"""User-facing native results, separate from predicted candidate acceptance."""
import math
import re


def last_verified_display(data):
    """Keep an earlier screenshot measurement distinct from current colors."""
    if data.get('verified') or data.get('last_verified_screenshot') is not True:return None
    colors=data.get('last_verified_colors');deltas=data.get('last_verified_deltas')
    if (not isinstance(colors,list) or len(colors) not in (2,3)
            or any(not isinstance(c,str) or not re.fullmatch('#[0-9A-F]{6}',c) for c in colors)):
        return None
    if not isinstance(deltas,list) or len(deltas)!=len(colors):deltas=[None]*len(colors)
    deltas=[d if type(d) in (int,float) and math.isfinite(d) and d>=0 else None for d in deltas]
    return dict(label='上次实测（当前未确认）',colors=list(colors),deltas=deltas,accepted=False,current=False)


# Causes of a screenshot verification or observation that did not pass; a
# code may carry a 1-based region number (hex_mismatch.2), kept in diagnostics.
VERIFICATION_TEXT={
    'occluded':('色卡被其他窗口挡住',
        '染色画面上方有其他窗口挡住了色卡，本轮未发送操作。请移开遮挡的窗口后重新开始。'),
    'ocr_timeout':('色码识别超时',
        '电脑较忙，色码文字来不及识别完，本轮未发送操作。请关闭占用较大的程序后重新开始。'),
    'ocr_unread':('未读出色卡色码',
        '截图里的色码文字没有识别出来，本轮未发送操作。请保持染色画面完整清晰后重新开始。'),
    'hex_mismatch':('色码核对不一致',
        '截图读出的色码与游戏数据不同，本轮未发送操作。请关闭画面滤镜后重新开始。'),
    'swatch_mismatch':('色块颜色有偏差',
        '截图里的色块与色码相差过大，本轮未发送操作。请关闭画面滤镜、HDR 或夜间模式后重新开始。'),
    'display_scale':('显示缩放导致画面尺寸不一致',
        '截图尺寸与游戏画面像素不符。请还原游戏窗口，寻色期间不要更改显示缩放，然后重新开始。'),
}
# Session checks after preparation that name their own cause.
UNAVAILABLE_TEXT={
    'window_context':('未能核对游戏窗口',
        '核对时游戏窗口的尺寸、位置或画面状态发生了变化，或同时找到多个游戏窗口。请不要拖动、缩放或最小化游戏窗口后重试；仍失败时可改用截图寻色。'),
    'input_backend':('未能核对游戏输入方式',
        '游戏的输入状态前后读取不一致，例如正在切换界面或加载。请回到游戏普通界面后重试。'),
    'palette_position':('未能读取色板位置',
        '读取色板在画面中的位置时没有通过核对，本轮未发送操作。可改用截图寻色，或重启游戏后再试精准寻色；详细原因已写入诊断记录。'),
    'unity_engine':('游戏引擎已更新',
        '游戏的引擎文件与已适配的版本不同，精准寻色暂时无法使用；截图寻色不受影响，可改用截图寻色。'),
    'render_scale':('画面分辨率无法对应',
        '游戏的渲染分辨率与窗口尺寸不一致，且无法换算坐标。请改为窗口化，或把游戏分辨率设为与显示器一致后重试。'),
    'input_assistant':('游戏输入被辅助功能接管',
        '游戏的鼠标位置与按键由输入辅助功能接管，模拟鼠标操作可能无效，本轮未发送操作。可改用截图寻色。'),
    'process_changed':('游戏进程已变化',
        '核对期间游戏退出或重新启动。请重新选择游戏窗口后再开始。'),
}

# Guidance while the cards are still being verified.
VERIFICATION_WAIT_TEXT={
    'occluded':
        '色卡被其他窗口挡住，请移开遮挡的窗口；工具正在重新核对色卡。F9 可停止。',
    'ocr_timeout':
        '色码识别较慢，请关闭占用较大的程序；工具正在重新核对色卡。F9 可停止。',
    'ocr_unread':
        '暂未读出色卡色码，请保持染色画面完整清晰；工具正在重新核对色卡。F9 可停止。',
    'hex_mismatch':
        '截图色码与游戏数据暂不一致，请关闭画面滤镜；工具正在重新核对色卡。F9 可停止。',
    'swatch_mismatch':
        '色块颜色与色码有偏差，请关闭画面滤镜、HDR 或夜间模式；工具正在重新核对色卡。F9 可停止。',
}


def verification_wait_text(code):
    """Waiting guidance for a verification cause; None when unknown."""
    if not isinstance(code,str):return None
    return VERIFICATION_WAIT_TEXT.get(code.split('.')[0])


def verification_text(code):
    """Title and guidance for a verification cause such as ``hex_mismatch.2``; None when unknown."""
    if not isinstance(code,str):return None
    return VERIFICATION_TEXT.get(code.split('.')[0])


def candidate_reason_text(reason):
    """Explain selection rejections without displaying internal exception text."""
    if reason in ('insufficient_protected_time','candidate_compile_timeout'):
        return '剩余时间不足以完成切换、返回与颜色复核，已保留当前实测结果。'
    if reason=='insufficient_protected_actions':
        return '完整切换与返回路线超过剩余操作额度，已保留当前实测结果。'
    if reason=='candidate_return_not_proven':
        return '所选方案的返回路线尚未完成验证，已保留当前实测结果。'
    if reason=='candidate_endpoint_not_reproduced':
        return '所选方案无法完成路线复核，已保留当前实测结果。'
    if reason=='reference_changed':
        return '当前色板位置或颜色已变化，已重新读取；请选择当前候选。'
    if reason=='stale_or_unknown_candidate':
        return '所选候选已失效，已保留当前颜色。'
    return '所选方案暂时无法安全切换，已保留当前实测结果。'


def retry_reason_text(reason):
    """Explain a disabled reset without presenting every refusal as a timeout."""
    if reason=='insufficient_retry_time':
        return '剩余时间不足以完成重试，已保留当前颜色。'
    if reason=='insufficient_retry_actions':
        return '剩余操作次数不足以完成重试，已保留当前颜色。'
    if reason=='action_limit':
        return '本局自动操作次数已达上限，已保留当前颜色。'
    if reason=='round_limit':
        return '本局自动搜索次数已达上限，已保留当前颜色。'
    if reason=='unsupported_retry_settings':
        return '无法确认当前画板的缩小路线，已保留当前颜色。'
    if reason=='retry_recovery_unavailable':
        return '无法确认重试后的恢复路线，已保留当前颜色。'
    if reason=='retry_resetting':
        return '当前动作尚未结束，请稍候再重试。'
    if reason=='session_closing':
        return '本局正在结束，已保留当前颜色。'
    return '当前状态暂时无法重试，已保留当前颜色。'


def result_text(data):
    reason=data.get('stop_reason')
    if reason=='unavailable' and data.get('unavailable_reason')=='server_selection':
        return ('服务器与游戏窗口不匹配','请在窗口选项旁选择对应服务器，并重新选择该服务器的游戏窗口。')
    if reason=='interrupted':
        if data.get('interruption_reason')=='focus_lost':
            return ('游戏失去焦点，已停止寻色','请保持游戏窗口在前台，再按 F8 开始。窗口尺寸本身不会触发此提示。')
        if data.get('interruption_reason')=='window_changed':
            return ('游戏窗口已移动或调整尺寸','运行期间窗口几何已变化，已停止旧坐标操作。请按 F8 按当前窗口重新识别。')
        if data.get('interruption_reason')=='activation_failed':
            return ('请先切回游戏窗口','未能将游戏切到前台，本轮已停止。请点击游戏窗口后按 F8 开始。')
    if reason=='palette_ended':
        return ('染色界面已关闭或结束','已停止自动操作。上次实测记录仅供查看，请以游戏当前颜色为准。')
    if reason=='session_binding_changed':
        return ('本局色板数据已变化','本局绑定不再成立，已停止自动操作。上次实测记录仅供查看，请以游戏当前颜色为准。')
    if reason in ('session_probe_unstable','session_observation_unstable'):
        return ('色板状态读取不稳定','多次检查仍未确认本局色板状态，已停止操作并保存诊断记录。上次实测记录仅供查看，请以游戏当前颜色为准。')
    if reason=='retry_minimum_unconfirmed':
        return ('重试缩放未完成确认','画板缩小后的状态未能确认，已停止重试。请以游戏当前颜色为准。')
    if reason=='input_outcome_unknown':
        return ('操作状态未完成确认','未能确认鼠标操作和释放状态，已停止后续动作。请以游戏当前颜色为准。')
    if reason=='initial_validation_timeout':
        return ('游戏初始化检查超时','进程或窗口检查尚未完成。请在游戏普通界面重试，并附上本次诊断记录。')
    if reason=='discovery_read_failure':
        return ('寻色准备未完成','本次准备未能完成，已停止并保存诊断记录。请在游戏普通界面重试，无需消耗染色道具。')
    if reason in ('initial_discovery_timeout','discovery_incomplete_timeout'):
        return ('色板扫描尚未完成','本次扫描未能完成候选和唯一性检查，不能据此判断没有染色板。请在游戏普通界面重新准备，等提示就绪后再进入染色。')
    if reason=='ambiguous_active_palette_timeout':
        return ('未能唯一绑定染色板','检测到多个活动色板候选。请确认只打开了一个染色板，并附上诊断记录。')
    if reason=='no_active_palette_timeout':
        return ('等待染色界面超时','等待期间未找到已验证的活动染色板，本轮没有发送操作。')
    if reason in ('initial_visual_timeout','observation_failed'):
        detail=data.get('stop_detail')
        cause=verification_text(detail) or UNAVAILABLE_TEXT.get(detail)
        if cause:return cause
    if reason=='read_failure_limit':
        category=data.get('unavailable_reason')
        if category not in (None,'preparation'):
            return result_text(dict(data,stop_reason='unavailable'))
        return ('游戏数据连续读取失败','多次读取本局色板与窗口状态都没有成功，已停止，本轮没有发送操作；详细原因已写入诊断记录。')
    if reason=='initial_visual_timeout':
        return ('本局色卡布局识别未完成','已检测到本局染色板，但色卡或取色点未完成截图核对，本轮未发送操作。截图与分割诊断已保存，请以游戏当前画面为准。')
    if reason=='user_candidate_observed' and data.get('verified'):
        return ('所选方案已复核','已保留您选择的方案。请查看各区域实测色差，在游戏内手动确认是否套用。')
    if reason=='candidate_recovery_unconfirmed':
        return ('所选方案返回未完成复核','切换后的恢复结果尚未确认。请以游戏当前颜色为准，详细记录已保存。')
    if reason=='no_available_regions':return ('本局没有已启用的可用区域','本局没有已启用的可用区域，请启用区域 1 或 2。')
    if data.get('verified') and data.get('accepted') and reason=='target_observed':
        return ('目标 HEX 已精确匹配' if data.get('target_exact') else '目标颜色已在容差内匹配',
                '当前颜色符合目标要求，但未回到此前保留的配色；请以游戏当前颜色为准。' if data.get('best_current') is False else
                '游戏色码已复核，请在游戏内手动确认是否套用。')
    if reason=='compromise_observed' and data.get('verified'):
        if data.get('best_current') is False:
            return ('未命中目标 · 当前妥协结果','当前颜色已复核，但未恢复此前更好的实测结果，请在游戏内手动确认是否采用。')
        detail='当前妥协配色已经复核。选色兼顾色相与饱和度，色差仍按原有 ΔE 显示；请在游戏内手动确认是否套用。'
        refinement=data.get('refinement_stop')
        if refinement in ('local_search_budget','local_search_timeout'):
            detail+=' 本轮细化搜索时间已用完，保留当前结果；不能据此判断无解。'
        elif refinement=='local_family_exhausted':
            detail+=' 当前局部动作组合未找到可安全执行的改善路线，不能据此判断无解。'
        elif refinement=='insufficient_protected_time':
            detail+=' 已保留恢复时间，当前余量不足以再安全试探。'
        return ('未命中目标 · 妥协方案',detail)
    if reason=='not_found_in_budget':
        return ('本轮未找到达标方案','有限搜索未找到符合目标的可执行方案，不能据此判断色板无解。')
    if reason=='insufficient_time':return ('剩余时间不足，已停止','未继续发送操作，请以游戏当前颜色为准。')
    if reason in ('insufficient_route_actions','insufficient_compromise_actions'):
        return ('剩余操作额度不足，已保留当前颜色','完整路线超过本轮剩余操作额度，未执行部分路线；请查看当前游戏颜色。')
    if reason=='observation_failed':return ('颜色复核暂未完成，已停止','已保留能够读取的游戏色码；该记录未完成截图复核，请以游戏当前颜色为准。')
    if reason=='already_active_palette':return ('无法绑定当前染色板','请确认只打开了一个染色板；关闭重叠窗口后重试。')
    if reason=='unavailable':
        category=data.get('unavailable_reason')
        if category=='process_access':
            return ('无法读取游戏进程（权限被拒绝）','请让工具与游戏使用相同权限级别；若游戏以管理员运行，请右键工具选择「以管理员身份运行」后重开。先在游戏普通界面重试，确认权限检查通过后再开始新一局染色。')
        if category=='module_resolution':
            return ('未能定位游戏模块','已记录目标进程及实际安装路径，请查看诊断记录。')
        if category=='game_build':
            return ('当前游戏版本尚未支持','游戏模块或数据版本与当前适配版本不同，详情已写入诊断记录。')
        if category=='ocr.pathUnreadable':
            return ('文字识别组件读不到所在路径','程序文件夹的路径里有系统编码不支持的文字。请把整个 ColorStudio 文件夹移到 D:\\ColorStudio 这类纯英文路径后重试。')
        if category=='ocr.componentMissing':
            return ('文字识别组件缺失','请重新解压完整安装包，并保留旁边的 _internal 文件夹。')
        if category in ('ocr.componentInvalid','ocr_assets'):
            return ('文字识别组件不可用','文字识别组件无法启动或响应过慢。请关闭占用较大的程序后重试；仍不可用时请重新解压完整安装包。')
        if category in UNAVAILABLE_TEXT:return UNAVAILABLE_TEXT[category]
        if category=='display_scale':return VERIFICATION_TEXT['display_scale']
        if category=='coordinate_mapping':
            return ('窗口坐标映射未完成','已记录游戏内部尺寸、物理窗口尺寸及缩放信息，请查看诊断记录。')
        if category=='window_measurement':
            return ('未能读取物理窗口坐标','请恢复游戏窗口，详情已写入诊断记录。')
        return ('当前游戏或窗口条件不支持','请检查游戏版本、窗口和程序权限，详情已写入诊断记录。')
    if reason=='interrupted':return ('已停止自动染色','请以游戏当前颜色为准。')
    if reason=='model_response_mismatch':return ('实际操作响应不符，已停止','已停止后续操作，请查看当前游戏颜色。')
    if reason=='internal_error':return ('工具内部错误，已停止','本轮未继续发送操作，详细异常已写入诊断记录。')
    if not data.get('verified'):
        return ('本轮寻色已停止','当前色码未完成复核，请以游戏内显示为准。')
    return ('本轮寻色已结束','当前颜色未达到全部目标，请以游戏内显示为准。')

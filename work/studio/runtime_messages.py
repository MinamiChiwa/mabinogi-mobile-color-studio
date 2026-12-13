"""Localized runtime diagnostics; technical exception identifiers stay in logs."""

# Complete clauses take precedence over generic UI words such as 'Region'.
EN = {
    '当前颜色已保留，未能进一步调整。': 'The current colors are kept. No further adjustment was available.',
    '自动染色': 'Automatic dyeing',
    '正在恢复本轮已实测的最佳方案。': 'Restoring the best combination measured in this round.',
    '未能恢复先前最佳结果，请以游戏当前颜色为准。': 'The previous best result could not be restored. Check the current colors in the game.',
    '先前最佳实测（未恢复）': 'Previous best measurement (not restored)',
    '本轮没有在预测阶段确认稳定可达的方案，未发送自动移动。': 'No reliably reachable combination was confirmed during prediction, so no automatic movement was sent.',
    '所选方案无法从当前位置可靠到达，已保留当前颜色。': 'The selected combination cannot be reached reliably from the current position. The current colors are kept.',
    '颜色板采集未能完成，已停止自动移动并保留游戏当前画面。': 'The color board could not be captured. Automatic movement stopped and the current game frame was kept.',
    '颜色板校验未能完成，已停止自动移动并保留游戏当前画面。': 'The color board could not be verified. Automatic movement stopped and the current game frame was kept.',
    '当前动作未能可靠复核，已停止自动移动并保留游戏当前画面。': 'The latest action could not be verified reliably. Automatic movement stopped and the current game frame was kept.',
    '备用方案未能可靠复核，已保留当前游戏画面。': 'The fallback could not be verified reliably. The current game frame is kept.',
    '所选备用方案未能可靠复核，已保留自动方案。': 'The selected fallback could not be verified reliably. The automatic combination is kept.',
    '所选方案未能完成位置复核，已保留自动方案。': 'The selected combination could not complete position verification. The automatic combination is kept.',
    '备用方案未能完成位置复核，已保留当前游戏画面。': 'The fallback could not complete position verification. The current game frame is kept.',
    '自动方案未返回可验证结果，已停止自动移动并保留游戏当前画面。': 'The automatic combination returned no verifiable result. Automatic movement stopped and the current game frame was kept.',
    '自动方案未能完成位置复核，已停止自动移动并保留当前游戏画面。': 'The automatic combination could not complete position verification. Automatic movement stopped and the current game frame was kept.',
    '自动染色未能可靠完成，已停止自动移动并保留游戏当前画面。': 'Automatic dyeing could not be completed reliably. Automatic movement stopped and the current game frame was kept.',
    '候选选择未能完成，已保持自动方案。': 'The candidate selection could not be completed. The automatic combination is kept.',
    '当前缩放已到游戏可用范围，正在改用无需继续缩放的备用方案。': 'The game zoom range has been reached. Trying a fallback that does not require further zooming.',
    '备用方案未返回可验证结果，已保留当前游戏画面。': 'The fallback returned no verifiable result. The current game frame is kept.',
    '所选方案无法生成安全操作，保持自动最佳方案。': 'The selected combination could not produce a safe action. The automatic best combination is kept.',
    '所选方案未返回可验证结果，已保留自动方案。': 'The selected combination returned no verifiable result. The automatic combination is kept.',
    '已停止自动移动': 'Automatic movement stopped',
    '已保留当前画面': 'Current game frame kept',
    '动作响应未能可靠确认，已读取并保留当前游戏颜色；请在游戏内确认是否套用。': 'The action response could not be verified reliably. The current game colors were read and kept; confirm the result in the game.',
    '当前动作未能可靠复核，已停止自动移动。': 'The latest action could not be verified reliably. Automatic movement stopped.',
    '可识别纹理特征不足': 'Not enough identifiable texture features',
    '前后图像匹配点不足': 'Not enough matching points between the captured images',
    '无法计算可靠位移': 'A reliable displacement could not be calculated',
    '一致纹理匹配点不足': 'Not enough consistent texture matches',
    '同材质重叠区域不足': 'Not enough overlap within the same material',
    '部分材质重叠区域不足': 'Not enough overlap in one or more material regions',
    '同材质颜色校验未通过': 'Color validation within the same material failed',
    '前后图像配准未通过': 'Alignment of the captured images could not be verified',
    '无法验证色板位置：': 'The board position could not be verified: ',
    '。已停止自动移动，请手动检查当前颜色。': '. Automatic movement stopped. Check the current colors in the game.',
    '无法验证色板位置：前后图像配准未通过。': 'The board position could not be verified because image alignment failed.',
    '游戏倒计时已到安全截止时间。': 'The game countdown reached the safe input deadline. Automatic movement stopped.',
    '诊断输入预留时间不足。': 'There is not enough time for the next diagnostic input.',
    '输入阶段预留时间不足。': 'Movement has ended to leave time for verification and return.',
    '本次调整未完成，已读取当前游戏颜色。': 'This adjustment was not completed. The current game colors have been read.',
    '未能读取当前色码，请以游戏内显示为准。': 'The current color codes could not be read. Refer to the colors displayed in the game.',
    '入口坐标参数已忽略；等待用户手动进入倒计时染色界面': 'The entry coordinates were ignored. Waiting for the timed dye screen to be opened manually.',
    '文字识别组件不可用，请修复 Tesseract 后再开始染色采样。': 'OCR is unavailable. Repair Tesseract before starting another dye session.',
}
TW = {
    '当前颜色已保留，未能进一步调整。': '已保留目前顏色，無法進一步調整。',
    '自动染色': '自動染色',
    '正在恢复本轮已实测的最佳方案。': '正在恢復本輪已實測的最佳方案。',
    '未能恢复先前最佳结果，请以游戏当前颜色为准。': '未能恢復先前最佳結果，請以遊戲目前顏色為準。',
    '先前最佳实测（未恢复）': '先前最佳實測（未恢復）',
    '本轮没有在预测阶段确认稳定可达的方案，未发送自动移动。': '本輪未能在預測階段確認穩定可達的方案，因此未發送自動移動。',
    '所选方案无法从当前位置可靠到达，已保留当前颜色。': '所選方案無法從目前位置可靠到達，已保留目前顏色。',
    '颜色板采集未能完成，已停止自动移动并保留游戏当前画面。': '無法完成顏色板採集，已停止自動移動並保留目前遊戲畫面。',
    '颜色板校验未能完成，已停止自动移动并保留游戏当前画面。': '無法完成顏色板驗證，已停止自動移動並保留目前遊戲畫面。',
    '当前动作未能可靠复核，已停止自动移动并保留游戏当前画面。': '最近一次操作無法可靠複核，已停止自動移動並保留目前遊戲畫面。',
    '备用方案未能可靠复核，已保留当前游戏画面。': '備用方案無法可靠複核，保留目前遊戲畫面。',
    '所选备用方案未能可靠复核，已保留自动方案。': '所選備用方案無法可靠複核，保留自動方案。',
    '所选方案未能完成位置复核，已保留自动方案。': '所選方案無法完成位置複核，保留自動方案。',
    '备用方案未能完成位置复核，已保留当前游戏画面。': '備用方案無法完成位置複核，保留目前遊戲畫面。',
    '自动方案未返回可验证结果，已停止自动移动并保留游戏当前画面。': '自動方案未返回可驗證結果，已停止自動移動並保留目前遊戲畫面。',
    '自动方案未能完成位置复核，已停止自动移动并保留当前游戏画面。': '自動方案無法完成位置複核，已停止自動移動並保留目前遊戲畫面。',
    '自动染色未能可靠完成，已停止自动移动并保留游戏当前画面。': '自動染色無法可靠完成，已停止自動移動並保留目前遊戲畫面。',
    '候选选择未能完成，已保持自动方案。': '候選方案選擇未完成，保留自動方案。',
    '当前缩放已到游戏可用范围，正在改用无需继续缩放的备用方案。': '遊戲縮放已達可用範圍，正在改用不需繼續縮放的備用方案。',
    '备用方案未返回可验证结果，已保留当前游戏画面。': '備用方案未返回可驗證結果，保留目前遊戲畫面。',
    '所选方案无法生成安全操作，保持自动最佳方案。': '所選方案無法產生安全操作，保留自動最佳方案。',
    '所选方案未返回可验证结果，已保留自动方案。': '所選方案未返回可驗證結果，保留自動方案。',
    '已停止自动移动': '已停止自動移動',
    '已保留当前画面': '已保留目前畫面',
    '动作响应未能可靠确认，已读取并保留当前游戏颜色；请在游戏内确认是否套用。': '操作回應無法可靠確認，已讀取並保留目前遊戲顏色；請在遊戲內確認是否套用。',
    '当前动作未能可靠复核，已停止自动移动。': '最近一次操作無法可靠複核，已停止自動移動。',
    '可识别纹理特征不足': '可辨識的紋理特徵不足',
    '前后图像匹配点不足': '前後影像的匹配點不足',
    '无法计算可靠位移': '無法計算可靠的位移',
    '一致纹理匹配点不足': '一致的紋理匹配點不足',
    '同材质重叠区域不足': '相同材質的重疊範圍不足',
    '部分材质重叠区域不足': '部分材質的重疊範圍不足',
    '同材质颜色校验未通过': '相同材質的顏色驗證未通過',
    '前后图像配准未通过': '前後影像的對齊驗證未通過',
    '游戏倒计时已到安全截止时间。': '遊戲倒數已到達安全操作期限，已停止自動移動。',
    '诊断输入预留时间不足。': '下一次診斷操作所需的時間不足。',
    '输入阶段预留时间不足。': '已結束移動，預留複核與返回時間。',
    '本次调整未完成，已读取当前游戏颜色。': '本次調整未完成，已讀取目前遊戲顏色。',
    '未能读取当前色码，请以游戏内显示为准。': '無法讀取目前色碼，請以遊戲內顯示為準。',
    '文字识别组件不可用，请修复 Tesseract 后再开始染色采样。': '文字辨識元件無法使用，請修復 Tesseract 後再開始染色採樣。',
}

# These are stable internal exception messages, not UI mode identifiers.
# Resolve them only at the display boundary, keeping saved diagnostics intact.
ERROR_SOURCE = {
    'Candidate expired or no longer matches the session': '候选方案已失效，或不再对应当前染色局。',
    'Candidate batch is empty': '当前没有可执行的候选方案。',
    'Default candidate already reserved': '自动方案已选定，无法重复选择。',
    'Default candidate must be executed first': '自动方案尚未完成定位，暂时无法切换。',
    'Candidate choice already made or unknown': '候选选择已提交，或所选方案已失效。',
    'Candidate was not reserved for execution': '所选方案尚未通过执行检查。',
    'Default candidate must be executed before a choice': '自动方案尚未完成定位，暂时无法切换。',
    'Automatic default must be executed before a choice': '自动方案尚未完成定位，暂时无法切换。',
    'Default candidate was already executed': '自动方案已执行，未重复发送操作。',
    'Unknown default candidate': '自动方案已失效，无法继续定位。',
    'Requested candidate is not the automatic default': '所选方案与自动方案不一致，未执行定位。',
    'Unknown candidate': '所选候选方案已失效。',
    'A different candidate choice is already reserved': '已有其他候选选择等待执行。',
    'Measured default pose is unavailable': '缺少当前姿态测量，未执行切换，保持当前颜色。',
    'Duplicate candidate IDs': '候选方案标识重复，无法安全选择。',
    'Invalid image registration': '图像配准数据无效，已停止自动移动。',
    'Scale or rotation changed; recompute candidates': '色板缩放或角度已变化，原候选方案失效。',
    'Game HEX could not be read reliably': '无法可靠读取游戏 HEX 色码，未确认结果达标。',
    'Board moved while choosing; recompute candidates': '选择期间色板已移动，原候选方案失效。',
    'Board too small': '识别到的色板尺寸过小，无法安全移动。',
    'Invalid wheel scale estimate': '无法可靠估算滚轮缩放倍率，已停止自动移动。',
    'Session geometry changed': '游戏窗口或色板位置已变化，原候选方案失效。',
    'Insufficient execution time': '游戏倒计时已结束，停止后续定位。',
    'Requested scale falls between wheel steps and no detent meets marker tolerance': '游戏滚轮档位无法达到所需倍率，已停止自动移动。',
    'Translation did not converge': '多次平移后仍未达到目标位置，已停止自动移动。',
    'Drag produced no measurable motion': '拖动后未检测到可靠位移，已停止自动移动。',
    'Unexpected image displacement': '色板位移与指令不符，已停止自动移动。',
    'Gesture pivot moved unexpectedly': '操作中心发生异常位移，已停止自动移动。',
    'Unexpected or stalled rotation': '色板旋转未响应或与指令不符，已停止自动移动。',
    'Unexpected or stalled wheel response': '色板缩放未响应或与指令不符，已停止自动移动。',
    'Positioning did not converge at all three markers': '三个取色点未全部对齐，已停止自动移动。',
    'No time for HEX verification': '游戏倒计时已结束，未完成 HEX 复核。',
    'HEX verification exceeded the deadline': 'HEX 复核期间游戏倒计时结束，未确认结果达标。',
    'Game HEX changed between verification frames': '两次读取的游戏 HEX 不一致，未确认结果达标。',
    'Board moved during HEX verification': 'HEX 复核期间色板发生移动，未确认结果达标。',
    'Marker alignment changed during verification': '复核期间取色点对齐发生变化，未确认结果达标。',
    'Game countdown deadline is unavailable': '缺少可靠的游戏倒计时，未开始后续操作。',
    'Workflow deadline expired before build': '游戏倒计时已结束，未开始拼图。',
    'Workflow deadline expired during build': '拼图期间游戏倒计时结束，未发布候选。',
    'Workflow deadline expired before choice': '游戏倒计时已结束，未切换候选方案。',
    'Candidate execution did not return measured pose and HEX verification': '候选执行缺少位置测量或 HEX 复核结果，未确认定位成功。',
    'Texture translation could not be established': '无法可靠测量采集图像的位移，未继续拼图。',
    'Measured motion disagrees with capture command': '采集图像位移与操作指令不符，未继续拼图。',
    'No validated vertical period': '无法验证色板的纵向重复周期，未继续拼图。',
    'Grid capture needs at least four board frames': '采集到的色板画面不足，无法拼图。',
    'Atlas analysis did not produce report.json': '拼图分析未生成有效结果，未发布候选。',
}

_ERROR_EN = {
    'Candidate expired or no longer matches the session': 'The candidate expired or no longer belongs to this dye session.',
    'Candidate batch is empty': 'There are no executable candidates.',
    'Default candidate already reserved': 'The automatic combination has already been selected.',
    'Default candidate must be executed first': 'The automatic combination must finish positioning before switching.',
    'Candidate choice already made or unknown': 'A choice was already submitted, or the selected candidate expired.',
    'Candidate was not reserved for execution': 'The selected combination has not passed the execution checks.',
    'Default candidate was already executed': 'The automatic combination was already executed. No input was repeated.',
    'Unknown default candidate': 'The automatic combination expired. Positioning cannot continue.',
    'Requested candidate is not the automatic default': 'The requested combination differs from the automatic selection. No positioning was performed.',
    'Unknown candidate': 'The selected candidate expired.',
    'A different candidate choice is already reserved': 'Another candidate choice is already pending.',
    'Duplicate candidate IDs': 'Candidate identifiers are duplicated. A safe selection could not be made.',
    'Invalid image registration': 'Image alignment data is invalid. Automatic movement stopped.',
    'Scale or rotation changed; recompute candidates': 'The board scale or angle changed. The previous candidates are no longer valid.',
    'Game HEX could not be read reliably': 'Game HEX codes could not be read reliably. The result has not been verified.',
    'Board moved while choosing; recompute candidates': 'The board moved during selection. The previous candidates are no longer valid.',
    'Board too small': 'The detected board is too small for safe movement.',
    'Invalid wheel scale estimate': 'The wheel zoom scale could not be estimated reliably. Automatic movement stopped.',
    'Session geometry changed': 'The game window or board position changed. The previous candidates are no longer valid.',
    'Insufficient execution time': 'The game countdown ended. Positioning stopped.',
    'Requested scale falls between wheel steps and no detent meets marker tolerance': 'The available wheel steps cannot reach the required scale. Automatic movement stopped.',
    'Translation did not converge': 'Repeated drags did not reach the target position. Automatic movement stopped.',
    'Drag produced no measurable motion': 'No reliable movement was detected after dragging. Automatic movement stopped.',
    'Unexpected image displacement': 'Board movement did not match the command. Automatic movement stopped.',
    'Gesture pivot moved unexpectedly': 'The control pivot moved unexpectedly. Automatic movement stopped.',
    'Unexpected or stalled rotation': 'Board rotation did not respond or did not match the command. Automatic movement stopped.',
    'Unexpected or stalled wheel response': 'Board zoom did not respond or did not match the command. Automatic movement stopped.',
    'Positioning did not converge at all three markers': 'The three color markers could not all be aligned. Automatic movement stopped.',
    'No time for HEX verification': 'The game countdown ended before HEX verification completed.',
    'HEX verification exceeded the deadline': 'The game countdown ended during HEX verification. The result has not been verified.',
    'Game HEX changed between verification frames': 'The two game HEX readings differed. The result has not been verified.',
    'Board moved during HEX verification': 'The board moved during HEX verification. The result has not been verified.',
    'Marker alignment changed during verification': 'Marker alignment changed during verification. The result has not been verified.',
    'Game countdown deadline is unavailable': 'A reliable game countdown is unavailable. No further input was started.',
    'Workflow deadline expired before build': 'The game countdown ended before atlas reconstruction started.',
    'Workflow deadline expired during build': 'The game countdown ended during atlas reconstruction. No candidates were published.',
    'Workflow deadline expired before choice': 'The game countdown ended. The candidate was not switched.',
    'Candidate execution did not return measured pose and HEX verification': 'Position measurements or HEX verification are missing. Successful positioning has not been confirmed.',
    'Texture translation could not be established': 'Captured image displacement could not be measured reliably. Atlas reconstruction stopped.',
    'Measured motion disagrees with capture command': 'Captured image displacement did not match the command. Atlas reconstruction stopped.',
    'No validated vertical period': 'The vertical repeat period of the board could not be verified. Atlas reconstruction stopped.',
    'Grid capture needs at least four board frames': 'There are not enough board images for atlas reconstruction.',
    'Atlas analysis did not produce report.json': 'Atlas analysis did not produce a valid result. No candidates were published.',
}
for _technical, _english in _ERROR_EN.items():
    EN[ERROR_SOURCE[_technical]] = _english

ERROR_SOURCE['Positioning did not converge at all color markers']='取色点未全部对齐，已停止自动移动。'
EN['取色点未全部对齐，已停止自动移动。']='The color markers could not all be aligned. Automatic movement stopped.'
TW['取色点未全部对齐，已停止自动移动。']='取色點未全部對齊，已停止自動移動。'
EN['未识别到染色小游戏的完整色码卡片。请先进入限时染色界面。']='The complete dye color-card layout was not detected. Open the timed dye screen first.'
TW['未识别到染色小游戏的完整色码卡片。请先进入限时染色界面。']='未辨識到染色小遊戲的完整色碼卡片，請先進入限時染色畫面。'

for _axis, _cn, _tw, _en in ((0, '横向', '橫向', 'horizontal'), (1, '纵向', '縱向', 'vertical')):
    for _technical, _reason_cn, _reason_tw, _reason_en in (
        ('Insufficient validated period returns on axis', '重复周期证据不足', '重複週期的證據不足', 'Not enough evidence for the'),
        ('Inconsistent period returns on axis', '重复周期测量不一致', '重複週期的測量不一致', 'Inconsistent measurements of the'),
    ):
        _source = f'色板{_cn}{_reason_cn}，未继续拼图。'
        ERROR_SOURCE[f'{_technical} {_axis}'] = _source
        EN[_source] = f'{_reason_en} {_en} repeat period. Atlas reconstruction stopped.'
        TW[_source] = f'色板{_tw}{_reason_tw}，未繼續拼圖。'

# OCR component and cross-machine diagnostics.
EN.update({
    '文字识别组件读不到所在路径：程序文件夹的路径里有系统编码不支持的文字。请把整个 ColorStudio 文件夹移到 D:\\ColorStudio 这类纯英文路径后重试。':
        'The OCR component cannot read its folder: the program folder path contains characters the system encoding cannot represent. Move the whole ColorStudio folder to an English-only path such as D:\\ColorStudio and try again.',
    '文字识别组件响应过慢：20 秒内没有完成识别。请关闭占用较大的程序后重试。':
        'The OCR component responded too slowly: recognition did not finish within 20 seconds. Close programs that use heavy resources and try again.',
    '文字识别组件读不到所在路径':
        'The OCR component cannot read its folder',
    '程序文件夹的路径里有系统编码不支持的文字。请把整个 ColorStudio 文件夹移到 D:\\ColorStudio 这类纯英文路径后重试。':
        'The program folder path contains characters the system encoding cannot represent. Move the whole ColorStudio folder to an English-only path such as D:\\ColorStudio and try again.',
    '文字识别组件缺失':
        'OCR component missing',
    '请重新解压完整安装包，并保留旁边的 _internal 文件夹。':
        'Extract the complete package again and keep the _internal folder next to the program.',
    '文字识别组件不可用':
        'OCR component unavailable',
    '文字识别组件无法启动或响应过慢。请关闭占用较大的程序后重试；仍不可用时请重新解压完整安装包。':
        'The OCR component could not start or responded too slowly. Close programs that use heavy resources and try again; if it still fails, extract the complete package again.',
})
TW.update({
    '文字识别组件读不到所在路径：程序文件夹的路径里有系统编码不支持的文字。请把整个 ColorStudio 文件夹移到 D:\\ColorStudio 这类纯英文路径后重试。':
        '文字辨識元件讀不到所在路徑：程式資料夾的路徑裡有系統編碼不支援的文字。請把整個 ColorStudio 資料夾移到 D:\\ColorStudio 這類純英文路徑後重試。',
    '文字识别组件响应过慢：20 秒内没有完成识别。请关闭占用较大的程序后重试。':
        '文字辨識元件回應過慢：20 秒內沒有完成辨識。請關閉占用較大的程式後重試。',
    '文字识别组件读不到所在路径':
        '文字辨識元件讀不到所在路徑',
    '程序文件夹的路径里有系统编码不支持的文字。请把整个 ColorStudio 文件夹移到 D:\\ColorStudio 这类纯英文路径后重试。':
        '程式資料夾的路徑裡有系統編碼不支援的文字。請把整個 ColorStudio 資料夾移到 D:\\ColorStudio 這類純英文路徑後重試。',
    '文字识别组件缺失':
        '文字辨識元件缺失',
    '请重新解压完整安装包，并保留旁边的 _internal 文件夹。':
        '請重新解壓縮完整安裝包，並保留旁邊的 _internal 資料夾。',
    '文字识别组件不可用':
        '文字辨識元件無法使用',
    '文字识别组件无法启动或响应过慢。请关闭占用较大的程序后重试；仍不可用时请重新解压完整安装包。':
        '文字辨識元件無法啟動或回應過慢。請關閉占用較大的程式後重試；仍無法使用時請重新解壓縮完整安裝包。',
})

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

# Native screenshot verification and session-check causes.
EN.update({
    '色卡被其他窗口挡住':
        'Color cards are covered by another window',
    '染色画面上方有其他窗口挡住了色卡，本轮未发送操作。请移开遮挡的窗口后重新开始。':
        'Another window covers the color cards on the dye screen. No input was sent this round. Move the covering window away and start again.',
    '色码识别超时':
        'HEX recognition timed out',
    '电脑较忙，色码文字来不及识别完，本轮未发送操作。请关闭占用较大的程序后重新开始。':
        'The computer is busy and the HEX text could not be recognized in time. No input was sent this round. Close programs that use heavy resources and start again.',
    '未读出色卡色码':
        'Card HEX could not be read',
    '截图里的色码文字没有识别出来，本轮未发送操作。请保持染色画面完整清晰后重新开始。':
        'The HEX text in the screenshot was not recognized. No input was sent this round. Keep the dye screen fully visible and clear, then start again.',
    '色码核对不一致':
        'HEX check mismatch',
    '截图读出的色码与游戏数据不同，本轮未发送操作。请关闭画面滤镜后重新开始。':
        'The HEX read from the screenshot differs from the game data. No input was sent this round. Turn off screen filters and start again.',
    '色块颜色有偏差':
        'Swatch color differs',
    '截图里的色块与色码相差过大，本轮未发送操作。请关闭画面滤镜、HDR 或夜间模式后重新开始。':
        'The swatch in the screenshot differs too much from its HEX. No input was sent this round. Turn off screen filters, HDR or night mode, then start again.',
    '显示缩放导致画面尺寸不一致':
        'Display scaling changed the captured size',
    '截图尺寸与游戏画面像素不符。请还原游戏窗口，寻色期间不要更改显示缩放，然后重新开始。':
        'The captured size does not match the game pixels. Restore the game window, do not change display scaling during the search, then start again.',
    '未能读取色板位置':
        'Could not read the palette position',
    '读取色板在画面中的位置时没有通过核对，本轮未发送操作。可改用截图寻色，或重启游戏后再试精准寻色；详细原因已写入诊断记录。':
        'Reading where the palette is on screen did not pass its checks. No input was sent this round. Use Screenshot Search, or restart the game and try Precise Search again; the exact cause is in the diagnostic record.',
    '未能核对游戏窗口':
        'Could not verify the game window',
    '核对时游戏窗口的尺寸、位置或画面状态发生了变化，或同时找到多个游戏窗口。请不要拖动、缩放或最小化游戏窗口后重试；仍失败时可改用截图寻色。':
        'The game window size, position or screen state changed during the check, or several game windows were found. Do not move, resize or minimize the game window and try again; if it still fails, use Screenshot Search.',
    '未能核对游戏输入方式':
        'Could not verify the game input path',
    '游戏的输入状态前后读取不一致，例如正在切换界面或加载。请回到游戏普通界面后重试。':
        'The game input state differed between reads, for example while switching screens or loading. Return to the normal game screen and try again.',
    '游戏进程已变化':
        'The game process changed',
    '核对期间游戏退出或重新启动。请重新选择游戏窗口后再开始。':
        'The game exited or restarted during the check. Select the game window again, then start.',
    '游戏数据连续读取失败':
        'Game data reads failed repeatedly',
    '多次读取本局色板与窗口状态都没有成功，已停止，本轮没有发送操作；详细原因已写入诊断记录。':
        "Repeated reads of this session's palette and window state failed. The search stopped without sending input; details are in the diagnostics.",
    '色卡被其他窗口挡住，请移开遮挡的窗口；工具正在重新核对色卡。F9 可停止。':
        'Another window covers the color cards. Move it away; the cards are being checked again. Press F9 to stop.',
    '色码识别较慢，请关闭占用较大的程序；工具正在重新核对色卡。F9 可停止。':
        'HEX recognition is slow. Close programs that use heavy resources; the cards are being checked again. Press F9 to stop.',
    '暂未读出色卡色码，请保持染色画面完整清晰；工具正在重新核对色卡。F9 可停止。':
        'Card HEX has not been read yet. Keep the dye screen fully visible and clear; the cards are being checked again. Press F9 to stop.',
    '截图色码与游戏数据暂不一致，请关闭画面滤镜；工具正在重新核对色卡。F9 可停止。':
        'The screenshot HEX does not match the game data yet. Turn off screen filters; the cards are being checked again. Press F9 to stop.',
    '色块颜色与色码有偏差，请关闭画面滤镜、HDR 或夜间模式；工具正在重新核对色卡。F9 可停止。':
        'Swatch colors differ from their HEX. Turn off screen filters, HDR or night mode; the cards are being checked again. Press F9 to stop.',
})
TW.update({
    '色卡被其他窗口挡住':
        '色卡被其他視窗擋住',
    '染色画面上方有其他窗口挡住了色卡，本轮未发送操作。请移开遮挡的窗口后重新开始。':
        '染色畫面上方有其他視窗擋住了色卡，本輪未傳送操作。請移開遮擋的視窗後重新開始。',
    '色码识别超时':
        '色碼辨識超時',
    '电脑较忙，色码文字来不及识别完，本轮未发送操作。请关闭占用较大的程序后重新开始。':
        '電腦較忙，色碼文字來不及辨識完，本輪未傳送操作。請關閉佔用較大的程式後重新開始。',
    '未读出色卡色码':
        '未讀出色卡色碼',
    '截图里的色码文字没有识别出来，本轮未发送操作。请保持染色画面完整清晰后重新开始。':
        '截圖裡的色碼文字沒有辨識出來，本輪未傳送操作。請保持染色畫面完整清晰後重新開始。',
    '色码核对不一致':
        '色碼核對不一致',
    '截图读出的色码与游戏数据不同，本轮未发送操作。请关闭画面滤镜后重新开始。':
        '截圖讀出的色碼與遊戲資料不同，本輪未傳送操作。請關閉畫面濾鏡後重新開始。',
    '色块颜色有偏差':
        '色塊顏色有偏差',
    '截图里的色块与色码相差过大，本轮未发送操作。请关闭画面滤镜、HDR 或夜间模式后重新开始。':
        '截圖裡的色塊與色碼相差過大，本輪未傳送操作。請關閉畫面濾鏡、HDR 或夜間模式後重新開始。',
    '显示缩放导致画面尺寸不一致':
        '顯示縮放導致畫面尺寸不一致',
    '截图尺寸与游戏画面像素不符。请还原游戏窗口，寻色期间不要更改显示缩放，然后重新开始。':
        '截圖尺寸與遊戲畫面畫素不符。請還原遊戲視窗，尋色期間不要更改顯示縮放，然後重新開始。',
    '未能读取色板位置':
        '未能讀取色板位置',
    '读取色板在画面中的位置时没有通过核对，本轮未发送操作。可改用截图寻色，或重启游戏后再试精准寻色；详细原因已写入诊断记录。':
        '讀取色板在畫面中的位置時沒有通過核對，本輪未傳送操作。可改用截圖尋色，或重新啟動遊戲後再試精準尋色；詳細原因已寫入診斷記錄。',
    '未能核对游戏窗口':
        '未能核對遊戲視窗',
    '核对时游戏窗口的尺寸、位置或画面状态发生了变化，或同时找到多个游戏窗口。请不要拖动、缩放或最小化游戏窗口后重试；仍失败时可改用截图寻色。':
        '核對時遊戲視窗的尺寸、位置或畫面狀態發生了變化，或同時找到多個遊戲視窗。請不要拖動、縮放或最小化遊戲視窗後重試；仍失敗時可改用截圖尋色。',
    '未能核对游戏输入方式':
        '未能核對遊戲輸入方式',
    '游戏的输入状态前后读取不一致，例如正在切换界面或加载。请回到游戏普通界面后重试。':
        '遊戲的輸入狀態前後讀取不一致，例如正在切換介面或載入。請回到遊戲普通介面後重試。',
    '游戏进程已变化':
        '遊戲程序已變化',
    '核对期间游戏退出或重新启动。请重新选择游戏窗口后再开始。':
        '核對期間遊戲退出或重新啟動。請重新選擇遊戲視窗後再開始。',
    '游戏数据连续读取失败':
        '遊戲資料連續讀取失敗',
    '多次读取本局色板与窗口状态都没有成功，已停止，本轮没有发送操作；详细原因已写入诊断记录。':
        '多次讀取本局色板與視窗狀態都沒有成功，已停止，本輪沒有傳送操作；詳細原因已寫入診斷記錄。',
    '色卡被其他窗口挡住，请移开遮挡的窗口；工具正在重新核对色卡。F9 可停止。':
        '色卡被其他視窗擋住，請移開遮擋的視窗；工具正在重新核對色卡。F9 可停止。',
    '色码识别较慢，请关闭占用较大的程序；工具正在重新核对色卡。F9 可停止。':
        '色碼辨識較慢，請關閉佔用較大的程式；工具正在重新核對色卡。F9 可停止。',
    '暂未读出色卡色码，请保持染色画面完整清晰；工具正在重新核对色卡。F9 可停止。':
        '暫未讀出色卡色碼，請保持染色畫面完整清晰；工具正在重新核對色卡。F9 可停止。',
    '截图色码与游戏数据暂不一致，请关闭画面滤镜；工具正在重新核对色卡。F9 可停止。':
        '截圖色碼與遊戲資料暫不一致，請關閉畫面濾鏡；工具正在重新核對色卡。F9 可停止。',
    '色块颜色与色码有偏差，请关闭画面滤镜、HDR 或夜间模式；工具正在重新核对色卡。F9 可停止。':
        '色塊顏色與色碼有偏差，請關閉畫面濾鏡、HDR 或夜間模式；工具正在重新核對色卡。F9 可停止。',
})

# Precise search on other game engine builds, render scaling and input assistants.
EN.update({
    '游戏引擎已更新':
        'The game engine was updated',
    '画面分辨率无法对应':
        'The render resolution cannot be mapped',
    '游戏输入被辅助功能接管':
        'Game input is handled by an input assistant',
    '游戏的引擎文件与已适配的版本不同，精准寻色暂时无法使用；截图寻色不受影响，可改用截图寻色。':
        "The game's engine files differ from the supported version, so Precise Search is unavailable for now. Screenshot Search is not affected; use it instead.",
    '游戏的渲染分辨率与窗口尺寸不一致，且无法换算坐标。请改为窗口化，或把游戏分辨率设为与显示器一致后重试。':
        "The game's render resolution differs from the window size and its coordinates cannot be converted. Switch to windowed mode or set the game resolution to match the display, then try again.",
    '游戏的鼠标位置与按键由输入辅助功能接管，模拟鼠标操作可能无效，本轮未发送操作。可改用截图寻色。':
        'An input assistant in the game handles the mouse position and buttons, so simulated mouse input may not work. No input was sent this round. Use Screenshot Search instead.',
})
TW.update({
    '游戏引擎已更新':
        '遊戲引擎已更新',
    '画面分辨率无法对应':
        '畫面解析度無法對應',
    '游戏输入被辅助功能接管':
        '遊戲輸入被輔助功能接管',
    '游戏的引擎文件与已适配的版本不同，精准寻色暂时无法使用；截图寻色不受影响，可改用截图寻色。':
        '遊戲的引擎檔案與已適配的版本不同，精準尋色暫時無法使用；截圖尋色不受影響，可改用截圖尋色。',
    '游戏的渲染分辨率与窗口尺寸不一致，且无法换算坐标。请改为窗口化，或把游戏分辨率设为与显示器一致后重试。':
        '遊戲的渲染解析度與視窗尺寸不一致，且無法換算座標。請改為視窗化，或把遊戲解析度設為與顯示器一致後重試。',
    '游戏的鼠标位置与按键由输入辅助功能接管，模拟鼠标操作可能无效，本轮未发送操作。可改用截图寻色。':
        '遊戲的滑鼠位置與按鍵由輸入輔助功能接管，模擬滑鼠操作可能無效，本輪未傳送操作。可改用截圖尋色。',
})

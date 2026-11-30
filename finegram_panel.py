# Finegram Panel 4.0 — компактная совместимая сборка
# Импорты на верхнем уровне — только те, что были в первой рабочей версии.
# Остальное импортируется лениво внутри методов.

import os

from android_utils import run_on_ui_thread
from base_plugin import BasePlugin, hook_wrapper
from file_utils import ensure_dir_exists, get_cache_dir, write_file
from ui.settings import Custom, Divider, Header, Selector, Switch, Text

__id__ = "finegram_panel"
__name__ = "Finegram Panel"
__description__ = "Панель оформления: темы, цвет текста, фон чата, пузыри, компактный ввод, обновление и перезапуск"
__author__ = "@MrLyar231"
__version__ = "4.2.0"
__icon__ = "exteraPlugins/1"

UPDATE_URL = "https://github.com/MrLyar231/finegram-panel/releases/latest/download/finegram_panel.py"

BASE_THEME = "\n".join(['actionBarDefaultTitle=-1\nactionBarDefaultIcon=-1\nprofile_title=-1\nactionBarDefaultArchived=-14474458\navatar_actionBarIconBlue=-1\nactionBarDefaultSearch=-1\nactionBarDefaultArchivedIcon=-1\nactionBarDefaultArchivedTitle=-1\nactionBarDefaultArchivedSearch=-1\nchat_unreadMessagesStartText=-620756993\nchat_inFileBackgroundSelected=-12757128\nwindowBackgroundChecked=-13666645\nradioBackgroundChecked=-12015889\ndialogTextBlue=-10177041\nchat_inTextSelectionHighlight=1515107571\nchat_inSentClockSelected=-7490861\navatar_backgroundActionBarGreen=-14602949\nchat_goDownButtonCounterBackground=-11425042\nactionBarActionModeDefault=-16777216\nactionBarActionModeDefaultTop=-16777216\nstatisticChartHintLine=452984831\nchats_menuPhone=-1815557944\nchat_outViews=-7357217\nstatisticChartLine_red=-832444\nchat_secretTimerBackground=-1239540194\navatar_actionBarSelectorCyan=-12758164\nchat_outViaBotNameText=-5448193\nchat_botKeyboardButtonText=-1\nprofile_actionPressedBackground=-8994579\nkey_chat_messagePanelVoiceLock=-1\nchat_secretChatStatusText=1862270975\nswitchTrack=-10461088\nchat_messagePanelVoicePressed=-1\nchat_inPreviewInstantSelectedText=-5648402\nchat_attachAudioBackground=-626837\nlocation_sendLocationBackground=-9919529\nactionBarDefaultSubmenuBackground=-16777216\nswitchTrackBlueThumb=-14803424\navatar_nameInMessageViolet=-6643205\nemptyListPlaceholder=-8553091\nchat_inAudioSelectedProgress=-1\nchats_nameMessage=-1315861\nchat_messagePanelShadow=2030043136\nchat_inMediaIcon=-1\nactionBarDefaultArchived=-16777216\navatar_subtitleInProfileViolet=-7628894\nchat_messagePanelCancelInlineBot=1694498815\ndialogSearchBackground=-13816531\nchat_outAudioSeekbarFill=-1\nactionBarWhiteSelector=285212671\nchat_botKeyboardButtonBackgroundPressed=-11974325\nplayer_time=-8553091\nchat_outFileProgressSelected=-1\nchat_outTimeSelectedText=-7023626\nchat_inFileProgressSelected=-1\nchangephoneinfo_image=-11184811\nchat_inAudioPerfomerText=-8749955\nstatisticChartBackZoomColor=-12145938\nplayer_button=-1\nkey_sheet_other=1140850687\nstatisticChartLine_lightblue=-12814100\nchat_inContactNameText=-8796932\nchats_menuPhoneCats=-8224126\nchat_outPreviewLine=-6631937\ndialogScrollGlow=-657931\nchat_messagePanelHint=1694498815\nwindowBackgroundGray=-16777216\nchat_inViaBotNameText=-8796932\nchat_outVoiceSeekbar=-10245406\nplayer_actionBarTitle=-1\ndialogGrayLine=-12040120\nchat_outFileIcon=-12689015\nchats_nameMessage_threeLines=-1315861\nchat_adminText=-8552575\nchat_inFileProgress=-1\ndialogIcon=-7566196\nchat_emojiPanelEmptyText=-8553090\nchat_emojiPanelBackspace=-9539985\nchat_replyPanelClose=1694498815\nchat_inContactPhoneSelectedText=-7490861\ndialogSearchText=-1\nactionBarTabUnactiveText=-7434609\nchat_outAudioTitleText=-1\nstatisticChartActivePickerChart=-665229191\nchat_emojiPanelBackground=-16777216\nchats_unreadCounter=-13000973\ngroupcreate_hintText=-8553091\nchat_inReplyMediaMessageSelectedText=-7490861\navatar_actionBarSelectorOrange=-12758164\ndialogCheckboxSquareUnchecked=-10855846\nchat_inMediaIconSelected=-1\nchat_inBubble=-16777216\nchat_outSentCheckRead=-506859265\nchat_emojiPanelStickerPackSelector=181267199\nchat_unreadMessagesStartArrowIcon=-9605777\navatar_backgroundActionBarOrange=-14602949\nwindowBackgroundWhiteBlackText=-1\navatar_backgroundActionBarBlue=-16777216\ndialogTextLink=-10177041\nchat_recordTime=2030043135\nchat_status=-9126407\nwindowBackgroundWhiteBlueHeader=-9652488\nfiles_folderIconBackground=-10637333\nchat_messagePanelVoiceBackground=-12284980\npassport_authorizeBackgroundSelected=-11627561\nswitchTrackBlueChecked=-8924673\nsharedMedia_linkPlaceholderText=-9474192\nplayer_seekBarBackground=1196577362\ndialogShadowLine=335544320\ngroupcreate_onlineText=-10177041\nprofile_status=-9846276\ndivider=-16777216\nchat_topPanelLine=-10771485\nchat_inReplyMessageText=-1\ndialogInputField=-8553091\nwindowBackgroundWhiteInputFieldActivated=-9522449\nchat_attachGalleryBackground=-11692299\nchat_outInstantSelected=-1\nactionBarDefaultSubmenuSeparator=-14803425\nchat_outSentCheck=-506859265\nkey_graySectionText=-8158332\nplayer_placeholder=-', '10197916\nchat_outFileSelectedIcon=-13925429\npicker_disabledButton=-11047552\ngroupcreate_spanBackground=-13816531\ndialogButton=-10177041\ncontextProgressInner1=1526726655\nchat_inLoaderPhotoIconSelected=-1\nactionBarDefaultSubtitle=1945301746\nchat_inContactPhoneText=-8486783\nchat_inlineResultIcon=-8796932\nchat_outBubbleGradientSelectedOverlay=352321535\nchats_draft=-637778102\ndialogLineProgress=-11032346\nlistSelector=771751936\nchat_outPreviewInstantText=-1\nchat_inMenuSelected=-1517440301\navatar_backgroundOrange=-869276\navatar_background2Orange=-1734333\navatar_actionBarSelectorGreen=-12758164\nchat_outLocationIcon=-1\nchat_inLoaderSelected=-11297295\nlocation_liveLocationProgress=-9919529\ndialogTextRed=-1152913\nchat_inBubbleShadow=838860800\nchat_outAudioProgress=-1\ndialogProgressCircle=-10177041\nstickers_menu=-10724260\navatar_subtitleInProfilePink=-7628894\nplayer_progress=-11292689\nchat_inReplyLine=-8796932\nchat_inAudioPerfomerSelectedText=-7490861\ndialogBackground=-16777216\ndialogLineProgressBackground=-12303292\nchat_inReplyNameText=-8796932\nchat_outAudioPerfomerSelectedText=-7023626\nactionBarActionModeDefaultIcon=-1\nwindowBackgroundWhiteRedText4=-3187617\nchat_goDownButtonIcon=-1\nwindowBackgroundWhiteRedText5=-1152913\nstatisticChartLine_lightgreen=-7352519\nchats_onlineCircle=-13130503\nchat_outAudioSelectedProgress=-1\nchat_messageTextOut=-328966\nchat_inInstant=-8796932\ngroupcreate_cursor=-10177041\navatar_backgroundSaved=-11558424\navatar_background2Saved=-15038233\nreturnToCallBackground=-10639897\ncheckboxSquareUnchecked=-11245959\ndialogCheckboxSquareDisabled=-12040120\nplayer_actionBar=-14671840\nchat_fieldOverlayText=-10177041\nchat_messagePanelVoiceDuration=-1\nchat_messagePanelSend=-11752972\nchats_sentReadCheck=-12145165\nswitchThumb=-12034697\nwindowBackgroundWhiteRedText2=-955034\npassport_authorizeBackground=-12352582\nchats_nameIcon=-1250068\nchat_inSentClock=-11050909\nkey_chats_menuTopShadow=789516\navatar_nameInMessageRed=-21124\nchat_outLoaderPhoto=-12623479\nchat_botSwitchToInlineText=-8796932\ndialogTextRed2=-1152913\nchats_nameMessageArchived=-8553091\navatar_nameInMessageOrange=-13984\nchats_pinnedIcon=-10197916\nchat_attachActiveTab=-9781249\nchat_replyPanelLine=838860800\navatar_subtitleInProfileOrange=-7628894\nchat_outSentCheckSelected=-5841921\ndialogSearchHint=-8421505\nchat_inVenueInfoSelectedText=-7490861\ndialogTextBlue2=-10177041\nactionBarDefaultArchivedSelector=-12698049\navatar_backgroundGroupCreateSpanBlue=-12829636\ndialogTextBlue3=-10177041\nswitchTrackBlueThumbChecked=-13794621\ndialogTextBlue4=-10177041\nchat_attachUnactiveTab=-9596506\nwindowBackgroundWhiteGreenText=-10371737\nactionBarTabActiveText=-10698241\nchat_emojiPanelIcon=-9539985\nchat_topPanelMessage=1694498815\nstatisticChartLine_golden=-2184161\nstatisticChartSignatureAlpha=-1946157057\nchat_emojiSearchIcon=-9211020\nchat_emojiPanelTrendingDescription=-8553090\ncalls_callReceivedGreenIcon=-12001930\nchats_pinnedOverlay=201326591\nwindowBackgroundWhiteInputField=-11513776\navatar_backgroundRed=-2326437\navatar_background2Red=-2863816\nstatisticChartLine_green=-12729793\nchat_emojiPanelIconSelector=-10177041\nchat_emojiPanelBadgeBackground=-11291403\nchat_inForwardedNameText=-8930052\nchats_actionBackground=-10575653\navatar_nameInMessageGreen=-7018619\nchat_outContactNameText=-1\nchat_TextSelectionCursor=-11028499\nchat_inSiteNameText=-8796932\nchat_linkSelectBackground=1516415459\nchats_archivePullDownBackground=-14145496\nwindowBackgroundWhiteBlueText=-10177041\navatar_nameInMessageCyan=-10623523\nchat_inLocationBackground=-12829636\nstatisticChartHighlightColor=-2030043137\nradioBackground=-10461088\nprofile_tabText=2030043135\ncontextProgressOuter1=-11555592\nchat_inFileIcon=-14145496\navatar_backgroundActionBarPink=-14602949\ndialogTextGray3=-8553091\ndialogTextGray2=-8553091\ndialogTextGray4=-8553091\nchat_searchPanelIcons=1694498815\nwindowBackgroundWhiteLinkText=-11032608\nchat_inAudioSeekbarSelected=-9203285\nchat_emojiPanelStickerPackSelectorLine=-10177041\nchat_outVenueInfoText=-7023626\nchat_outContac', 'tPhoneText=-7023626\nchat_inAudioTitleText=-8796932\nchat_messageLinkIn=-8796932\nchats_menuBackground=-16777216\nwindowBackgroundCheckText=-1\nchat_serviceBackground=-1774766281\nchats_secretIcon=-9316522\nchat_inFileBackground=-13882324\nchat_inBubbleSelected=-13546911\nchat_mediaMenu=-1\nchat_outViewsSelected=-4268038\nchat_outInstant=-1\nchat_emojiPanelShadowLine=-1610612736\nactionBarDefaultSearchPlaceholder=-2097152001\nprofile_tabSelector=268435455\nactionBarActionModeDefaultSelector=520093695\nchat_outForwardedNameText=-5448193\ndialogRoundCheckBox=-10177041\nchat_emojiPanelTrendingTitle=-1\nactionBarTabLine=-12339201\nswitchThumbChecked=-10376479\nchat_stickersHintPanel=-14606046\nchat_outSiteNameText=-1\nwindowBackgroundWhite=-16777216\nchat_outUpCall=-1\ngroupcreate_offlineText=-8549479\nchat_inVoiceSeekbarSelected=-9203285\ndialogTextGray=-8553091\nchat_messageLinkOut=-5316609\nchats_nameArchived=-5592406\navatar_backgroundArchived=-12829636\npicker_badge=-11097097\nchat_outFileInfoSelectedText=-4268038\nchats_tabletSelectedOverlay=268435455\nchat_outAudioDurationSelectedText=-7023626\navatar_backgroundArchivedHidden=-12279320\nchat_attachCameraIcon1=-32171\nundo_background=-181917656\npremiumGradientBackground3=-16777216\npremiumGradientBackground4=-16777216\npremiumGradientBackground1=-16578545\navatar_actionBarSelectorPink=-12758164\npremiumGradientBackground2=-16645625\npremiumStarGradient1=-2342678\npremiumStarGradient2=-9992961\ndialogTextHint=-8553091\nstatisticChartLine_orange=-1457126\nchat_topPanelTitle=-10440716\nchat_inAudioCacheSeekbar=-10461088\nchat_outContactIcon=-1\nchat_inFileInfoText=-9013641\navatar_subtitleInProfileBlue=2029911551\nkey_chat_messagePanelVoiceLockShadow=0\nchat_inPreviewLine=-8796932\nprofile_creatorIcon=-10177041\nprofile_actionBackground=-11560229\navatar_subtitleInProfileGreen=-7628894\nchats_sentCheck=-12145165\nstatisticChartInactivePickerChart=-667862461\nchats_unreadCounterMuted=-12237499\nchat_outVoiceSeekbarFill=-1\nchat_outReplyLine=-8466689\nchat_messagePanelIcons=1694498815\nchat_inReplyMediaMessageText=-8421247\ninappPlayerTitle=1862270975\nchat_emojiPanelIconSelected=-10177041\nprogressCircle=-10177027\nchat_inContactBackground=-11494936\nchat_botKeyboardButtonBackground=-13882322\nchats_menuItemIcon=-8224126\nchat_outVenueInfoSelectedText=-7023626\nwallpaperFileOffset=-1\nchat_outBubbleShadow=838860800\nchat_outVenueNameText=-3019777\ncheckboxSquareBackground=-10177051\nchat_mediaSentClock=-1291845633\nfiles_folderIcon=-1\nchat_outTextSelectionHighlight=2122236141\nchats_menuCloudBackgroundCats=-11232035\nswitchTrackBlue=-9934742\nchat_topPanelClose=1694498815\nprofile_adminIcon=-8549479\nchats_verifiedBackground=-12145929\nchat_inTimeSelectedText=-7490861\nchat_outFileBackgroundSelected=520093695\nchat_outVoiceSeekbarSelected=-9263908\nwindowBackgroundWhiteGrayIcon=-8553091\navatar_backgroundActionBarViolet=-14602949\nprofile_verifiedCheck=-1\nlistSelectorSDK21=234881023\nkey_chat_messagePanelVoiceLockBackground=-14606046\nchat_outFileNameText=-1\npicker_enabledButton=-9781249\ninappPlayerBackground=-16777216\navatar_nameInMessagePink=-624741\nwindowBackgroundWhiteGrayText=1862270975\nstatisticChartSignature=-1214008894\nactionBarDefaultSubmenuItemIcon=2029911551\navatar_actionBarSelectorViolet=-12758164\nchat_attachPollBackground=-2183099\navatar_nameInMessageBlue=-8796932\ndialogTextBlack=-592138\nactionBarDefault=-16777216\nlocation_placeLocationBackground=-9919529\nprofile_actionIcon=-1\nwindowBackgroundUnchecked=-14803424\nactionBarDefaultSelector=385875967\nchats_menuTopShadow=-1541595875\nchat_outAudioPerfomerText=-7023626\nsharedMedia_startStopLoadIcon=-10177041\nchat_serviceBackgroundSelected=1503372718\ninappPlayerPlayPause=-10177041\nchat_inVenueInfoText=-9013641\ncheckboxSquareDisabled=1682199394\nchat_replyPanelIcons=-11100695\nfastScrollInactive=-12500671\nchat_outSentClockSelected=-4268038\nfeaturedStickers_addedIcon=-11754001\nchat_goDownButtonCounter=-1\nswitchTrackBlueSelectorChecked=848091135\nchat_outFileBackground=520093695\nchats_name=-921103\npremiumStartSmallS', 'tarsColor=-8290049\nswitchTrackBlueSelector=431611386\ndialogBadgeBackground=-10177041\nchat_outBubbleSelected=-11829841\navatar_backgroundInProfileBlue=-11232035\nchat_inFileNameText=-1\nstatisticChartLine_blue=-11362305\ninappPlayerPerformer=-1\nchat_inInstantSelected=-5648402\nchat_outFileInfoText=-7357217\nchat_inLocationIcon=-1\ngroupcreate_checkboxCheck=-1\nchat_outContactPhoneSelectedText=-7023626\nchat_unreadMessagesStartBackground=-14606046\nchat_inLoaderPhoto=-13882324\nstatisticChartCheckboxInactive=-6579301\nchat_inFileInfoSelectedText=-7490861\nchat_wallpaper=-15790320\nchat_outMenuSelected=-541138950\nfastScrollActive=-13133079\nchat_outLoaderPhotoSelected=-13208924\nchat_muteIcon=1688577445\nchat_selectedBackground=710909411\nchat_inAudioDurationText=-9013641\nchat_recordedVoiceBackground=-11690258\nchat_secretTimeText=-3289650\ngroupcreate_sectionText=-8553091\nactionBarDefaultSubmenuItem=-1\nchats_actionMessage=-10178583\nchat_inLoaderPhotoIcon=-1\nchat_addContact=-8796932\navatar_actionBarSelectorBlue=436207615\nswitchTrackChecked=-12215069\nplayer_placeholderBackground=-13355980\nwindowBackgroundWhiteHintText=-8553091\nchat_inLoader=-11495191\nchat_adminSelectedText=-7490861\ngroupcreate_spanText=-657931\nchat_outPreviewInstantSelectedText=-1\nplayer_actionBarSelector=-14013910\nkey_player_progressCachedBackground=-11184811\nchat_outTimeText=-7023626\nchat_outBubble=-13210449\navatar_backgroundActionBarCyan=-14602949\nchat_attachFileBackground=-10830604\nchat_attachHideBackground=-14074026\nstatisticChartChevronColor=-9012091\nchats_menuItemText=-184549377\nchats_message=-8224126\nchat_outReplyNameText=-6301185\nchats_menuTopBackgroundCats=-16777216\nchat_outReplyMediaMessageText=-7023626\nchat_textSelectBackground=1516415459\nchat_messagePanelVoiceDelete=-1\nchat_inAudioProgress=-1\nchat_inReactionButtonTextSelected=-1\nchats_date=-8882056\nchat_messagePanelText=-1\nactionBarTabSelector=827876202\nkey_sheet_scrollUp=637534207\nplayer_buttonActive=-10177041\nundo_cancelColor=-9652225\nchat_outLoaderPhotoIcon=-1\nchat_outContactBackground=-9919529\nsharedMedia_linkPlaceholder=-14474460\nwindowBackgroundWhiteBlueText7=-8796932\nchat_outLocationBackground=285212671\nwindowBackgroundWhiteBlueText3=-11689489\nwindowBackgroundWhiteBlueText2=-12935187\nwindowBackgroundWhiteBlueText5=-10177041\nwindowBackgroundWhiteBlueText4=-10177041\nchat_replyPanelMessage=-8553090\nstickers_menuSelector=402653183\nchat_inViewsSelected=-7490861\nchat_emojiBottomPanelIcon=-9539985\nwindowBackgroundWhiteLinkSelection=1030010365\nplayer_background=-14474461\ninappPlayerClose=1862270975\nchat_outMediaIcon=-1\nchats_message_threeLines=-8224126\nplayer_actionBarSubtitle=1694498815\nchat_outAudioCacheSeekbar=-1\nchat_attachContactBackground=-2183099\nchats_sentClock=-9539986\nchat_inAudioSeekbar=-11119018\navatar_subtitleInProfileRed=-7628894\navatar_backgroundActionBarRed=-14602949\nstatisticChartLine_indigo=-7906075\ndialogSearchIcon=-8882056\nchat_inPreviewInstantText=-8796932\nchats_archiveBackground=-12219694\ndialog_liveLocationProgress=-9919529\nchat_inViews=-8881024\nchat_outLoaderSelected=-1\ndialogButtonSelector=436207615\nchats_archivePinBackground=-13619152\nplayer_actionBarItems=-1\nchat_sentError=-633010\nplayer_progressBackground=-12829636\navatar_actionBarSelectorRed=-12758164\nchat_inAudioDurationSelectedText=-7490861\nwindowBackgroundWhiteGrayText2=1862139391\nchat_outAudioSeekbarSelected=-562182145\nchat_outLoaderPhotoIconSelected=-1\nplayer_actionBarTop=-14671840\nwindowBackgroundWhiteGrayText8=-8553091\nwindowBackgroundWhiteGrayText5=-8549479\nwindowBackgroundWhiteGrayText6=-8553091\nwindowBackgroundWhiteGrayText3=-7960954\nwindowBackgroundWhiteGrayText4=-9803158\nchat_inTimeText=-8552575\ndialogRadioBackground=-10855846\nstatisticChartRipple=748994002\nchat_BlurAlpha=-1056964608\nchat_outBubbleGradient=-12874567\nchat_outReplyMessageText=-1\nchat_recordedVoiceDot=-1221292\nchat_messagePanelBackground=-16777216\nchat_inLoaderPhotoSelected=-14925725\nchat_inReactionButtonText=-1\nchats_messageArchived=-8224126\nchat_inVoiceSeekbarFill=-', '10177041\ngraySection=-16053492\nchat_outAudioSeekbar=-545404929\nchats_muteIcon=-11184811\nchat_inVoiceSeekbar=-10263709\nchat_outFileProgress=-1\nprofile_verifiedBackground=-10636552\nchat_outLoader=-1\nchats_actionPressedBackground=-9388826\nwindowBackgroundWhiteGreenText2=-10366101\nchat_replyPanelName=-10308359\nchat_outMediaIconSelected=-1\nwindowBackgroundWhiteValueText=-529942787\nchat_outAudioDurationText=-7023626\nchat_outMenu=-7420685\nchat_goDownButton=-14606046\nchats_secretName=-9316522\nchat_inMenu=-10656924\nchat_recordVoiceCancel=-10638868\nchat_inFileSelectedIcon=-15056797\nchat_outReplyMediaMessageSelectedText=-7023626\nchat_reportSpam=-1481631\nchat_messageTextIn=-328966\ndialogRedIcon=-554801041\navatar_subtitleInProfileCyan=-7628894\nchats_attachMessage=-8224126\nchat_topPanelBackground=-16777216\nchat_outSentClock=-6698513\ndialogBackgroundGray=-16777216\nchat_searchPanelText=-10767620\nchat_inContactIcon=-1\ncodehighlight_annotation=-4475848\ncodehighlight_atrule=-3377102\ncodehighlight_attr_name=-5654586\ncodehighlight_attr_value=-5914015\ncodehighlight_boolean=-3377102\ncodehighlight_builtin=-1523862\ncodehighlight_cdata=-8355712\ncodehighlight_char=-9795751\ncodehighlight_class_name=0\ncodehighlight_comment=-8355712\ncodehighlight_constant=-6785366\ncodehighlight_deleted=-12039606\ncodehighlight_delimiter=-3377102\ncodehighlight_doctype=-1523862\ncodehighlight_entity=-9922629\ncodehighlight_function=-14739\ncodehighlight_important=-3377102\ncodehighlight_inserted=-14072778\ncodehighlight_keyword=-3377102\ncodehighlight_number=-9922629\ncodehighlight_operator=-5654586\ncodehighlight_prolog=-8355712\ncodehighlight_property=-6785366\ncodehighlight_punctuation=-5654586\ncodehighlight_regex=-13221579\ncodehighlight_selector=-3377102\ncodehighlight_string=-9795751\ncodehighlight_symbol=-9922629\ncodehighlight_tag=-1523862\ncodehighlight_url=-14124066\ncodehighlight_variable=-6785366'])

THEME_NAMES = ["AMOLED", "Светлая"]
ACCENTS = [
    ("Янтарь", "#FFB74D"),
    ("Неоновый синий", "#4FA3FF"),
    ("Фиолетовый", "#B388FF"),
    ("Мятный", "#4DD0A5"),
    ("Коралл", "#FF7A6E"),
]
WALLS = [("По умолчанию", None), ("Угольный", "#0B0E14"),
         ("Синий", "#101A2B"), ("Тёплый", "#2A2118")]
BUBBLES = ["Стандарт", "Контраст", "Пастель"]
BUBBLE_COLORS = [
    ("По умолчанию", None),
    ("Графит", "#1B2230"),
    ("Индиго", "#243044"),
    ("Фиолет", "#2E2337"),
    ("Мята", "#1E3530"),
    ("Светлый", "#F1F3F5"),
]

ACCENT_KEYS = (
    "dialogButton", "dialogTextBlue", "dialogTextBlue2", "dialogTextBlue3",
    "dialogTextBlue4", "windowBackgroundWhiteBlueText", "windowBackgroundWhiteBlueText2",
    "windowBackgroundWhiteBlueText3", "windowBackgroundWhiteBlueText4",
    "windowBackgroundWhiteBlueText5", "windowBackgroundWhiteBlueText7",
    "windowBackgroundWhiteBlueHeader", "chat_fieldOverlayText", "chat_messageLinkOut",
    "chat_outInstant", "chat_inInstant", "chats_actionBackground",
    "chats_unreadCounter", "checkboxSquareBackground", "switchTrackChecked",
    "switchThumbChecked", "profile_actionIcon", "actionBarTabLine",
    "chat_attachActiveTab", "chat_emojiPanelIconSelected", "player_buttonActive",
    "chats_verifiedBackground", "dialogProgressCircle", "dialogRoundCheckBox",
    "groupcreate_onlineText", "chats_nameIcon", "chat_outFileNameText",
)

DARK = {
    "actionBarDefault": "#0E1117", "actionBarDefaultTitle": "#FFFFFF",
    "actionBarDefaultSubtitle": "#9AA7B4", "actionBarDefaultIcon": "#FFFFFF",
    "windowBackgroundWhite": "#0B0E14", "windowBackgroundGray": "#0B0E14",
    "dialogBackground": "#121722", "dialogBackgroundGray": "#121722",
    "windowBackgroundWhiteBlackText": "#FFFFFF", "windowBackgroundWhiteGrayText": "#9AA7B4",
    "windowBackgroundWhiteGrayText2": "#9AA7B4", "windowBackgroundWhiteHintText": "#8B98A8",
    "chats_menuBackground": "#0E1117", "chats_menuItemText": "#E6EDF3",
    "chats_menuItemIcon": "#9AA7B4", "chats_menuPhone": "#8B98A8",
    "chats_name": "#E6EDF3", "chats_nameArchived": "#9AA7B4",
    "chats_nameMessage": "#9AA7B4", "chats_message": "#9AA7B4",
    "chats_date": "#8B98A8", "chats_sentClock": "#8B98A8",
    "chats_unreadCounter": "#2C6FB5", "chats_unreadCounterMuted": "#5A6673",
    "chats_pinnedIcon": "#8B98A8", "dialogTextBlack": "#E6EDF3",
    "dialogTextGray": "#9AA7B4", "dialogTextGray2": "#9AA7B4",
    "dialogTextGray3": "#9AA7B4", "dialogTextGray4": "#9AA7B4",
    "dialogTextHint": "#8B98A8", "groupcreate_hintText": "#8B98A8",
    "chat_messagePanelBackground": "#0E1117", "chat_messagePanelText": "#FFFFFF",
    "chat_messagePanelHint": "#8B98A8", "chat_messagePanelIcons": "#9AA7B4",
    "chat_messageTextIn": "#E6EDF3", "chat_messageTextOut": "#E6EDF3",
    "chat_inTimeText": "#8B98A8", "chat_outTimeText": "#8B98A8",
    "graySection": "#0F141D", "key_graySectionText": "#9AA7B4",
    "divider": "#1B2230", "listSelector": "#1E2836",
}
LIGHT = {
    "actionBarDefault": "#FFFFFF", "actionBarDefaultTitle": "#1A1A1A",
    "actionBarDefaultSubtitle": "#5F6368", "actionBarDefaultIcon": "#5F6368",
    "windowBackgroundWhite": "#FFFFFF", "windowBackgroundGray": "#F5F5F5",
    "dialogBackground": "#FFFFFF", "dialogBackgroundGray": "#FFFFFF",
    "windowBackgroundWhiteBlackText": "#1A1A1A", "windowBackgroundWhiteGrayText": "#5F6368",
    "windowBackgroundWhiteGrayText2": "#5F6368", "windowBackgroundWhiteHintText": "#8A8F98",
    "chats_menuBackground": "#FFFFFF", "chats_menuItemText": "#202124",
    "chats_menuItemIcon": "#5F6368", "chats_menuPhone": "#7A7F88",
    "chats_name": "#202124", "chats_nameArchived": "#70757D",
    "chats_nameMessage": "#5F6368", "chats_message": "#5F6368",
    "chats_date": "#7A7F88", "chats_sentClock": "#7A7F88",
    "chats_unreadCounter": "#4FA3FF", "chats_unreadCounterMuted": "#A8ADB5",
    "chats_pinnedIcon": "#7A7F88", "dialogTextBlack": "#202124",
    "dialogTextGray": "#5F6368", "dialogTextGray2": "#5F6368",
    "dialogTextGray3": "#5F6368", "dialogTextGray4": "#5F6368",
    "dialogTextHint": "#8A8F98", "groupcreate_hintText": "#8A8F98",
    "chat_messagePanelBackground": "#FFFFFF", "chat_messagePanelText": "#1A1A1A",
    "chat_messagePanelHint": "#8A8F98", "chat_messagePanelIcons": "#5F6368",
    "chat_messageTextIn": "#202124", "chat_messageTextOut": "#202124",
    "chat_inTimeText": "#7A7F88", "chat_outTimeText": "#7A7F88",
    "graySection": "#F5F5F5", "key_graySectionText": "#5F6368",
    "divider": "#E0E0E0", "listSelector": "#E8EAED",
}


def argb(value):
    number = 0xFF000000 | int(value.lstrip("#"), 16)
    return number - 0x100000000


def build_theme(theme_index, accent_index, wall_index, bubble_index,
                in_color_index=0, out_color_index=0):
    theme_index = max(0, min(int(theme_index or 0), 1))
    accent_index = max(0, min(int(accent_index or 0), len(ACCENTS) - 1))
    wall_index = max(0, min(int(wall_index or 0), len(WALLS) - 1))
    bubble_index = max(0, min(int(bubble_index or 0), len(BUBBLES) - 1))
    in_color_index = max(0, min(int(in_color_index or 0), len(BUBBLE_COLORS) - 1))
    out_color_index = max(0, min(int(out_color_index or 0), len(BUBBLE_COLORS) - 1))
    is_light = theme_index == 1

    values = {}
    for line in BASE_THEME.splitlines():
        if "=" in line:
            key, _, value = line.partition("=")
            values[key.strip()] = value.strip()

    overrides = dict(LIGHT if is_light else DARK)
    accent = ACCENTS[accent_index][1]
    for key in ACCENT_KEYS:
        overrides[key] = accent
    if WALLS[wall_index][1]:
        overrides["chat_wallpaper"] = WALLS[wall_index][1]
    if bubble_index == 1:
        overrides["chat_inBubble"] = "#F1F3F5" if is_light else "#151B26"
        overrides["chat_outBubble"] = "#DCEBFF" if is_light else "#2A3B55"
    elif bubble_index == 2:
        overrides["chat_inBubble"] = "#FFF3E0" if is_light else "#241B2B"
        overrides["chat_outBubble"] = "#FFE0B2" if is_light else "#3B2A4D"
    if BUBBLE_COLORS[in_color_index][1]:
        overrides["chat_inBubble"] = BUBBLE_COLORS[in_color_index][1]
    if BUBBLE_COLORS[out_color_index][1]:
        overrides["chat_outBubble"] = BUBBLE_COLORS[out_color_index][1]

    for key, color in overrides.items():
        values[key] = str(argb(color))
    return "\n".join("%s=%s" % (k, v) for k, v in values.items())


class FinegramPanel(BasePlugin):
    def __init__(self):
        BasePlugin.__init__(self)
        self._styled = set()
        self._originals = {}
        self._view_padding = {}
        self._view_background = {}

    def on_plugin_load(self):
        self._install_compact_hook()
        self._sync_compact()
        if self.get_setting("apply_on_start", True):
            run_on_ui_thread(self._apply_theme, 1200)

    def _sync_compact(self):
        # Никаких флагов iOS и никаких изменений по высоте — только боковые зазоры
        # задаются в хуке onMeasure. Здесь просто clearing состояния стилизации.
        self._styled = set()
        self._originals = {}
        self._view_padding = {}
        self._view_background = {}

    def _install_compact_hook(self):
        try:
            from hook_utils import get_private_field

            target = "org.telegram.ui.Components.ChatActivityEnterView"

            def before(param):
                try:
                    view = param.thisObject
                    if view is None:
                        return
                    key = int(view.hashCode())
                    enabled = bool(self.get_setting("compact_input", False))
                    if not getattr(self, "_hook_fired_logged", False):
                        self._hook_fired_logged = True
                        self.logger.info("compact hook fired enabled=%s view=%s",
                                         enabled, view.getClass().getName())
                    if not enabled:
                        original_background = self._view_background.pop(key, None)
                        if original_background is not None:
                            try:
                                view.setBackground(original_background)
                            except Exception:
                                pass
                        original_padding = self._view_padding.pop(key, None)
                        if original_padding is not None:
                            try:
                                view.setPadding(original_padding[0], original_padding[1],
                                                original_padding[2], original_padding[3])
                            except Exception:
                                pass
                        for (saved_key, name), background in list(self._originals.items()):
                            if saved_key == key:
                                try:
                                    child = get_private_field(view, name)
                                    if child is not None and background is not None:
                                        child.setBackground(background)
                                except Exception:
                                    pass
                                self._originals.pop((saved_key, name), None)
                        self._styled.discard(key)
                        return
                    if key in self._styled:
                        return

                    from android.graphics.drawable import GradientDrawable
                    from android.graphics import Color
                    from org.telegram.messenger import AndroidUtilities
                    from org.telegram.ui.ActionBar import Theme

                    margin = AndroidUtilities.dp(6)
                    radius = AndroidUtilities.dp(20)
                    try:
                        self._view_background[key] = view.getBackground()
                        view.setBackgroundColor(Color.TRANSPARENT)
                    except Exception:
                        pass
                    color = Theme.getColor(Theme.key_chat_inBubble)
                    # Только три внешних контейнера: вложение / поле ввода / кнопки справа
                    names = ("attachLayout", "messageEditTextContainer", "sendButtonContainer")
                    found = []
                    for name in names:
                        try:
                            child = get_private_field(view, name)
                            if child is None:
                                continue
                            found.append(name)
                            self._originals[(key, name)] = child.getBackground()
                            background = GradientDrawable()
                            background.setCornerRadius(radius)
                            background.setColor(color)
                            try:
                                background.setAlpha(150)
                            except Exception:
                                pass
                            child.setBackground(background)
                            params = child.getLayoutParams()
                            if params is not None:
                                params.leftMargin = margin
                                params.rightMargin = margin
                                child.setLayoutParams(params)
                        except Exception:
                            pass
                    self._styled.add(key)
                    self.logger.info("compact bubbles view=%s children=%s margin=%d",
                                     view.getClass().getSimpleName(), ",".join(found), margin)
                except Exception as error:
                    if not getattr(self, "_hook_error_logged", False):
                        self._hook_error_logged = True
                        self.logger.error("compact hook error: %s", error)

            count = 0
            for name in ("onMeasure", "onLayout"):
                try:
                    tokens = self.hook_all_methods(target, name,
                                                   hook_wrapper(before=before), priority=5)
                    count += len(tokens or [])
                except Exception:
                    pass
            self.logger.info("compact hooks installed: %d", count)
        except Exception:
            self.logger.exception("compact visual hook failed")

    def _on_compact_changed(self, value):
        self._sync_compact()
        self.logger.info("compact switch changed to %s", value)
        self._notify("Компактный ввод: " + ("вкл" if value else "выкл"))

    def _notify(self, message):
        try:
            from ui.bulletin import BulletinHelper
            BulletinHelper.show_info(message)
        except Exception:
            self.logger.info(message)

    def _restart_click(self, *args):
        def show():
            try:
                from ui.alert import AlertDialogBuilder
                from client_utils import get_last_fragment
                fragment = get_last_fragment()
                activity = fragment.getParentActivity() if fragment else None
                if activity is None:
                    self._restart_app()
                    return

                def yes(dialog, which):
                    dialog.dismiss()
                    self._restart_app()

                builder = AlertDialogBuilder(activity)
                builder.set_title("Перезапустить Finegram?")
                builder.set_message("Клиент закроется и откроется заново. Несохранённые черновики могут потеряться.")
                builder.set_positive_button("Да", yes)
                builder.set_negative_button("Нет", lambda dlg, which: dlg.dismiss())
                builder.show()
            except Exception:
                self._restart_app()

        run_on_ui_thread(show)

    def _restart_app(self):
        try:
            from android.content import Context, Intent
            from android.app import AlarmManager, PendingIntent
            from android.os import Process
            from java.lang import System
            from org.telegram.messenger import ApplicationLoader

            context = ApplicationLoader.applicationContext
            launch = context.getPackageManager().getLaunchIntentForPackage(context.getPackageName())
            if launch is not None:
                try:
                    flags = PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE
                except Exception:
                    flags = PendingIntent.FLAG_UPDATE_CURRENT
                pending = PendingIntent.getActivity(context, 4242, launch, flags)
                alarm = context.getSystemService(Context.ALARM_SERVICE)
                alarm.set(AlarmManager.RTC, System.currentTimeMillis() + 1200, pending)
            Process.killProcess(Process.myPid())
            System.exit(0)
        except Exception:
            self.logger.exception("restart failed")
            self._notify("Не удалось перезапустить — закрой и открой Finegram вручную")

    def _bubble(self, text, subtext="", on_click=None):
        from ui.settings import Custom

        def create(context, *args):
            try:
                from android.widget import FrameLayout, TextView
                from android.graphics.drawable import GradientDrawable
                from org.telegram.messenger import AndroidUtilities
                from org.telegram.ui.ActionBar import Theme

                pad = AndroidUtilities.dp(14)
                label = TextView(context)
                label.setText(text if not subtext else text + "\n" + subtext)
                label.setTextColor(Theme.getColor(Theme.key_windowBackgroundWhiteBlackText))
                background = GradientDrawable()
                background.setCornerRadius(AndroidUtilities.dp(18))
                background.setColor(Theme.getColor(Theme.key_chat_inBubble))
                # полупрозрачное «жидкое стекло» + тонкая светлая кромка
                try:
                    background.setAlpha(130)
                    background.setStroke(AndroidUtilities.dp(1), 0x30FFFFFF)
                except Exception:
                    pass
                label.setBackground(background)
                label.setPadding(pad, pad, pad, pad)
                wrapper = FrameLayout(context)
                params = FrameLayout.LayoutParams(-1, -2)
                edge = -AndroidUtilities.dp(14)
                params.setMargins(edge, AndroidUtilities.dp(4), edge, AndroidUtilities.dp(4))
                wrapper.addView(label, params)
                return wrapper
            except Exception:
                from android.widget import TextView
                fallback = TextView(context)
                fallback.setText(text)
                return fallback

        return Custom(create_view=create, on_click=on_click)

    def _current(self, key, options, default=0):
        try:
            index = int(self.get_setting(key, default) or 0)
        except Exception:
            index = default
        if 0 <= index < len(options):
            return options[index]
        return str(index)

    def _choose(self, title, labels, key, default=0):
        def show():
            try:
                from ui.alert import AlertDialogBuilder
                from client_utils import get_last_fragment
                fragment = get_last_fragment()
                activity = fragment.getParentActivity() if fragment else None
                if activity is None:
                    return

                def pick(dialog, which):
                    dialog.dismiss()
                    self.set_setting(key, which, reload_settings=True)

                builder = AlertDialogBuilder(activity)
                builder.set_title(title)
                builder.set_items(labels, pick)
                builder.set_negative_button("Отмена", lambda dlg, which: dlg.dismiss())
                builder.show()
            except Exception:
                self.logger.exception("selector unavailable")

        run_on_ui_thread(show)

    def _toggle(self, title, message, key, default=False):
        def show():
            try:
                from ui.alert import AlertDialogBuilder
                from client_utils import get_last_fragment
                fragment = get_last_fragment()
                activity = fragment.getParentActivity() if fragment else None
                if activity is None:
                    return

                def yes(dialog, which):
                    dialog.dismiss()
                    self.set_setting(key, not bool(self.get_setting(key, default)))

                builder = AlertDialogBuilder(activity)
                builder.set_title(title)
                builder.set_message(message)
                builder.set_positive_button("Да", yes)
                builder.set_negative_button("Нет", lambda dlg, which: dlg.dismiss())
                builder.show()
            except Exception:
                self.logger.exception("toggle unavailable")

        run_on_ui_thread(show)

    def create_settings(self):
        return [
            Header(text="Finegram Panel"),
            Selector(key="theme_index", text="Тема", default=0,
                     items=THEME_NAMES, icon="msg_settings",
                     on_change=self._changed),
            Divider(),
            Selector(key="accent_index", text="Цвет текста", default=0,
                     items=[a[0] for a in ACCENTS], icon="msg_list",
                     on_change=self._changed),
            Divider(),
            Selector(key="wall_index", text="Фон чата", default=0,
                     items=[w[0] for w in WALLS], icon="msg_image",
                     on_change=self._changed),
            Divider(),
            Header(text="Пузыри"),
            Selector(key="bubble_index", text="Стиль пузырей", default=0,
                     items=BUBBLES, icon="msg_bubble",
                     on_change=self._changed),
            Divider(),
            Selector(key="in_color_index", text="Цвет входящих", default=0,
                     items=[c[0] for c in BUBBLE_COLORS], icon="msg_bubble",
                     on_change=self._changed),
            Divider(),
            Selector(key="out_color_index", text="Цвет исходящих", default=0,
                     items=[c[0] for c in BUBBLE_COLORS], icon="msg_bubble",
                     on_change=self._changed),
            Divider(),
            Header(text="Поведение"),
            Switch(key="apply_on_start", text="Применять при запуске",
                   default=True, icon="msg_check"),
            Divider(),
            Switch(key="compact_input", text="Компактный ввод",
                   default=False, icon="msg_edit",
                   subtext="Только боковые зазоры слева и справа, высота не меняется",
                   on_change=self._on_compact_changed),
            Divider(),
            Header(text="Действия"),
            Text(text="Обновить плагин",
                 subtext="Ссылка уже встроена — вставлять ничего не нужно",
                 icon="msg_download", on_click=self._update_click),
            Divider(),
            Text(text="Установить изменение",
                 subtext="Применить выбранные настройки с подтверждением",
                 icon="msg_check", on_click=self._apply_click),
            Divider(),
            Text(text="Перезапустить Finegram",
                 subtext="Закрыть и открыть клиент заново",
                 icon="msg_restart", on_click=self._restart_click),
            Divider(),
            Text(text="Автор: @MrLyar231", icon="msg_info"),
        ]

    def _changed(self, index):
        run_on_ui_thread(self._apply_theme)

    def _apply_theme(self):
        self._sync_compact()
        try:
            from java.io import File
            from org.telegram.ui.ActionBar import Theme

            path = os.path.join(get_cache_dir(), "finegram_panel.attheme")
            ensure_dir_exists(get_cache_dir())
            write_file(path, build_theme(
                self.get_setting("theme_index", 0),
                self.get_setting("accent_index", 0),
                self.get_setting("wall_index", 0),
                self.get_setting("bubble_index", 0),
                self.get_setting("in_color_index", 0),
                self.get_setting("out_color_index", 0),
            ))
            result = Theme.applyThemeFile(File(path), "Finegram Panel", None, False)
            if result is None:
                self.logger.error("applyThemeFile returned null")
        except Exception:
            self.logger.exception("theme apply failed")

    def _apply_click(self, *args):
        run_on_ui_thread(self._confirm_apply)

    def _confirm_apply(self):
        try:
            from ui.alert import AlertDialogBuilder
            from client_utils import get_last_fragment
            fragment = get_last_fragment()
            activity = fragment.getParentActivity() if fragment else None
            if activity is None:
                self._apply_theme()
                return

            def on_yes(dialog, which):
                dialog.dismiss()
                self._apply_theme()

            builder = AlertDialogBuilder(activity)
            builder.set_title("Установить изменение?")
            builder.set_message("Выбранные тема и настройки будут применены сейчас.")
            builder.set_positive_button("Да", on_yes)
            builder.set_negative_button("Нет", lambda dlg, which: dlg.dismiss())
            builder.show()
        except Exception:
            self.logger.exception("confirmation unavailable, applying directly")
            self._apply_theme()

    def _update_click(self, *args):
        try:
            from client_utils import run_on_queue
            run_on_queue(self._download)
        except Exception:
            self._download()

    def _download(self):
        try:
            import urllib.request
            request = urllib.request.Request(UPDATE_URL,
                                            headers={"User-Agent": "FinegramPanel/4.0"})
            with urllib.request.urlopen(request, timeout=20) as response:
                data = response.read()
            source = data.decode("utf-8", "replace")
            if "__id__" not in source or "finegram_panel" not in source:
                raise ValueError("not a Finegram Panel plugin")
            version = "unknown"
            for line in source.splitlines():
                if line.startswith("__version__") and "=" in line:
                    version = line.split("=", 1)[1].strip().strip('"').strip("'")
                    break
            if version == __version__:
                self._toast("Версия уже актуальна")
                return
            path = os.path.join(get_cache_dir(), "finegram_panel_update.py")
            write_file(path, source)
            from java.io import File
            from com.th3nekit.finegram.plugins import FGPluginsController
            installed = FGPluginsController.INSTANCE.install(File(path))
            if installed is None:
                raise RuntimeError("install failed")
            self._toast("Плагин обновлён до " + version)
        except Exception as error:
            self.logger.exception("update failed")
            self._toast("Не удалось обновить: " + str(error))

    def _toast(self, message):
        try:
            from ui.bulletin import BulletinHelper
            BulletinHelper.show_info(message)
        except Exception:
            self.logger.info(message)

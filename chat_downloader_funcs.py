"""مولّد تلقائياً — مكتبة chat_downloader لـ APL.

مكتبة chat_downloader للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chat_downloader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHAT_DOWNLOADER_FUNCS = {
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_CSVCW": "chat_downloader.output.continuous_write.CSVCW",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_CSVCW_اكتب": "chat_downloader.output.continuous_write.CSVCW.write",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_CW": "chat_downloader.output.continuous_write.CW",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_CW_أغلق": "chat_downloader.output.continuous_write.CW.close",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_CW_اكتب": "chat_downloader.output.continuous_write.CW.write",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_CW_فلوش": "chat_downloader.output.continuous_write.CW.flush",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_TXTCW": "chat_downloader.output.continuous_write.TXTCW",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_TXTCW_اكتب": "chat_downloader.output.continuous_write.TXTCW.write",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_جسونكو": "chat_downloader.output.continuous_write.JSONCW",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_جسونكو_اكتب": "chat_downloader.output.continuous_write.JSONCW.write",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_جسونلكو": "chat_downloader.output.continuous_write.JSONLCW",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_جسونلكو_اكتب": "chat_downloader.output.continuous_write.JSONLCW.write",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_كونتينواوس_وريتير": "chat_downloader.output.continuous_write.ContinuousWriter",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_كونتينواوس_وريتير_أغلق": "chat_downloader.output.continuous_write.ContinuousWriter.close",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_كونتينواوس_وريتير_اكتب": "chat_downloader.output.continuous_write.ContinuousWriter.write",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_كونتينواوس_وريتير_هل_افتراضي": "chat_downloader.output.continuous_write.ContinuousWriter.is_default",
    "تشات_دونلودير_اوتبوت_كونتينواوس_اكتب_كونتينواوس_وريتير_هل_ينيتياليسيد": "chat_downloader.output.continuous_write.ContinuousWriter.is_initialised",
    "تشات_دونلودير_تشات_دونلودير_تشات_دونلودير": "chat_downloader.chat_downloader.ChatDownloader",
    "تشات_دونلودير_تشات_دونلودير_تشات_دونلودير_أغلق": "chat_downloader.chat_downloader.ChatDownloader.close",
    "تشات_دونلودير_تشات_دونلودير_تشات_دونلودير_إنشاء_سيسيون": "chat_downloader.chat_downloader.ChatDownloader.create_session",
    "تشات_دونلودير_تشات_دونلودير_تشات_دونلودير_جلب_تشات": "chat_downloader.chat_downloader.ChatDownloader.get_chat",
    "تشات_دونلودير_تشات_دونلودير_تشات_دونلودير_جلب_سيسيون": "chat_downloader.chat_downloader.ChatDownloader.get_session",
    "تشات_دونلودير_تشات_دونلودير_شغّل": "chat_downloader.chat_downloader.run",
    "تشات_دونلودير_ديبوجينج_تيستينج_استثناء": "chat_downloader.debugging.TestingException",
    "تشات_دونلودير_ديبوجينج_تيستينج_موديس": "chat_downloader.debugging.TestingModes",
    "تشات_دونلودير_ديبوجينج_ديبوج_سجل": "chat_downloader.debugging.debug_log",
    "تشات_دونلودير_ديبوجينج_ديسابل_لوجير": "chat_downloader.debugging.disable_logger",
    "تشات_دونلودير_ديبوجينج_سجل": "chat_downloader.debugging.log",
    "تشات_دونلودير_ديبوجينج_سوبورتس_كولاور": "chat_downloader.debugging.supports_colour",
    "تشات_دونلودير_ديبوجينج_ضبط_تيستينج_نمط": "chat_downloader.debugging.set_testing_mode",
    "تشات_دونلودير_ديبوجينج_ضبط_سجل_ليفيل": "chat_downloader.debugging.set_log_level",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_IRC": "chat_downloader.sites.twitch.TwitchChatIRC",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_IRC_أغلق_كونيكتيون": "chat_downloader.sites.twitch.TwitchChatIRC.close_connection",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_IRC_اربط_تشانيل": "chat_downloader.sites.twitch.TwitchChatIRC.join_channel",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_IRC_ريكف": "chat_downloader.sites.twitch.TwitchChatIRC.recv",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_IRC_سيند_راو": "chat_downloader.sites.twitch.TwitchChatIRC.send_raw",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_IRC_ضبط_مهلة": "chat_downloader.sites.twitch.TwitchChatIRC.set_timeout",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_دونلودير": "chat_downloader.sites.twitch.TwitchChatDownloader",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_دونلودير_جلب_تشات_حسب_تدفق_يد": "chat_downloader.sites.twitch.TwitchChatDownloader.get_chat_by_stream_id",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_دونلودير_جلب_تشات_حسب_فود_يد": "chat_downloader.sites.twitch.TwitchChatDownloader.get_chat_by_vod_id",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_دونلودير_جلب_تشات_حسب_كليب_يد": "chat_downloader.sites.twitch.TwitchChatDownloader.get_chat_by_clip_id",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_دونلودير_جلب_توب_ليفيستريمس": "chat_downloader.sites.twitch.TwitchChatDownloader.get_top_livestreams",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_دونلودير_جلب_فيتوريد_فيديوس": "chat_downloader.sites.twitch.TwitchChatDownloader.get_featured_videos",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_دونلودير_جلب_وسير_فيديوس": "chat_downloader.sites.twitch.TwitchChatDownloader.get_user_videos",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_دونلودير_جلب_وسير_كليبس": "chat_downloader.sites.twitch.TwitchChatDownloader.get_user_clips",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_تشات_دونلودير_جينيرات_ورلس": "chat_downloader.sites.twitch.TwitchChatDownloader.generate_urls",
    "تشات_دونلودير_سيتيس_تويتش_تويتش_خطأ": "chat_downloader.sites.twitch.TwitchError",
    "تشات_دونلودير_سيتيس_جلب_كل_سيتيس": "chat_downloader.sites.get_all_sites",
    "تشات_دونلودير_سيتيس_زوم_زوم_تشات_دونلودير": "chat_downloader.sites.zoom.ZoomChatDownloader",
    "تشات_دونلودير_سيتيس_زوم_زوم_تشات_دونلودير_جلب_تشات_حسب_فيديو_يد": "chat_downloader.sites.zoom.ZoomChatDownloader.get_chat_by_video_id",
    "تشات_دونلودير_سيتيس_زوم_زوم_خطأ": "chat_downloader.sites.zoom.ZoomError",
    "تشات_دونلودير_سيتيس_فاسيبوك_فاسيبوك_تشات_دونلودير": "chat_downloader.sites.facebook.FacebookChatDownloader",
    "تشات_دونلودير_سيتيس_فاسيبوك_فاسيبوك_تشات_دونلودير_جلب_تشات_حسب_فيديو_يد": "chat_downloader.sites.facebook.FacebookChatDownloader.get_chat_by_video_id",
    "تشات_دونلودير_سيتيس_فاسيبوك_فاسيبوك_تشات_دونلودير_جينيرات_ورلس": "chat_downloader.sites.facebook.FacebookChatDownloader.generate_urls",
    "تشات_دونلودير_سيتيس_فاسيبوك_فاسيبوك_خطأ": "chat_downloader.sites.facebook.FacebookError",
    "تشات_دونلودير_سيتيس_فاسيبوك_معدل_حد_خطأ": "chat_downloader.sites.facebook.RateLimitError",
    "تشات_دونلودير_سيتيس_كومون_أساس_تشات_دونلودير": "chat_downloader.sites.common.BaseChatDownloader",
    "تشات_دونلودير_سيتيس_كومون_أساس_تشات_دونلودير_أغلق": "chat_downloader.sites.common.BaseChatDownloader.close",
    "تشات_دونلودير_سيتيس_كومون_أساس_تشات_دونلودير_إعادة_محاولة": "chat_downloader.sites.common.BaseChatDownloader.retry",
    "تشات_دونلودير_سيتيس_كومون_أساس_تشات_دونلودير_امسح_كوكيس": "chat_downloader.sites.common.BaseChatDownloader.clear_cookies",
    "تشات_دونلودير_سيتيس_كومون_أساس_تشات_دونلودير_تشيك_فور_ينفاليد_أنواع": "chat_downloader.sites.common.BaseChatDownloader.check_for_invalid_types",
    "تشات_دونلودير_سيتيس_كومون_أساس_تشات_دونلودير_جلب_سيت_قيمة": "chat_downloader.sites.common.BaseChatDownloader.get_site_value",
    "تشات_دونلودير_سيتيس_كومون_أساس_تشات_دونلودير_جلب_سيسيون_هيديرس": "chat_downloader.sites.common.BaseChatDownloader.get_session_headers",
    "تشات_دونلودير_سيتيس_كومون_أساس_تشات_دونلودير_جلب_كوكي_قيمة": "chat_downloader.sites.common.BaseChatDownloader.get_cookie_value",
    "تشات_دونلودير_سيتيس_كومون_أساس_تشات_دونلودير_جلب_مابيد_مفاتيح": "chat_downloader.sites.common.BaseChatDownloader.get_mapped_keys",
    "تشات_دونلودير_سيتيس_كومون_أساس_تشات_دونلودير_جينيرات_ورلس": "chat_downloader.sites.common.BaseChatDownloader.generate_urls",
    "تشات_دونلودير_سيتيس_كومون_أساس_تشات_دونلودير_حدّث_سيسيون_هيديرس": "chat_downloader.sites.common.BaseChatDownloader.update_session_headers",
    "تشات_دونلودير_سيتيس_كومون_أساس_تشات_دونلودير_ضبط_كوكي_قيمة": "chat_downloader.sites.common.BaseChatDownloader.set_cookie_value",
    "تشات_دونلودير_سيتيس_كومون_أساس_تشات_دونلودير_مطابقات": "chat_downloader.sites.common.BaseChatDownloader.matches",
    "تشات_دونلودير_سيتيس_كومون_تشات": "chat_downloader.sites.common.Chat",
    "تشات_دونلودير_سيتيس_كومون_تشات_اتاتش_وريتير": "chat_downloader.sites.common.Chat.attach_writer",
    "تشات_دونلودير_سيتيس_كومون_تشات_برينت_فورماتيد": "chat_downloader.sites.common.Chat.print_formatted",
    "تشات_دونلودير_سيتيس_كومون_تشات_فورمات": "chat_downloader.sites.common.Chat.format",
    "تشات_دونلودير_سيتيس_كومون_ريمابير": "chat_downloader.sites.common.Remapper",
    "تشات_دونلودير_سيتيس_كومون_ريمابير_ريماب": "chat_downloader.sites.common.Remapper.remap",
    "تشات_دونلودير_سيتيس_كومون_ريمابير_ريماب_قاموس": "chat_downloader.sites.common.Remapper.remap_dict",
    "تشات_دونلودير_سيتيس_كومون_سيت_افتراضي": "chat_downloader.sites.common.SiteDefault",
    "تشات_دونلودير_سيتيس_كومون_يماج": "chat_downloader.sites.common.Image",
    "تشات_دونلودير_سيتيس_كومون_يماج_جسون": "chat_downloader.sites.common.Image.json",
    "تشات_دونلودير_سيتيس_ياوتوب_ياو_توب_تشات_دونلودير": "chat_downloader.sites.youtube.YouTubeChatDownloader",
    "تشات_دونلودير_سيتيس_ياوتوب_ياو_توب_تشات_دونلودير_جلب_بليليست_عناصر": "chat_downloader.sites.youtube.YouTubeChatDownloader.get_playlist_items",
    "تشات_دونلودير_سيتيس_ياوتوب_ياو_توب_تشات_دونلودير_جلب_تشات_حسب_تشانيل_يد": "chat_downloader.sites.youtube.YouTubeChatDownloader.get_chat_by_channel_id",
    "تشات_دونلودير_سيتيس_ياوتوب_ياو_توب_تشات_دونلودير_جلب_تشات_حسب_فيديو_يد": "chat_downloader.sites.youtube.YouTubeChatDownloader.get_chat_by_video_id",
    "تشات_دونلودير_سيتيس_ياوتوب_ياو_توب_تشات_دونلودير_جلب_تشات_حسب_كليب_يد": "chat_downloader.sites.youtube.YouTubeChatDownloader.get_chat_by_clip_id",
    "تشات_دونلودير_سيتيس_ياوتوب_ياو_توب_تشات_دونلودير_جلب_تشات_حسب_كوستوم_وسيرنام": "chat_downloader.sites.youtube.YouTubeChatDownloader.get_chat_by_custom_username",
    "تشات_دونلودير_سيتيس_ياوتوب_ياو_توب_تشات_دونلودير_جلب_تشات_حسب_هاندل": "chat_downloader.sites.youtube.YouTubeChatDownloader.get_chat_by_handle",
    "تشات_دونلودير_سيتيس_ياوتوب_ياو_توب_تشات_دونلودير_جلب_تشات_حسب_وسير_يد": "chat_downloader.sites.youtube.YouTubeChatDownloader.get_chat_by_user_id",
    "تشات_دونلودير_سيتيس_ياوتوب_ياو_توب_تشات_دونلودير_جلب_فيديو_بيانات": "chat_downloader.sites.youtube.YouTubeChatDownloader.get_video_data",
    "تشات_دونلودير_سيتيس_ياوتوب_ياو_توب_تشات_دونلودير_جلب_وسير_فيديوس": "chat_downloader.sites.youtube.YouTubeChatDownloader.get_user_videos",
    "تشات_دونلودير_سيتيس_ياوتوب_ياو_توب_تشات_دونلودير_جينيرات_ورلس": "chat_downloader.sites.youtube.YouTubeChatDownloader.generate_urls",
    "تشات_دونلودير_فورماتينج_فورمات_عنصر_فورماتير": "chat_downloader.formatting.format.ItemFormatter",
    "تشات_دونلودير_فورماتينج_فورمات_عنصر_فورماتير_فورمات": "chat_downloader.formatting.format.ItemFormatter.format",
    "تشات_دونلودير_كلي_سبليتير": "chat_downloader.cli.splitter",
    "تشات_دونلودير_كلي_مين": "chat_downloader.cli.main",
    "تشات_دونلودير_كلي_نص_2_منطقي": "chat_downloader.cli.str2bool",
    "تشات_دونلودير_وتيلس_تيميد_وتيلس_بوسيكس_تيميد_ينبوت": "chat_downloader.utils.timed_utils.posix_timed_input",
    "تشات_دونلودير_وتيلس_تيميد_وتيلس_تيميد_جينيراتور": "chat_downloader.utils.timed_utils.TimedGenerator",
    "تشات_دونلودير_وتيلس_تيميد_وتيلس_تيميد_جينيراتور_بدء_تيمير": "chat_downloader.utils.timed_utils.TimedGenerator.start_timer",
    "تشات_دونلودير_وتيلس_تيميد_وتيلس_تيميد_جينيراتور_بدء_يناكتيفيتي_تيمير": "chat_downloader.utils.timed_utils.TimedGenerator.start_inactivity_timer",
    "تشات_دونلودير_وتيلس_تيميد_وتيلس_تيميد_جينيراتور_ريسيت_يناكتيفيتي_تيمير": "chat_downloader.utils.timed_utils.TimedGenerator.reset_inactivity_timer",
    "تشات_دونلودير_وتيلس_تيميد_وتيلس_تيميد_ينبوت": "chat_downloader.utils.timed_utils.timed_input",
    "تشات_دونلودير_وتيلس_تيميد_وتيلس_مهلة_وكوريد": "chat_downloader.utils.timed_utils.TimeoutOccurred",
    "تشات_دونلودير_وتيلس_تيميد_وتيلس_يتشو": "chat_downloader.utils.timed_utils.echo",
    "تشات_دونلودير_وتيلس_تيميد_وتيلس_ينتيروبتيبل_نوم": "chat_downloader.utils.timed_utils.interruptible_sleep",
    "تشات_دونلودير_وتيلس_كور_أساس_64_ينكود": "chat_downloader.utils.core.base64_encode",
    "تشات_دونلودير_وتيلس_كور_احذف_بريفيكسيس": "chat_downloader.utils.core.remove_prefixes",
    "تشات_دونلودير_وتيلس_كور_احذف_سوفيكسيس": "chat_downloader.utils.core.remove_suffixes",
    "تشات_دونلودير_وتيلس_كور_اربج_صحيح_إلى_رجبا": "chat_downloader.utils.core.arbg_int_to_rgba",
    "تشات_دونلودير_وتيلس_كور_بارس_تاريخ": "chat_downloader.utils.core.parse_date",
    "تشات_دونلودير_وتيلس_كور_بارس_تيميزون": "chat_downloader.utils.core.parse_timezone",
    "تشات_دونلودير_وتيلس_كور_بارس_يسو_8601": "chat_downloader.utils.core.parse_iso8601",
    "تشات_دونلودير_وتيلس_كور_باوس": "chat_downloader.utils.core.pause",
    "تشات_دونلودير_وتيلس_كور_بريفيريدينكودينج": "chat_downloader.utils.core.preferredencoding",
    "تشات_دونلودير_وتيلس_كور_تري_بارس_جسون": "chat_downloader.utils.core.try_parse_json",
    "تشات_دونلودير_وتيلس_كور_تري_جلب_أول_قيمة": "chat_downloader.utils.core.try_get_first_value",
    "تشات_دونلودير_وتيلس_كور_تري_جلب_أول_مفتاح": "chat_downloader.utils.core.try_get_first_key",
    "تشات_دونلودير_وتيلس_كور_تشونكس": "chat_downloader.utils.core.chunks",
    "تشات_دونلودير_وتيلس_كور_تيميستامب_إلى_ميكروسيكوندس": "chat_downloader.utils.core.timestamp_to_microseconds",
    "تشات_دونلودير_وتيلس_كور_ثوانٍ_إلى_وقت": "chat_downloader.utils.core.seconds_to_time",
    "تشات_دونلودير_وتيلس_كور_جلب_افتراضي_ارجس": "chat_downloader.utils.core.get_default_args",
    "تشات_دونلودير_وتيلس_كور_جلب_تيتل_من_ويباج": "chat_downloader.utils.core.get_title_of_webpage",
    "تشات_دونلودير_وتيلس_كور_حدّث_قاموس_ويثاوت_وفيروريت": "chat_downloader.utils.core.update_dict_without_overwrite",
    "تشات_دونلودير_وتيلس_كور_رجبا_إلى_هيكس": "chat_downloader.utils.core.rgba_to_hex",
    "تشات_دونلودير_وتيلس_كور_ريبلاك_ويث_ونديرسكوريس": "chat_downloader.utils.core.replace_with_underscores",
    "تشات_دونلودير_وتيلس_كور_ريجيكس_سيرتش": "chat_downloader.utils.core.regex_search",
    "تشات_دونلودير_وتيلس_كور_ساف_برينت": "chat_downloader.utils.core.safe_print",
    "تشات_دونلودير_وتيلس_كور_ساف_مسار": "chat_downloader.utils.core.safe_path",
    "تشات_دونلودير_وتيلس_كور_سطّح_جسون": "chat_downloader.utils.core.flatten_json",
    "تشات_دونلودير_وتيلس_كور_صحيح_ور_لاشيء": "chat_downloader.utils.core.int_or_none",
    "تشات_دونلودير_وتيلس_كور_عشري_ور_لاشيء": "chat_downloader.utils.core.float_or_none",
    "تشات_دونلودير_وتيلس_كور_كاميل_كاس_قسّم": "chat_downloader.utils.core.camel_case_split",
    "تشات_دونلودير_وتيلس_كور_محاولات": "chat_downloader.utils.core.attempts",
    "تشات_دونلودير_وتيلس_كور_مولتي_جلب": "chat_downloader.utils.core.multi_get",
    "تشات_دونلودير_وتيلس_كور_ميكروسيكوندس_إلى_تيميستامب": "chat_downloader.utils.core.microseconds_to_timestamp",
    "تشات_دونلودير_وتيلس_كور_نص_ور_لاشيء": "chat_downloader.utils.core.str_or_none",
    "تشات_دونلودير_وتيلس_كور_نيستيد_حدّث": "chat_downloader.utils.core.nested_update",
    "تشات_دونلودير_وتيلس_كور_وراب_اس_قائمة": "chat_downloader.utils.core.wrap_as_list",
    "تشات_دونلودير_وتيلس_كور_وقت_إلى_ثوانٍ": "chat_downloader.utils.core.time_to_seconds",
    "تشات_دونلودير_وتيلس_كور_ينسور_ثوانٍ": "chat_downloader.utils.core.ensure_seconds",
    "تشات_دونلودير_يرورس_URL_نوت_بروفيديد": "chat_downloader.errors.URLNotProvided",
    "تشات_دونلودير_يرورس_بارسينج_خطأ": "chat_downloader.errors.ParsingError",
    "تشات_دونلودير_يرورس_تشات_جينيراتور_خطأ": "chat_downloader.errors.ChatGeneratorError",
    "تشات_دونلودير_يرورس_تشات_دونلودير_خطأ": "chat_downloader.errors.ChatDownloaderError",
    "تشات_دونلودير_يرورس_تشات_ديسابليد": "chat_downloader.errors.ChatDisabled",
    "تشات_دونلودير_يرورس_ريتريس_يكسيديد": "chat_downloader.errors.RetriesExceeded",
    "تشات_دونلودير_يرورس_سيت_خطأ": "chat_downloader.errors.SiteError",
    "تشات_دونلودير_يرورس_سيت_نوت_سوبورتيد": "chat_downloader.errors.SiteNotSupported",
    "تشات_دونلودير_يرورس_فورمات_خطأ": "chat_downloader.errors.FormatError",
    "تشات_دونلودير_يرورس_فورمات_ملف_نوت_فاوند": "chat_downloader.errors.FormatFileNotFound",
    "تشات_دونلودير_يرورس_فورمات_نوت_فاوند": "chat_downloader.errors.FormatNotFound",
    "تشات_دونلودير_يرورس_فيديو_نوت_فاوند": "chat_downloader.errors.VideoNotFound",
    "تشات_دونلودير_يرورس_فيديو_ونافيلابل": "chat_downloader.errors.VideoUnavailable",
    "تشات_دونلودير_يرورس_فيديو_ونبليابل": "chat_downloader.errors.VideoUnplayable",
    "تشات_دونلودير_يرورس_كوكي_خطأ": "chat_downloader.errors.CookieError",
    "تشات_دونلودير_يرورس_لوجين_ريكويريد": "chat_downloader.errors.LoginRequired",
    "تشات_دونلودير_يرورس_نو_تشات_ريبلي": "chat_downloader.errors.NoChatReplay",
    "تشات_دونلودير_يرورس_نو_فيديوس": "chat_downloader.errors.NoVideos",
    "تشات_دونلودير_يرورس_نو_كونتينواتيون": "chat_downloader.errors.NoContinuation",
    "تشات_دونلودير_يرورس_وسير_نوت_فاوند": "chat_downloader.errors.UserNotFound",
    "تشات_دونلودير_يرورس_ونيكسبيكتيد_خطأ": "chat_downloader.errors.UnexpectedError",
    "تشات_دونلودير_يرورس_ينفاليد_URL": "chat_downloader.errors.InvalidURL",
    "تشات_دونلودير_يرورس_ينفاليد_باراميتير": "chat_downloader.errors.InvalidParameter",
}

CHAT_DOWNLOADER_CONSTS = {
    "تشات_دونلودير_ديبوجينج_HAS_كولوراما": "chat_downloader.debugging.HAS_COLORAMA",
    "تشات_دونلودير_وتيلس_تيميد_وتيلس_CR": "chat_downloader.utils.timed_utils.CR",
    "تشات_دونلودير_وتيلس_تيميد_وتيلس_CRLF": "chat_downloader.utils.timed_utils.CRLF",
    "تشات_دونلودير_وتيلس_تيميد_وتيلس_LF": "chat_downloader.utils.timed_utils.LF",
    "تشات_دونلودير_وتيلس_تيميد_وتيلس_SP": "chat_downloader.utils.timed_utils.SP",
    "تشات_دونلودير_وتيلس_تيميد_وتيلس_بولينج_TIME": "chat_downloader.utils.timed_utils.POLLING_TIME",
}

IMPORT_MODULES = ['chat_downloader', 'chat_downloader.chat_downloader', 'chat_downloader.cli', 'chat_downloader.debugging', 'chat_downloader.errors', 'chat_downloader.formatting.format', 'chat_downloader.output.continuous_write', 'chat_downloader.sites', 'chat_downloader.sites.common', 'chat_downloader.sites.facebook', 'chat_downloader.sites.twitch', 'chat_downloader.sites.youtube', 'chat_downloader.sites.zoom', 'chat_downloader.utils.core', 'chat_downloader.utils.timed_utils']
IMPORT_CHECK = r"(?<![\w.])(?:chat_downloader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHAT_DOWNLOADER_HELP = [
    "# chat_downloader - مكتبة chat_downloader للغة APL",
]

_CHAT_DOWNLOADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chat_downloader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHAT_DOWNLOADER_CONSTS:
        return CHAT_DOWNLOADER_CONSTS[word]
    if word in CHAT_DOWNLOADER_FUNCS:
        return CHAT_DOWNLOADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHAT_DOWNLOADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHAT_DOWNLOADER_TOKEN.sub(_chat_downloader_replace, text)

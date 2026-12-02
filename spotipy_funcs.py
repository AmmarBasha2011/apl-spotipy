"""مولّد تلقائياً — مكتبة spotipy لـ APL.

واجهة سبوتيفاي.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spotipy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPOTIPY_FUNCS = {
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_دجانجو_سيسيون_ذاكرة_مؤقتة_هاندلير": "spotipy.cache_handler.DjangoSessionCacheHandler",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_دجانجو_سيسيون_ذاكرة_مؤقتة_هاندلير_جلب_مخزّن_توكين": "spotipy.cache_handler.DjangoSessionCacheHandler.get_cached_token",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_دجانجو_سيسيون_ذاكرة_مؤقتة_هاندلير_ساف_توكين_إلى_ذاكرة_مؤقتة": "spotipy.cache_handler.DjangoSessionCacheHandler.save_token_to_cache",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ذاكرة_مؤقتة_ملف_هاندلير": "spotipy.cache_handler.CacheFileHandler",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ذاكرة_مؤقتة_ملف_هاندلير_جلب_مخزّن_توكين": "spotipy.cache_handler.CacheFileHandler.get_cached_token",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ذاكرة_مؤقتة_ملف_هاندلير_ساف_توكين_إلى_ذاكرة_مؤقتة": "spotipy.cache_handler.CacheFileHandler.save_token_to_cache",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ذاكرة_مؤقتة_هاندلير": "spotipy.cache_handler.CacheHandler",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ذاكرة_مؤقتة_هاندلير_جلب_مخزّن_توكين": "spotipy.cache_handler.CacheHandler.get_cached_token",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ذاكرة_مؤقتة_هاندلير_ساف_توكين_إلى_ذاكرة_مؤقتة": "spotipy.cache_handler.CacheHandler.save_token_to_cache",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ريديس_ذاكرة_مؤقتة_هاندلير": "spotipy.cache_handler.RedisCacheHandler",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ريديس_ذاكرة_مؤقتة_هاندلير_جلب_مخزّن_توكين": "spotipy.cache_handler.RedisCacheHandler.get_cached_token",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ريديس_ذاكرة_مؤقتة_هاندلير_ساف_توكين_إلى_ذاكرة_مؤقتة": "spotipy.cache_handler.RedisCacheHandler.save_token_to_cache",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_فلاسك_سيسيون_ذاكرة_مؤقتة_هاندلير": "spotipy.cache_handler.FlaskSessionCacheHandler",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_فلاسك_سيسيون_ذاكرة_مؤقتة_هاندلير_جلب_مخزّن_توكين": "spotipy.cache_handler.FlaskSessionCacheHandler.get_cached_token",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_فلاسك_سيسيون_ذاكرة_مؤقتة_هاندلير_ساف_توكين_إلى_ذاكرة_مؤقتة": "spotipy.cache_handler.FlaskSessionCacheHandler.save_token_to_cache",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ميمكاتش_ذاكرة_مؤقتة_هاندلير": "spotipy.cache_handler.MemcacheCacheHandler",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ميمكاتش_ذاكرة_مؤقتة_هاندلير_جلب_مخزّن_توكين": "spotipy.cache_handler.MemcacheCacheHandler.get_cached_token",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ميمكاتش_ذاكرة_مؤقتة_هاندلير_ساف_توكين_إلى_ذاكرة_مؤقتة": "spotipy.cache_handler.MemcacheCacheHandler.save_token_to_cache",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ميموري_ذاكرة_مؤقتة_هاندلير": "spotipy.cache_handler.MemoryCacheHandler",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ميموري_ذاكرة_مؤقتة_هاندلير_جلب_مخزّن_توكين": "spotipy.cache_handler.MemoryCacheHandler.get_cached_token",
    "سبوتيباي_ذاكرة_مؤقتة_هاندلير_ميموري_ذاكرة_مؤقتة_هاندلير_ساف_توكين_إلى_ذاكرة_مؤقتة": "spotipy.cache_handler.MemoryCacheHandler.save_token_to_cache",
    "سبوتيباي_كلينت_سبوتيفي": "spotipy.client.Spotify",
    "سبوتيباي_كلينت_سبوتيفي_أضف_إلى_كويوي": "spotipy.client.Spotify.add_to_queue",
    "سبوتيباي_كلينت_سبوتيفي_ابحث_تراك": "spotipy.client.Spotify.seek_track",
    "سبوتيباي_كلينت_سبوتيفي_ارتيست": "spotipy.client.Spotify.artist",
    "سبوتيباي_كلينت_سبوتيفي_ارتيست_البومس": "spotipy.client.Spotify.artist_albums",
    "سبوتيباي_كلينت_سبوتيفي_ارتيست_توب_تراكس": "spotipy.client.Spotify.artist_top_tracks",
    "سبوتيباي_كلينت_سبوتيفي_ارتيست_ريلاتيد_ارتيستس": "spotipy.client.Spotify.artist_related_artists",
    "سبوتيباي_كلينت_سبوتيفي_ارتيستس": "spotipy.client.Spotify.artists",
    "سبوتيباي_كلينت_سبوتيفي_افيلابل_ماركيتس": "spotipy.client.Spotify.available_markets",
    "سبوتيباي_كلينت_سبوتيفي_البوم": "spotipy.client.Spotify.album",
    "سبوتيباي_كلينت_سبوتيفي_البوم_تراكس": "spotipy.client.Spotify.album_tracks",
    "سبوتيباي_كلينت_سبوتيفي_البومس": "spotipy.client.Spotify.albums",
    "سبوتيباي_كلينت_سبوتيفي_التالي": "spotipy.client.Spotify.next",
    "سبوتيباي_كلينت_سبوتيفي_التالي_تراك": "spotipy.client.Spotify.next_track",
    "سبوتيباي_كلينت_سبوتيفي_اوديو_اناليسيس": "spotipy.client.Spotify.audio_analysis",
    "سبوتيباي_كلينت_سبوتيفي_اوديو_فيتوريس": "spotipy.client.Spotify.audio_features",
    "سبوتيباي_كلينت_سبوتيفي_باوس_بليباك": "spotipy.client.Spotify.pause_playback",
    "سبوتيباي_كلينت_سبوتيفي_بدء_بليباك": "spotipy.client.Spotify.start_playback",
    "سبوتيباي_كلينت_سبوتيفي_بريفياوس": "spotipy.client.Spotify.previous",
    "سبوتيباي_كلينت_سبوتيفي_بريفياوس_تراك": "spotipy.client.Spotify.previous_track",
    "سبوتيباي_كلينت_سبوتيفي_بليليست": "spotipy.client.Spotify.playlist",
    "سبوتيباي_كلينت_سبوتيفي_بليليست_أضف_عناصر": "spotipy.client.Spotify.playlist_add_items",
    "سبوتيباي_كلينت_سبوتيفي_بليليست_احذف_سبيسيفيك_وكورينسيس_من_عناصر": "spotipy.client.Spotify.playlist_remove_specific_occurrences_of_items",
    "سبوتيباي_كلينت_سبوتيفي_بليليست_احذف_كل_وكورينسيس_من_عناصر": "spotipy.client.Spotify.playlist_remove_all_occurrences_of_items",
    "سبوتيباي_كلينت_سبوتيفي_بليليست_تراكس": "spotipy.client.Spotify.playlist_tracks",
    "سبوتيباي_كلينت_سبوتيفي_بليليست_تشانج_ديتيلس": "spotipy.client.Spotify.playlist_change_details",
    "سبوتيباي_كلينت_سبوتيفي_بليليست_ريبلاك_عناصر": "spotipy.client.Spotify.playlist_replace_items",
    "سبوتيباي_كلينت_سبوتيفي_بليليست_ريوردير_عناصر": "spotipy.client.Spotify.playlist_reorder_items",
    "سبوتيباي_كلينت_سبوتيفي_بليليست_عناصر": "spotipy.client.Spotify.playlist_items",
    "سبوتيباي_كلينت_سبوتيفي_بليليست_كوفير_يماج": "spotipy.client.Spotify.playlist_cover_image",
    "سبوتيباي_كلينت_سبوتيفي_بليليست_وبلود_كوفير_يماج": "spotipy.client.Spotify.playlist_upload_cover_image",
    "سبوتيباي_كلينت_سبوتيفي_بليليست_يس_فولوينج": "spotipy.client.Spotify.playlist_is_following",
    "سبوتيباي_كلينت_سبوتيفي_تراك": "spotipy.client.Spotify.track",
    "سبوتيباي_كلينت_سبوتيفي_تراكس": "spotipy.client.Spotify.tracks",
    "سبوتيباي_كلينت_سبوتيفي_ترانسفير_بليباك": "spotipy.client.Spotify.transfer_playback",
    "سبوتيباي_كلينت_سبوتيفي_جديد_ريليسيس": "spotipy.client.Spotify.new_releases",
    "سبوتيباي_كلينت_سبوتيفي_جلب_اوديوبوك": "spotipy.client.Spotify.get_audiobook",
    "سبوتيباي_كلينت_سبوتيفي_جلب_اوديوبوك_تشابتيرس": "spotipy.client.Spotify.get_audiobook_chapters",
    "سبوتيباي_كلينت_سبوتيفي_جلب_اوديوبوكس": "spotipy.client.Spotify.get_audiobooks",
    "سبوتيباي_كلينت_سبوتيفي_ديفيسيس": "spotipy.client.Spotify.devices",
    "سبوتيباي_كلينت_سبوتيفي_ريكومينداتيون_جينر_سيدس": "spotipy.client.Spotify.recommendation_genre_seeds",
    "سبوتيباي_كلينت_سبوتيفي_ريكومينداتيونس": "spotipy.client.Spotify.recommendations",
    "سبوتيباي_كلينت_سبوتيفي_سيرتش": "spotipy.client.Spotify.search",
    "سبوتيباي_كلينت_سبوتيفي_سيرتش_ماركيتس": "spotipy.client.Spotify.search_markets",
    "سبوتيباي_كلينت_سبوتيفي_شو": "spotipy.client.Spotify.show",
    "سبوتيباي_كلينت_سبوتيفي_شو_يبيسوديس": "spotipy.client.Spotify.show_episodes",
    "سبوتيباي_كلينت_سبوتيفي_شوس": "spotipy.client.Spotify.shows",
    "سبوتيباي_كلينت_سبوتيفي_شوفل": "spotipy.client.Spotify.shuffle",
    "سبوتيباي_كلينت_سبوتيفي_ضبط_اوث": "spotipy.client.Spotify.set_auth",
    "سبوتيباي_كلينت_سبوتيفي_فولوم": "spotipy.client.Spotify.volume",
    "سبوتيباي_كلينت_سبوتيفي_فيتوريد_بليليستس": "spotipy.client.Spotify.featured_playlists",
    "سبوتيباي_كلينت_سبوتيفي_كاتيجوري": "spotipy.client.Spotify.category",
    "سبوتيباي_كلينت_سبوتيفي_كاتيجوري_بليليستس": "spotipy.client.Spotify.category_playlists",
    "سبوتيباي_كلينت_سبوتيفي_كاتيجوريس": "spotipy.client.Spotify.categories",
    "سبوتيباي_كلينت_سبوتيفي_كرر": "spotipy.client.Spotify.repeat",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_بليباك": "spotipy.client.Spotify.current_playback",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير": "spotipy.client.Spotify.current_user",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_بليليست_إنشاء": "spotipy.client.Spotify.current_user_playlist_create",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_بليليستس": "spotipy.client.Spotify.current_user_playlists",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_بلينج_تراك": "spotipy.client.Spotify.current_user_playing_track",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_توب_ارتيستس": "spotipy.client.Spotify.current_user_top_artists",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_توب_تراكس": "spotipy.client.Spotify.current_user_top_tracks",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_ريسينتلي_بليد": "spotipy.client.Spotify.current_user_recently_played",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_البومس": "spotipy.client.Spotify.current_user_saved_albums",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_البومس_أضف": "spotipy.client.Spotify.current_user_saved_albums_add",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_البومس_احذف": "spotipy.client.Spotify.current_user_saved_albums_delete",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_البومس_يحتوي": "spotipy.client.Spotify.current_user_saved_albums_contains",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_تراكس": "spotipy.client.Spotify.current_user_saved_tracks",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_تراكس_أضف": "spotipy.client.Spotify.current_user_saved_tracks_add",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_تراكس_احذف": "spotipy.client.Spotify.current_user_saved_tracks_delete",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_تراكس_يحتوي": "spotipy.client.Spotify.current_user_saved_tracks_contains",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_شوس": "spotipy.client.Spotify.current_user_saved_shows",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_شوس_أضف": "spotipy.client.Spotify.current_user_saved_shows_add",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_شوس_احذف": "spotipy.client.Spotify.current_user_saved_shows_delete",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_شوس_يحتوي": "spotipy.client.Spotify.current_user_saved_shows_contains",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_عناصر": "spotipy.client.Spotify.current_user_saved_items",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_يبيسوديس": "spotipy.client.Spotify.current_user_saved_episodes",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_يبيسوديس_أضف": "spotipy.client.Spotify.current_user_saved_episodes_add",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_يبيسوديس_احذف": "spotipy.client.Spotify.current_user_saved_episodes_delete",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_سافيد_يبيسوديس_يحتوي": "spotipy.client.Spotify.current_user_saved_episodes_contains",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_فولو_بليليست": "spotipy.client.Spotify.current_user_follow_playlist",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_فولويد_ارتيستس": "spotipy.client.Spotify.current_user_followed_artists",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_فولوينج_ارتيستس": "spotipy.client.Spotify.current_user_following_artists",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_فولوينج_وسيرس": "spotipy.client.Spotify.current_user_following_users",
    "سبوتيباي_كلينت_سبوتيفي_كورينت_وسير_ونفولو_بليليست": "spotipy.client.Spotify.current_user_unfollow_playlist",
    "سبوتيباي_كلينت_سبوتيفي_كورينتلي_بلينج": "spotipy.client.Spotify.currently_playing",
    "سبوتيباي_كلينت_سبوتيفي_كويوي": "spotipy.client.Spotify.queue",
    "سبوتيباي_كلينت_سبوتيفي_مي": "spotipy.client.Spotify.me",
    "سبوتيباي_كلينت_سبوتيفي_وسير": "spotipy.client.Spotify.user",
    "سبوتيباي_كلينت_سبوتيفي_وسير_بليليست": "spotipy.client.Spotify.user_playlist",
    "سبوتيباي_كلينت_سبوتيفي_وسير_بليليست_أضف_تراكس": "spotipy.client.Spotify.user_playlist_add_tracks",
    "سبوتيباي_كلينت_سبوتيفي_وسير_بليليست_أضف_يبيسوديس": "spotipy.client.Spotify.user_playlist_add_episodes",
    "سبوتيباي_كلينت_سبوتيفي_وسير_بليليست_إنشاء": "spotipy.client.Spotify.user_playlist_create",
    "سبوتيباي_كلينت_سبوتيفي_وسير_بليليست_احذف_سبيسيفيك_وكورينسيس_من_تراكس": "spotipy.client.Spotify.user_playlist_remove_specific_occurrences_of_tracks",
    "سبوتيباي_كلينت_سبوتيفي_وسير_بليليست_احذف_كل_وكورينسيس_من_تراكس": "spotipy.client.Spotify.user_playlist_remove_all_occurrences_of_tracks",
    "سبوتيباي_كلينت_سبوتيفي_وسير_بليليست_تراكس": "spotipy.client.Spotify.user_playlist_tracks",
    "سبوتيباي_كلينت_سبوتيفي_وسير_بليليست_تشانج_ديتيلس": "spotipy.client.Spotify.user_playlist_change_details",
    "سبوتيباي_كلينت_سبوتيفي_وسير_بليليست_ريبلاك_تراكس": "spotipy.client.Spotify.user_playlist_replace_tracks",
    "سبوتيباي_كلينت_سبوتيفي_وسير_بليليست_ريوردير_تراكس": "spotipy.client.Spotify.user_playlist_reorder_tracks",
    "سبوتيباي_كلينت_سبوتيفي_وسير_بليليست_فولو_بليليست": "spotipy.client.Spotify.user_playlist_follow_playlist",
    "سبوتيباي_كلينت_سبوتيفي_وسير_بليليست_ونفولو": "spotipy.client.Spotify.user_playlist_unfollow",
    "سبوتيباي_كلينت_سبوتيفي_وسير_بليليست_يس_فولوينج": "spotipy.client.Spotify.user_playlist_is_following",
    "سبوتيباي_كلينت_سبوتيفي_وسير_بليليستس": "spotipy.client.Spotify.user_playlists",
    "سبوتيباي_كلينت_سبوتيفي_وسير_فولو_ارتيستس": "spotipy.client.Spotify.user_follow_artists",
    "سبوتيباي_كلينت_سبوتيفي_وسير_فولو_وسيرس": "spotipy.client.Spotify.user_follow_users",
    "سبوتيباي_كلينت_سبوتيفي_وسير_ونفولو_ارتيستس": "spotipy.client.Spotify.user_unfollow_artists",
    "سبوتيباي_كلينت_سبوتيفي_وسير_ونفولو_وسيرس": "spotipy.client.Spotify.user_unfollow_users",
    "سبوتيباي_كلينت_سبوتيفي_يبيسود": "spotipy.client.Spotify.episode",
    "سبوتيباي_كلينت_سبوتيفي_يبيسوديس": "spotipy.client.Spotify.episodes",
    "سبوتيباي_وتيل_إعادة_محاولة": "spotipy.util.Retry",
    "سبوتيباي_وتيل_إعادة_محاولة_ينكريمينت": "spotipy.util.Retry.increment",
    "سبوتيباي_وتيل_برومبت_فور_وسير_توكين": "spotipy.util.prompt_for_user_token",
    "سبوتيباي_وتيل_جلب_هوست_بورت": "spotipy.util.get_host_port",
    "سبوتيباي_وتيل_نورماليز_سكوب": "spotipy.util.normalize_scope",
    "سبوتيباي_وث_2_بدء_لوكال_هتب_سيرفير": "spotipy.oauth2.start_local_http_server",
    "سبوتيباي_وث_2_ريكويست_هاندلير": "spotipy.oauth2.RequestHandler",
    "سبوتيباي_وث_2_ريكويست_هاندلير_دو_GET": "spotipy.oauth2.RequestHandler.do_GET",
    "سبوتيباي_وث_2_ريكويست_هاندلير_سجل_ميساج": "spotipy.oauth2.RequestHandler.log_message",
    "سبوتيباي_وث_2_سبوتيفي_O_اوث": "spotipy.oauth2.SpotifyOAuth",
    "سبوتيباي_وث_2_سبوتيفي_O_اوث_بارس_اوث_ريسبونس_ورل": "spotipy.oauth2.SpotifyOAuth.parse_auth_response_url",
    "سبوتيباي_وث_2_سبوتيفي_O_اوث_بارس_ريسبونس_كود": "spotipy.oauth2.SpotifyOAuth.parse_response_code",
    "سبوتيباي_وث_2_سبوتيفي_O_اوث_جلب_اكسيس_توكين": "spotipy.oauth2.SpotifyOAuth.get_access_token",
    "سبوتيباي_وث_2_سبوتيفي_O_اوث_جلب_اوث_ريسبونس": "spotipy.oauth2.SpotifyOAuth.get_auth_response",
    "سبوتيباي_وث_2_سبوتيفي_O_اوث_جلب_اوثوريز_ورل": "spotipy.oauth2.SpotifyOAuth.get_authorize_url",
    "سبوتيباي_وث_2_سبوتيفي_O_اوث_جلب_اوثوريزاتيون_كود": "spotipy.oauth2.SpotifyOAuth.get_authorization_code",
    "سبوتيباي_وث_2_سبوتيفي_O_اوث_جلب_مخزّن_توكين": "spotipy.oauth2.SpotifyOAuth.get_cached_token",
    "سبوتيباي_وث_2_سبوتيفي_O_اوث_ريفريش_اكسيس_توكين": "spotipy.oauth2.SpotifyOAuth.refresh_access_token",
    "سبوتيباي_وث_2_سبوتيفي_O_اوث_فاليدات_توكين": "spotipy.oauth2.SpotifyOAuth.validate_token",
    "سبوتيباي_وث_2_سبوتيفي_PKCE": "spotipy.oauth2.SpotifyPKCE",
    "سبوتيباي_وث_2_سبوتيفي_PKCE_بارس_اوث_ريسبونس_ورل": "spotipy.oauth2.SpotifyPKCE.parse_auth_response_url",
    "سبوتيباي_وث_2_سبوتيفي_PKCE_بارس_ريسبونس_كود": "spotipy.oauth2.SpotifyPKCE.parse_response_code",
    "سبوتيباي_وث_2_سبوتيفي_PKCE_جلب_اكسيس_توكين": "spotipy.oauth2.SpotifyPKCE.get_access_token",
    "سبوتيباي_وث_2_سبوتيفي_PKCE_جلب_اوثوريز_ورل": "spotipy.oauth2.SpotifyPKCE.get_authorize_url",
    "سبوتيباي_وث_2_سبوتيفي_PKCE_جلب_اوثوريزاتيون_كود": "spotipy.oauth2.SpotifyPKCE.get_authorization_code",
    "سبوتيباي_وث_2_سبوتيفي_PKCE_جلب_بك_هاندشاك_باراميتيرس": "spotipy.oauth2.SpotifyPKCE.get_pkce_handshake_parameters",
    "سبوتيباي_وث_2_سبوتيفي_PKCE_جلب_مخزّن_توكين": "spotipy.oauth2.SpotifyPKCE.get_cached_token",
    "سبوتيباي_وث_2_سبوتيفي_PKCE_ريفريش_اكسيس_توكين": "spotipy.oauth2.SpotifyPKCE.refresh_access_token",
    "سبوتيباي_وث_2_سبوتيفي_PKCE_فاليدات_توكين": "spotipy.oauth2.SpotifyPKCE.validate_token",
    "سبوتيباي_وث_2_سبوتيفي_اوث_أساس": "spotipy.oauth2.SpotifyAuthBase",
    "سبوتيباي_وث_2_سبوتيفي_اوث_أساس_يس_توكين_منتهي": "spotipy.oauth2.SpotifyAuthBase.is_token_expired",
    "سبوتيباي_وث_2_سبوتيفي_كلينت_كريدينتيالس": "spotipy.oauth2.SpotifyClientCredentials",
    "سبوتيباي_وث_2_سبوتيفي_كلينت_كريدينتيالس_جلب_اكسيس_توكين": "spotipy.oauth2.SpotifyClientCredentials.get_access_token",
    "سبوتيباي_وث_2_سبوتيفي_يمبليسيت_جرانت": "spotipy.oauth2.SpotifyImplicitGrant",
    "سبوتيباي_وث_2_سبوتيفي_يمبليسيت_جرانت_بارس_اوث_ريسبونس_ورل": "spotipy.oauth2.SpotifyImplicitGrant.parse_auth_response_url",
    "سبوتيباي_وث_2_سبوتيفي_يمبليسيت_جرانت_بارس_ريسبونس_توكين": "spotipy.oauth2.SpotifyImplicitGrant.parse_response_token",
    "سبوتيباي_وث_2_سبوتيفي_يمبليسيت_جرانت_جلب_اكسيس_توكين": "spotipy.oauth2.SpotifyImplicitGrant.get_access_token",
    "سبوتيباي_وث_2_سبوتيفي_يمبليسيت_جرانت_جلب_اوث_ريسبونس": "spotipy.oauth2.SpotifyImplicitGrant.get_auth_response",
    "سبوتيباي_وث_2_سبوتيفي_يمبليسيت_جرانت_جلب_اوثوريز_ورل": "spotipy.oauth2.SpotifyImplicitGrant.get_authorize_url",
    "سبوتيباي_وث_2_سبوتيفي_يمبليسيت_جرانت_جلب_مخزّن_توكين": "spotipy.oauth2.SpotifyImplicitGrant.get_cached_token",
    "سبوتيباي_وث_2_سبوتيفي_يمبليسيت_جرانت_فاليدات_توكين": "spotipy.oauth2.SpotifyImplicitGrant.validate_token",
    "سبوتيباي_يكسيبتيونس_سبوتيفي_أساس_استثناء": "spotipy.exceptions.SpotifyBaseException",
    "سبوتيباي_يكسيبتيونس_سبوتيفي_استثناء": "spotipy.exceptions.SpotifyException",
    "سبوتيباي_يكسيبتيونس_سبوتيفي_حالة_خطأ": "spotipy.exceptions.SpotifyStateError",
    "سبوتيباي_يكسيبتيونس_سبوتيفي_وث_خطأ": "spotipy.exceptions.SpotifyOauthError",
}

SPOTIPY_CONSTS = {
    "سبوتيباي_وث_2_سبوتيفي_O_اوث_OAUTH_TOKEN_URL": "spotipy.oauth2.SpotifyOAuth.OAUTH_TOKEN_URL",
    "سبوتيباي_وث_2_سبوتيفي_O_اوث_OAUTH_اوثوريز_URL": "spotipy.oauth2.SpotifyOAuth.OAUTH_AUTHORIZE_URL",
    "سبوتيباي_وث_2_سبوتيفي_PKCE_OAUTH_TOKEN_URL": "spotipy.oauth2.SpotifyPKCE.OAUTH_TOKEN_URL",
    "سبوتيباي_وث_2_سبوتيفي_PKCE_OAUTH_اوثوريز_URL": "spotipy.oauth2.SpotifyPKCE.OAUTH_AUTHORIZE_URL",
    "سبوتيباي_وث_2_سبوتيفي_كلينت_كريدينتيالس_OAUTH_TOKEN_URL": "spotipy.oauth2.SpotifyClientCredentials.OAUTH_TOKEN_URL",
    "سبوتيباي_وث_2_سبوتيفي_يمبليسيت_جرانت_OAUTH_اوثوريز_URL": "spotipy.oauth2.SpotifyImplicitGrant.OAUTH_AUTHORIZE_URL",
}

IMPORT_MODULES = ['spotipy', 'spotipy.cache_handler', 'spotipy.client', 'spotipy.exceptions', 'spotipy.oauth2', 'spotipy.util']
IMPORT_CHECK = r"(?<![\w.])(?:spotipy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPOTIPY_HELP = [
    "# spotipy - واجهة سبوتيفاي",
]

_SPOTIPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spotipy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPOTIPY_CONSTS:
        return SPOTIPY_CONSTS[word]
    if word in SPOTIPY_FUNCS:
        return SPOTIPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPOTIPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPOTIPY_TOKEN.sub(_spotipy_replace, text)

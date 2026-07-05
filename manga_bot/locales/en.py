"""
en.py — English language texts
"""

# ==============================
# START / GENERAL
# ==============================

WELCOME = """👋 Welcome, <b>{name}</b>!

📚 Here you can read the best <b>manga</b> and watch <b>anime</b> in your language.

Choose an option below 👇"""

WELCOME_BACK = """👋 Welcome back, <b>{name}</b>!

Choose an option below 👇"""

CHOOSE_LANGUAGE = """🌐 Choose your language / Tilni tanlang / Выберите язык:"""

LANGUAGE_CHANGED = """✅ Language changed!

The bot will now communicate with you in <b>English</b> 🇬🇧"""

BLOCKED = """⛔ You have been blocked from the bot.

To appeal: @MangaAdmin_username"""

SUBSCRIPTION_REQUIRED = """📢 Please subscribe to the following channels to use the bot:"""
SUBSCRIPTION_CHECK = """⏳ Checking..."""
SUBSCRIPTION_SUCCESS = """✅ Thank you! You have subscribed to all channels.\n\nWelcome to the bot! 🎉"""
SUBSCRIPTION_FAILED = """❌ You haven't subscribed to all channels yet.\n\nPlease subscribe and check again."""

MAIN_MENU = """🏠 Main menu\n\nWhat would you like to do?"""

BTN_MANGA = "📚 Manga"
BTN_ANIME = "🎌 Anime"
BTN_TOP = "🔥 TOP"
BTN_ONGOING = "⏳ Ongoing"
BTN_CONTINUE = "🔄 Continue"
BTN_SEARCH = "🔍 Search"
BTN_FAVORITES = "❤️ Favorites"
BTN_HISTORY = "📖 History"
BTN_NOTIFICATIONS = "🔔 Notifications"
BTN_PROFILE = "👤 Profile"
BTN_LANGUAGE = "🌐 Language"
BTN_PREMIUM = "💎 Premium"
BTN_SKIP = "⏭ Skip"
BTN_BACK = "🔙 Back"
BTN_MAIN_MENU = "🏠 Main menu"
BTN_FEEDBACK = "📩 Report a problem"
BTN_CANCEL = "❌ Cancel"
BTN_CONFIRM = "✅ Confirm"
BTN_YES = "✅ Yes"
BTN_NO = "❌ No"
BTN_PREV = "◀️ Previous"
BTN_NEXT = "Next ▶️"
BTN_CLOSE = "🚫 Close"

MANGA_LIST = """📚 <b>All Manga</b> ({total} total)\n\nPage: {page}/{total_pages}"""
MANGA_LIST_EMPTY = """📚 No manga yet.\n\nComing soon! 🔜"""
MANGA_DETAIL = """📖 <b>{title}</b>\n\n{cover}📝 <b>Description:</b> {description}\n🎭 <b>Genre:</b> {genres}\n📊 <b>Status:</b> {status}\n⭐ <b>Rating:</b> {rating}/5 ({rating_count} ratings)\n📚 <b>Chapters:</b> {chapters_count}\n👁 <b>Views:</b> {views}\n🕐 <b>Updated:</b> {updated_at}"""
MANGA_CHAPTERS = """📑 <b>{title}</b> — Chapter list\n\nPage: {page}/{total_pages} | Total: {total} chapters"""
MANGA_CHAPTERS_EMPTY = """📑 No chapters yet.\n\nCheck back soon! 🔜"""
MANGA_FAVORITE_ADDED = "❤️ Added to favorites!"
MANGA_FAVORITE_REMOVED = "💔 Removed from favorites!"
MANGA_WATCH_ADDED = "🔔 You will receive notifications for new chapters!"
MANGA_WATCH_REMOVED = "🔕 Notifications disabled!"

CHAPTER_SENT = """📖 <b>{manga_title}</b>\n📄 Chapter {number}\n❤️ Likes: {likes}"""
NO_PREV_CHAPTER = "◀️ This is the first chapter!"
NO_NEXT_CHAPTER = "▶️ No new chapters yet!"
ENTER_CHAPTER_NUMBER = "Enter chapter number (1 — {max}):"
CHAPTER_NUMBER_INVALID = "❌ Invalid number. Enter a number between 1 and {max}."

ANIME_LIST = """🎌 <b>All Anime</b> ({total} total)\n\nPage: {page}/{total_pages}"""
ANIME_LIST_EMPTY = """🎌 No anime yet.\n\nComing soon! 🔜"""
ANIME_DETAIL = """🎌 <b>{title}</b>\n\n{cover}📝 <b>Description:</b> {description}\n🎭 <b>Genre:</b> {genres}\n📊 <b>Status:</b> {status}\n⭐ <b>Rating:</b> {rating}/5 ({rating_count} ratings)\n🎬 <b>Episodes:</b> {episodes_count}\n👁 <b>Views:</b> {views}\n🕐 <b>Updated:</b> {updated_at}"""
ANIME_EPISODES_EMPTY = "🎬 No episodes yet."
ANIME_FAVORITE_ADDED = "❤️ Added to favorites!"
ANIME_FAVORITE_REMOVED = "💔 Removed from favorites!"
ANIME_WATCH_ADDED = "🔔 You will receive notifications for new episodes!"
ANIME_WATCH_REMOVED = "🔕 Notifications disabled!"

EPISODE_SENT = """🎬 <b>{anime_title}</b>\n📺 Episode {number}\n❤️ Likes: {likes}"""
NO_PREV_EPISODE = "◀️ This is the first episode!"
NO_NEXT_EPISODE = "▶️ No new episodes yet!"

SEARCH_START = """🔍 <b>Search</b>\n\nEnter the manga or anime title (minimum {min} characters):"""
SEARCH_RESULTS = """🔍 <b>Search: "{query}"</b>\n\nFound: {total} results"""
SEARCH_EMPTY = """🔍 Nothing found for "<b>{query}</b>".\n\nTry different keywords."""
SEARCH_TOO_SHORT = """⚠️ Query is too short.\n\nEnter at least {min_length} characters."""

FAVORITES_EMPTY = """❤️ <b>Favorites</b>\n\nYou haven't added anything to favorites yet.\n\nBrowse manga and anime and add them! 📚"""
FAVORITES_LIST = """❤️ <b>Favorites</b> ({total} total)\n\nPage: {page}/{total_pages}"""

HISTORY_EMPTY = """📖 <b>History</b>\n\nYou haven't read anything yet.\n\nStart reading manga or watching anime! 📚"""
HISTORY_LIST = """📖 <b>History</b> ({total} total)\n\nPage: {page}/{total_pages}"""

PROFILE = """👤 <b>My Profile</b>

👤 <b>Name:</b> {name}
🆔 <b>ID:</b> <code>{user_id}</code>
📅 <b>Registered:</b> {created_at}
🌐 <b>Language:</b> {language}

💎 <b>Premium status:</b>
{premium_status}

📊 <b>My Statistics:</b>
📖 Manga read: <b>{manga_count}</b>
🎌 Anime watched: <b>{anime_count}</b>
📄 Chapters read: <b>{chapters_read}</b>
🎬 Episodes watched: <b>{episodes_watched}</b>
❤️ Favorites: <b>{favorites}</b>
🔔 Watches: <b>{notifications}</b>
⭐ Ratings given: <b>{ratings}</b>
💬 Comments written: <b>{comments}</b>
🎁 Referrals: <b>{referrals}</b>"""
PREMIUM_STATUS_ACTIVE = "✅ Active until {date} ({days} days left)"
PREMIUM_STATUS_INACTIVE = "❌ Not active"

PREMIUM_INFO = """💎 <b>Premium Subscription</b>\n\n🚀 Premium benefits:\n• New chapters <b>{hours} hours</b> before everyone else\n• Access to all premium content\n• No mandatory subscriptions\n\n💰 <b>Prices:</b>\n• 1 month — {price_1m} UZS\n• 3 months — {price_3m} UZS\n• 1 year — {price_1y} UZS"""
PREMIUM_ACTIVE_INFO = """💎 <b>Your Premium is Active!</b>\n\n📅 Start: {start_date}\n⏰ Expires: {end_date}\n⏳ Days remaining: {days}"""
PREMIUM_CHOOSE_PLAN = "💎 Choose a subscription plan:"
PREMIUM_CHOOSE_PAYMENT = "💳 Choose a payment method:"
PREMIUM_PAYMENT_STARS = """⭐ <b>Payment via Telegram Stars</b>\n\nAmount: <b>{amount} Stars</b>\n\nClick the button below to pay:"""
PREMIUM_MANUAL_INSTRUCTIONS = """💳 <b>Manual Payment</b>\n\nAmount: <b>{amount} UZS</b>\nCard: <code>{card}</code>\n\nAfter payment, send a screenshot with the comment:\n<code>{comment}</code>"""
PREMIUM_ACTIVATED = """🎉 <b>Congratulations!</b>

💎 Premium has been activated!

📅 Start: <b>{start}</b>
📅 End: <b>{end}</b>

✅ Now you can:
— Skip the mandatory subscription
— See new content {hours} hours early
— Access exclusive content"""
PREMIUM_ALREADY_ACTIVE = "💎 You already have an active Premium!"
PREMIUM_EXTENDED = "✅ Premium extended! New expiry: {date}"
PREMIUM_PROMO_ENTER = "🎁 Enter your promo code:"
PREMIUM_PROMO_SUCCESS = "🎉 Promo code applied! +{days} days of Premium"
PREMIUM_PROMO_INVALID = "❌ Invalid or expired promo code."
PREMIUM_PROMO_USED = "❌ You have already used this promo code."

REFERRAL_INFO = """👥 <b>Referral Program</b>\n\n🔗 Your link:\n{link}\n\n👥 Friends invited: {count}\n🎁 Bonus: {bonus} days of Premium per person\n\nShare the link and get Premium for free!"""

NOTIFICATIONS_EMPTY = "🔔 No new notifications."
NOTIFICATIONS_LIST = "🔔 <b>Notifications</b> ({total} total)\n\nPage: {page}/{total_pages}"

TOP_LIST = "🔥 <b>TOP {type}</b>\n\nPage: {page}/{total_pages}"
ONGOING_LIST = "⏳ <b>Ongoing {type}</b> ({total} total)\n\nPage: {page}/{total_pages}"
ONGOING_EMPTY = "⏳ No ongoing content yet."
RANDOM_RESULT = "🎲 Random selection for you!"

COMMENTS_LIST = "💬 <b>Comments</b> ({total} total)\n\nPage: {page}/{total_pages}"
COMMENTS_EMPTY = "💬 No comments yet. Be the first!"
COMMENT_ADD_PROMPT = "✏️ Write your comment ({min}–{max} characters):"
COMMENT_TOO_SHORT = "❌ Comment is too short. Minimum {min} characters."
COMMENT_TOO_LONG = "❌ Comment is too long. Maximum {max} characters."
COMMENT_ADDED = "✅ Comment added!"
COMMENT_DELETED = "🗑 Comment deleted."

RATE_TITLE = "⭐ Rate <b>{title}</b>:"
RATE_SUCCESS = "✅ Thank you! You rated it {score}/5 ⭐"

MAINTENANCE_USER_MSG = "🔧 The bot is under maintenance. Please try again later."

ERROR_NOT_FOUND = "❌ Not found."
ERROR_PERMISSION_DENIED = "⛔ You don't have permission!"
ERROR_PREMIUM_REQUIRED = "💎 This content is for Premium subscribers only!\n\nGet Premium to access all content."
CONTENT_NOT_AVAILABLE_YET = "⏳ This content will be available in {hours} hours.\n\nGet Premium to access it right now!"

BTN_READ = "📖 Read"
BTN_CHAPTERS = "📑 Chapters"
BTN_RATE = "⭐ Rate"
BTN_FAVORITE = "❤️ Add to favorites"
BTN_UNFAVORITE = "💔 Remove from favorites"
BTN_WATCH = "🔔 Subscribe"
BTN_UNWATCH = "🔕 Unsubscribe"
BTN_COMMENTS = "💬 Comments ({count})"
BTN_LIKE = "❤️ {count}"
BTN_DISLIKE = "👎"
BTN_PREV_CHAPTER = "◀️"
BTN_NEXT_CHAPTER = "▶️"
BTN_BACK_TO_MANGA = "🔙 Back to manga"
BTN_BACK_TO_ANIME = "🔙 Back to anime"
BTN_SEARCH_AGAIN = "🔍 Search again"
BTN_GET_PREMIUM = "💎 Get Premium"
BTN_ENTER_PROMO = "🎁 Enter promo code"
BTN_PREMIUM_1M = "1️⃣ 1 month — {price} UZS"
BTN_PREMIUM_3M = "3️⃣ 3 months — {price} UZS"
BTN_PREMIUM_1Y = "1️⃣2️⃣ 1 year — {price} UZS"
BTN_PREMIUM_EXTEND = "🔄 Extend"
BTN_PAY_STARS = "⭐ Telegram Stars ({stars} ⭐)"
BTN_PAY_CLICK = "💳 Pay via Click"
BTN_PAY_PAYME = "💳 Pay via Payme"
BTN_PAY_MANUAL = "💵 Manual payment"
BTN_CHECK_PAYMENT = "✅ I've paid"
BTN_REFERRAL_LINK = "🔗 My referral link"
BTN_POST_NOW = "📢 Post now"
BTN_POST_NO = "⏭ Skip"
BTN_18PLUS_YES = "🔞 Yes, 18+"
BTN_18PLUS_NO = "✅ No, all ages"
BTN_PREMIUM_YES = "✅ Yes, premium"
BTN_PREMIUM_NO = "❌ No, free"

# ==============================
# ADMIN PANEL
# ==============================

ADMIN_WELCOME = """👑 <b>Admin Panel</b>

Level: <b>{level}</b>
Admin: <b>{name}</b>
Date: {date} {time}

📊 <b>Statistics:</b>
👥 Total users: <b>{total_users}</b>
💎 Premium users: <b>{premium_users}</b>
📚 Manga: <b>{manga_count}</b>
🎌 Anime: <b>{anime_count}</b>
🆕 New today: <b>{today_users}</b>"""

USERS_MENU = """👥 <b>User Management</b>\n\nTotal: <b>{total}</b>\nPremium: <b>{premium}</b>\nBlocked: <b>{blocked}</b>"""
USER_NOT_FOUND = "❌ User not found."
USER_INFO = """👤 <b>User Info</b>\n\n🆔 ID: <code>{user_id}</code>\n👤 Name: {name}\n🔗 Username: {username}\n🌐 Language: {language}\n💎 Premium: {premium}\n📅 Registered: {created_at}\n⚠️ Warnings: {warns}/{max_warns}\n🚫 Blocked: {is_blocked}"""
USER_PREMIUM_GIVEN = "✅ Premium granted to {name} for {days} days!"
USER_PREMIUM_REMOVED = "❌ Premium removed from {name}!"
USER_WARNED = "⚠️ User has been warned! ({warns}/{max})"
USER_BLOCKED = "🚫 {name} has been blocked!"
USER_UNBLOCKED = "✅ {name} has been unblocked!"
BROADCAST_MENU = "📢 <b>Broadcast</b>\n\nTotal users: {total}\nPremium: {premium}\nActive today: {today}"
BROADCAST_SENT = "✅ Message sent to {count} users!"
BROADCAST_CONFIRM = "📢 Send to <b>{count}</b> users?\n\nMessage:\n{text}"

ADD_MANGA_TITLE = "📖 Enter manga title:"
ADD_MANGA_DESC = "📝 Enter manga description:"
ADD_MANGA_GENRES = "🎭 Select genres (you can choose multiple):\n\nSelected: {selected}"
ADD_MANGA_STATUS = "📊 Select status:"
ADD_MANGA_PREMIUM = "💎 Is this premium content?"
ADD_MANGA_18PLUS = "🔞 Is this 18+ content?"
ADD_MANGA_COVER = "🖼 Send cover image or skip:"
ADD_MANGA_SUCCESS = "✅ Manga <b>{title}</b> successfully added!"
ADD_CHAPTER_MANGA = "📖 Enter manga title to add a chapter to:"
ADD_CHAPTER_NUMBER = "📄 Enter chapter number:"
ADD_CHAPTER_TITLE = "📝 Enter chapter title (or skip):"
ADD_CHAPTER_FILE = "📎 Send the chapter file (PDF):"
ADD_CHAPTER_SUCCESS = "✅ Chapter {number} successfully added!"
ADD_ANIME_TITLE = "🎌 Enter anime title:"
ADD_ANIME_DESC = "📝 Enter anime description:"
ADD_ANIME_GENRES = "🎭 Select genres:\n\nSelected: {selected}"
ADD_EPISODE_ANIME = "🎬 Enter anime title to add an episode to:"
ADD_EPISODE_NUMBER = "📺 Enter episode number:"
ADD_EPISODE_TITLE = "📝 Enter episode title (or skip):"
ADD_EPISODE_FILE = "🎬 Send the episode file (video):"
ADD_EPISODE_SUCCESS = "✅ Episode {number} successfully added!"
ADD_GENRE_CUSTOM_PROMPT = "✏️ Enter the genre name:"
ADD_GENRE_CUSTOM_SUCCESS = "✅ Genre «{genre}» added!"

BTN_ADMIN_CONTENT = "📚 Content"
BTN_ADMIN_USERS = "👥 Users"
BTN_ADMIN_PREMIUM = "💎 Premium"
BTN_ADMIN_BROADCAST = "📢 Broadcast"
BTN_ADMIN_STATS = "📊 Statistics"
BTN_ADMIN_CHANNELS = "📢 Channels"
BTN_ADMIN_SETTINGS = "⚙️ Settings"
BTN_ADMIN_BACKUP = "💾 Backup"
BTN_ADMIN_LOGS = "📋 Logs"
BTN_ADMIN_ADMINS = "👑 Admins"
BTN_ADMIN_MANGA = "📚 Manga"
BTN_ADMIN_ANIME = "🎌 Anime"
BTN_ADD_MANGA = "➕ Add new manga"
BTN_EDIT_MANGA = "📝 Edit manga"
BTN_DELETE_MANGA = "🗑 Delete manga"
BTN_ADD_CHAPTER = "📄 Add chapter"
BTN_EDIT_CHAPTER = "📝 Edit chapter"
BTN_DELETE_CHAPTER = "🗑 Delete chapter"
BTN_ALL_MANGA_LIST = "📋 All manga"
BTN_ADD_ANIME = "➕ Add new anime"
BTN_ADD_EPISODE = "🎬 Add episode"
BTN_DELETE_ANIME = "🗑 Delete anime"
BTN_DELETE_EPISODE = "🗑 Delete episode"
BTN_ALL_ANIME_LIST = "📋 All anime"
BTN_ALL_USERS = "📋 All users"
BTN_PREMIUM_USERS = "💎 Premium users"
BTN_BLOCKED_USERS = "🚫 Blocked"
BTN_NEW_TODAY = "🆕 New today"
BTN_SEARCH_USER = "🔍 Find user"
BTN_ADD_CUSTOM_GENRE = "✏️ Add custom genre"

COMMAND_START = "Start the bot"
COMMAND_HELP = "Help and guide"
COMMAND_PREMIUM = "Premium info"
COMMAND_REF = "My referral link"
COMMAND_SEARCH = "Search manga or anime"
COMMAND_CONTINUE = "Continue from last"
COMMAND_FAVORITES = "Favorites list"
COMMAND_HISTORY = "Reading history"
COMMAND_PROFILE = "My profile"
COMMAND_LANGUAGE = "Change language"
COMMAND_TOP = "TOP manga and anime"
COMMAND_RANDOM = "Random manga or anime"
COMMAND_NEW = "Newly added content"
COMMAND_ONGOING = "Ongoing content"
COMMAND_GENRES = "Filter by genre"
COMMAND_SETTINGS = "Settings"
COMMAND_ADMIN = "Admin panel"
COMMAND_STATS = "Statistics"
COMMAND_BROADCAST = "Send broadcast"
COMMAND_BACKUP = "Create backup"
COMMAND_LOGS = "View logs"

# ==============================
# FEEDBACK
# ==============================

FEEDBACK_PROMPT = """📩 <b>Report a Problem</b>

What's not working? Please describe in detail:

<b>Example:</b>
Manga: One Piece, chapter 3 — file won't load

Or write the anime name, episode number and the issue:"""

FEEDBACK_SENT = """✅ Your report has been sent to the admin!

They'll look into it soon."""
# ==============================
# QO'SHIMCHA TARJIMALAR (avtomatik to'ldirildi)
# ==============================

ADD_ADMIN_ID = "Enter the new admin's Telegram ID:"
ADD_CHAPTER_FILES = """📄 <b>{title}</b> — Add Chapter

Send the PDF files:
(up to {max} at a time)

⚠️ If the filename contains a number, the bot detects it automatically.
If not, the bot will ask."""
ADD_MANGA_CONFIRM = """✅ <b>Manga info:</b>

📖 Title: <b>{title}</b>
🖼 Cover: {cover}
📝 Description: {description}
🎭 Genre: {genres}
📊 Status: {status}
💎 Premium: {is_premium}
🔞 18+: {is_18plus}

Save it?"""
ADMINS_MENU = """👑 <b>Admin Management</b>

👑 President Admin: You
🔑 Head Admins: <b>{head_count}</b>
🔧 Worker Admins: <b>{worker_count}</b>"""
ADMIN_ADDED = "✅ {name} has been added to the admin list! ({level})"
ADMIN_NOT_FOUND = "❌ No user found with this ID!"
ADMIN_REMOVED = "✅ Admin removed!"
ANIME_ADDED = "✅ Anime added successfully!"
ANIME_DELETED = "🗑 Anime deleted!"
ANIME_EPISODES = """🎬 <b>{title}</b> — Episode List

Total: {total} episodes
Page: {page}/{total_pages}"""
BACKUP_FAILED = "❌ An error occurred while creating the backup!"
BACKUP_IN_PROGRESS = "⏳ Creating backup...\n(this may take a moment)"
BACKUP_MENU = """🗄️ <b>Backup Management</b>

Last backup:
📅 {last_date}
✅ {last_status}"""
BACKUP_SELECT_TYPE = "💾 <b>Select backup type:</b>"
BACKUP_SUCCESS = """✅ <b>Backup created successfully!</b>

📦 {filename}
📊 Size: {size}
📅 Date: {date}"""
BOT_SETTINGS_MENU = "⚙️ <b>Bot Settings</b>"
BROADCAST_DONE = """✅ <b>Broadcast sent!</b>

✅ Delivered: <b>{success}</b>
❌ Failed (blocked): <b>{failed}</b>
⏱ Time: <b>{time}</b>"""
BROADCAST_PREVIEW = """✅ <b>Message preview:</b>

{text}

📤 Will be sent to {count} users"""
BROADCAST_SENDING = "📤 Sending broadcast..."
BROADCAST_WRITE = "📣 Write the broadcast message:\n(text, photo, or video allowed)"
BTN_ADD_HEAD_ADMIN = "➕ Add Head Admin"
BTN_ADD_WORKER_ADMIN = "➕ Add Worker Admin"
BTN_ADMIN_LIST = "📋 Admin list"
BTN_ANIME_EPISODES = "🎬 View episodes"
BTN_ANIME_FAVORITE = "❤️ Add to favorites"
BTN_ANIME_RATE = "⭐ Rate"
BTN_ANIME_START_WATCH = "🎬 Start watching"
BTN_ANIME_UNFAVORITE = "💔 Remove from favorites"
BTN_ANIME_UNWATCH = "🔕 Stop watching"
BTN_ANIME_WATCH = "🔔 Watch"
BTN_BACKUP_CONTENT = "📖 Manga/anime only"
BTN_BACKUP_FULL = "📦 Full backup (everything)"
BTN_BACKUP_HISTORY = "📋 Backup history"
BTN_BACKUP_MANUAL = "💾 Manual backup"
BTN_BACKUP_RESTORE = "♻️ Restore from backup"
BTN_BACKUP_SETTINGS = "⚙️ Backup settings"
BTN_BACKUP_SETTINGS_ONLY = "⚙️ Settings only"
BTN_BACKUP_USERS = "👥 Users only"
BTN_BLOCK_USER = "🚫 Block"
BTN_BROADCAST_ALL = "👥 All users ({count})"
BTN_BROADCAST_EDIT = "✏️ Edit"
BTN_BROADCAST_ONE = "👤 One user"
BTN_BROADCAST_PREMIUM = "💎 Premium only ({count})"
BTN_BROADCAST_SEND = "📤 Send"
BTN_BROADCAST_TODAY = "🆕 Joined today ({count})"
BTN_CHANGE_HEAD_ADMIN = "🔄 Change Head Admin"
BTN_CHANNEL_BOT = "🤖 Go to bot"
BTN_CHANNEL_READ = "📖 Read"
BTN_CHANNEL_WATCH = "🎬 Watch"
BTN_CHAPTER_COMMENT = "✍️ Write a comment"
BTN_CHAPTER_COMMENTS = "💬 Comments ({count})"
BTN_CHAPTER_DELETE = "🗑 Delete this chapter"
BTN_CHAPTER_LIKE = "❤️ {likes}"
BTN_CHAPTER_LIKED = "❤️ {likes} ✓"
BTN_CHAPTER_NEXT = "Next chapter ▶️"
BTN_CHAPTER_PREV = "◀️ Previous chapter"
BTN_COMMENT_DELETE = "🗑 Delete"
BTN_COMMENT_DISLIKE = "👎 {count}"
BTN_COMMENT_LIKE = "👍 {count}"
BTN_COMMENT_REPORT = "🚩 Report"
BTN_CONTINUE_FROM_LAST = "▶️ Continue from {item_type} {number}"
BTN_CONTINUE_LIST = "📑 Go to list"
BTN_EPISODE_COMMENT = "✍️ Write a comment"
BTN_EPISODE_COMMENTS = "💬 Comments ({count})"
BTN_EPISODE_DELETE = "🗑 Delete this episode"
BTN_EPISODE_LIKE = "❤️ {likes}"
BTN_EPISODE_LIKED = "❤️ {likes} ✓"
BTN_EPISODE_NEXT = "Next episode ▶️"
BTN_EPISODE_PREV = "◀️ Previous episode"
BTN_EXPORT_EXCEL = "📥 Download Excel"
BTN_FAV_ALL = "🔀 All"
BTN_FAV_ANIME = "🎌 Anime"
BTN_FAV_CLEAR = "🗑 Clear all"
BTN_FAV_MANGA = "📚 Manga"
BTN_FROM_BEGINNING = "▶️ From the start (chapter 1)"
BTN_FROM_LAST = "🔄 From last chapter ({number})"
BTN_GIVE_PREMIUM = "💎 Give premium"
BTN_HISTORY_CLEAR = "🗑 Clear history"
BTN_IS_SPOILER = "🔴 Mark as spoiler"
BTN_LOGS_ADMIN = "👑 Admin actions"
BTN_LOGS_ERRORS = "❌ Error log"
BTN_LOGS_EXPORT = "📥 Export"
BTN_LOGS_PREMIUM = "💎 Premium actions"
BTN_LOGS_SECURITY = "🚨 Security events"
BTN_LOGS_USERS = "👥 User actions"
BTN_MAKE_ADMIN = "👑 Make admin"
BTN_MANGA_CHAPTERS = "📑 View chapters"
BTN_MANGA_FAVORITE = "❤️ Add to favorites"
BTN_MANGA_RATE = "⭐ Rate"
BTN_MANGA_START_FROM = "▶️ Continue from chapter {number}"
BTN_MANGA_START_READ = "📖 Start reading"
BTN_MANGA_UNFAVORITE = "💔 Remove from favorites"
BTN_MANGA_UNWATCH = "🔕 Stop watching"
BTN_MANGA_WATCH = "🔔 Watch"
BTN_MANUAL_DAYS = "🔢 Custom"
BTN_MESSAGE_USER = "✉️ Send message"
BTN_NOTIFY_READ = "▶️ Read"
BTN_NOTIFY_UNWATCH = "🔕 Stop watching"
BTN_NOTIF_CLEAR = "🔕 Clear all"
BTN_NOTIF_CUSTOM = "🕐 Custom"
BTN_NOTIF_DAILY = "🕐 Once a day ({hour}:00)"
BTN_NOTIF_IMMEDIATE = "🕐 Notify immediately"
BTN_NOTIF_SETTINGS = "⚙️ Settings"
BTN_NOTIF_TOGGLE = "🔔 Toggle on/off"
BTN_NOT_SPOILER = "✅ Not a spoiler"
BTN_ONGOING_ANIME = "🎌 Ongoing Anime"
BTN_ONGOING_MANGA = "📚 Ongoing Manga"
BTN_PERIOD_ALL = "🗃 All time"
BTN_PERIOD_MONTH = "🗓 This month"
BTN_PERIOD_TODAY = "🗓 Today"
BTN_PERIOD_WEEK = "📅 This week"
BTN_POST_LATER = "⏰ Send later"
BTN_PROFILE_DELETE = "🚫 Delete account"
BTN_PROFILE_GET_PREMIUM = "💎 Get premium"
BTN_PROFILE_LANGUAGE = "🌐 Change language"
BTN_PROFILE_REFERRAL = "🎁 My referral link"
BTN_PROFILE_SETTINGS = "⚙️ Settings"
BTN_PROMO_CODE = "🎁 Have a promo code?"
BTN_RANDOM_AGAIN = "🎲 Another random"
BTN_RANDOM_ANIME = "🎌 Random Anime"
BTN_RANDOM_MANGA = "📚 Random Manga"
BTN_REFERRAL_COPY = "📋 Copy"
BTN_REFERRAL_SHARE = "📤 Share"
BTN_REMOVE_ADMIN = "🗑 Remove admin"
BTN_REMOVE_PREMIUM = "❌ Remove premium"
BTN_REPLACE = "🔄 Replace"
BTN_SELECT_NUMBER = "🔢 Choose chapter number"
BTN_SETTINGS_18PLUS = "🔞 18+ settings"
BTN_SETTINGS_CHANNELS = "📢 Channel settings"
BTN_SETTINGS_COMMENTS = "💬 Comment settings"
BTN_SETTINGS_GENERAL = "🤖 General settings"
BTN_SETTINGS_LANGUAGE = "🌐 Language settings"
BTN_SETTINGS_MAINTENANCE = "🔧 Maintenance mode"
BTN_SETTINGS_NOTIF = "🔔 Notification settings"
BTN_SETTINGS_PREMIUM = "💎 Premium settings"
BTN_SETTINGS_REFERRAL = "🎁 Referral settings"
BTN_SETTINGS_SEARCH = "🔍 Search settings"
BTN_SETTINGS_SECURITY = "🛡 Security settings"
BTN_SETTINGS_STATS = "📊 Statistics settings"
BTN_SKIP_FILE = "⏭ Skip"
BTN_STAR_1 = "⭐"
BTN_STAR_2 = "⭐⭐"
BTN_STAR_3 = "⭐⭐⭐"
BTN_STAR_4 = "⭐⭐⭐⭐"
BTN_STAR_5 = "⭐⭐⭐⭐⭐"
BTN_STATS_ALL = "📊 Overall"
BTN_STATS_MONTH = "🗓 This month"
BTN_STATS_TODAY = "📆 Today"
BTN_STATS_WEEK = "📅 This week"
BTN_TOP_ANIME = "🎌 TOP Anime"
BTN_TOP_MANGA = "📚 TOP Manga"
BTN_UNBLOCK_USER = "✅ Unblock"
BTN_WARNED_USERS = "⚠️ Warned users"
BTN_WARN_USER = "⚠️ Give warning"
BTN_WATCH_ALL = "🔔 Watch all"
CHANGE_HEAD_CONFIRM = """⚠️ <b>FINAL WARNING!</b>

New Head Admin:
👤 <b>{name}</b>
🆔 <code>{user_id}</code>

Confirm?
This action cannot be undone!"""
CHANGE_HEAD_WARNING = """⚠️ <b>ATTENTION!</b>

This is a very important action!
Are you sure you want to change the head admin?

Enter the new head admin's Telegram ID:"""
CHANNEL_POST_ANIME = """🎌 <b>New episode is out!</b>

🎌 <b>{title}</b>
🎬 <b>Episode {number}</b>

📊 Status: {status}
🎬 Total episodes: {total}

💎 Premium: Watch now!
⏰ Regular: in {hours} hours"""
CHANNEL_POST_MANGA = """📖 <b>New chapter is out!</b>

🎌 <b>{title}</b>
📄 <b>Chapter {number}</b>

📊 Status: {status}
📚 Total chapters: {total}

💎 Premium: Read now!
⏰ Regular: in {hours} hours"""
CHAPTERS_CONFIRM = """✅ <b>All chapters confirmed:</b>

{chapter_list}

📢 Post to channels?"""
EPISODES_CONFIRM = """✅ <b>All episodes confirmed:</b>

{episode_list}

📢 Post to channels?"""
CHAPTERS_SAVED = """✅ <b>{count}</b> chapters saved!

📖 {manga_title}"""
CHAPTER_ASK_NUMBER = """📄 <b>{filename}</b>

Which chapter number is this file?
Enter the number:"""
EPISODE_ASK_NUMBER = """📄 <b>{filename}</b>

Which episode number is this file?
Enter the number:"""
CHAPTER_DELETED = "🗑 Chapter deleted!"
CHAPTER_DETAIL = """📖 <b>{manga_title}</b>
📄 <b>Chapter {number}</b>{title_part}

📥 Loading chapter..."""
CHAPTER_FILES_RECEIVED = """📄 <b>{count}</b> files received!

✅ <b>Detected automatically:</b>
{auto_list}

{manual_section}"""
CHAPTER_MANUAL_SECTION = """❓ <b>Number not detected:</b>
{manual_list}"""
CHAPTER_NUMBER_EXISTS = """⚠️ Chapter {number} already exists!

Enter a different number or skip:"""
EPISODE_NUMBER_EXISTS = """⚠️ Episode {number} already exists!

Enter a different number or skip:"""
CLICK_PAYMENT = """💳 <b>Payment via Click</b>

💰 Amount: <b>{amount}</b> UZS

Transfer to:
📱 <b>Click:</b> <code>{number}</code>
💬 <b>Comment:</b> <code>PREMIUM_{user_id}</code>

After paying, send the receipt 👇"""
CLICK_RECEIPT_RECEIVED = """✅ Your receipt has been received!

⏳ The admin is reviewing it...
(usually 5-30 minutes)

You'll be notified once confirmed."""
COMMENT_ITEM = """👤 <b>{name}</b>
💬 {text}
👍 {likes}   👎 {dislikes}"""
COMMENT_SPOILER = "🔴 [SPOILER — Tap to view]"
COMMENT_SUCCESS = "✅ Your comment has been added!"
COMMENT_WRITE = """✍️ <b>Write a comment</b>

Write your comment:
(min {min} — max {max} characters)

⚠️ If it's a spoiler, mark it with <code>[SPOILER]</code>"""
CONTINUE_DETAIL = """🔄 <b>Continue</b>

📖 <b>{title}</b>
Last read: {item_type} {item_number}"""
CONTINUE_EMPTY = """📭 You haven't read anything yet.

Pick a manga or anime and start reading!"""
CONTINUE_ITEM = """🔄 <b>{title}</b>
📄 Last: {item_type} {number}
🕐 {updated_at}"""
CONTINUE_LIST = """🔄 <b>Your reading history</b>

Page: {page}/{total_pages}"""
ENTER_PREMIUM_DAYS = "How many days of premium? (enter a number):"
EPISODE_DELETED = "🗑 Episode deleted!"
EPISODE_DETAIL = """🎌 <b>{anime_title}</b>
🎬 <b>Episode {number}</b>{title_part}

📥 Loading episode..."""
ERROR_ALREADY_EXISTS = "❌ This already exists!"
ERROR_FILE_TOO_LARGE = "❌ File is too large!"
ERROR_FLOOD = "⏳ Please wait a moment..."
ERROR_GENERAL = "❌ An error occurred. Please try again."
ERROR_INVALID_INPUT = "❌ Invalid input."
FAVORITES_CLEARED = "🗑 All favorites removed!"
FAVORITES_CLEAR_CONFIRM = """⚠️ <b>Attention!</b>

All favorites will be removed.
Are you sure you want to clear them?"""
FAVORITE_ITEM = """{icon} <b>{title}</b>
⭐ {rating} | {item_type} {count} | {status}
{watch_status}"""
GIVE_PREMIUM_SELECT = """💎 <b>Give premium</b>

👤 {name}

Choose duration:"""
HEAD_ADMIN_CHANGED = """⚠️ <b>Head admin changed!</b>

Old: {old_name} (<code>{old_id}</code>)
New: {new_name} (<code>{new_id}</code>)

📅 {date}"""
HEAD_ADMIN_CHANGE_REQUEST = """⚠️ <b>Head admin change request!</b>

👤 {requester} wants to change the head admin.

New admin: {new_name} (<code>{new_id}</code>)

Confirm?"""
HELP_TEXT = """📚 <b>Manga uz Bot — Help</b>

<b>Main commands:</b>
/start — Start the bot
/search — Search
/top — TOP content
/continue — Continue reading
/favorites — Favorites
/history — History
/profile — Profile
/premium — Premium
/language — Language
/random — Random

<b>For questions and suggestions:</b>
@MangaAdmin_username"""
HISTORY_CLEARED = "🗑 Reading history cleared!"
HISTORY_CLEAR_CONFIRM = """⚠️ <b>Attention!</b>

Your entire reading history will be removed.
Are you sure you want to clear it?"""
LOGS_MENU = "📋 <b>System Logs</b>"
MAINTENANCE_OFF = "✅ Maintenance mode disabled!"
MAINTENANCE_ON = """🔧 <b>Maintenance mode enabled!</b>

Notify users about this?"""
MANGA_ADDED = """✅ Manga added successfully!

📖 <b>{title}</b>
📄 Chapters: 0"""
MANGA_DELETED = "🗑 Manga deleted!"
NEW_CHAPTER_NOTIFY = """🔔 <b>New chapter is out!</b>

📖 <b>{manga_title}</b>
📄 Chapter {number} is now available!

{premium_text}"""
NEW_EPISODE_NOTIFY = """🔔 <b>New episode is out!</b>

🎌 <b>{anime_title}</b>
🎬 Episode {number} is now available!

{premium_text}"""
NOTIFICATIONS_CLEARED = "🔕 All watches removed!"
NOTIFICATIONS_CLEAR_CONFIRM = """⚠️ <b>Attention!</b>

All your watches will be removed.
Are you sure you want to clear them?"""
NOTIFICATIONS_STATUS_OFF = "🔕 Off"
NOTIFICATIONS_STATUS_ON = "✅ On"
NOTIFY_NORMAL_TEXT = "⏰ <b>Regular:</b> unlocks in {hours} hours"
NOTIFY_PREMIUM_TEXT = "💎 <b>Premium:</b> Read now!"
NOTIF_HOUR_INVALID = "❌ Invalid hour! Enter a number from 0 to 23."
NOTIF_HOUR_SET = "✅ Notifications will arrive daily at {hour}:00!"
NOTIF_SETTINGS = """⚙️ <b>Notification Settings</b>

1. Status: {status}
2. Time: {time_setting}"""
NOTIF_SET_HOUR = """🕐 Set notification time:

Enter the hour (0-23):
Example: 20 (for 8:00 PM)"""
ONGOING_ANIME = """⏳ <b>Ongoing Anime</b> ({total})

Page: {page}/{total_pages}"""
ONGOING_CHOOSE = """⏳ <b>Ongoing</b>

What would you like to see?"""
ONGOING_MANGA = """⏳ <b>Ongoing Manga</b> ({total})

Page: {page}/{total_pages}"""
PAYME_PAYMENT = """💳 <b>Payment via Payme</b>

💰 Amount: <b>{amount}</b> UZS

Transfer to:
📱 <b>Payme:</b> <code>{number}</code>
💬 <b>Comment:</b> <code>PREMIUM_{user_id}</code>

After paying, send the receipt 👇"""
PERIOD_ALL = "All time"
PERIOD_MONTH = "This month"
PERIOD_TODAY = "Today"
PERIOD_WEEK = "This week"
PREMIUM_EXPIRED_NOTIFY = """😔 <b>Premium has expired!</b>

💎 Your premium subscription has ended.

To continue, use /premium"""
PREMIUM_EXPIRY_REMINDER = """⚠️ <b>Premium is about to expire!</b>

💎 Your premium expires in <b>{days} days</b>.
📅 Expiry date: <b>{date}</b>

To extend, use /premium"""
PREMIUM_GIVEN = "✅ {name} has been given {days} days of premium!"
PREMIUM_REJECTED = """❌ <b>Payment rejected.</b>

For inquiries: @MangaAdmin_username"""
PREMIUM_REMOVED = "✅ Premium removed from {name}!"
PREMIUM_SELECT_DURATION = """💎 <b>Premium</b>

Choose a duration:"""
PREMIUM_SELECT_PAYMENT = """💎 <b>Premium — {duration}</b>

💰 Amount: <b>{amount}</b> UZS

Choose a payment method:"""
PROFILE_DELETED = "✅ Your account has been deleted. Goodbye! 👋"
PROFILE_DELETE_CONFIRM = """⚠️ <b>Attention!</b>

If you delete your account:
❌ All favorites will be removed
❌ Reading history will be removed
❌ Premium will be removed
❌ Watches will be removed

Are you sure you want to delete it?"""
PROFILE_PREMIUM_ACTIVE = "✅ <b>Premium active</b>\n📅 Expires: <b>{date}</b> ({days} days left)"
PROFILE_PREMIUM_INACTIVE = "❌ No premium"
PROFILE_SETTINGS = "⚙️ <b>Settings</b>"
PROMO_ALREADY_USED = "❌ You've already used this promo code!"
PROMO_ENTER = "🎁 Enter your promo code:"
PROMO_EXPIRED = "❌ This promo code has expired!"
PROMO_LIMIT = "❌ This promo code has reached its limit!"
PROMO_NOT_FOUND = "❌ Invalid promo code!"
PROMO_SUCCESS = """🎉 <b>Promo code accepted!</b>

🎁 <b>{code}</b> — <b>{days}</b> days of free premium!

✅ Activated!
📅 Expires: <b>{end_date}</b>"""
RANDOM_ANIME = "🎲 <b>Random pick!</b>"
RANDOM_CHOOSE = """🎲 <b>Random</b>

What would you like to pick?"""
RANDOM_EMPTY = "😔 No content available yet."
RANDOM_MANGA = "🎲 <b>Random pick!</b>"
RATE_UPDATE = "✅ Your rating has been updated! ⭐ {score}/5"
REFERRAL_COPIED = "✅ Link copied!"
RESTORE_CONFIRM = """⚠️ <b>Attention!</b>

Restoring from backup will erase current data!
Are you sure you want to restore?"""
RESTORE_FAILED = "❌ An error occurred while restoring!"
RESTORE_SUCCESS = "✅ Data restored from backup!"
SEARCH_ANIME_SECTION = "\n🎌 <b>Anime:</b>"
SEARCH_MANGA_SECTION = "\n📚 <b>Manga:</b>"
SEARCH_PROMPT = """🔍 <b>Search</b>

Enter the manga or anime title:
(at least {min_length} characters)"""
SEARCH_USER_PROMPT = "🔍 Enter the user's ID, username, or name:"
SELECT_MANGA_FOR_CHAPTER = """📄 <b>Add chapter</b>

Which manga do you want to add a chapter to?"""
SELECT_START_CHAPTER = """📖 <b>{title}</b>

Where would you like to start?"""
STATS_PERIOD = """📊 <b>Statistics</b>

Choose a period:"""
STATS_REPORT = """📊 <b>Statistics — {period}</b>

👥 <b>Users:</b>
🆕 New: +<b>{new_users}</b>
👥 Total: <b>{total_users}</b>
🚫 Blocked: <b>{blocked}</b>
💎 Premium: <b>{premium}</b>

📖 <b>Content:</b>
👁 Reads: <b>{reads}</b>
🎬 Watches: <b>{watches}</b>
❤️ Likes: <b>{likes}</b>
💬 Comments: <b>{comments}</b>
⭐ Ratings: <b>{ratings}</b>

💰 <b>Revenue:</b>
⭐ Stars: <b>{stars}</b> ⭐
💳 Click: <b>{click}</b> UZS
💳 Payme: <b>{payme}</b> UZS
💰 Total: ~<b>{total_income}</b> UZS"""
TOP_ANIME = """🔥 <b>TOP Anime</b>

Period: {period}
Page: {page}/{total_pages}"""
TOP_CHOOSE = """🔥 <b>TOP</b>

What would you like to see?"""
TOP_EMPTY = "😔 No ratings data yet."
TOP_MANGA = """🔥 <b>TOP Manga</b>

Period: {period}
Page: {page}/{total_pages}"""
USER_DETAIL = """👤 <b>User Info</b>

👤 Name: <b>{name}</b>
🆔 ID: <code>{user_id}</code>
📱 Username: {username}
📅 Joined: <b>{created}</b>
🌐 Language: {language}
💎 Premium: {premium}
⚠️ Warnings: <b>{warns}/{max_warns}</b>
🚫 Blocked: {blocked}

📊 <b>Statistics:</b>
📖 Read: {manga_count} manga
🎌 Watched: {anime_count} anime
💬 Comments: {comments}"""
WATCH_ALL_SUCCESS = "🔔 Watch added to all ongoing manga/anime!"

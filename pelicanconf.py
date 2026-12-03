import locale
locale.setlocale(locale.LC_TIME, 'en_US.UTF-8')  # Set to English locale

DEFAULT_LANG = 'en'
AUTHOR = 'Ben Gras'
OUTPUT_PATH = 'docs/'
PATH = 'content'
THEME = "pelican-themes/papyrus"
SITEURL = 'https://www.shrike-systems.com'
SITENAME = 'Ben Gras'
TIMEZONE = 'CET'
DELETE_OUTPUT_DIRECTORY = True
FEED_ATOM = 'atom.xml'
FEED_RSS = 'rss.xml'
SUBTITLE = 'Ben Gras'
SUBTEXT = '''Security researcher: hardware and systems security —
microarchitecture, firmware, and operating systems.
More on the <a href="/pages/about-this-site.html">about page</a>.'''
COPYRIGHT = '© Ben Gras · Shrike Systems'
SOCIAL = (
    ('github', 'https://github.com/bengras'),
    ('linkedin', 'https://www.linkedin.com/in/bengras'),
)

# --- Landing page and metadata -------------------------------------------
# The site leads with the personal name (SITENAME). The consultancy name is
# shown next to it in the nav, smaller, and in the footer. Set to '' to hide.
BUSINESS_NAME = 'Shrike Systems'
# Plain-text version of SUBTEXT, used for <meta name="description"> and
# link previews (Open Graph) on pages that have no summary of their own.
SITE_DESCRIPTION = ('Security researcher: hardware and systems security — '
                    'microarchitecture, firmware, and operating systems.')
# Browser-tab and link-preview title of the home page.
SITE_TITLE = 'Ben Gras · Security researcher: hardware and systems security'
# Shown as a mailto: link on the home page. Set to '' to leave it off.
CONTACT_EMAIL = 'beng@shrike-systems.com'
# Picture used on the home page and in link previews.
PROFILE_IMAGE = 'images/profile.jpg'
# Proof points listed on the home page: (what, detail, link).
# Links starting with '/' are relative to the site root.
HIGHLIGHTS = (
    ('TLBleed',
     "USENIX Security '18 and Black Hat USA '18, first author",
     '/tlbleed-at-usenix-security-and-black-hat-usa.html'),
    ('ASLR on the Line',
     "NDSS '17, first author; Pwnie Award for Most Innovative Research 2017",
     '/pwnie-award-for-most-innovative-research.html'),
    ('PhD cum laude',
     'William C. Carter (DSN) and Roger Needham (EuroSys) thesis awards, 2023',
     '/pages/research.html#awards'),
    ('Intel, since 2019',
     "firmware fuzzing and pre-silicon RTL dataflow tracking (CellIFT, "
     "USENIX Security '22; IODyne); two US patents",
     '/pages/research.html#patents'),
    ('RTEMS Foundation',
     'founding board member',
     '/pages/research.html#service'),
)
# How many posts the home page lists before pointing at the archive.
HOME_POSTS = 8
# Posts with "Added: <when>" metadata were written after the fact; show
# that on the post. Set to False to hide the note everywhere.
SHOW_ADDED_NOTE = True
# Posts with "Unlisted: true" metadata keep their URL, tags and feed entry
# but are left out of the home page, the archive and the sitemap.

STATIC_PATHS = [ 'images' , 'files' , 'extra/favicon.png', 'extra/robots.txt' ]
EXTRA_PATH_METADATA = {
    'extra/favicon.png': { 'path': 'favicon.png' },
    'extra/robots.txt': { 'path': 'robots.txt' },
}

DISPLAY_PAGES_ON_MENU = True
# Nav shows the pages plus Archive; tags and categories pages are still
# generated (old links keep working) but are no longer in the nav.
DIRECT_TEMPLATES = ['index', 'tags', 'categories', 'archives', 'sitemap']
SITEMAP_SAVE_AS = 'sitemap.xml'
PAGINATED_TEMPLATES = {'index': None, 'tag': None, 'category': None, 'author': None, 'archives': None}
# Single author; skip author index pages.
AUTHOR_SAVE_AS = ''
AUTHORS_SAVE_AS = ''

PLUGIN_PATHS = ['pelican-plugins']
PLUGINS = ['readtime', 'neighbors', 'pelican-toc']
TOC = {'TOC_HEADERS': '^h[1-3]', 'TOC_RUN': 'true', 'TOC_INCLUDE_TITLE': 'false'}

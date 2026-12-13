# Word Timeline

[Compare words and phrases in books](https://coolcode.ca/wordtimeline/)

<!-- coolcode:guide -->
Compare Montreal with Toronto in English books. Move the year slider, switch off smoothing or open the table for the original values. Try hockey and lacrosse, then compare Montréal and Québec in French. Enter your own words or short phrases and choose Compare. For searches outside the saved collection, you can load the Google Books chart or follow the direct link.
<!-- /coolcode:guide -->

## Source and limits

[Google Books Ngram Viewer](https://books.google.com/ngrams) supplies both the saved frequencies and optional chart embeds. Its [guide and reuse statement](https://books.google.com/ngrams/info) describe the corpora and limitations. The 2024 edition runs through 2022. The English and French collections include books published around the world. Place names do not identify the origin of the books. A title, a person and a place may share a name. Changes in publication, selection, optical character recognition and sparse early coverage can change the pattern.

The saved chart multiplies each original proportion by a million. A phrase is divided by all word sequences of the same length in that year and corpus. Compare levels for equal-length terms only. Smoothing averages neighbouring yearly proportions within the selected period. Each year gets the same weight. The table and CSV retain original values. The peak is the first year with the largest displayed value in that interval. The selected historical examples are a fixed edition.

The browser loads the index from this site. Local terms stay on the device unless you choose to share them or follow a link. Optional embedded charts send your search terms, book corpus, years and smoothing to Google Books only after a button press. Google may process technical information about the request and runs its own analytics in the embed. Shared links restore external queries as a preview only. The fragment belongs to the reader and is omitted from the page request. There are no API keys or separate server routes. These chart frequencies can also support vocabulary history and dated book comparisons. Join on corpus, term, case, n-gram length and publication year.

## Expand or customize

- Edit `web/edition.json`. Each group contains the corpus code, a unique label, and a list of distinct terms in that language. The first two terms form the suggested pair. Choose up to ten terms per source request. The source supports phrases up to seven words. Verify any new corpus names against the official viewer before adding them to the language selector.
- Run `python3 scripts/collect.py` to read the official Google chart embeds for those groups. Previously checked source pages are kept in an ignored local cache keyed by full query URL. For a fresh edition use a new empty cache path outside the project, as in `python3 scripts/collect.py ../word-capture-2`. The importer validates each year and requested term, preserving the existing edition if a group fails. Source URLs and acquisition dates remain in `web/words.json`. Review counts, corpus versions, changed date limits and examples before replacing a fixed edition. Earlier editions remain in Git history. No background collection is needed for the fixed period.
- Run `node --test tests/*.test.mjs`, `python3 -m unittest discover -s tests -v` and `python3 scripts/build.py`. Preview with `python3 -m http.server --directory dist`. Install test requirements from `tests/browser-requirements.txt`, use `python3 -m playwright install chromium` and run `python3 tests/browser_smoke.py` for desktop and phone checks.
- Commit the reviewed configuration, data and tests together. Push to main for the offline Pages build, check and deployment, or run the existing Pages workflow. Changes to the tool catalogue also require synchronizing the hub manifest and README guide. No secrets, scheduled jobs or new permissions are required.

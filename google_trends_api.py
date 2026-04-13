from pytrends.request import TrendReq
import pandas as pd

from keywords import (
    netflix_series_keywords,
    nfl_keywords,
    soda_keywords,
    patriotic_movies_keywords,
    video_game_keywords,
    soccer_keywords,
    book_keywords,
    bank_keywords,
    tv_show_keywords,
)


class PyTrendsAPI:
    def __init__(self, kw_list, geo, timeframe):
        self.pytrends = TrendReq(hl='en-US', timeout=(5, 25), retries=10)
        self.kw_list = kw_list
        self.geo = geo
        self.timeframe = timeframe

    def get_keyword_popularity(self):
        self.pytrends.build_payload(
            self.kw_list, cat=358, timeframe=self.timeframe, geo=self.geo, gprop=''
        )
        return self.pytrends.interest_by_region()


def merge_dataframes(df1, df2, on):
    return pd.merge(df1, df2, on=on)


def build_code_to_name_map(codes, names):
    return dict(zip(codes, names))


def codes_to_names(codes, code_name_map):
    return [code_name_map[code] for code in codes]


def compare_keywords(comparison_keyword, all_keywords, geo='US', timeframe='today 3-m'):
    all_data = pd.DataFrame()

    for i in range(0, len(all_keywords), 4):
        kw_list = [comparison_keyword] + all_keywords[i:i + 4]
        pytrends = PyTrendsAPI(kw_list, geo, timeframe)
        popularity = pytrends.get_keyword_popularity()
        popularity = popularity.drop(columns=[comparison_keyword])

        if all_data.empty:
            all_data = popularity
        else:
            all_data = merge_dataframes(all_data, popularity, 'geoName')

        print(f"Total Keywords Compared: {len(all_data.columns)}")

    return all_data


def get_top_keywords(data, keyword_map, top_n=8, output_file='results/output.csv'):
    results = []
    for _, row in data.iterrows():
        sorted_row = row.sort_values(ascending=False)
        top_codes = sorted_row.head(top_n).index.to_list()
        top_names = codes_to_names(top_codes, keyword_map)
        results.append([sorted_row.name] + top_names)

    columns = ['Region'] + [f'Keyword {i + 1}' for i in range(top_n)]
    df = pd.DataFrame(results, columns=columns)
    df.to_csv(output_file, index=False)
    print(f"Results saved to {output_file}")


def run(keyword_dict, top_n=8, output_file='results/output.csv', geo='US', timeframe='today 3-m'):
    if not keyword_dict:
        print("Please provide a keyword dictionary to run the script")
        return

    data = compare_keywords(
        keyword_dict['comparison_keyword'],
        keyword_dict['keyword_codes'],
        geo=geo,
        timeframe=timeframe,
    )
    keyword_map = build_code_to_name_map(keyword_dict['keyword_codes'], keyword_dict['keyword_names'])
    get_top_keywords(data, keyword_map, top_n=top_n, output_file=output_file)


if __name__ == '__main__':
    run(soda_keywords, output_file='results/soda-keywords.csv')

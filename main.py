from scipy.stats import wilcoxon

def run_wilcoxon_signed_rank_test(pre_scores, post_scores):
    """Wilcoxonの符号順位検定を実行し、検定統計量とp値を返す。"""
    return wilcoxon(pre_scores, post_scores)

def display_test_result(test_statistic, p_value):
    """検定結果を出力する。"""
    print(f'統計量 = {test_statistic:.3f}')
    print(f'p値 = {p_value:.4f}')

def get_sample_scores():
    """処置前後のサンプルスコアのペアを返す。"""
    pre_treatment_scores = [73, 62, 82, 78, 51, 90, 96, 80, 79, 68]
    post_treatment_scores = [80, 61, 85, 83, 49, 95, 93, 88, 75, 81]
    return pre_treatment_scores, post_treatment_scores

def main():
    pre_treatment_scores, post_treatment_scores = get_sample_scores()
    test_statistic, p_value = run_wilcoxon_signed_rank_test(pre_treatment_scores, post_treatment_scores)
    display_test_result(test_statistic, p_value)

if __name__ == "__main__":
    main()

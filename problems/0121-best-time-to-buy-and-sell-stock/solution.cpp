class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int m_profit = 0;
        int m_price = INT_MAX;
        for(auto price : prices){
            m_price = min(m_price, price);
            int profit = price - m_price;
            m_profit = max(profit, m_profit);
        }
        return m_profit;
    }
};

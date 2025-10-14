class Solution:
    def myAtoi(self, s: str) -> int:
        int_data = {"sign": 1, "value": ""}

        ptr = 0

        # Ignore leading whitespace
        while ptr < len(s) and s[ptr] == " ":
            ptr += 1

        # Read sign
        if ptr < len(s) and s[ptr] == "-":
            int_data["sign"] = -1
        if ptr < len(s) and (s[ptr] == "-" or s[ptr] == "+"):
            ptr += 1

        # Ignore leading zeros
        while ptr < len(s) and s[ptr] == "0":
            ptr += 1

        # Read digits
        while ptr < len(s) and s[ptr].isdigit():
            int_data["value"] += s[ptr]
            ptr += 1

        if len(int_data["value"]) == 0:
            return 0

        res = int(int_data["value"]) * int_data["sign"]

        if res > 2**31-1:
            res = 2**31-1
        elif res < -2**31:
            res = -2**31

        return res

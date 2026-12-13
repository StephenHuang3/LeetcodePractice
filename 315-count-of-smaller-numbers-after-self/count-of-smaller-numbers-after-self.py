class Solution:
    def countSmaller(self, nums: list[int]) -> list[int]:
        
        N = len(nums)
        nums = [[nums[i], i] for i in range(N)]
        # print(nums)
        ret = [0 for i in range(N)]
        def dnc(start, stop):
            if stop - start < 1:
                return
            if stop - start == 1:
                if nums[stop] < nums[start]:
                    ret[start] += 1
                return
            mid = (start + stop) // 2
            # print("mid", mid, "start", start, "stop", stop)
            dnc(start, mid)
            dnc(mid + 1, stop)

            l_sort = sorted(nums[start:mid + 1])
            r_sort = sorted(nums[mid + 1:stop + 1])
            # print("lsort", l_sort)
            # print("r_sort", r_sort)
            i = 0
            j = 0
            while i < len(l_sort):
                # print("start loop")
                while j < len(r_sort) and r_sort[j][0] < l_sort[i][0]:
                    j += 1
                ret[l_sort[i][1]] += j
                # print("i", i, "ret[l_sort[i][1]]", ret[l_sort[i][1]], "j", j)
                i += 1
                # print(i < len(l_sort))



        dnc(0, N - 1)
        return ret
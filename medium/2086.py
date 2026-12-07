class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        return (
            -1 
            if (
                "HHH" in hamsters
                or hamsters.startswith("HH")
                or hamsters.endswith("HH")
                or hamsters == "H"
            )
            else hamsters.count("H") - hamsters.count("H.H")
        )

    # def minimumBuckets(self, hamsters: str) -> int:
    #     if "HHH" in hamsters or hamsters == "H" or hamsters.startswith("HH") or hamsters.endswith("HH"):
    #         return -1
        
    #     hamsters = hamsters.replace("H.H", "H")

    #     return hamsters.count("H")
        
def main():
    sol = Solution()
    print(sol.minimumBuckets(hamsters = "H..H"))
    print(sol.minimumBuckets(hamsters = ".H.H."))
    print(sol.minimumBuckets(hamsters = ".HHH."))

if __name__ == '__main__':
    main()
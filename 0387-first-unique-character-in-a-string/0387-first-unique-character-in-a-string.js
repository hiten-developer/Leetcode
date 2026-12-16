/**
 * @param {string} s
 * @return {number}
 */
var firstUniqChar = function(s) {
    const charMap = new Map();

    for(let i=0;i<s.length;i++){
        if(charMap.has(s[i]) || s.includes(s[i],i + 1)){
            charMap.set(s[i],charMap.get(s[i]) || 0 + 1)
        }
        else{
            return i; 
        }

    }
    return -1;
};
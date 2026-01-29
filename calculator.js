class myMap{
    constructor(){
        this.bucket=new Array(9);
    };
    Hash(key){
        return key%10;
    }
    set(key,value){
        const index=this.Hash(key);
        console.log(this.bucket[index]=value);
    };

    get(key){
        const index=this.Hash(key);
        console.log(this.bucket[index]);
        
    };
    delete(key){
        const index=this.Hash(key);
        delete this.bucket[index];
    }

};

const map=new myMap();
map.set(1,"one");
map.set(2,"two");
map.get(1);
map.delete(2);
map.get(2);

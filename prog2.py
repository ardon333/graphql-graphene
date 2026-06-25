import graphene

class UserType(graphene.ObjectType):
    id=graphene.Int()
    name=graphene.String()
    age=graphene.Int()

    #if i add a paramter 

class Query(graphene.ObjectType):
    user=graphene.Field(UserType,user_id=graphene.Int())

    def resolve_user(self,info,user_id):
         users = [
            {"id": 1, "name": "John",  "age": 30},
            {"id": 2, "name": "Sarah", "age": 25},
            {"id": 3, "name": "Mike",  "age": 22},
        ]
         
         for u in users:
            if u["id"] == user_id:
                return UserType(id=u["id"], name=u["name"], age=u["age"])
            
schema=graphene.Schema(query=Query)

result=schema.execute({})




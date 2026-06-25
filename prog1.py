import graphene


#creating the waiter that inherits object type
class Query(graphene.ObjectType):

    #creating a field inside the class
    hello=graphene.String()

    #what to send back when the user asks for hello
    def resolve_hello(self,info):
        return "hello world"
    

schema=graphene.Schema(query=Query)

result=schema.execute("{ hello}")
print(result)
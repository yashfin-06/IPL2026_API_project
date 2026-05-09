from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Player
from .serializers import PlayerSerializer


# Create your views here.
# API view to get all players
@api_view(['GET'])
def get_all_players(request):
    players = Player.objects.all()
    serializer = PlayerSerializer(players, many=True)
    return Response(serializer.data)

# create API view to insert one player
@api_view(['POST'])
def insert_one_player(request):
    serializer = PlayerSerializer(data=request.data,many = False)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

# create API view to insert team
@api_view(['POST'])
def insert_team(request):
    print(request.data)
    serializer = PlayerSerializer(data=request.data,many = True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)


# create API view to get players by team name
@api_view(['GET'])
def get_players_by_team(request, t_name):
    players = Player.objects.filter(t_name=t_name)
    serializer = PlayerSerializer(players, many=True)
    return Response(serializer.data)

# create API view to get players by specialization throuhgh query parameter
@api_view(['GET'])
def get_players_by_specialization(request):
    specialization = request.query_params.get('specialization')
    players = Player.objects.filter(specialization=specialization)
    serializer = PlayerSerializer(players, many=True)
    return Response(serializer.data)

# create API view to update player by p_id
@api_view(['PUT'])
def update_player(request, p_id):
    try:
        player = Player.objects.get(p_id=p_id)
    except Player.DoesNotExist:
        return Response({'error': 'Player not found'}, status=404)

    serializer = PlayerSerializer(player, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)

# create API view to delete player by p_id
@api_view(['DELETE'])
def delete_player(request, p_id):
    try:
        player = Player.objects.get(p_id=p_id)
    except Player.DoesNotExist:
        return Response({'error': 'Player not found'}, status=404)

    player.delete()
    return Response(status=204)
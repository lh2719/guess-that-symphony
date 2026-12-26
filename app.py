
from flask import Flask, render_template_string

app = Flask(__name__)

SONGS = [
    # NEW 8 SYMPHONIES
    {"title":"Symphony No. 2","artist":"Joseph Bologne de Saint-Georges","url":"https://youtu.be/k_ufhlkCs7g"},
    {"title":"Symphony No. 45 (Farewell)","artist":"Joseph Haydn","url":"https://youtu.be/3mjF6skVVFY"},
    {"title":"Symphony No. 104 (London)","artist":"Joseph Haydn","url":"https://youtu.be/kg6Q9tkHOw0"},
    {"title":"Symphony No. 25","artist":"Wolfgang Amadeus Mozart","url":"https://youtu.be/ojDuSz7YxTw"},
    {"title":"Symphony No. 41 (Jupiter)","artist":"Wolfgang Amadeus Mozart","url":"https://youtu.be/UsNk-7j9lpY"},
    {"title":"Symphony No. 3 (Eroica)","artist":"Ludwig van Beethoven","url":"https://youtu.be/hzICisZjM9I"},
    {"title":"Symphony No. 5","artist":"Ludwig van Beethoven","url":"https://youtu.be/yKl4T5BnhOA"},
    {"title":"Symphony No. 9","artist":"Ludwig van Beethoven","url":"https://youtu.be/gT91esZK90I"},

    # ORIGINAL 12 SYMPHONIES
    {"title":"Symphony No. 3","artist":"Louise Farrenc","url":"https://youtu.be/EkC0FmWTgYA"},
    {"title":"Symphony No. 4 (Italian)","artist":"Felix Mendelssohn","url":"https://youtu.be/ovPdGKXxmO4"},
    {"title":"Symphonie fantastique","artist":"Hector Berlioz","url":"https://youtu.be/5HgqPpjIH5c"},
    {"title":"Symphony No. 8 (Unfinished)","artist":"Franz Schubert","url":"https://youtu.be/3tisvEpblig"},
    {"title":"Symphony No. 2 (Resurrection)","artist":"Gustav Mahler","url":"https://youtu.be/2D9DfuF-Hf4"},
    {"title":"Symphony No. 4","artist":"Pyotr Ilyich Tchaikovsky","url":"https://youtu.be/Y7G5ithbFys"},
    {"title":"Symphony No. 1","artist":"Johannes Brahms","url":"https://youtu.be/51xDbdUFc8o"},
    {"title":"Symphony No. 1","artist":"Florence Price","url":"https://youtu.be/Zp5zfF09lkw"},
    {"title":"Afro-American Symphony (Symphony No. 1)","artist":"William Grant Still","url":"https://youtu.be/fbTwe9mZdhM"},
    {"title":"Symphony No. 9 (From the New World)","artist":"Antonín Dvořák","url":"https://youtu.be/jOofzffyDSA"},
    {"title":"Symphony No. 3 (Rhenish)","artist":"Robert Schumann","url":"https://youtu.be/3lRdCGIp-rg"},
    {"title":"Gaelic Symphony","artist":"Amy Beach","url":"https://youtu.be/mboLohFzUg4"}
]

HTML = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>Guess That Symphony</title>

<style>
* { box-sizing:border-box; }

body {
    background:#101018;
    color:white;
    font-family:Arial,sans-serif;
    text-align:center;
    padding:20px;
    margin:0;
}

.container {
    max-width:680px;
    margin:25px auto;
    background:#1c1c29;
    padding:30px 22px;
    border-radius:22px;
    border:1px solid #333344;
}

h1 {color:#d9b46b;font-size:30px}
.subtitle,.small {color:#aaa}

.score {
    color:#d9b46b;
    font-size:23px;
    font-weight:bold;
    margin:20px;
}

.timer {
    font-size:54px;
    font-weight:bold;
    color:#d9b46b;
    margin:15px;
}

button {
    background:#d9b46b;
    color:#171717;
    border:none;
    padding:14px 22px;
    border-radius:30px;
    font-weight:bold;
    font-size:15px;
    cursor:pointer;
    margin:7px;
}

button:disabled {opacity:.45;cursor:not-allowed}
.wrong {background:#b84646;color:white}
.hidden {display:none!important}

input[type="text"] {
    width:90%;
    max-width:450px;
    padding:16px;
    border-radius:10px;
    border:1px solid #555;
    font-size:16px;
    margin:15px;
    background:#292939;
    color:white;
}

.message {
    font-size:19px;
    margin:20px;
    line-height:1.6;
}

.answer {
    color:#d9b46b;
    font-size:22px;
    font-weight:bold;
}

.player-wrapper {
    position:relative;
    width:100%;
    max-width:480px;
    aspect-ratio:16/9;
    margin:20px auto;
    background:#292939;
    border-radius:12px;
    overflow:hidden;
}

#playerHost,#playerHost iframe {
    position:absolute;
    inset:0;
    width:100%;
    height:100%;
}

#videoCover {
    position:absolute;
    inset:0;
    z-index:100;
    background:#1c1c29;
    display:flex;
    flex-direction:column;
    align-items:center;
    justify-content:center;
    border:2px solid #d9b46b;
    border-radius:12px;
    color:#d9b46b;
    font-size:22px;
    pointer-events:auto;
}

#videoCover p {font-size:17px;font-weight:bold}
#videoCover small {color:#aaa;font-size:13px}

.audio-label {color:#d9b46b;font-weight:bold}

.selection-box {
    text-align:left;
    max-width:520px;
    margin:20px auto;
    background:#292939;
    padding:12px;
    border-radius:12px;
}

.song-option {
    display:flex;
    align-items:center;
    gap:12px;
    padding:13px 8px;
    border-bottom:1px solid #444455;
    cursor:pointer;
}

.song-option:last-child {border-bottom:none}

.song-option input {
    width:20px;
    height:20px;
    margin:0;
    accent-color:#d9b46b;
    flex-shrink:0;
}

.song-info {
    display:flex;
    flex-direction:column;
    gap:4px;
}

.song-title {
    color:white;
    font-weight:bold;
    font-size:15px;
}

.song-artist {
    color:#aaa;
    font-size:13px;
}

.selection-count {
    color:#d9b46b;
    font-weight:bold;
    margin:18px;
}

.selection-buttons {
    display:flex;
    justify-content:center;
    flex-wrap:wrap;
}
</style>
</head>

<body>
<div class="container">

<h1>🎼 GUESS THAT SYMPHONY</h1>
<p class="subtitle">A classical music guessing challenge</p>

<div id="setup">
    <p>Choose which symphonies you want included!</p>
    <p class="small">Check the recordings you'd like to hear.</p>

    <div class="selection-buttons">
        <button onclick="selectAll(true)">SELECT ALL</button>
        <button class="wrong" onclick="selectAll(false)">DESELECT ALL</button>
    </div>

    <div id="songSelection" class="selection-box"></div>
    <p id="selectionCount" class="selection-count"></p>
    <button onclick="startGame()">START GAME 🎵</button>
</div>

<div id="game" class="hidden">
    <div class="score" id="score">Score: 0 / 0</div>
    <h3 id="round">Round 1</h3>
    <div class="timer" id="timer">30</div>
    <p id="status">Preparing your recording...</p>

    <div id="audioArea" class="hidden">
        <p class="audio-label">🎧 LISTEN CAREFULLY</p>
        <div class="player-wrapper">
            <div id="playerHost"><div id="player"></div></div>
            <div id="videoCover">
                <div style="font-size:45px;">🎼</div>
                <p>GUESS THAT SYMPHONY</p>
                <small>Listen carefully! No peeking!</small>
            </div>
        </div>
        <button id="listenButton" class="hidden" onclick="startListening()">▶ START LISTENING</button>
    </div>

    <div id="guessArea" class="hidden">
        <input id="guess" type="text" placeholder="Enter your guess..." autocomplete="off">
        <br>
        <button onclick="submitGuess()">SUBMIT GUESS</button>
    </div>

    <div id="answerArea" class="hidden">
        <h3>Your guess:</h3>
        <p id="yourGuess"></p>
        <h3>Correct answer:</h3>
        <p class="answer" id="correctTitle"></p>
        <p class="answer" id="correctArtist"></p>
        <button onclick="replayExcerpt()">↻ REPLAY EXCERPT</button>
        <p>Did you get it right?</p>
        <button onclick="markAnswer(true)">✓ I GOT IT RIGHT</button>
        <button class="wrong" onclick="markAnswer(false)">✗ I GOT IT WRONG</button>
    </div>

    <div id="message" class="message"></div>
    <button id="nextButton" class="hidden" onclick="nextSong()">NEXT SYMPHONY →</button>
    <p class="small">Random selection from your chosen symphonies</p>
</div>
</div>

<script src="https://www.youtube.com/iframe_api"></script>

<script>
const SONGS = {{ songs|tojson }};
let selectedSongs = SONGS.map((song,index)=>index);

function buildSongSelection() {
    const container = document.getElementById("songSelection");

    container.innerHTML = SONGS.map((song,index)=>`
        <label class="song-option">
            <input type="checkbox" value="${index}" checked onchange="updateSelection()">
            <span class="song-info">
                <span class="song-title">${song.title}</span>
                <span class="song-artist">${song.artist}</span>
            </span>
        </label>
    `).join("");

    updateSelection();
}

function updateSelection() {
    selectedSongs = Array.from(
        document.querySelectorAll('#songSelection input:checked')
    ).map(input=>Number(input.value));

    document.getElementById("selectionCount").innerText =
        selectedSongs.length + " symphonies selected";
}

function selectAll(select) {
        document.querySelectorAll("#songSelection input").forEach(input=>{
            input.checked=select;
        });
        updateSelection();
    }

    let current=null;
    let score=0;
    let round=0;
    let timer=null;
    let replayTimer=null;
    let player=null;
    let playerReady=false;
    let apiReady=false;
    let gameStarted=false;
    let answered=false;
    let submitted=false;
    let timerStarted=false;
    let roundCounted=false;
    let pendingStart=0;
    let gameToken=0;

    window.onYouTubeIframeAPIReady=function(){
        apiReady=true;
        if(gameStarted) loadNextRecording(gameToken);
    };

    function startGame(){
        updateSelection();

        if(selectedSongs.length===0){
            alert("Please select at least one symphony!");
            return;
        }

        score=0;
        round=0;
        gameStarted=true;

        document.getElementById("setup").classList.add("hidden");
        document.getElementById("game").classList.remove("hidden");

        updateScore();
        nextSong();
    }

    function updateScore(){
        document.getElementById("score").innerText=
            "Score: "+score+" / "+round;
    }

    function stopPlayer(){
        clearInterval(timer);
        clearTimeout(replayTimer);

        if(player&&playerReady) player.pauseVideo();
    }

    function nextSong(){
        stopPlayer();

        gameToken++;
        const token=gameToken;

        current=null;
        playerReady=false;

        answered=false;
        submitted=false;
        timerStarted=false;
        roundCounted=false;

        document.getElementById("round").innerText="Round "+(round+1);
        document.getElementById("timer").innerText="30";
        document.getElementById("status").innerText="Preparing your recording...";
        document.getElementById("message").innerText="";
        document.getElementById("guess").value="";
        document.getElementById("guess").disabled=false;

        [
            "audioArea","guessArea","answerArea",
            "nextButton","listenButton"
        ].forEach(id=>{
            document.getElementById(id).classList.add("hidden");
        });

        document.getElementById("videoCover").classList.remove("hidden");
        document.getElementById("listenButton").disabled=false;

        if(player){
            player.destroy();
            player=null;
        }

        document.getElementById("playerHost").innerHTML=
            '<div id="player"></div>';

        if(apiReady){
            loadNextRecording(token);
        } else {
            document.getElementById("status").innerText=
                "Connecting to YouTube...";
        }
    }

    function loadNextRecording(token){
        if(token!==gameToken)return;

        const available=selectedSongs.map(index=>SONGS[index]);

        if(!available.length)return;

        current=available[Math.floor(Math.random()*available.length)];

        const match=current.url.match(
            /(?:youtu\.be\/|youtube\.com\/(?:watch\?v=|embed\/|shorts\/))([A-Za-z0-9_-]{11})/
        );

        if(!match){
            skipRecording(token);
            return;
        }

        document.getElementById("status").innerText=
            "Loading your mystery recording...";
        document.getElementById("audioArea").classList.remove("hidden");

        playerReady=false;

        player=new YT.Player("player",{
            height:"100%",
            width:"100%",
            videoId:match[1],
            playerVars:{
                autoplay:0,
                controls:0,
                disablekb:1,
                fs:0,
                rel:0,
                playsinline:1
            },
            events:{
                onReady:function(event){
                    if(token!==gameToken){
                        event.target.destroy();
                        return;
                    }

                    playerReady=true;
                    prepareExcerpt(token,0);
                },

                onStateChange:function(event){
                    if(token!==gameToken)return;

                    if(event.data===YT.PlayerState.PLAYING){
                        if(!submitted&&!timerStarted){
                            timerStarted=true;

                            if(!roundCounted){
                                round++;
                                roundCounted=true;
                                updateScore();
                            }

                            startTimer(token);

                            document.getElementById("guessArea").classList.remove("hidden");
                            document.getElementById("status").innerText=
                                "🎵 Listening! Enter your guess anytime.";
                        }
                    }

                    if(event.data===YT.PlayerState.ENDED&&!submitted&&timerStarted){
                        clearInterval(timer);
                        document.getElementById("status").innerText=
                            "Recording finished! Submit your guess.";
                    }
                },

                onError:function(event){
                    if(token!==gameToken)return;

                    console.log("YouTube error:",event.data);
                    skipRecording(token);
                }
            }
        });
    }

    function prepareExcerpt(token,attempt){
        if(token!==gameToken||!player||!playerReady)return;

        const duration=player.getDuration();

        if(!duration||duration<=30){
            if(attempt<10){
                setTimeout(()=>prepareExcerpt(token,attempt+1),500);
            } else {
                skipRecording(token);
            }
            return;
        }

        pendingStart=Math.floor(Math.random()*(duration-30+1));
        player.seekTo(pendingStart,true);

        document.getElementById("status").innerText=
            "Your mystery recording is ready!";
        document.getElementById("listenButton").classList.remove("hidden");
        document.getElementById("listenButton").disabled=false;
    }

    function skipRecording(token){
        if(token!==gameToken)return;

        clearInterval(timer);

        if(player){
            player.destroy();
            player=null;
        }

        playerReady=false;

        document.getElementById("playerHost").innerHTML=
            '<div id="player"></div>';
        document.getElementById("status").innerText=
            "Trying another recording...";

        loadNextRecording(token);
    }

    function startListening(){
        if(!player||!playerReady||timerStarted||submitted)return;

        document.getElementById("listenButton").disabled=true;

        player.unMute();
        player.setVolume(100);
        player.seekTo(pendingStart,true);
        player.playVideo();

        document.getElementById("status").innerText=
            "🎵 Your mystery recording is playing!";
    }

    function startTimer(token){
        let seconds=30;

        clearInterval(timer);
        document.getElementById("timer").innerText="30";

        timer=setInterval(()=>{
            if(token!==gameToken||submitted){
                clearInterval(timer);
                return;
            }

            seconds--;
            document.getElementById("timer").innerText=seconds;

            if(seconds<=0){
                clearInterval(timer);

                if(player&&playerReady) player.pauseVideo();

                document.getElementById("status").innerText=
                    "⏰ TIME'S UP! Submit your guess.";
            }
        },1000);
    }

    function submitGuess(){
        if(!current||answered||submitted||!timerStarted)return;

        const guess=document.getElementById("guess").value.trim();

        if(!guess){
            alert("Please enter your guess first!");
            return;
        }

        submitted=true;

        clearInterval(timer);
        clearTimeout(replayTimer);

        if(player&&playerReady) player.pauseVideo();

        document.getElementById("videoCover").classList.add("hidden");
        document.getElementById("yourGuess").innerText=guess;
        document.getElementById("correctTitle").innerText=current.title;
        document.getElementById("correctArtist").innerText=current.artist;
        document.getElementById("guess").disabled=true;

        document.getElementById("guessArea").classList.add("hidden");
        document.getElementById("answerArea").classList.remove("hidden");

        document.getElementById("status").innerText=
            "Answer revealed! Did you get it right?";
    }

    function replayExcerpt(){
        if(!player||!playerReady)return;

        clearTimeout(replayTimer);

        player.seekTo(pendingStart,true);
        player.playVideo();

        document.getElementById("status").innerText=
            "Replaying the excerpt...";

        replayTimer=setTimeout(()=>{
            if(player&&playerReady){
                player.pauseVideo();
                document.getElementById("status").innerText=
                    "Replay finished.";
            }
        },30000);
    }

    function markAnswer(correct){
        if(!submitted||answered)return;

        answered=true;

        if(correct){
            score++;
            document.getElementById("message").innerText=
                "🎉 Correct! +1 point!";
        } else {
            document.getElementById("message").innerText=
                "❌ No point this round!";
        }

        updateScore();

        document.getElementById("answerArea").classList.add("hidden");
        document.getElementById("nextButton").classList.remove("hidden");
    }

    buildSongSelection();

</script>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML, songs=SONGS)

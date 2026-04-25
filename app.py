import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import speech_recognition as sr

st.title("🎤 My 音声翻訳＆シャドーイング アプリ")

if "recognized_text" not in st.session_state:
    st.session_state.recognized_text = "初めまして。これから一緒に勉強を頑張りましょう！"

# スマホのブラウザ対応のマイク入力
audio_value = st.audio_input("マイクボタンを押して日本語を話してください")

if audio_value is not None:
    st.info("🔄 音声を文字に変換中...")
    r = sr.Recognizer()
    # 録音された音声データを読み込む
    with sr.AudioFile(audio_value) as source:
        audio_data = r.record(source)
    try:
        # Googleの無料音声認識エンジンで文字起こし
        text = r.recognize_google(audio_data, language='ja-JP')
        st.session_state.recognized_text = text
        st.success("✨ 音声の読み取りが完了しました！")
    except sr.UnknownValueError:
        st.error("⚠️ 音声をうまく聞き取れませんでした。もう一度試してください。")
    except sr.RequestError as e:
        st.error(f"⚠️ エラーが発生しました: {e}")

japanese_text = st.text_area("日本語を確認・修正できます：", st.session_state.recognized_text)

if st.button("翻訳して音声を生成"):
    st.info("処理中...")
    translator = GoogleTranslator(source='ja', target='en')
    english_text = translator.translate(japanese_text)
    
    st.subheader("英語の翻訳結果:")
    st.write(english_text)
    
    tts = gTTS(text=english_text, lang='en')
    audio_file = "sample_audio.mp3"
    tts.save(audio_file)
    st.audio(audio_file, format='audio/mp3')
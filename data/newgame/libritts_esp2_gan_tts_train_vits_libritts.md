# NewGame/libritts_esp2_gan_tts_train_vits_libritts

## Resumen

`NewGame/libritts_esp2_gan_tts_train_vits_libritts` es un modelo de síntesis de voz (text-to-speech) entrenado con el sistema `esp2_gan_tts` de ESPnet3 sobre el corpus LibriTTS. El autor del repositorio es el usuario NewGame, aunque la model card atribuye la creación del experimento a `ttrachu` y lo vincula a un fork del repositorio oficial de ESPnet. Se trata de un bundle empaquetado a partir de la receta `egs3/libritts/esp2_gan_tts`, con la configuración `train_vits_libritts`.

El modelo emplea un generador VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) con condicionamiento por embedding de hablante (x-vector). Con 96.378.782 parámetros (unos 385,52 MB en float32), es un modelo compacto orientado a síntesis multi-hablante en inglés, ya que el corpus LibriTTS es de habla inglesa y el G2P configurado es `espeak_ng_english_us_vits`.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible dentro del ecosistema ESPnet3, útil para quienes trabajan con recetas de TTS y quieren partir de un checkpoint entrenado, pero sin documentación de licencia, idiomas ni pipeline declarados en Hugging Face. No es un modelo de propósito general ni compite con sistemas TTS comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (generador `vits_generator` con encoder de texto tipo conformer, posterior encoder, flow normalizador y decoder HiFi-GAN) sobre ESPnet3 |
| Parametros totales | 96.378.782 (100% entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada de texto por fonemas, sin ventana definida) |
| Tipos de cuantizacion | no disponible (pesos en `torch.float32` al 100%) |
| Idiomas soportados | no declarados en la model card; el corpus LibriTTS y el G2P `espeak_ng_english_us_vits` apuntan a ingles |
| Licencia | no disponible |
| Formato de pesos | bundle `model_pack` de ESPnet3 (checkpoint de PyTorch, `torch.float32`); no se indica safetensors ni GGUF |
| Tamano del repositorio | 0,4 GB |
| Frecuencia de muestreo | 22.050 Hz (configuracion `fs: 22050`) |
| Dimension del embedding de hablante | 192 (`spk_embed_dim: 192`) |
| Extractor de x-vector | SpeechBrain `spkrec-ecapa-voxceleb` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS implementada en ESPnet3. El generador incluye un encoder de texto con 6 bloques, 2 cabezas de atención, convoluciones positionwise de kernel 3, positional encoding relativo, self-attention relativa y estilo macaron; un posterior encoder de 16 capas con kernel 5; un flow normalizador de 4 flows con 4 capas cada uno y kernel 5; y un decoder con canales 512, kernel 7, escalas de upsampling `[8, 8, 2, 2]` y bloques residuales con kernels `[3, 7, 11]` y dilataciones `[1, 3, 5]`. Los canales ocultos del generador son 192 y los globales 256, con `segment_size` 32.

El condicionamiento multi-hablante se realiza mediante embeddings de hablante de dimensión 192 extraídos con el modelo ECAPA-TDNN de SpeechBrain (`spkrec-ecapa-voxceleb`) a partir de grabaciones de referencia. La entrada de texto se convierte a fonemas mediante el cleaner `tacotron` y el G2P `espeak_ng_english_us_vits`, con vocabulario construido sobre `phn_tokens.txt`. El corpus es LibriTTS, filtrado a utterances de entre 1 y 20 segundos. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un TTS de este tipo). El entrenamiento se ejecutó en 1 dispositivo y 1 nodo.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) en inglés, condicionada por un embedding de hablante.
- Generación multi-hablante: permite seleccionar la voz proporcionando un vector `spembs` de dimensión 192.
- Salida de audio a 22.050 Hz en formato float32.
- Conversión de texto a fonemas mediante G2P basado en eSpeak NG (variante inglesa estadounidense).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente generativo de audio.
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidades multilingües: no declaradas; la configuración apunta exclusivamente a inglés.

## Casos de uso

- Investigación en TTS con ESPnet3: sirve como checkpoint de partida para reproducir la receta `egs3/libritts/esp2_gan_tts` y comparar variantes de arquitectura VITS.
- Clonación de voz controlada en laboratorio: dado un x-vector extraído con ECAPA-TDNN de una grabación de referencia, el modelo sintetiza la misma voz sobre texto nuevo, útil para estudios de similitud de hablante.
- Generación de datos sintéticos de audio para aumento de corpus: permite producir utterances en inglés con distintas voces para entrenar o evaluar otros sistemas de ASR.
- Pruebas de pipelines de evaluación TTS: los resultados publicados (DNSMOS, UTMOS, WER/CER con Whisper) permiten usar el modelo como baseline reproducible en comparaciones.
- Prototipado de asistentes de voz en inglés: con 96 M de parámetros y pesos float32 de unos 385 MB, se puede desplegar en una GPU modesta para demos de síntesis en tiempo casi real.
- Docencia y formación: ejemplo didáctico completo de un sistema TTS end-to-end con condicionamiento por hablante, G2P y métricas objetivas.
- Integración en aplicaciones de accesibilidad: lectura de texto en inglés con voces seleccionables, siempre que se resuelva la licencia para uso comercial.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de LibriTTS:

| Metrica | Valor |
|---|---|
| dns_overall | 3,1881 |
| dns_p808 | 3,7857 |
| spk_similarity | 0,5047 |
| utmos | 2,9765 |
| whisper_cer | 7,1238 |
| whisper_wer | 12,7028 |

No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (pesos de 385,52 MB más buffers de 164,16 KB y activaciones); en la práctica, menos de 2 GB con overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia no interactiva.
- Opciones de despliegue: el paquete oficial es `espnet3.publication.InferenceModel`; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS). El launcher de demo `egs3/TEMPLATE/esp2_gan_tts/src/app.py` calcula el x-vector desde una grabación de referencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (VITS LibriTTS, ESPnet3) | 96,4 M | Texto fonemizado + x-vector de 192 dim | no disponible | Hugging Face, 55 descargas |
| VITS original (Kim et al., 2021) | ~80 M (aprox.) | Texto + embedding de hablante | MIT (codigo de referencia) | Repositorio oficial y checkpoints LJSpeech |
| Coqui TTS (XTTS v2) | ~470 M | Texto multi-idioma + referencia de audio | Coqui Public Model License (no comercial) | Hugging Face, muy extendido |
| Piper TTS (voces VITS) | ~20-60 M por voz | Texto + voz fija | MIT | Repositorio y voces ONNX |

La comparación es orientativa: este checkpoint es un artefacto de investigación sin licencia declarada, mientras que las alternativas tienen licencias y ecosistemas de despliegue más maduros. Los datos de Coqui y Piper no provienen de la información proporcionada y deben verificarse en sus fuentes.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el riesgo legal es alto para producción.
- Idiomas no declarados oficialmente; el pipeline (LibriTTS + eSpeak NG inglés estadounidense) limita la síntesis al inglés.
- El condicionamiento por hablante exige un x-vector extraído con el mismo modelo ECAPA-TDNN de SpeechBrain; usar otro extractor degradará la similitud de voz.
- Calidad objetiva moderada: spk_similarity de 0,5047 y WER de 12,70 con Whisper indican que la inteligibilidad y el parecido de voz no son de nivel producción.
- Riesgo de alucinación acústica: como todo TTS generativo, puede producir artefactos, ruidos o pronunciaciones incorrectas, especialmente en texto fuera de dominio.
- Sin soporte de tool calling, agentes ni razonamiento; no debe evaluarse como modelo de lenguaje.
- Repositorio con muy poca tracción (55 descargas, 1 like) y creado por un usuario no oficial; la model card referencia un fork (`NewGamezzz/espnet`) en lugar del repositorio canónico.
- No hay información sobre sesgos del corpus LibriTTS (predominantemente inglés estadounidense y voces de audiolibros), que se trasladarán a las voces sintetizadas.
- Los pesos están en float32 sin cuantizaciones publicadas; no hay versiones GGUF ni ONNX listas para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NewGame/libritts_esp2_gan_tts_train_vits_libritts
- Repositorio referenciado en la model card: https://huggingface.co/espnet/libritts_esp2_gan_tts_train_vits_libritts
- Fork de ESPnet del autor: https://github.com/NewGamezzz/espnet
- Repositorio oficial de ESPnet: https://github.com/espnet/espnet
- Extractor de x-vector SpeechBrain: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- Corpus LibriTTS: https://www.openslr.org/60/

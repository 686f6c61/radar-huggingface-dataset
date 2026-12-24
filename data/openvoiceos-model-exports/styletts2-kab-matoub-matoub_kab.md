# OpenVoiceOS-Model-Exports/styletts2-kab-matoub-matoub_kab

## Resumen

styletts2-kab-matoub-matoub_kab es una exportación a ONNX del modelo de síntesis de voz Matoub-82M, un fine-tune de Kokoro-82M (arquitectura StyleTTS2) especializado en la lengua cabilia (kab), hablada en Argelia. El modelo original fue entrenado por Abderahmane Ainouche (AƔBALU) y esta versión, publicada por OpenVoiceOS-Model-Exports, lo empaqueta para la librería phoonnx, una biblioteca de text-to-speech basada en ONNX.

El modelo resuelve la generación de voz sintética en cabilia, un idioma con pocos recursos tecnológicos, y lo hace con una única voz masculina (`kab_male`) a 24 kHz de frecuencia de muestreo. Al estar exportado a ONNX con las mismas ponderaciones pero sin reentrenamiento, permite inferencia sin PyTorch y con menor dependencia de framework.

Es relevante porque facilita la integración de TTS en cabilia dentro de asistentes de voz y sistemas de accesibilidad, y porque el tamaño del repositorio (0,3 GB) lo hace desplegable en entornos de consumo. La calidad, medida con un ASR cabilio, muestra un WER de 0,231 frente al 0,154 de las grabaciones humanas del mismo conjunto de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (fine-tune de Kokoro-82M) |
| Parametros totales | 82 M (según el nombre y el modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; TTS por fonemas) |
| Tipos de cuantizacion | ONNX sin cuantizar (las ponderaciones son las de PyTorch en un único grafo) |
| Idiomas soportados | cabilia (`kab`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`), estilo en `style.bin`, configuración en `config.json` |
| Frecuencia de muestreo | 24 kHz |
| Entrada de texto | fonemas `matoub_kab` (alfabeto IPA) |
| Voz | una voz masculina (`kab_male`) |
| Librería | phoonnx |
| Tamaño del repo | 0.3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2, que combina la generación de estilo y prosodia con un decodificador de audio y un discriminador adversarial. Es un fine-tune de Kokoro-82M (hexgrad), que a su vez se apoya en StyleTTS2 (yl4579), con un total de 82 millones de parámetros. La exportación a ONNX coloca las ponderaciones en un único grafo `model.onnx`; el vector de estilo entra como entrada del grafo a través de `style.bin`, y `config.json` contiene la configuración propia de phoonnx. Las ponderaciones no se reentrenaron en el proceso de conversión.

El entrenamiento humano procede de grabaciones de Common Voice en cabilia; estas grabaciones son telefónicas y tienen poco contenido por encima de 7,9 kHz, por lo que la voz hereda esa limitación de ancho de banda. El text input esperado son fonemas IPA bajo el inventario `matoub_kab`. No se dispone en la información proporcionada de datos sobre número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de voz sintética en cabilia (TTS) en formato WAV a 24 kHz.
- Una única voz masculina (`kab_male`) con vector de estilo fijo integrado mediante `style.bin`.
- Entrada por fonemas IPA `matoub_kab`, por lo que el front-end de fonemización debe producir ese inventario antes de invocar al modelo.
- Integración con la librería phoonnx (`TTSVoice.load` y `synthesize_wav`).
- Inferencia en ONNX sin PyTorch.
- No dispone de tool calling, capacidades de agente, razonamiento multietapa, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz en cabilia: el modelo permite sintetizar respuestas en cabilia desde un asistente doméstico o un sistema OpenVoiceOS, con una voz consistente a 24 kHz y sin depender de PyTorch.
- Lectura de notificaciones y mensajes en entornos sin cobertura de lectores de pantalla en cabilia: se fonemiza el texto con `matoub_kab` y se obtiene audio listo para reproducir en dispositivos con ONNX Runtime.
- Accesibilidad para personas con discapacidad visual en Argelia: la integración con phoonnx y ONNX permite embarcar el modelo en un dispositivo de consumo y leer contenido en cabilia a 82 M de parámetros.
- Doblaje y locuciones de bajo coste en cabilia: para vídeos cortos, anuncios o material educativo, la voz `kab_male` ofrece audio sintético reproducible con un único vector de estilo.
- Prototipos de podcast o audiolibros en cabilia: el pipeline es sintetizable por lotes con ONNX Runtime, y el tamaño de repositorio (0,3 GB) encaja en un servidor de inferencia modesto.
- Evaluación y benchmark de ASR en cabilia: el modelo se usó para generar audio y medir WER/CER con un ASR cabilio (nvidia-kab-conformer-transducer-large-onnx), sirviendo como caso de prueba para sistemas de reconocimiento en esa lengua.
- Aplicaciones educativas para aprendizaje de cabilia: la salida en fonemas IPA `matoub_kab` permite emparejar el audio con la transcripción fonética esperada.

## Benchmarks y rendimiento

Evaluación con el ASR cabilio nvidia-kab-conformer-transducer-large-onnx (int8) sobre seis frases (26 palabras) del split de test del conjunto TutlaytAI/kabyle_asr, sin considerar mayúsculas ni puntuación:

| Audio | WER | CER |
|---|---|---|
| Esta voz | 0.231 | 0.052 |
| Grabaciones humanas de las mismas frases | 0.154 | 0.044 |

La muestra es pequeña, por lo que estos datos indican que la voz es inteligible pero no permiten ordenarla frente a otras voces.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,3 GB, por lo que el grafo ONNX cabe holgadamente en memoria de cualquier GPU de consumo actual.
- GPU recomendadas: no hay recomendaciones publicadas por el autor; por tamaño, cualquier GPU con soporte ONNX Runtime (CudaExecutionProvider) es suficiente.
- Cabe en GPU de consumo: sí, con 82 M de parámetros y 0,3 GB de repositorio, cabe en tarjetas con relativamente poca VRAM (por ejemplo, 4-8 GB) aunque el dato exacto no está publicado.
- Opciones de despliegue: ONNX Runtime mediante la librería phoonnx; no se menciona compatibilidad con vLLM, Ollama, llama.cpp ni TGI (no aplicables a TTS de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| styletts2-kab-matoub-matoub_kab (este) | 82 M | No aplica; 24 kHz | kab | Apache-2.0 | WER 0.231 / CER 0.052 (ASR cabilio, muestra pequeña) |
| agbalu/Matoub-82M (base PyTorch) | 82 M | No aplica; 24 kHz previsto | kab | Apache-2.0 | Mismo modelo antes de exportar a ONNX |
| Kokoro-82M (hexgrad) | 82 M | No aplica | Multilingüe (no kab de forma específica) | Apache-2.0 | No disponible en la información proporcionada |
| nvidia-kab-conformer-transducer-large-onnx | no disponible | No disponible | kab | no disponible | Es un ASR, no un TTS; se usó para evaluar este modelo |

Los modelos comparables directos son el base Matoub-82M y Kokoro-82M, ambos Apache-2.0 y con 82 M de parámetros.

## Limitaciones y advertencias

- Las grabaciones de entrenamiento son telefónicas y tienen poco contenido por encima de aproximadamente 7,9 kHz; la voz sintética tiene esa misma limitación de ancho de banda.
- El autor del modelo base indica que no debe usarse para clonar la voz de una persona sin consentimiento.
- Solo hay una voz (`kab_male`) y un único idioma (`kab`); no hay soporte multilingüe.
- La evaluación de calidad se hizo sobre seis frases (26 palabras); los números de WER y CER son orientativos y no permiten extraer conclusiones firmes de ranking.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse la condición de no clonar voces sin consentimiento indicada por el autor del modelo base.
- El modelo requiere un front-end de fonemización que produzca el inventario `matoub_kab` en IPA; un texto sin fonemizar no puede alimentar el grafo.
- Al ser una exportación ONNX sin reentrenamiento, no aporta mejoras de calidad respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/styletts2-kab-matoub-matoub_kab
- Modelo base Matoub-82M: https://huggingface.co/agbalu/Matoub-82M/tree/3d00056f3663d4d1d364e9b12c21230685a0ba9a
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Script de exportación: https://github.com/TigreGotico/phoonnx/blob/dev/scripts/conversion/styletts2/export_matoub.py
- Arquitectura StyleTTS2: https://github.com/yl4579/StyleTTS2
- Conjunto de datos kabyle_asr: https://huggingface.co/datasets/TutlaytAI/kabyle_asr
- ASR usado en la evaluación: https://huggingface.co/OpenVoiceOS-Model-Exports/nvidia-kab-conformer-transducer-large-onnx
- Common Voice cabilia: https://commonvoice.mozilla.org/kab

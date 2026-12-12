# samuelolubukun/murivo-tts-21m-yoruba

## Resumen

Murivo-TTS 21M Yorùbá es un motor de síntesis de voz (text-to-speech) ultraligero desarrollado por el usuario samuelolubukun, diseñado específicamente para el idioma yoruba (yo), hablado en el suroeste de Nigeria. El modelo combina un backbone acústico de tipo Diffusion Transformer (DiT) con flow-matching de aproximadamente 20,9 millones de parámetros con el vocoder neuronal VoxCPM2 Causal AudioVAE, que permite sintetizar audio nativamente a 48.000 Hz. Su propuesta de valor es ofrecer TTS de alta fidelidad de forma 100% offline y con un peso de tan solo unos 41,9 MB en FP16.

El modelo se inicializa a partir de los pesos preentrenados de la arquitectura Rápido DiT y se entrena en dos etapas: una primera fase de fundamento sobre narración de OpenBible en yoruba (5.000 pasos) y una segunda fase conversacional sobre Nigerian Common Voice (1.800 pasos). La alineación de duraciones a nivel de carácter se extrae mediante el alineador forzado MMS de Meta (facebook/mms-1b-all), lo que permite mapear tonos, subpuntos y ortografía a frames acústicos.

Es relevante porque aborda un idioma de bajos recursos con ortografía tonal compleja, un ámbito donde la mayoría de los TTS comerciales tienen cobertura escasa, y lo hace con un modelo minúsculo que puede ejecutarse en hardware muy modesto y sin dependencias de sistema como espeak-ng.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-Matching Diffusion Transformer (DiT) con solver ODE Euler; vocoder VoxCPM2 Causal AudioVAE |
| Parametros totales | ~20,9 M (backbone DiT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (fichero publicado ~41,9 MB); otras no disponibles |
| Idiomas soportados | Yoruba (yo) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), fichero `murivo_21m_yo.pt` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de Diffusion Transformer (DiT) con flow-matching, resuelta mediante un solver ODE de Euler, inicializada desde los pesos preentrenados de Rápido DiT. La síntesis de audio se completa con el vocoder neuronal VoxCPM2 Causal AudioVAE, que genera directamente audio a 48 kHz. El checkpoint publicado corresponde a la etapa 2 (conversacional), en el paso 1.800. La alineación se realizó con objetivos de duración a nivel de carácter extraídos con el alineador forzado MMS-1B-all de Meta.

El entrenamiento se estructuró en un currículo de dos fases. La etapa 1 (Foundation) se entrenó sobre narración de OpenBible en yoruba durante 5.000 pasos, con un calentamiento inicial en el que se congeló el backbone DiT para anclar la alineación texto-duración antes de descongelarlo para el entrenamiento conjunto; la pérdida final fue de 0,9328 (flow: 0,8912). La etapa 2 (Conversational) se afinó sobre Nigerian Common Voice (yoruba) durante 1.800 pasos, manteniendo congelado el backbone DiT para evitar que el ruido de micrófono y la acústica de sala degradaran la calidad de voz, actualizando únicamente el predictor de duración y el codificador de texto; la pérdida de duración final fue de 0,1881. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en yoruba a 48.000 Hz de forma nativa.
- Modelado de ortografía tonal yoruba: tonos, subpuntos (ọ, ẹ) y vocales abiertas.
- Modelado de duraciones a nivel de carácter mediante alineación forzada.
- Prosodia conversacional y cadencia coloquial tras el afinado en Common Voice.
- Inferencia 100% offline, sin dependencias de C nativas ni de espeak-ng.
- Ejecución ligera: fichero de ~41,9 MB en FP16.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada o modo de razonamiento.

## Casos de uso

- Lectura de textos y contenidos editoriales en yoruba: el modelo sintetiza narración con calidad de estudio (88,8% de precisión fonética base en condiciones de estudio) gracias a su entrenamiento sobre OpenBible, adecuado para audiolibros o artículos.
- Asistentes de voz conversacionales en yoruba: la etapa 2 aporta prosodia coloquial y cadencia natural, apropiada para interfaces de voz de atención al usuario en dispositivos de bajos recursos.
- Accesibilidad para personas con discapacidad visual: al ser 100% offline y pesar ~41,9 MB, puede integrarse en lectores de pantalla locales sin conexión ni servicios en la nube.
- Aplicaciones educativas de aprendizaje de yoruba: la precisión tonal (66,4% estricta en FLEURS) permite practicar tonos y pronunciación, aunque con las limitaciones indicadas más abajo.
- Despliegue en dispositivos embebidos o de gama baja: el reducido tamaño del backbone DiT y la ausencia de dependencias de sistema facilitan su integración en hardware modesto.
- Generación de avisos y anuncios automatizados en yoruba: la velocidad de inferencia (12,1× tiempo real en FLEURS y 8,6× en estudio) permite procesar lotes de textos cortos con baja latencia.
- Prototipado e investigación en TTS para lenguas de bajos recursos: sirve como base ligera y reproducible para experimentar con flow-matching y alineación forzada en idiomas tonales.

## Benchmarks y rendimiento

Evaluación contra Meta MMS-1B-all (adaptador `yor`) sobre 100 frases retenidas de Google FLEURS (`yo_ng`) y 15 grabaciones de estudio de OpenBible:

| Suite de evaluacion | Muestras | Precision fonetica base ↑ | Precision tonal estricta ↑ | WER Murivo ↓ | WER humano nativo ↓ | Brecha con humano | RTF ↑ |
|---|---|---|---|---|---|---|---|
| Google FLEURS (`yo_ng`) | 100 frases | 78,2% (CER 21,8%) | 66,4% (CER 33,6%) | 79,6% | 58,3% | +21,3% | 12,1× tiempo real |
| OpenBible Studio (retenido) | 15 retenidas | 88,8% (CER 11,2%) | 81,9% (CER 18,1%) | 47,0% | 16,8% | +30,2% | 8,6× tiempo real |

Nota del autor: en Google FLEURS, los propios hablantes nativos de estudio obtienen un 58,3% de WER al ser decodificados por MMS-1B, debido a la dificultad intrínseca de la ortografía tonal yoruba para los modelos ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB; el fichero de pesos ocupa ~41,9 MB en FP16.
- GPU recomendadas: cualquier GPU moderna; no se requiere A100 ni H100. Funciona en GPUs de consumo como RTX 4090, RTX 3060 o incluso GTX 1650.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: inferencia directa con PyTorch (dependencias `torch`, `soundfile`, `numpy`); el autor proporciona `infer.py` para uso por línea de comandos. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: RTF de 12,1× tiempo real en FLEURS y 8,6× en estudio, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / frecuencia | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murivo-TTS 21M Yorùbá | ~20,9 M | 48 kHz de salida | Yoruba | Apache 2.0 | Hugging Face (0 descargas, 2 likes) |
| Meta MMS-TTS (adaptador yor) | no disponible en la informacion | no disponible | Multilingue (incl. yoruba) | no disponible en la informacion | Hugging Face / Meta |
| VoxCPM2 (vocoder usado) | no disponible en la informacion | 48 kHz | no disponible | no disponible en la informacion | no disponible en la informacion |

No se dispone en la información proporcionada de datos de rendimiento de alternativas comparables para una comparación cuantitativa; los datos de MMS-1B-all se emplean aquí como referencia de evaluación ASR, no como TTS comparable.

## Limitaciones y advertencias

- Cobertura limitada a un único idioma (yoruba); no soporta otros idiomas.
- Precisión tonal estricta del 66,4% en FLEURS: puede producir errores de tono que alteren el significado en yoruba, un riesgo relevante para producción.
- WER de 79,6% en FLEURS frente al 58,3% del hablante nativo: brecha de +21,3% respecto a la paridad humana.
- El checkpoint publicado corresponde al paso 1.800 de la etapa 2; no se documenta una versión final o estabilizada.
- Posible sesgo hacia el dominio de OpenBible (narración religiosa) en la etapa 1, aunque mitigado parcialmente por el afinado conversacional.
- El backbone DiT se mantuvo congelado en la etapa 2, lo que limita la adaptación acústica a dominios conversacionales ruidosos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no documenta garantías ni soporte.
- Modelo con 0 descargas y 2 likes en el momento de la ficha: ecosistema de validación muy reducido.
- No se documentan mecanismos de control de prosodia, emoción ni selección de hablante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuelolubukun/murivo-tts-21m-yoruba
- Dataset OpenBible (multilingual-tts): https://huggingface.co/datasets/multilingual-tts/open-bible
- Dataset Nigerian Common Voice (benjaminogbonna): https://huggingface.co/datasets/benjaminogbonna/nigerian_common_voice_dataset
- Alineador forzado Meta MMS-1B-all: https://huggingface.co/facebook/mms-1b-all
- Muestras de audio: https://huggingface.co/samuelolubukun/murivo-tts-21m-yoruba/resolve/main/sentence_1.wav (y sentence_2.wav, sentence_3.wav)
- Banner del modelo: https://huggingface.co/samuelolubukun/murivo-tts-21m-yoruba/resolve/main/murivo-banner.jpg

# samuelolubukun/murivo-tts-21m-igbo

## Resumen

Murivo-TTS 21M Igbo es un motor de síntesis de voz (text-to-speech) ultraligero desarrollado por el usuario samuelolubukun, diseñado especificamente para el idioma igbo (Nigeria sudoriental). Combina una columna vertebral acústica de tipo Diffusion Transformer (DiT) con flow-matching de aproximadamente 20,9 millones de parametros con el vocoder neuronal VoxCPM2 Causal AudioVAE, que permite sintetizar audio nativo a 48.000 Hz sin dependencias de librerias C ni de `espeak-ng`.

El modelo se entrenó en dos etapas usando la arquitectura ligera Rápido DiT, inicializada desde pesos preentrenados de Rápido. La primera etapa se centró en narración de OpenBible en igbo para anclar la alineacion texto-duracion, y la segunda se afinó sobre Nigerian Common Voice (igbo) para mejorar la prosodia conversacional. El checkpoint publicado corresponde a la etapa 2 conversacional, en el paso 1.800.

Su relevancia radica en que ofrece sintesis de voz de Alta calidad (48 kHz) para un idioma de bajos recursos como el igbo, con un tamano de fichero de solo ~41,9 MB en FP16, lo que lo hace desplegable en entornos con recursos muy limitados y 100% offline. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-Matching Diffusion Transformer (DiT) con solver ODE Euler + vocoder VoxCPM2 48 kHz Causal AudioVAE |
| Parametros totales | ~20,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (fichero publicado); no se documentan otras |
| Idiomas soportados | Igbo (ig) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, ~41,9 MB en FP16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de Diffusion Transformer (DiT) con flow-matching, resuelta mediante un solver ODE de Euler, que actua como columna vertebral acústica. Sobre ella se acopla el vocoder neuronal VoxCPM2 Causal AudioVAE, que genera audio directamente a 48.000 Hz. La arquitectura base es la Rápido DiT, inicializada desde pesos preentrenados de Rápido.

El entrenamiento se estructuro en dos etapas. En la etapa 1 (Foundation), se entrenaron 5.000 pasos sobre narracion igbo de OpenBible, con un calentamiento inicial en el que se congeló la columna DiT para anclar la alineacion texto-duracion antes de descongelarla para el entrenamiento conjunto; la pérdida final fue de 0,9410 (flow: 0,8872). Los objetivos de alineacion a nivel de caracter se extrajeron con el alineador forzado de Meta `facebook/mms-1b-all`, mapeando tonos, subpuntos y ortografia a tramas acústicas. En la etapa 2 (Conversational), se afinó durante 1.800 pasos sobre Nigerian Common Voice (igbo), manteniendo congelada la columna DiT para evitar que el ruido de microfono y la acústica de sala degradaran la calidad de voz, actualizando solo el predictor de duracion y el codificador de texto; la pérdida de duracion final fue de 0,2708.

## Capacidades

- Sintesis de voz (text-to-speech) para igbo a 48.000 Hz nativos.
- Manejo de ortografia igbo compleja: vocales con subpunto (ị, ọ, ụ), combinaciones nasales y armonia vocalica.
- Modelado de tonos y patrones de descenso tonal del igbo.
- Prosodia conversacional y ritmo natural gracias al afinado sobre Common Voice.
- Inferencia 100% offline sin dependencias de librerias C ni `espeak-ng`.
- API de Python (`MurivoTTS`) y CLI (`infer.py`) para integracion.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- **Lectura de textos religiosos y narracion**: el modelo se entrenó sobre OpenBible en igbo, por lo que es adecuado para generar audiolibros y narraciones de escrituras con pronunciacion correcta de subpuntos y tonos.
- **Accesibilidad para hablantes de igbo**: conversion de texto a voz para lectores de pantalla y aplicaciones de accesibilidad en igbo, con audio de 48 kHz y despliegue offline en dispositivos modestos.
- **Contenido educativo en igbo**: generacion de material audio para aprendizaje del idioma, aprovechando el modelado de armonia vocalica y patrones tonales para pronunciacion didactica.
- **Locucion automatizada de bajo coste**: produccion de voces en off para videos, anuncios o podcasts en igbo con un fichero de ~41,9 MB, sin infraestructura GPU dedicada.
- **Integracion en asistentes de voz locales**: al ser 100% offline y ligero, puede embeberse en asistentes de voz para comunidades igbo-parlantes con conectividad limitada.
- **Prototipado rapido de TTS para idiomas de bajos recursos**: sirve como base reproducible (Apache 2.0) para investigadores que quieran adaptar la arquitectura Rápido DiT a otros idiomas africanos.
- **Sistemas de megafonia y anuncios automatizados**: sintesis de avisos y mensajes en igbo para transporte, comercio o servicios publicos, con latencia baja gracias a su tamano reducido.

## Benchmarks y rendimiento

Evaluado contra Meta MMS-1B-all (adaptador `ibo`) congelado sobre 100 frases retenidas de Google FLEURS (`ig_ng`) y 15 grabaciones de estudio retenidas de OpenBible Igbo:

| Suite de evaluacion | Muestras | Precision de caracteres ↑ | WER Murivo ↓ | CER Murivo ↓ | WER humano nativo ↓ | Brecha con paridad humana | RTF ↑ |
|---|---|---|---|---|---|---|---|
| Google FLEURS (`ig_ng`) | 100 frases | 76,8% | 60,3% | 23,2% | 42,2% | +18,1% | 13,6× tiempo real |
| OpenBible Studio (retenido) | 15 retenidas | 78,6% | 61,7% | 21,4% | 43,6% | +18,1% | 7,8× tiempo real |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero de pesos es de ~41,9 MB en FP16, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es sobredimensionada. La inferencia en CPU es viable.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual e incluso en dispositivos de bajos recursos.
- Opciones de despliegue: inferencia directa con PyTorch (`torch`, `soundfile`, `numpy`) mediante el script `infer.py` o la API `MurivoTTS`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: RTF de 13,6× en FLEURS y 7,8× en OpenBible Studio, es decir, genera audio entre 7,8 y 13,6 veces mas rapido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murivo-TTS 21M Igbo | ~20,9 M | no disponible | igbo | Apache 2.0 | Hugging Face |
| Meta MMS-1B-all (adaptador ibo) | ~1.000 M | no disponible | multilingue (incl. ibo) | no disponible en la informacion | Hugging Face |
| Rápido DiT (base) | no disponible | no disponible | no disponible | no disponible en la informacion | no disponible |

No se dispone de datos comparativos de benchmarks frente a otras alternativas TTS especificas para igbo en la informacion proporcionada. El unico punto de comparacion documentado es Meta MMS-1B-all, usado como referencia de evaluacion (WER humano nativo de 42,2% en FLEURS).

## Limitaciones y advertencias

- El modelo solo soporta igbo; no es multilingue.
- El checkpoint es de etapa 2 conversacional en el paso 1.800, por lo que puede no estar completamente convergido.
- El WER de 60,3% en FLEURS y 61,7% en OpenBible indica una tasa de error elevada en terminos absolutos, aunque el autor la presenta como cercana a la paridad humana (+18,1% de brecha).
- Riesgo de alucinacion acústica y errores de pronunciacion en palabras fuera del dominio de entrenamiento (textos religiosos y voz conversacional).
- La etapa 2 mantuvo congelada la columna DiT para evitar ruido de microfono; esto puede limitar la variedad de estilos y voces.
- No se documentan sesgos especificos, pero al entrenarse sobre OpenBible y Common Voice, puede reflejar sesgos de dominio y de los hablantes de esos corpus.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las licencias de los datasets de entrenamiento (OpenBible y Nigerian Common Voice) para produccion.
- No se documentan limitaciones de longitud de contexto; se desconoce el maximo de texto por inferencia.
- El repositorio muestra 0 descargas y 0 likes, lo que sugiere poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/samuelolubukun/murivo-tts-21m-igbo
- Dataset OpenBible: https://huggingface.co/datasets/multilingual-tts/open-bible
- Dataset Nigerian Common Voice: https://huggingface.co/datasets/benjaminogbonna/nigerian_common_voice_dataset
- Alineador forzado Meta MMS: https://huggingface.co/facebook/mms-1b-all
- Banner del modelo: https://huggingface.co/samuelolubukun/murivo-tts-21m-igbo/resolve/main/murivo-banner.jpg
- Muestra de audio 1: https://huggingface.co/samuelolubukun/murivo-tts-21m-igbo/resolve/main/sentence_1.wav
- Muestra de audio 2: https://huggingface.co/samuelolubukun/murivo-tts-21m-igbo/resolve/main/sentence_2.wav
- Muestra de audio 3: https://huggingface.co/samuelolubukun/murivo-tts-21m-igbo/resolve/main/sentence_3.wav

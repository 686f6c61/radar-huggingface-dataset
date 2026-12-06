# Scicom-intl/Clearline-NC-GPU

## Resumen

Clearline-NC-GPU es un modelo de supresión de ruido y mejora de voz (speech enhancement) diseñado para eliminar ruido de fondo manteniendo todas las voces presentes en la señal, no solo la del hablante principal. Lo desarrolla Scicom-intl (autor: Husein Zolkepli) y se publica bajo el pipeline `audio-to-audio` con pesos en safetensors y código PyTorch. Con 555 millones de parámetros, opera a 16 kHz mono, es causal y añade únicamente 10 ms de look-ahead, lo que lo hace apto tanto para procesamiento por lotes de grabaciones completas como para streaming en vivo.

El modelo es la versión 2 del modelo publicado en el paper *The Voice on the Line* (arXiv:2610.35272), afinado para conservar a todos los interlocutores en lugar de aislar a uno solo. Se presenta como el profesor (teacher) del modo de calidad de Clearline-NC-CPU y como alternativa GPU a esa variante CPU. Su relevancia actual radica en que ofrece cancelación de ruido causal de alta calidad (PESQ 2.719 en VoiceBank+DEMAND, DNSMOS 2.95 en grabaciones reales de DNS 2020) sin necesidad de enrollment ni de procesar la señal de forma bidireccional.

La arquitectura combina un FrameFormer de 1024 dimensiones y 16 capas con ventana de atención de 10 s, una LSTM sobre los frames de la llamada completa y un WavLM-Large causal entrenado en paralelo. El modelo recuerda la llamada entera, por lo que no conviene trocear las grabaciones, y para señales superiores a dos minutos recurre al motor de streaming del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FrameFormer (1024 dim, 16 capas, ventana de atencion de 10 s) + LSTM sobre frames + WavLM-Large causal |
| Parametros totales | 555.229.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de atencion de 10 s; memoria de la llamada completa via LSTM |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; el motor de streaming se ejecuta en media precision) |
| Idiomas soportados | no disponible (procesamiento de voz independiente del idioma) |
| Licencia | no disponible (sin definir; parte de los datos de entrenamiento son CC BY-NC) |
| Formato de pesos | safetensors (float32), codigo PyTorch |
| Frecuencia de muestreo | 16 kHz mono, entrada y salida |
| Latencia (streaming) | 10 ms de look-ahead, salida 10 ms por detras de la entrada |
| Tamano del repo | 2.4 GB |

## Arquitectura y entrenamiento

El modelo parte del diseño de *The Voice on the Line*: un FrameFormer de 1024 dimensiones y 16 capas con ventana de atención de 10 s que procesa representaciones de frame, una LSTM que recorre los frames de toda la llamada para mantener memoria global y un WavLM-Large causal entrenado junto al resto del sistema. La variante GPU v2 se obtiene afinando el modelo publicado originalmente para conservar a todos los hablantes en lugar de aislar a uno solo, y nunca recibe enrollment. El resultado es un modelo causal con 10 ms de look-ahead que puede operar en vivo o sobre grabaciones completas.

Los datos de entrenamiento concretos no se detallan en la información disponible, salvo que no se entrenó con VoiceBank, VCTK ni DEMAND, y que parte del corpus empleado es CC BY-NC (Expresso, EARS, WHAM!), lo que condiciona la licencia. La versión 2 incorpora una pérdida perceptual que mejora PESQ y DNSMOS a costa de un SI-SDR ligeramente inferior en VoiceBank respecto a la v1. No se especifica el número de tokens ni si hubo RLHF/DPO, algo que no aplica a un modelo de mejora de audio.

## Capacidades

- Supresión de ruido de fondo en voz a 16 kHz mono con salida audio-a-audio.
- Conservación de múltiples hablantes: una segunda voz solo pierde 0.7 dB, mientras que el babble de multitud se reduce 30 dB en clips de desarrollo.
- Procesamiento causal con 10 ms de look-ahead, apto para llamadas en vivo.
- Streaming en tiempo real por bloques de 20 ms con salida 10 ms por detrás de la entrada.
- Procesamiento de grabaciones completas de hasta dos minutos en una sola pasada.
- Procesamiento de grabaciones largas (más de dos minutos) mediante el motor de streaming del modelo base en media precisión.
- Acepta cualquier frecuencia de muestreo y número de canales en la línea de comandos, remuestreando a 16 kHz mono.
- No requiere enrollment ni selección de hablante objetivo.
- No soporta tool calling, agentes, visión ni audio generativo: es exclusivamente un modelo de mejora de voz.

## Casos de uso

- Atención al cliente en vivo: integrado en un agente de voz sobre GPU, el modelo limpia la señal del cliente y del agente con 10 ms de latencia, manteniendo ambas voces inteligibles en entornos ruidosos.
- Transcripción automática (ASR) en producción: al reducir ruido y babble antes de enviar el audio al motor STT, mejora la precisión en centros de llamadas con ruido de fondo variable.
- Grabación y archivado de reuniones: procesa la grabación completa en una pasada (hasta dos minutos) conservando a todos los participantes, sin necesidad de trocear la señal.
- Streaming de llamadas largas: para llamadas de más de dos minutos, el motor de streaming en media precisión procesa a tres veces tiempo real en 4.5 GB de una GPU, adecuado para pipelines de tiempo real.
- Voice agents y asistentes telefónicos: sustituye al modelo CPU cuando hay GPU disponible y se necesita mayor calidad perceptual (PESQ, DNSMOS) en la señal entregada al usuario.
- Preprocesado para modelos de reconocimiento de hablante o diarización: al preservar todas las voces y atenuar solo el ruido, sirve como etapa previa sin eliminar interlocutores secundarios.
- Limpieza de datasets de audio: procesamiento por lotes de corpus ruidosos con pesos float32 en GPU antes de usarlos para entrenamiento o evaluación.

## Benchmarks y rendimiento

Resultados del benchmark de cancelación de ruido de STT-API, con los mismos harness y conjuntos de test de la model card de Clearline-NC-CPU. Los modelos GPU y DeepFilterNet3 se ejecutan sobre archivos completos (o su stream, en el caso causal); GTCRN y Clearline-NC-CPU se ejecutan en streaming mediante sus plugins.

| Metrica | GTCRN | DeepFilterNet3 (archivo completo) | Clearline-NC-CPU (modo calidad) | Clearline-NC-GPU v1 | Clearline-NC-GPU v2 |
|---|---:|---:|---:|---:|---:|
| VoiceBank+DEMAND PESQ | 2.535 | 2.673 | 2.597 | 2.614 | **2.719** |
| VoiceBank+DEMAND SI-SDR | 14.6 dB | 15.0 dB | 16.8 dB | **18.0 dB** | 16.5 dB |
| VoiceBank+DEMAND ESTOI | 0.820 | 0.838 | 0.833 | 0.841 | **0.847** |
| DNS 2020 synthetic PESQ | 2.293 | 2.499 | 2.550 | 2.600 | **2.741** |
| DNS 2020 synthetic SI-SDR | 14.9 dB | 13.4 dB | 16.4 dB | **17.0 dB** | **17.0 dB** |
| DNS 2020 synthetic ESTOI | 0.872 | 0.897 | 0.898 | 0.908 | **0.916** |
| DNS 2020 real, DNSMOS overall | 2.75 | 2.87 | 2.77 | 2.84 | **2.95** |
| DNS 2020 real, DNSMOS speech | 3.07 | 3.18 | 3.06 | 3.13 | **3.23** |
| DNS 2020 real, DNSMOS background | 3.86 | 3.96 | 3.93 | 3.96 | **4.01** |

La v2 supera a la v1 en los tres corpus y a DeepFilterNet3 en PESQ y DNSMOS. La v1 mantiene un SI-SDR superior en VoiceBank, precio de la pérdida perceptual de la v2. Como referencia, NVIDIA RE-USE (bidireccional, grabación completa) obtiene PESQ 3.08 en VoiceBank+DEMAND, 3.45 en DNS 2020 synthetic y DNSMOS 3.26 en grabaciones reales; su entrenamiento incluye VCTK y DNS5, por lo que solo el último conjunto queda fuera de su entrenamiento.

## Requisitos de hardware

- Inferencia en float32 sobre GPU; el motor de streaming se ejecuta en media precisión.
- Memoria estimada: 4.5 GB de una GPU para el motor de streaming en media precisión (dato de la model card); los pesos float32 (555M parámetros) ocupan aproximadamente 2.2 GB, más overhead de activaciones.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; cualquier GPU con al menos 4.5 GB de VRAM libres debería poder ejecutar el motor de streaming en media precisión.
- Cabe en GPU de consumo con suficiente VRAM (por ejemplo, gamas con 6-8 GB o más), aunque no se confirma oficialmente.
- Despliegue: código PyTorch propio (`example.py` con `load`, `enhance`, `stream` y línea de comandos), más el motor de streaming del modelo base (`vi/stream.py`). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Throughput: el motor de streaming procesa a tres veces tiempo real en 4.5 GB de una GPU; la pasada completa sobre archivos de hasta dos minutos se realiza en una sola pasada.
- Fidelidad del streaming: en precisión simple, el motor en vivo reproduce la salida de archivo completo con una diferencia de 100 dB; en media precisión, 55.1 dB frente a una ejecución exacta sobre 600 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | PESQ VoiceBank+DEMAND | PESQ DNS 2020 synthetic | DNSMOS overall (real) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| Clearline-NC-GPU v2 | 555M | 10 s de atencion, memoria de llamada completa | 2.719 | 2.741 | 2.95 | no disponible | Hugging Face |
| Clearline-NC-CPU (modo calidad) | no disponible | no disponible | 2.597 | 2.550 | 2.77 | no disponible | Hugging Face |
| DeepFilterNet3 | no disponible | archivo completo | 2.673 | 2.499 | 2.87 | no disponible | no disponible |
| GTCRN | no disponible | streaming | 2.535 | 2.293 | 2.75 | no disponible | no disponible |
| NVIDIA RE-USE | no disponible | bidireccional, grabacion completa | 3.08 | 3.45 | 3.26 | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo orientado a GPU: para un solo núcleo de CPU dentro de un agente LiveKit, el autor recomienda Clearline-NC-CPU.
- Conserva todas las voces: si se necesita aislar solo al interlocutor principal, debe usarse voice-isolator.
- Licencia sin definir: parte de los datos de entrenamiento son CC BY-NC (Expresso, EARS, WHAM!), lo que impide confirmar el uso comercial.
- No se debe trocear una grabación: sobre 600 s, trozos de 60 s con 10 s de contexto solo coinciden con la salida sin cortar a 20.6 dB; para señales largas hay que usar el motor de streaming.
- La pasada completa en una sola vez está pensada para grabaciones de hasta dos minutos.
- La pérdida perceptual de la v2 reduce el SI-SDR en VoiceBank respecto a la v1 (16.5 dB frente a 18.0 dB).
- No se detallan sesgos conocidos, riesgo de alucinación (no aplica a un modelo de audio) ni limitaciones idiomáticas en la información disponible.
- No hay datos publicados sobre cuantizaciones distintas de float32 y media precisión.
- El paper de Clearline está pendiente de publicación (preprint).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scicom-intl/Clearline-NC-GPU
- Paper base: https://arxiv.org/abs/2610.35272
- Modelo base: https://huggingface.co/Scicom-intl/voice-isolator
- Versión CPU: https://huggingface.co/Scicom-intl/Clearline-NC-CPU
- Modelo VAD: https://huggingface.co/Scicom-intl/Clearline-VAD
- Colección Clearline: https://huggingface.co/collections/Scicom-intl/clearline-6ae3f6e7cbdc1a74fc801725
- Repositorio de código: no disponible (el código se distribuye dentro del repo de Hugging Face: `example.py`, `vi/stream.py`)
- Demo: no disponible

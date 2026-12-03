# sakasegawa/parakeet-tdt_ctc-0.6b-ja-dialogue-GGUF

## Resumen

parakeet-tdt_ctc-0.6b-ja-dialogue es un modelo de reconocimiento automático del habla (ASR) en japonés, especializado en audio conversacional y de diálogo. Se trata de una cuantización en formato GGUF del modelo original de DeNA (dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue), que a su vez es un ajuste fino del parakeet-tdt_ctc-0.6b-ja de NVIDIA, un reconocedor FastConformer entrenado para japonés.

La particularidad de este ajuste fino es que fue entrenado específicamente sobre backchannels (interjecciones de confirmación como "un" o "hai"), respuestas cortas, frases conversacionales y audio que solo contiene ruido, para el cual el modelo no transcribe nada. Esto lo hace especialmente adecuado para transcripción de diálogos reales, donde los modelos ASR genéricos suelen producir alucinaciones o transcribir ruidos de fondo.

Esta versión GGUF está empaquetada por el usuario sakasegawa para ejecutarse exclusivamente en speech.cpp (versión 0.9.4 o posterior), una implementación propia de inferencia de modelos de voz. No es compatible con llama.cpp, LM Studio, Ollama ni otras herramientas que leen GGUF, ya que el diseño del archivo es específico de speech.cpp. El modelo tiene 619 millones de parámetros y ofrece múltiples niveles de cuantización desde F16 hasta Q4_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder Conformer) con decodificador TDT/CTC y red de predicción LSTM |
| Parametros totales | 619.285.606 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | japonés (ja) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (formato propio de speech.cpp, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un FastConformer, una variante del encoder Conformer optimizada para ASR que combina atención multi-cabeza con convoluciones depthwise y reduce la secuencia temporal mediante subsampling. Incluye un decodificador híbrido TDT/CTC (Token-and-Duration Transducer y Connectionist Temporal Classification) con una red de predicción basada en LSTM y una red conjunta (joint network). El modelo base fue entrenado por NVIDIA (parakeet-tdt_ctc-0.6b-ja) y posteriormente ajustado por DeNA sobre datos de diálogo en japonés.

El ajuste fino de DeNA incorpora datos de backchannels, respuestas cortas, frases conversacionales y segmentos que contienen únicamente ruido, con el objetivo de que el modelo no genere transcripciones espurias en esos casos. La decodificación es greedy, replicando el comportamiento por defecto de NeMo. La model card no proporciona detalles sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en japonés con salida de texto.
- Generación de marcas de tiempo por token (opción `--timestamps`).
- Detección de actividad de voz (VAD) integrada mediante Silero VAD (opciones `--vad silero-vad` y `server_vad`).
- Manejo de audio conversacional: backchannels, respuestas cortas y frases de diálogo.
- Supresión de transcripción en segmentos que solo contienen ruido.
- Ejecución en un único archivo GGUF sin dependencias externas de pesos.
- Aceleración por Metal en macOS, Vulkan en Windows y Linux, y ejecución en CPU.
- Servidor HTTP integrado mediante `speech serve` con API documentada.
- No soporta tool calling, agentes, visión, audio de entrada más allá de ASR ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo está entrenado para diálogo, por lo que gestiona turnos cortos, interjecciones y silencios sin generar texto alucinado en segmentos de ruido, algo crítico en reuniones reales con pausas y ruido de fondo.
- Subtitulado de contenido audiovisual japonés: la opción `--timestamps` permite generar subtítulos sincronizados, y el VAD integrado segmenta automáticamente el audio de entrada.
- Análisis de atención al cliente: transcripción de conversaciones telefónicas o de chat de voz en japonés para su posterior análisis de calidad, con la ventaja de que los backchannels no se transcriben como texto espurio.
- Transcripción en dispositivos de borde: con el archivo Q4_K de 0.36 GB, el modelo cabe en hardware modesto y puede ejecutarse en CPU, lo que permite desplegarlo en entornos sin GPU dedicada.
- Integración en pipelines de datos: el servidor HTTP de speech.cpp permite exponer el modelo como servicio para procesar lotes de audio en un flujo de trabajo automatizado.
- Investigación en ASR conversacional: al ser un ajuste fino especializado en diálogo, sirve como referencia para comparar el comportamiento de modelos ASR genéricos frente a modelos adaptados a conversación.
- Prototipado rápido en macOS: la aceleración Metal permite ejecutar el modelo en un Apple Silicon sin configuración adicional, útil para pruebas de concepto.

## Benchmarks y rendimiento

La model card menciona que se midió el CER (Character Error Rate) de cada tipo de cuantización con speech-bench el 2026-12-02 sobre una GPU L40S con Vulkan, utilizando el dataset asr-ja-bench v1.1, que comprende 18.318 utterances (23,4 horas) de cinco conjuntos de test públicos japoneses (JSUT, JVNV, TEDxJP-10K, FLEURS y SpeechBSD). Sin embargo, la información proporcionada se interrumpe en la tabla de resultados y no incluye los valores numéricos de CER. Tampoco se proporcionan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,36 GB (Q4_K) y 1,24 GB (F16) de memoria, según el tipo de cuantización.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona una L40S para las mediciones de CER y un Apple M5 para las pruebas de precisión y memoria.
- Cabe en GPU de consumo: sí, con cualquier cuantización, dado el reducido tamaño del modelo (0,36-1,24 GB).
- Opciones de despliegue: exclusivamente speech.cpp (versión 0.9.4 o posterior para los archivos, 0.11.4 o posterior para el nombre del catálogo). No es compatible con llama.cpp, LM Studio, Ollama ni TGI.
- Aceleración: Metal en macOS, Vulkan en Windows y Linux, y CPU sin aceleración.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| sakasegawa/parakeet-tdt_ctc-0.6b-ja-dialogue-GGUF | 619 M | no disponible | ja | CC-BY-4.0 | GGUF (speech.cpp) | Hugging Face |
| dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue | 619 M | no disponible | ja | no disponible en la información | safetensors (NeMo) | Hugging Face |
| NVIDIA parakeet-tdt_ctc-0.6b-ja | 619 M | no disponible | ja | no disponible en la información | NeMo | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo reconoce japonés; el campo `language` de una petición solo se comprueba contra `ja`.
- No es compatible con llama.cpp, LM Studio, Ollama ni otras herramientas que leen GGUF; requiere speech.cpp 0.9.4 o posterior.
- El nombre del catálogo `parakeet-tdt_ctc-0.6b-ja-dialogue` solo funciona en speech.cpp 0.11.4 o posterior.
- En los archivos Q6_K, Q5_K y Q4_K, las matrices de la red de predicción y de la red conjunta se cuantizan a Q8_0 porque sus filas de 640 valores no son bloques completos de 256, lo que puede introducir diferencias menores respecto a F16.
- La decodificación es greedy, sin opción de beam search en la información disponible.
- No se han publicado datos sobre sesgos del modelo en la información proporcionada.
- Riesgo de alucinación: el ajuste fino está diseñado para suprimir la transcripción en segmentos de ruido, pero no se documentan tasas de error específicas para audio fuera de dominio.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero se debe verificar la licencia del modelo base original de DeNA y de NVIDIA.
- El modelo está pensado para ASR; no soporta otras tareas de lenguaje.

## Enlaces

- [Hugging Face: sakasegawa/parakeet-tdt_ctc-0.6b-ja-dialogue-GGUF](https://huggingface.co/sakasegawa/parakeet-tdt_ctc-0.6b-ja-dialogue-GGUF)
- [Modelo base: dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue](https://huggingface.co/dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue)
- [speech.cpp (repositorio)](https://github.com/nyosegawa/speech.cpp)
- [Documentación de FastConformer en speech.cpp](https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/fastconformer.md)
- [Documentación de la línea de comandos de speech.cpp](https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md)
- [Documentación del servidor de speech.cpp](https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md)
- [Dataset asr-ja-bench](https://huggingface.co/datasets/third-intelligence/asr-ja-bench)

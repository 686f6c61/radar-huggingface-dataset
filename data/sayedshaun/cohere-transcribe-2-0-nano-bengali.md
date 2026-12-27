# SayedShaun/cohere-transcribe-2.0-nano-bengali

## Resumen
SayedShaun/cohere-transcribe-2.0-nano-bengali es un ajuste fino completo de CohereLabs/cohere-transcribe-2.0-nano, el modelo de reconocimiento automatico del habla (ASR) de Cohere Labs, especializado en bengali (bangla). El modelo base no soporta bengali, por lo que este ajuste anade el idioma mediante 1.183,8 horas de audio etiquetado procedente de ocho corpus publicos (IndicVoices, OpenSLR-53, Vaani, Kathbath, Ben-10, Common Voice, Shrutilipi y FLEURS), con 728.628 clips y unos 3,7 pases de entrenamiento.

El modelo tiene 456.581.495 parametros y se distribuye en formato safetensors (repo de 2,8 GB) bajo licencia Apache-2.0. Es relevante porque ofrece una alternativa abierta y entrenable para transcripcion de bengali con un WER agregado de 13,68 en los conjuntos de test oficiales (Common Voice y FLEURS), aunque con una limitacion critica: los dialectos regionales de Ben-10 alcanzan un WER del 67,29 y no son utilizables en produccion.

El autor no es Cohere; se trata de un ajuste fino de la comunidad, no una version oficial del modelo. La arquitectura heredada es la de un modelo encoder-decoder de tipo transformer para speech-to-sequence (clase CohereAsrV2 en transformers), con soporte de timestamps solo de forma parcial y sin entrenamiento especifico en esta adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de speech-to-sequence (CohereAsrV2, clase `AutoModelForSpeechSeq2Seq`) |
| Parametros totales | 456.581.495 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto textual; se recomienda usar clips de 30 s o menos (ventana de audio) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors (sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | Bengali / Bangla (`bn`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Se partio del modelo base CohereLabs/cohere-transcribe-2.0-nano, un transformer encoder-decoder para ASR. Se anadieron 582 piezas de bengali al tokenizer y se actualizaron todos los pesos del encoder y del decoder, excepto los componentes de alineacion para timestamps y los embeddings del tokenizer original. La funcion de perdida combino un 0,7 de atencion y un 0,3 de CTC auxiliar (la cabeza CTC no se incluye en la publicacion).

El entrenamiento cubrio 1.183,8 horas de audio, con un primer pase y unos 2,7 pases adicionales usando SpecAugment y mostrando los clips de Ben-10 tres veces por pase. Los datos provienen de IndicVoices (606,7 h, 51,3%), OpenSLR-53 (214,1 h, 18,1%), Vaani (157,3 h, 13,3%), Kathbath (84,0 h, 7,1%), Ben-10 (52,7 h, 4,5%), Common Voice (34,3 h, 2,9%), Shrutilipi (27,9 h, 2,4%) y FLEURS bn_in (6,9 h, 0,6%). Se descartaron 45.457 clips de 774.085 totales por duracion (20.741), fuga de datos hacia dev/test (19.381) o texto inutilizable (5.335). No se empleo RLHF ni DPO.

## Capacidades
- Reconocimiento automatico del habla (ASR) para bengali en audio de hasta 30 segundos.
- Transcripcion con opcion de puntuacion: en modo con puntuacion, WER 14,6 frente a 14,7 en modo `no-punc` sobre 600 clips de test.
- Gestion de conversaciones o audios multi-segmento si se trocean en piezas de 8 a 15 segundos cortadas en pausas.
- Soporte multilingues: solo bengali (el modelo base no soportado bengali no conserva necesariamente sus idiomas originales en esta adaptacion).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline `automatic-speech-recognition` de transformers.
- Sin soporte fiable de timestamps: las partes de alineacion no se entrenaron para bengali.
- Sin soporte de tool calling, agentes ni capacidades multimodales de vision/audio aparte del ASR.

## Casos de uso
- **Transcripcion de entrevistas y focus groups en bengali**: el modelo puede procesar clips de hasta 30 segundos y, si se trocean en piezas de 8 a 15 segundos cortadas en pausas, reconstruir transcripciones completas con un WER de entorno al 14% en audio limpio, adecuado para generar borradores revisados por humanos.
- **Subtitulado de contenido audiovisual en bengali**: con un pipeline que segmente el audio por silencios y ejecute el modelo por lotes, se obtienen subtitulos con puntuacion y CER cercano al 3,5% en conjuntos como Common Voice y FLEURS.
- **Sistemas de atencion al cliente en bengali con revision humana**: la salida se puede usar como transcripcion de referencia para agentes humanos, siempre que se aplique una capa de revision en casos sensibles dado el riesgo de alucinacion y de repeticiones.
- **Indexacion y busqueda de podcasts o audio educativo**: extraer texto de grabaciones de clase de 5,7 s de media (el modelo esta entrenado con clips de 3,5 a 16 s) permite construir un indice buscable sobre grabaciones bengali.
- **Investigacion en ASR de bajo recurso**: el modelo sirve como punto de partida (checkpoint base) para nuevos ajustes con datasets bengali adicionales o dialectos, ya que el tokenizer admite 582 nuevas piezas y el codigo de entrenamiento es abierto bajo Apache-2.0.
- **Evaluacion comparativa de ASR en bengali**: por su licencia Apache-2.0 y sus resultados publicados con Common Voice, FLEURS, Kathbath, IndicVoices, OpenSLR-37 y Ben-10, se puede emplear como linea base en estudios de reconocimiento en idiomas indios.
- **Transcripcion de mensajes de voz en aplicaciones**: con audio de 3 a 16 segundos, tipico de mensajeria, el modelo cubre el dominio de entrenamiento con un WER de 9,71 en Kathbath (validacion).

## Benchmarks y rendimiento
Evaluacion con decodificacion greedy, prompt `<|nopnc|>`, `no_repeat_ngram_size=6`, ignorando mayusculas y puntuacion.

| Fuente | Conjunto | Clips | Horas | WER (%) | CER (%) |
|---|---|---|---|---|---|
| Common Voice | test | 9.402 | 16,7 | 13,28 | 3,33 |
| FLEURS `bn_in` | test | 911 | 3,4 | 15,64 | 4,56 |
| Kathbath | validation | 2.236 | 4,1 | 9,71 | 1,87 |
| IndicVoices | validation | 4.005 | 6,6 | 13,56 | 4,83 |
| OpenSLR-37 | no usado en entrenamiento | 1.846 | 2,9 | 21,47 | 4,35 |
| Ben-10 (dialectos regionales) | validation | 1.666 | 8,0 | 67,29 | 41,60 |
| **Test oficiales (Common Voice + FLEURS)** | **test** | **10.313** | **20,1** | **13,68** | **3,54** |

- No aparece ninguna frase de estos conjuntos en los datos de entrenamiento.
- Se usaron conjuntos de validacion cuando la fuente no tiene split de test oficial; 200 clips de cada validacion se emplearon tambien para monitorizar el entrenamiento.
- Se excluyeron nueve clips de test de mas de 30 segundos.
- OpenSLR-53, Vaani y Shrutilipi no tienen datos apartados, por lo que no se puntuan.
- No se publican comparaciones con otros modelos ASR de bengali en la informacion disponible.

## Requisitos de hardware
- **VRAM estimada**: no hay datos publicados; con 456,6 millones de parametros, la inferencia en fp16 ronda los ~1 GB de pesos y en fp32 unos ~1,8 GB, mas activaciones y cache, de manera orientativa; no se especifica en la model card.
- **GPU recomendadas**: no disponibles; por tamano, cabe en GPUs consumer actuales (por ejemplo, 8-12 GB de VRAM), aunque no se ha verificado throughput.
- **Consumer GPU**: el modelo cabe en principio en GPUs consumer con 4-8 GB o mas en fp16, pero no hay mediciones publicadas.
- **Opciones de despliegue**: transformers >= 5.27 con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles; el autor declara explicitamente que la velocidad de inferencia no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SayedShaun/cohere-transcribe-2.0-nano-bengali | 456,6 M | Clips <= 30 s | Apache-2.0 | Hugging Face (0 descargas, 0 likes) | Ajuste comunitario, solo bengali, WER 13,68 en test oficiales |
| CohereLabs/cohere-transcribe-2.0-nano | No disponible | No disponible | Apache-2.0 | Hugging Face | Modelo base; no soporta bengali segun la card |
| Otros ASR bengali (Whisper-large, IndicWhisper, etc.) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | Sin datos comparativos en la fuente |

No hay datos suficientes para comparar WER frente a Whisper u otros ASR de bengali; la comparativa se limita al modelo base y a la ausencia de benchmarks alternativos en la informacion disponible.

## Limitaciones y advertencias
- **Dialectos regionales**: no utilizables; WER del 67,29 y CER del 41,60 en Ben-10.
- **Repeticiones**: el modelo puede quedarse en bucle repitiendo palabras; el autor recomienda mantener `no_repeat_ngram_size=6` activado en la generacion.
- **No probado**: audio ruidoso o de telefono, velocidad de inferencia y los idiomas originales del modelo base, que probablemente han empeorado.
- **Timestamps**: las partes de alineacion no se entrenaron para bengali; no deben fiarse.
- **Longitud de audio**: se recomienda usar clips de 30 s o menos; para audios largos, trocear en pausas en piezas de 8 a 15 s.
- **Verificacion humana**: el propio autor recomienda revision humana donde los errores importen.
- **Distribucion y visibilidad**: 0 descargas y 0 likes en el momento de la consulta; es un ajuste comunitario no oficial de Cohere.
- **Licencias de datos**: los datasets de entrenamiento tienen sus propias licencias, distintas de la Apache-2.0 del modelo.
- **Rendimiento en produccion**: sin mediciones de latencia, throughput ni pruebas en dominios reales; el CER del 3,5% agregado no garantiza robustez en audio telefonico o con ruido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SayedShaun/cohere-transcribe-2.0-nano-bengali
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- Shrutilipi: https://huggingface.co/datasets/ai4bharat/Shrutilipi
- Vaani: https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- Ben-10: https://huggingface.co/datasets/bengaliAI/Ben-10
- FLEURS: https://huggingface.co/datasets/google/fleurs
- OpenSLR-53: https://www.openslr.org/53/
- Common Voice: https://commonvoice.mozilla.org/

# YuCeong-May/Unified-TS-ASR

## Resumen

Unified-TS-ASR es una colección de checkpoints de investigación para reconocimiento automático del habla dirigido a un hablante objetivo (target-speaker ASR) en mezclas de dos hablantes en mandarín. Lo desarrolla el usuario YuCeong-May y se publica en Hugging Face bajo licencia Apache 2.0. El modelo resuelve el problema de transcribir únicamente la voz de un hablante designado dentro de una grabación con múltiples voces solapadas, algo crítico en reuniones, entrevistas o grabaciones de vigilancia.

La aproximación es inusual: en lugar de depender exclusivamente de un embedding de hablante, el sistema acepta tres modalidades de guía (cue): un texto conocido que aparece en el discurso del hablante objetivo (text cue de 2 a 5 caracteres chinos), una locución de inscripción (enrollment utterance) del mismo hablante, o ambas combinadas. La arquitectura es un Conformer con objetivo CTC, con módulos específicos para inyectar la información de guía mediante cross-attention o condicionamiento FiLM.

El repositorio, de 1,6 GB, incluye once variantes de checkpoint que cubren desde modelos solo texto hasta modelos duales que fusionan ambas señales. Es relevante ahora porque demuestra que la información léxica (una palabra conocida del hablante) puede complementar o sustituir a la información biométrica del hablante, abriendo una vía más práctica para escenarios donde no hay una muestra limpia de enrollment.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (encoder acústico) con módulos de guía por cross-attention y condicionamiento FiLM |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; features de 25 ms con salto de 10 ms) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (estado DeepSpeed), acompañado de `config.yaml`; no es safetensors ni GGUF |

Otros datos técnicos relevantes: frecuencia de muestreo de 16 kHz, features de 80 bancos de filtros, tokenizador de caracteres con 8.408 entradas, cue de texto de 2 a 5 caracteres chinos, y evaluación sobre mezclas de dos hablantes.

## Arquitectura y entrenamiento

El backbone acústico es un Conformer con objetivo de entrenamiento CTC. Sobre él se añaden módulos de condicionamiento según la variante:

- **Modelos text-cue**: la cue de texto se codifica con `KeywordTransformerEncoderDae` y se inyecta en `ConformerKceEncoderDae` mediante cross-attention.
- **Modelos speaker-enrollment**: hay dos familias. La variante *embedding-free* usa cross-attention directa sobre las features de enrollment sin encoder de hablante preentrenado; la variante con *embedding* emplea embeddings online CAM++ de 192 dimensiones con condicionamiento FiLM (requiere un encoder de verificación de hablante chino congelado, cuya ruta de inicialización es local al proyecto).
- **Modelos dual-cue**: `unified-ts-asr-concat` concatena las representaciones de ambas cues antes de condicionar el encoder; `unified-ts-asr-parallel` procesa las dos rutas con fusión paralela.

Las variantes text-cue exploran distintas tasas de muestreo negativo de la cue (`positive_prob` de 0,7 y 0,5), y algunas añaden una cabeza auxiliar de clasificación de hablante con distintos pesos y regularización. La variante *embedding-free-low-frame* reduce los frames de enrollment con `enroll_lfr_m: 3` y `enroll_lfr_n: 3`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (en un modelo CTC no es lo habitual).

## Capacidades

- Reconocimiento automático del habla en mandarín sobre mezclas de dos hablantes.
- Selección del hablante objetivo mediante tres modalidades: text cue, enrollment speech o ambas.
- Evaluación configurable: los modelos duales pueden operar en modo solo texto, solo enrollment, ambas cues o sin cue.
- Codificación de cues de texto de 2 a 5 caracteres chinos mediante cross-attention.
- Condicionamiento por embedding de hablante (CAM++ de 192 dimensiones) o por cross-attention directa sobre frames de enrollment.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- **Transcripción de reuniones con solapamiento de voces**: dado un fragmento de audio donde dos personas hablan a la vez, el modelo transcribe solo al hablante designado usando una palabra conocida de su intervención o una muestra previa de su voz.
- **Actas y minutas selectivas**: en una grabación de sala con varios participantes, se puede aislar la transcripción de un participante concreto (por ejemplo, el moderador) pasando una cue textual o un enrollment de unos segundos.
- **Verificación de contenido en llamadas**: en atención al cliente o líneas de soporte, transcribir solo al cliente o solo al agente según se proporcione una cue de texto o una locución de enrollment.
- **Sistemas de subtitulado para entrevistas**: en entrevistas de dos personas, generar subtítulos del entrevistado usando una muestra de su voz o una palabra clave de su discurso.
- **Análisis forense de grabaciones**: extraer la transcripción de un sospechoso o testigo concreto en una mezcla, aportando una cue textual conocida o un enrollment grabado.
- **Investigación en separación y ASR multihablante**: como baseline reproducible para comparar métodos de condicionamiento por texto frente a enrollment en el dataset de evaluación publicado.
- **Prototipos de asistencia a personas con discapacidad auditiva**: transcripción en tiempo casi real del hablante relevante en entornos ruidosos con múltiples voces, condicionando con una cue conocida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1,6 GB, lo que sugiere checkpoints de tamaño moderado (no se detalla el número de parámetros).
- VRAM estimada para inferencia: no disponible; orientativamente, un Conformer CTC de tamaño medio suele caber en 4-8 GB en fp16, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el uso de DeepSpeed en el entrenamiento no implica requisitos de inferencia elevados, pero no hay datos.
- Opciones de despliegue: no es compatible con `AutoModel.from_pretrained()` de Transformers; requiere las clases personalizadas de estilo FunASR del repositorio de código. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, cabría comparar con otros sistemas de target-speaker ASR (por ejemplo, aproximaciones basadas en separación de fuentes o en enrollment con ECAPA/CAM++), pero no se dispone de cifras para una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo de investigación: los checkpoints están pensados para experimentación, no para producción sin validación adicional.
- Solo mandarín: no hay soporte multilingüe.
- Restringido a mezclas de dos hablantes; el comportamiento con tres o más voces no está documentado.
- Requiere reconstrucción manual: hay que emparejar `config.yaml` y `model.pt` y disponer del código del repositorio; varias rutas del YAML (manifests locales, configuración de DeepSpeed, ruta de inicialización de CAM++) apuntan al entorno original y deben sustituirse.
- La variante con CAM++ necesita un encoder de verificación de hablante chino congelado de 192 dimensiones que no se incluye en el repositorio.
- Riesgo de alucinación y errores de transcripción en condiciones de ruido o solapamiento severo; no hay métricas publicadas que cuantifiquen ese riesgo.
- La cue de texto debe ser contigua y de 2 a 5 caracteres chinos; cues más largas o no presentes en el discurso del objetivo pueden degradar el resultado.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo no incluye garantías ni soporte.
- Sesgos: no se documentan sesgos conocidos, pero al estar entrenado solo en mandarín y en un dominio acústico concreto, la generalización a otros dialectos o acentos no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuCeong-May/Unified-TS-ASR
- Dataset de evaluación: https://huggingface.co/datasets/YuCeong-May/Unified-TS-ASR-Eval
- Código: https://github.com/YuCeong-May/Unified-TS-ASR

# sabatb72/class-forcedalign

## Resumen

`class-forcedalign` es un sistema de alineamiento forzado (forced alignment) de audio y transcripcion desarrollado por el usuario sabatb72. Su objetivo es obtener marcas temporales a nivel de emision (utterance) y de palabra a partir de una grabacion y su transcripcion, en escenarios especialmente dificiles: aulas ruidosas donde coexisten voces infantiles y adultas. No es un modelo unico, sino un ensemble que combina las salidas de varios alineadores y las fusiona mediante votacion.

El paquete se distribuye como libreria de Python (`class_forcedalign`) bajo licencia Apache 2.0 y esta orientado a un unico idioma, el ingles. El repositorio de Hugging Face no almacena pesos propios (tamano de 0,0 GB); el componente descarga y orquesta modelos externos como Wav2Vec2, Parakeet, Qwen3-ASR/ForcedAligner y WhisperX.

Su relevancia radica en que el alineamiento forzado es un paso critico en pipelines de analisis de habla en educacion, transcripcion diarizada y evaluacion de pronunciacion, y los alineadores convencionales suelen degradarse con ruido de fondo y multiples hablantes. La propuesta de ensemble busca mitigar esa fragilidad combinando varios sistemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de alineadores forzados (Wav2Vec2, Parakeet TDT, Qwen3-ASR + Qwen3-ForcedAligner, WhisperX, BEACON) |
| Parametros totales | no disponible (depende de los modelos externos orquestados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo no contiene pesos; se distribuye como paquete Python) |

## Arquitectura y entrenamiento

El sistema no entrena un modelo propio, sino que actua como capa de orquestacion y fusion sobre cuatro alineadores externos: `aadel4/Wav2vec_Classroom_WSP_FT` (Wav2Vec2 ajustado a habla de aula), `nvidia/parakeet-tdt-0.6b-v3`, `Qwen/Qwen3-ASR-1.7B` junto con `Qwen/Qwen3-ForcedAligner-0.6B`, y `WhisperX` con `Systran/faster-whisper-large-v2`, ademas de `BEACON`. Cada modelo produce sus propias marcas temporales y el sistema las combina mediante votacion para obtener el `start`/`end` final a nivel de emision, conservando tambien las marcas individuales de cada modelo (`start_w2v`, `start_parakeet`, `start_qwen`, `start_whisperx`, etc.).

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo ajuste con RLHF o DPO, ya que el proyecto no entrena pesos propios. La innovacion tecnica destacable es precisamente el esquema de ensemble con votacion, pensado para robustecer el alineamiento frente a ruido y voces mixtas de ninos y adultos, un escenario donde los alineadores individuales tienden a fallar.

## Capacidades

- Alineamiento forzado de audio con transcripcion, devolviendo marcas temporales a nivel de emision y de palabra.
- Salida unificada en una tabla (DataFrame) exportable a CSV, con columnas de inicio y fin por emision.
- Nivel de granularidad configurable: `utterance`, `word` o `both`.
- Acepta audio en varios formatos: fichero de audio, array de NumPy o diccionario de audio de `datasets`.
- Acepta transcripcion en CSV o DataFrame con columna `text`, con `start`/`end` aproximados opcionales, o texto plano con una emision por linea.
- Fusion por votacion de las marcas temporales de cuatro alineadores distintos.
- Registro de log de la salida de cada modelo, con opcion `quiet=False` para inspeccion completa.
- Capacidad de ejecucion en GPU (`device="cuda"`).

## Casos de uso

- Analisis de habla en aulas: el sistema esta disenado especificamente para grabaciones ruidosas con ninos y adultos, por lo que resulta adecuado para investigacion educativa donde se necesita segmentar y temporizar intervenciones de alumnos y docentes.
- Transcripcion diarizada con marcas temporales: al devolver `start`/`end` por emision, puede alimentar pipelines de subtitulado o de analisis conversacional que requieran sincronizacion precisa entre texto y audio.
- Evaluacion de pronunciacion y fluidez: las marcas a nivel de palabra (`start_end_word`) permiten medir duraciones, pausas y ritmo en estudios de adquisicion del lenguaje.
- Generacion de subtitulos SRT/VTT: la tabla resultante con inicio y fin por emision se puede transformar directamente en subtitulos sincronizados.
- Control de calidad de transcripciones: comparar las marcas de los distintos modelos (`start_w2v`, `start_parakeet`, etc.) permite detectar segmentos donde los alineadores discrepan y revisar manualmente esas zonas.
- Investigacion en procesamiento de habla: sirve como linea base de ensemble para comparar el rendimiento de alineadores individuales frente a la fusion por votacion en condiciones de ruido.
- Extraccion de caracteristicas temporales para modelos posteriores: las duraciones por palabra y emision pueden usarse como features en tareas de clasificacion de habla o analisis de interaccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al orquestar modelos como Whisper large-v2, Qwen3-ASR-1.7B y Parakeet 0.6B, el consumo agregado sera sustancialmente mayor que el de un unico alineador, aunque no se especifica cifra.
- GPU recomendadas: no disponible; el ejemplo de uso indica `device="cuda"`, por lo que se asume soporte de GPU NVIDIA.
- Cabe en GPU de consumo: no disponible; depende de los modelos descargados y de si se ejecutan secuencialmente o en paralelo.
- Opciones de despliegue: paquete Python `class_forcedalign` instalable con `pip install "class-forcedalign[all]"`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| class-forcedalign | Ensemble de alineadores | no disponible (orquesta modelos externos) | no disponible | Apache 2.0 | Paquete Python + repo HF sin pesos |
| WhisperX | Alineador forzado sobre Whisper | depende de Whisper (large-v2 ~1.5B) | no disponible | MIT (WhisperX) / MIT (Whisper) | Codigo abierto en GitHub |
| Qwen3-ForcedAligner-0.6B | Alineador forzado | 0.6B | no disponible | no disponible | Hugging Face |
| Parakeet TDT 0.6B v3 | ASR/alineamiento | 0.6B | no disponible | no disponible | Hugging Face (NVIDIA) |

La comparativa es aproximada: `class-forcedalign` no es un modelo de pesos unicos, sino un envoltorio que combina varios de estos sistemas, por lo que su rendimiento dependera de los modelos subyacentes y del esquema de votacion.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El repositorio no contiene pesos propios (0,0 GB); requiere descargar varios modelos externos, con las implicaciones de licencia y almacenamiento que ello conlleva.
- No se han publicado benchmarks, por lo que el rendimiento real del ensemble frente a alineadores individuales no esta cuantificado.
- El proyecto tiene 0 descargas y 0 likes, lo que indica una adopcion nula y ausencia de validacion comunitaria.
- Al depender de multiples modelos, los requisitos de VRAM y el tiempo de ejecucion seran mayores que los de un unico alineador; no se documentan cifras.
- Riesgo de alucinacion o desalineamiento en segmentos con ruido extremo o solapamiento de voces; la propia documentacion indica que las emisiones que no se pueden alinear se dejan vacias.
- No se especifican sesgos conocidos ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El codigo de la libreria `class_forcedalign` no se detalla en la informacion disponible; conviene revisar el repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sabatb72/class-forcedalign
- Wav2Vec2 classroom: https://huggingface.co/aadel4/Wav2vec_Classroom_WSP_FT
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Qwen3-ForcedAligner-0.6B: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- WhisperX (GitHub): https://github.com/m-bain/whisperX
- Faster-Whisper large-v2: https://huggingface.co/Systran/faster-whisper-large-v2
- BEACON (GitHub): https://github.com/MagicLuke/BEACON

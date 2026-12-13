# PyRin/nemotron-3.5-asr-streaming-0.6b-lid

## Resumen

Nemotron LID v1.0 es un modelo de identificacion de idioma hablado (spoken language identification, LID) derivado del modelo de reconocimiento automatico del habla NVIDIA Nemotron 3.5 ASR Streaming 0.6B. Lo publica el usuario independiente PyRin en Hugging Face como un fine-tuning especializado: en lugar de transcribir audio, devuelve una distribucion de probabilidad sobre 100 etiquetas de idioma. El modelo opera en modo streaming, comienza a emitir decisiones tras un segundo de audio y actualiza cada 200 ms, lo que lo hace adecuado para enrutamiento de llamadas, subtitulado en vivo o seleccion de modelo ASR por idioma.

Tecnicamente no es un modelo completo: el checkpoint conserva las 16 primeras capas del encoder del modelo base de NVIDIA, con un bloque feed-forward ajustado en la capa 16, y anade un clasificador de atencion temporal que combina las salidas de las capas 8, 12 y 16. El mismo fichero incluye clasificadores de rechazo (abstencion) y de cambio de idioma. El decoder ASR del modelo original no se utiliza. El checkpoint pesa 1.645,7 MB en FP32 y existe una variante empaquetada en 4 bits de 233,1 MB.

Es relevante porque cubre 100 idiomas hablados con una huella pequena (411 millones de parametros en safetensors) y ofrece tres modos de decision (strict, cached y adaptive) con precision top-1 declarada de hasta el 73,93 % en FP32. La licencia es OpenMDW 1.1 y el modelo se distribuye con un modulo de inferencia propio (`nemotron_lid.py`) que requiere una version fijada de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (16 primeras capas de Nemotron 3.5 ASR Streaming 0.6B) con clasificador de atencion temporal sobre las capas 8, 12 y 16; clasificadores adicionales de rechazo y de cambio de idioma |
| Parametros totales | 411.393.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de decision de 1 segundo con actualizaciones cada 200 ms (hops de 320 muestras a 16 kHz) |
| Tipos de cuantizacion | FP32 (por defecto) y empaquetado 4-bit en grupos de 32 (185 matrices grandes); el cargador Q4 expande a BF16/FP32 en el arranque, sin kernel 4-bit dedicado |
| Idiomas soportados | 100 idiomas hablados (etiquetas de idioma); audio de entrada a 16 kHz mono |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder del ASR streaming de NVIDIA, pero truncado a 16 capas y con la capa 16 modificada mediante un bloque feed-forward ajustado. Sobre las representaciones de las capas 8, 12 y 16 se aplica un clasificador de atencion temporal que produce la distribucion sobre las 100 etiquetas de idioma. El checkpoint incorpora ademas un clasificador de rechazo aprendido (para abstenerse cuando el audio no es habla soportada o es silencio) y un detector de cambio de idioma, usados por el modo adaptive. El decoder ASR y los ficheros de entrenamiento del modelo base no son necesarios para la inferencia.

Los datos de ajuste citados en la model card son google/fleurs, TalTechNLP/voxlingua107_wds, facebook/omnilingual-asr-corpus y prathoshap/sushrota-sanskrit-asr-data. No se detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo RLHF o DPO; esa informacion no esta disponible. La innovacion principal es el diseno de streaming con tres modos de agregacion temporal: strict (solo el ultimo segundo), cached (ultimo segundo con historial causal del encoder) y adaptive (mezcla de ambas estimaciones ponderada por confianza relativa, con rechazo y deteccion de cambio aprendidos).

## Capacidades

- Identificacion de idioma hablado con distribucion de probabilidad sobre 100 etiquetas.
- Procesamiento en streaming: primera decision tras 1 segundo de audio y actualizaciones cada 200 ms.
- Tres modos de salida: strict, cached y adaptive (por defecto).
- Deteccion de cambio de idioma dentro de una misma emision (campo `change`).
- Abstencion o rechazo ante silencio, ruido de fondo o habla no soportada (campo `language` nulo cuando se retiene la decision).
- Umbral de confianza configurable mediante `min_confidence`.
- API Python con `detect` (fichero o muestras PCM) y `stream` (paquetes en vivo), con `reset()` entre grabaciones.
- Entrada de audio normalizada mono a 16 kHz; el modo fichero remezcla y remuestrea automaticamente.
- No realiza transcripcion: es exclusivamente un clasificador de idioma.

## Casos de uso

- Enrutamiento de llamadas en centros de contacto: el modelo identifica el idioma del interlocutor en el primer segundo y permite derivar la llamada al agente o al modelo ASR adecuado, con actualizaciones cada 200 ms si el cliente cambia de idioma.
- Seleccion dinamica de modelo ASR en pipelines multilingues: usar la salida LID para escoger el modelo de transcripcion o el prompt de idioma antes de invocar un ASR, reduciendo errores de transcripcion en entornos con varios idiomas.
- Subtitulado y transcripcion en directo: integrado en un pipeline de streaming, etiqueta cada segmento con su idioma para que el motor de subtitulos aplique el modelo y el vocabulario correctos en tiempo real.
- Analitica de contenido audiovisual: procesar archivos de audio o video para estimar la distribucion de idiomas de una grabacion completa mediante `detect`, util en catalogacion de archivos y moderacion.
- Asistentes de voz y dispositivos embebidos: con la variante Q4 (233,1 MB) el modelo cabe en dispositivos con recursos limitados y permite decidir el idioma de respuesta antes de cargar un modelo generativo mayor.
- Monitorizacion de calidad y cumplimiento: detectar cambios de idioma o idiomas no soportados en grabaciones para disparar revisiones humanas, usando el clasificador de rechazo para descartar silencio y ruido.
- Investigacion en linguisticas y corpus multilingues: etiquetar automaticamente grandes colecciones de audio con 100 clases de idioma y umbrales de confianza ajustables.

## Benchmarks y rendimiento

Resultados declarados en la model card (top-1 sobre 16.000 decisiones solapadas, con abstenciones incluidas; 10 grabaciones de 4 segundos por idioma, FLEURS en 83 idiomas y VoxLingua107 en 17):

| Modo | Top-1 FP32 | Top-1 Q4 |
|---|---:|---:|
| strict | 54,85 % | 52,17 % |
| cached | 73,93 % | 72,26 % |
| adaptive (por defecto) | 73,48 % | 72,05 % |

En un conjunto separado de 1.660 grabaciones nuevas en 83 idiomas, la precision en modo adaptive fue del 72,68 % en FP32 y del 70,11 % en Q4. La agregacion de `detect` sobre la grabacion completa no tiene benchmark de precision propio. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP32 ocupa 1.645,7 MB en disco y en memoria; la variante Q4 ocupa 233,1 MB en disco, pero el cargador la expande a BF16 (encoder en CUDA) o FP32 (CPU y clasificador), por lo que el ahorro de VRAM no esta medido.
- GPU recomendadas: cualquier GPU CUDA con al menos unos pocos GB libres; el modelo elige CUDA automaticamente y permite forzar CPU con `device="cpu"`.
- Cabe en GPU de consumo: si, incluidas RTX 4090 y tarjetas de gama media con suficiente memoria; en CPU funciona en FP32.
- Despliegue: modulo propio `nemotron_lid.py` con Transformers en version fijada y `huggingface-hub>=2.4,<3`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la variante Q4 no tiene kernel 4-bit dedicado y que las reducciones de latencia o VRAM no se han medido. El CLI procesa ficheros sin ritmo en tiempo real; la API Python acepta paquetes en vivo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PyRin/nemotron-3.5-asr-streaming-0.6b-lid | Clasificador LID streaming | 411 M | ventana de 1 s, updates cada 200 ms | 100 idiomas hablados | openmdw-1.1 | Hugging Face |
| nvidia/nemotron-3.5-asr-streaming-0.6b | ASR streaming multilingue | 0,6 B (nominal) | streaming | 32 locales soportados (tokenizer con 40) | no disponible en la informacion | Hugging Face |
| VoxLingua107 (referencia de dataset) | Dataset de identificacion de idioma | no aplica | no aplica | 107 idiomas | no disponible | usado como fuente de evaluacion |

La comparacion con otros clasificadores LID dedicados (por ejemplo, variantes de VoxLingua107 o modelos de identificacion de idioma de tamanos similares) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La independencia de hablante no se ha establecido; el rendimiento puede variar con las condiciones de grabacion.
- El modo strict baja al 54,85 % de top-1 en FP32, muy por debajo de cached y adaptive; elegir mal el modo degrada mucho la precision.
- La distribucion de salida esta condicionada a las etiquetas soportadas, incluso durante la abstencion; silencio, ruido de fondo o habla no soportada pueden producir puntuaciones muy concentradas.
- `detect` agrega todas las ventanas utiles de la grabacion y no estima el tiempo por idioma; esa agregacion no tiene benchmark de precision separado.
- Riesgo de confusion entre idiomas cercanos y de falsos cambios de idioma; el detector de cambio solo es aprendido en modo adaptive, y los demas modos usan una regla de confirmacion simple.
- El modelo no transcribe; no debe usarse como ASR.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; no se detallan en la informacion las restricciones concretas.
- Requiere Python 3.12, una version fijada de Transformers y revisar `nemotron_lid.py` antes de ejecutarlo, ya que es codigo de inferencia personalizado descargado del Hub.
- El checkpoint Q4 no aporta aceleracion real: se expande a punto flotante al arrancar y no hay kernel 4-bit.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y es un modelo de investigacion independiente, no oficial de NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PyRin/nemotron-3.5-asr-streaming-0.6b-lid
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- README en japones: https://huggingface.co/PyRin/nemotron-3.5-asr-streaming-0.6b-lid/blob/main/README.ja.md
- Modulo de inferencia: https://huggingface.co/PyRin/nemotron-3.5-asr-streaming-0.6b-lid/blob/main/nemotron_lid.py
- Documentacion del modelo base en transcribe.cpp: https://github.com/.../transcribe.cpp/docs/models/nemotron-3.5-asr-streaming-0.6b.md (ruta citada en los resultados de busqueda)
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset VoxLingua107: https://huggingface.co/datasets/TalTechNLP/voxlingua107_wds
- Dataset Omnilingual ASR Corpus: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Dataset Sushrota Sanskrit ASR: https://huggingface.co/datasets/prathoshap/sushrota-sanskrit-asr-data

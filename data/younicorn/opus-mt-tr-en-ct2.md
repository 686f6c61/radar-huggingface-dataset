# Younicorn/opus-mt-tr-en-CT2

## Resumen

`opus-mt-tr-en-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-tr-en`, publicada por el usuario Younicorn. Se trata de un modelo neuronal de traduccion de turco a ingles basado en la arquitectura Marian (transformer encoder-decoder) propia de la familia OPUS-MT, optimizado para inferencia con la libreria CTranslate2 mediante cuantizacion en 8 bits.

El repositorio incluye dos variantes de pesos: `float16/` (157 MB) e `int8_float16/` (82 MB), que el usuario puede cargar con distintos tipos de computo (`float16`, `bfloat16`, `int8_float16`, `int8`, `float32`, etc.) en tiempo de carga. Su relevancia practica radica en que ofrece un modelo de traduccion muy ligero (0,2 GB de repositorio) con velocidad de decenas a centenares de frases por segundo en GPU, sin perdida apreciable de calidad (59,77 chrf en int8_float16 frente a 59,30 en float16 sobre fleurs-tr-en).

El modelo resuelve la tarea de traduccion turco-ingles en entornos con recursos limitados, donde el despliegue de un modelo original de Hugging Face con PyTorch resulta mas pesado. No se dispone de datos sobre el numero de parametros del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, familia OPUS-MT) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPUs) |
| Idiomas soportados | Turco (tr) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (dos carpetas: `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es una conversion a CTranslate2 de `Helsinki-NLP/opus-mt-tr-en`, un modelo de traduccion de la familia OPUS-MT entrenado sobre corpus paralelos del proyecto OPUS y que utiliza la arquitectura Marian con Transformer encoder-decoder. La conversion no modifica la arquitectura, sino que exporta los pesos originales a formato CTranslate2 y ofrece variantes cuantizadas en 8 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO ni innovaciones tecnicas adicionales en la model card. La principal particularidad tecnica de esta publicacion es la doble distribucion de pesos (float16 e int8_float16) con seleccion de tipo de computo en tiempo de carga, lo que permite escoger el equilibrio entre precision y velocidad sin reentrenar.

## Capacidades

- Traduccion automatica de texto de turco a ingles.
- Soporte de inferencia en GPU y CPU mediante CTranslate2.
- Carga rapida con distintos tipos de computo (float16, bfloat16, int8, float32, int16) segun la carpeta seleccionada.
- Cuantizacion int8 que reduce el tamano a la mitad (82 MB frente a 157 MB) sin perdida relevante de calidad.
- Traduccion por lotes con throughput de decenas a centenares de frases por segundo en GPU.
- No se documentan capacidades de razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Traduccion de contenidos en linea de turco a ingles: el modelo puede procesar lotes de frases con una calidad medida de 59,77 chrf (fleurs-tr-en) y una velocidad de 184,5 frases/s en GPU, adecuado para traduccion de articulos, noticias o documentacion.
- Localizacion de productos y formularios: con un tamano de 82 MB en int8_float16, puede embeberse en servicios de backend que traduzcan cadenas cortas de interfaz de usuario con latencia baja.
- Atencion al cliente multilingue: traduccion de mensajes de usuarios turcos a ingles antes de alimentar un sistema de analisis o un chatbot, usando la carpeta float16 para mayor fidelidad.
- Procesamiento por lotes de corpus: ejecucion en CPU con CTranslate2 (con el tipo int16 en CPUs Intel) para traducir grandes volumenes sin depender de GPU.
- Subsistema de traduccion en pipelines de datos: integracion en scripts de extraccion que normalicen texto turco a ingles antes de un analisis posterior, aprovechando el bajo consumo de memoria (409-473 MB).
- Despliegue en dispositivos con VRAM limitada: la variante int8_float16 cabe en GPUs de consumo (por ejemplo, RTX 4070 Ti con 12 GB segun las mediciones del autor) con holgura y bajo consumo de memoria.
- Servicio de microtraduccion en aplicaciones web: por su reducido tamano y compatibilidad con CTranslate2, es viable en contenedores pequenos o entornos serverless.

## Benchmarks y rendimiento

| Variante | Tamano | Calidad (fleurs-tr-en, chrf) | Velocidad (GPU) | Memoria | Ejecucion |
|---|---|---|---|---|---|
| `float16/` | 157 MB | 59,30 | 251,4 frases/s | 473 MB | CUDA, CPU |
| `int8_float16/` | 82 MB | 59,77 | 184,5 frases/s | 409 MB | CUDA, CPU |

Mediciones proporcionadas por el autor sobre una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA; la memoria indicada corresponde a una carga ligera.

## Requisitos de hardware

- VRAM estimada para inferencia: 409 MB (int8_float16) y 473 MB (float16) en carga ligera, segun el autor; lotes mayores incrementan el consumo.
- GPU utilizada en las mediciones: NVIDIA RTX 4070 Ti (12 GB); compatible con otros modelos de GPU NVIDIA con CUDA.
- Cabe en cualquier GPU de consumo actual (por ejemplo, RTX 3060, RTX 4060, RTX 4070) con amplio margen.
- Tambien puede ejecutarse en CPU; el tipo `int16` esta orientado a CPUs Intel.
- Opciones de despliegue: CTranslate2 (libreria principal), con carga explicita del tipo de computo; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 251,4 frases/s (float16) y 184,5 frases/s (int8_float16) en GPU. No se publican datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `Younicorn/opus-mt-tr-en-CT2` | No disponible | No disponible | 59,77 chrf (int8_float16) | Apache 2.0 | CTranslate2 (float16, int8_float16) | Hugging Face |
| `Helsinki-NLP/opus-mt-tr-en` (modelo base) | No disponible | No disponible | No disponible en esta ficha | Apache 2.0 | PyTorch/safetensors | Hugging Face |
| Alternativas de traduccion tr-en de dominio publico (p. ej. Marian/NLLB) | No disponible | No disponible | No disponible | Variable segun modelo | Variable | Hugging Face |

La model card no incluye datos de benchmark comparativos frente a modelos alternativos; los datos del modelo base y de otros sistemas de traduccion turco-ingles no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card, pero al ser un modelo OPUS-MT entrenado con corpus paralelos puede heredar sesgos y errores de los datos originales.
- Riesgo de alucinacion: en traduccion, los errores se manifiestan como omisiones, repeticiones o traducciones incorrectas; no se publican analisis de error.
- Limitaciones de idioma: solo se soporta turco e ingles; no hay datos sobre manejo de dominios tecnicos, jerga o texto informal.
- Limitacion de contexto: no se indica la longitud maxima de contexto; las metricas se basan en fleurs-tr-en (frases), no en documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar los terminos del modelo base original.
- Caveat de produccion: el rendimiento medido corresponde a una sola GPU (RTX 4070 Ti) y a carga ligera; los valores de memoria y velocidad pueden variar con batch size y hardware.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-tr-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tr-en

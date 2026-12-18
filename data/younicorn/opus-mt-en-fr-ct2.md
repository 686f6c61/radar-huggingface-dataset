# Younicorn/opus-mt-en-fr-CT2

## Resumen

`Younicorn/opus-mt-en-fr-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-fr`, publicado por el usuario Younicorn. El modelo original pertenece a la familia OPUS-MT de la Universidad de Helsinki, basada en la arquitectura Marian (transformer encoder-decoder) y entrenada para traduccion ingles-frances. Esta version no altera los pesos del modelo base, sino que los convierte y cuantiza para su despliegue eficiente con la libreria CTranslate2.

El repositorio incluye dos carpetas con pesos almacenados en distinta precision: `float16/` (154 MB) e `int8_float16/` (80 MB). La innovacion practica es que la precision de computo se selecciona en tiempo de carga, de modo que un mismo artefacto puede ejecutarse en `float16`, `bfloat16`, `int8_float16`, `int8_bfloat16`, `int8_float32`, `int8`, `float32` o `int16` (este ultimo para CPUs Intel). El modelo esta orientado a tareas de traduccion de texto en el pipeline `translation` y se distribuye bajo licencia Apache 2.0.

Es relevante para desarrolladores que necesitan un motor de traduccion EN-FR ligero, desplegable en GPU consumer o CPU, con un equilibrio medido entre calidad (chrF 62,13 en float16 y 61,94 en int8_float16 sobre el conjunto de evaluacion wmt-en-fr) y velocidad (118 y 104 frases por segundo en una RTX 4070 Ti, respectivamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | No disponible (tamano de repo 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 |
| Idiomas soportados | Ingles (en) y frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-fr` emplea la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal. Los pesos se han convertido al formato de CTranslate2, que almacena dos variantes: una en `float16/` (154 MB) y otra en `int8_float16/` (80 MB). La precision de computo no queda fijada en el archivo, sino que se elige al cargar el modelo entre los tipos soportados por CTranslate2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La unica metrica de calidad publicada por el autor es el chrF sobre el conjunto de evaluacion wmt-en-fr: 62,13 para `float16/` y 61,94 para `int8_float16/`, lo que indica una perdida de calidad de 0,19 puntos al pasar a int8.

## Capacidades

- Traduccion automatica de texto de ingles a frances.
- Generacion de texto secuencia a secuencia (pipeline `text2text-generation`).
- Ejecucion en GPU CUDA y en CPU con CTranslate2.
- Seleccion de precision de computo en tiempo de carga entre ocho tipos (`float16`, `bfloat16`, `int8_float16`, `int8_bfloat16`, `int8_float32`, `int8`, `float32`, `int16`).
- Soporte para CPUs Intel mediante el tipo `int16`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica EN-FR: el modelo puede traducir articulos, manuales y guias de forma por lotes gracias a su rendimiento de 104-118 frases por segundo en GPU, adecuado para procesar volumenes grandes de texto.
- Localizacion de interfaces y cadenas de aplicacion: al ser un modelo ligero (80-154 MB) y ejecutable en CPU, puede integrarse en pipelines de build para traducir ficheros de recursos sin depender de servicios externos.
- Traduccion en tiempo real de mensajes de chat: con una latencia baja en GPU consumer, permite traducir conversaciones EN-FR en aplicaciones de mensajeria.
- Procesamiento por lotes en servidores sin GPU: la variante `int8_float16/` y el soporte de `int16` para CPUs Intel permiten desplegar el modelo en infraestructura CPU.
- Traduccion de contenidos para comercio electronico: descripciones de producto y resenas EN-FR pueden traducirse de forma masiva con un coste de memoria reducido (601-825 MB en carga ligera).
- Integracion en pipelines de datos multilingues: como paso de preprocesamiento para normalizar corpus EN-FR antes de entrenar otros modelos.
- Traduccion de subtitulos o transcripciones: el throughput de mas de 100 frases por segundo facilita el procesado de transcripciones largas divididas en segmentos.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, con carga ligera:

| Carpeta | Tamano | Calidad (chrF, wmt-en-fr) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| `float16/` | 154 MB | 62,13 | 118,0 frases/s | 601 MB |
| `int8_float16/` | 80 MB | 61,94 | 104,0 frases/s | 825 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo esta especializado en traduccion y no en tareas generales.

## Requisitos de hardware

- VRAM estimada: 601 MB en carga ligera para `float16/` y 825 MB para `int8_float16/` (medido en RTX 4070 Ti); un lote mayor incrementa el consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el autor valido el modelo en una RTX 4070 Ti (12 GB).
- Cabe en GPU consumer: si, con margen amplio en tarjetas de 4 GB o superiores.
- Tambien ejecutable en CPU (soporta `int16` en CPUs Intel y el resto de tipos en CPU generica).
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo), con integracion posible en servidores de traduccion basados en CTranslate2; no se documentan otros formatos como GGUF, Ollama o vLLM.
- Latencia y throughput: 118,0 frases/s (float16) y 104,0 frases/s (int8_float16) en GPU con carga ligera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-fr-CT2 | No disponible | No disponible | chrF 62,13 (float16) | Apache 2.0 | Hugging Face (CTranslate2) |
| Helsinki-NLP/opus-mt-en-fr | No disponible | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face (transformers) |
| Otros modelos OPUS-MT EN-FR | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a variantes de la misma familia OPUS-MT, ya que no se dispone de datos de benchmarks de alternativas en la informacion proporcionada. La diferencia principal frente al modelo base es el formato CTranslate2 con cuantizacion seleccionable en carga y un tamano de repo de 0,2 GB.

## Limitaciones y advertencias

- Solo soporta la direccion ingles a frances; no traduce frances a ingles ni otros pares de idiomas.
- No se dispone de informacion sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion en traduccion: como todo modelo neuronal de traduccion, puede generar contenido no presente en el texto original, especialmente en entradas ambiguas o fuera de dominio.
- No se documenta la longitud maxima de contexto; el rendimiento puede degradarse en frases muy largas.
- La cuantizacion int8 reduce ligeramente la calidad (chrF 61,94 frente a 62,13 en float16).
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion correspondientes.
- El modelo tiene un uso muy limitado en la comunidad (70 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validacion en produccion es escasa.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para tareas generales de generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-fr-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- Libreria CTranslate2: https://github.com/OpenNMT/CTranslate2

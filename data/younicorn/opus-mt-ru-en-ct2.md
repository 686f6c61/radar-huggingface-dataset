# Younicorn/opus-mt-ru-en-CT2

## Resumen

`opus-mt-ru-en-CT2` es una conversion a CTranslate2 del modelo de traduccion automatica `Helsinki-NLP/opus-mt-ru-en`, desarrollada por el usuario Younicorn. El modelo realiza traduccion neuronal de ruso a ingles y su principal aportacion es el empaquetado en dos variantes de precision (`float16` e `int8_float16`) optimizadas para el motor CTranslate2, lo que permite elegir el tipo de computo en el momento de la carga segun los recursos disponibles.

El modelo hereda la arquitectura y los pesos del original de Helsinki-NLP, un transformer encoder-decoder de la familia OPUS-MT entrenado sobre corpus paralelos multilingues. El repositorio ocupa unicamente 0,2 GB en total, una cifra muy reducida que facilita el despliegue en entornos con GPU modesta o incluso en CPU.

Su relevancia practica reside en el rendimiento medido: la variante `float16` alcanza 59,00 chrF en fleurs-ru-en con 244,6 frases por segundo en una RTX 4070 Ti, mientras que la variante `int8_float16` ocupa 84 MB y mantiene 58,38 chrF con 187,3 frases por segundo. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (solo CPU Intel) |
| Idiomas soportados | ruso (ru) como origen, ingles (en) como destino |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-ru-en`, un transformer secuencia a secuencia con encoder y decoder, de la familia OPUS-MT de Helsinki-NLP. Este repositorio no aporta entrenamiento nuevo: es una conversion del modelo base a CTranslate2, con dos carpetas de pesos almacenadas, `float16/` (160 MB) e `int8_float16/` (84 MB), y la precision de computo se selecciona al cargar el modelo.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales mas alla de la propia conversion a CTranslate2 y la cuantizacion int8.

## Capacidades

- Traduccion automatica de texto de ruso a ingles (direccion fija ru a en).
- Ejecucion en GPU (CUDA) y en CPU con el motor CTranslate2.
- Seleccion de precision en tiempo de carga entre float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (Intel CPUs).
- Inferencia por lotes con throughput medido de hasta 244,6 frases por segundo en GPU.
- No dispone de soporte de tool calling, agentes, vision, audio ni razonamiento multi-paso: es un modelo puramente de traduccion.
- Capacidad multilingue limitada a la pareja ruso-ingles.

## Casos de uso

- Traduccion por lotes de documentacion tecnica en ruso: el modelo procesa cientos de frases por segundo en GPU, lo que permite traducir grandes volumenes de texto de forma economica en un pipeline offline.
- Localizacion de contenido web: integrado en un servicio de traduccion, convierte articulos y fichas de producto en ruso a ingles con una huella de memoria de 409-473 MB.
- Procesamiento de soporte al cliente en ruso: normaliza y traduce consultas de usuarios rusos a ingles antes de pasarlas a un modelo mayor o a un sistema de ticketing.
- Extraccion de informacion a partir de fuentes rusas: traduccion previa de articulos, informes o noticias para alimentar pipelines de analisis y indexacion.
- Despliegue en entornos con recursos limitados: la variante `int8_float16` (84 MB) cabe en GPU consumer e incluso en CPU, adecuada para edge computing o portatiles.
- Investigacion en traduccion automatica: linea base ligera y reproducible para comparar tecnicas de cuantizacion o experimentos de inferencia con CTranslate2.
- Traduccion de logs y mensajes de error: los 473 MB de memoria en carga ligera permiten ejecutarlo junto a otros servicios en la misma GPU.

## Benchmarks y rendimiento

Datos publicados en la model card (fleurs-ru-en, medidos con CTranslate2 y CUDA en una NVIDIA RTX 4070 Ti de 12 GB):

| Variante | Tamano | chrF (fleurs-ru-en) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| `float16/` | 160 MB | 59,00 | 244,6 frases/s | 473 MB |
| `int8_float16/` | 84 MB | 58,38 | 187,3 frases/s | 409 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 473 MB para `float16/` y 409 MB para `int8_float16/` en carga ligera; lotes grandes consumen mas memoria.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA, incluida RTX 4070 Ti (la usada en las mediciones); tambien funciona en CPU.
- Cabe en cualquier GPU consumer: el modelo es de tamano muy reducido (160 MB / 84 MB de pesos).
- Opciones de despliegue: CTranslate2 (libreria nativa del repositorio) con backend CUDA o CPU; no se mencionan formatos GGUF ni soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 244,6 frases/s con `float16` y 187,3 frases/s con `int8_float16` en RTX 4070 Ti; en CPU no se proporcionan datos.

## Comparativa con modelos similares

| Modelo | Direccion | Formato | Tamano | chrF (fleurs-ru-en) | Licencia |
|---|---|---|---|---|---|
| `opus-mt-ru-en-CT2` (float16) | ru a en | CTranslate2 | 160 MB | 59,00 | CC-BY-4.0 |
| `opus-mt-ru-en-CT2` (int8_float16) | ru a en | CTranslate2 | 84 MB | 58,38 | CC-BY-4.0 |
| `Helsinki-NLP/opus-mt-ru-en` | ru a en | Hugging Face Transformers | no disponible | no disponible | CC-BY-4.0 |

No se dispone de datos de rendimiento del modelo base ni de otras alternativas en la informacion proporcionada, por lo que la comparativa se limita a las dos variantes del propio repositorio frente al modelo original del que derivan.

## Limitaciones y advertencias

- Solo traduce de ruso a ingles; no soporta la direccion inversa ni otros pares de idiomas.
- No se dispone de datos sobre sesgos, dominios de entrenamiento ni calidad fuera de fleurs-ru-en.
- Riesgo de alucinacion o errores de traduccion en textos tecnicos, nombres propios o jerga no cubiertos por los datos de entrenamiento.
- La longitud maxima de contexto no esta documentada; secuencias muy largas pueden requerir fragmentacion previa.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribucion al autor y al modelo base.
- El repositorio no incluye tokenizador ni pipeline completo: se debe integrar manualmente con CTranslate2.
- No compatible con el ecosistema Transformers de forma directa sin conversion inversa.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-ru-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ru-en

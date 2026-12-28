# seridez/LFM3-1.7B-oQ4h

## Resumen

LFM3-1.7B-oQ4h es una cuantizacion en 4 bits del modelo LiquidAI/LFM3-1.7B de Liquid AI, publicada por el usuario independiente seridez para Apple silicon. El checkpoint reduce los pesos originales en BF16 a 1,04 GB mediante oMLX Trellis v2 y rotaciones de Hadamard, con el objetivo de ejecutar un modelo de 1,7B parametros en memoria unificada de Apple con una calidad casi identica a la del original. Es relevante ahora porque permite inferencia local a 84 tokens/s en un M3 Pro con solo 1,074 GB de memoria MLX pico durante la decodificacion.

El modelo base es un transformer conversacional de 1,7B parametros con soporte para modo de razonamiento (etiquetas think), plantilla de chat y generacion de texto. La cuantizacion no implica entrenamiento ni fine-tuning: solo modifica los pesos y el `config.json` de la distribucion original. La ficha esta dirigida a desarrolladores que quieran evaluar el coste-calidad de esta variante frente al BF16 antes de integrarla en aplicaciones locales en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B, detalle completo no disponible en la informacion proporcionada) |
| Parametros totales | Prefijo "1.7B" en el ID y el modelo base; recuento verificado no disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (oQ4h: oMLX Trellis v2 con rotaciones de Hadamard y precision mixta a nivel 4; 142 matrices attention/convolution/feed-forward + 11 compuertas de atencion afinadas) |
| Idiomas soportados | No disponibles (la evaluacion publicada usa solo texto en ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base LiquidAI/LFM3-1.7B, no un modelo entrenado desde cero. La cuantizacion aplica oMLX Trellis v2 y rotaciones de Hadamard a 142 matrices de atencion, convolucion y feed-forward, y refina 11 compuertas de atencion (gates) mediante cuantizacion afin. Ambas variantes de la familia oQ4 usan precision mixta al nivel 4 de oMLX y comparten una matriz de importancia calculada en memoria a partir de 128 secuencias de 512 tokens del dataset `oqe_code_multilingual`.

No hubo entrenamiento ni fine-tuning en el proceso de conversion; Liquid AI, Inc. proporciono el modelo original y seridez modifico los pesos y el `config.json`, generando un nuevo indice de shards. La configuracion omite el mapeo original de codigo remoto de Transformers; el tokenizador, la plantilla de chat, los ficheros de tokens especiales y los ajustes de generacion permanecen sin cambios. Cada fichero modificado incluye un aviso de modificacion en sus metadatos.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno mediante la plantilla de chat del modelo base.
- Modo de razonamiento opcional: la plantilla de chat admite `enable_thinking=False/True` (etiquetas think en el modelo base).
- Generacion de codigo: el dataset de calibracion de importancia (`oqe_code_multilingual`) sugiere soporte de codigo en la distribucion original, aunque no se publican evaluaciones de codigo de esta cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio y tool calling: no se documentan en la informacion proporcionada.
- Inferencia local optimizada para Apple silicon mediante MLX, con decodificacion de un token por paso y cache gestionada con `model.make_cache()`.

## Casos de uso

- Asistente conversacional local en macOS: el modelo cabe en 1,074 GB de memoria MLX pico y decodifica a 84,06 tokens/s en un M3 Pro, lo que permite mantener un chat interactivo en un portatil Apple con 36 GiB de memoria unificada.
- Despliegue de un LLM pequeno en aplicaciones de escritorio sin GPU dedicada: la cuantizacion 4 bits y el formato MLX evitan depender de CUDA y reducen la huella de memoria frente a los 3,472 GB del BF16.
- Prototipado de pipelines de generacion de texto en investigacion: el modelo base de 1,7B y la licencia abierta con umbral de ingresos de 10 M USD permiten experimentar a bajo coste antes de escalar a variantes mayores.
- Evaluacion de trade-off calidad/memoria: los datos publicados de perplexidad, KL y concordancia top-1 frente al BF16 permiten decidir si esta variante mantiene suficiente fidelidad para la tarea concreta.
- Generacion de codigo en entornos locales de bajo recursos: la matriz de importancia se construyo sobre un dataset de codigo multilingue, lo que sugiere que los pesos cuantizados conservan la region mas relevante para ese dominio.
- Razonamiento conversacional con modo thinking: la plantilla de chat expone la opcion `enable_thinking`, util para tareas de razonamiento paso a paso en local antes de activar herramientas externas.
- Base para fine-tuning ligero o LoRA sobre MLX: el checkpoint en safetensors y el script de carga con `mlx_vlm.utils.load_model` permiten servir como punto de partida en trabajos de adaptacion local.

## Benchmarks y rendimiento

Datos publicados en la model card sobre WikiText-2 (8.192 predicciones en 16 bloques de 512 tokens, texto en ingles, Apple M3 Pro de 36 GiB, median de 3 ejecuciones con batch size 1 y prompt de 128 tokens):

| Checkpoint | Perplexidad ↓ | KL frente a BF16 ↓ | Concordancia top-1 ↑ | Decodificacion (tokens/s) ↑ | Memoria MLX pico en decodificacion |
|---|---:|---:|---:|---:|---:|
| BF16 (LiquidAI/LFM3-1.7B) | 39,259 | 0 | 100 % | 36,08 | 3,472 GB |
| oQ4e (seridez/LFM3-1.7B-oQ4e) | 45,097 | 0,18469 | 79,25 % | 101,10 | 1,055 GB |
| oQ4h (este checkpoint) | 39,287 | 0,04031 | 89,17 % | 84,06 | 1,074 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores miden solo fidelidad frente al BF16 sobre una muestra pequena de texto en ingles y no evaluan calidad de chat, razonamiento ni contexto largo.

## Requisitos de hardware

- Inferencia soportada exclusivamente en Apple silicon mediante MLX; no se documenta soporte CUDA, ROCm ni CPU generica.
- Memoria pico durante decodificacion medida en Apple M3 Pro: 1,074 GB para oQ4h y 1,055 GB para oQ4e, frente a 3,472 GB del BF16.
- GPU recomendadas: Apple M3 Pro con 36 GiB de memoria unificada es la configuracion usada en las pruebas publicadas; otros chips Apple no se evaluaron en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple silicon con memoria unificada suficiente (el repo ocupa 1,1 GB y los pesos 1,04 GB).
- Opciones de despliegue: oMLX (revision `2aa6f36`, con el hook de carga de oqh registrado explicitamente), mlx-vlm 0.8.1, MLX 0.33.0 y Transformers 5.25.1. La aplicacion estandar de oMLX, en la revision probada, rechaza LFM3 en su cargador automatico de Trellis; hay que llamar a `install_load_hook()` y `apply_lfm3_rope_patch()` en un proceso nuevo.
- Latencia y throughput estimados: 84,06 tokens/s de decodificacion y 101,10 tokens/s para oQ4e en M3 Pro con batch size 1; el BF16 rinde 36,08 tokens/s en la misma maquina.
- El script de ejemplo descarga el checkpoint, aplica el chat template y genera una respuesta greedy de hasta 64 tokens; no cubre prefill de prompts largos ni concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiquidAI/LFM3-1.7B (BF16) | 1,7B | No disponible | Perplejidad 39,259; 36,08 tok/s en M3 Pro | LFM Open License v1.0 | Hugging Face (oficial) |
| seridez/LFM3-1.7B-oQ4e | 1,7B | No disponible | Perplejidad 45,097; KL 0,18469; 79,25 % acuerdo top-1; 101,10 tok/s; 1,055 GB | LFM Open License v1.0 | Hugging Face (comunidad) |
| seridez/LFM3-1.7B-oQ4h | 1,7B | No disponible | Perplejidad 39,287; KL 0,04031; 89,17 % acuerdo top-1; 84,06 tok/s; 1,074 GB | LFM Open License v1.0 | Hugging Face (comunidad) |
| Modelos comparables de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La evaluacion publicada usa una muestra pequena de texto en ingles sobre WikiText-2; no cubre calidad de chat, razonamiento, codigo ni contexto largo, por lo que las metricas no deben extrapolarse a esos escenarios.
- La concordancia top-1 del 89,17 % significa que en aproximadamente el 10 % de las predicciones oQ4h elige un token distinto al BF16; ademas, coincidir con el BF16 no garantiza correccion factual.
- La licencia LFM Open License v1.0 es "other" y exige revisar la seccion 5 antes de uso comercial, incluido un umbral de ingresos anuales de 10 millones de USD.
- Compatibilidad limitada: la aplicacion estandar de oMLX en la revision probada rechaza LFM3 en su cargador automatico de Trellis; hay que registro manual del hook de carga y del parche de RoPE en un proceso nuevo, porque el hook afecta a todos los modulos MLX de ese proceso.
- La configuracion omite el mapeo original de codigo remoto de Transformers, por lo que no debe cargarse con `trust_remote_code=True` esperando el comportamiento del modelo base.
- Los pesos estan en formato MLX y safetensors para Apple silicon; no se documenta compatibilidad con llama.cpp, GGUF, vLLM ni TGI.
- La cuantizacion no fue entrenada ni ajustada: los errores del BF16 original se heredan y no se corrigen.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingue de esta variante.
- El checkpoint es una publicacion de comunidad con 0 descargas y 0 likes en el momento de la consulta; conviene validar el rendimiento en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/seridez/LFM3-1.7B-oQ4h
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Revision concreta del modelo base citada: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f72dfe953f534820b0cbbbff63b003fd2d43ced5
- Variante oQ4e: https://huggingface.co/seridez/LFM3-1.7B-oQ4e
- Dataset de evaluacion WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext/tree/b08601e04326c79dfdd32d625aee71d232d685c3/wikitext-2-raw-v1
- oMLX (revision probada): https://github.com/jundot/omlx/tree/2aa6f365e7c83c3632824dbe2afb6b3a1a7e8d77
- FAQ de licencia de Liquid AI: https://www.liquid.ai/lfm-license

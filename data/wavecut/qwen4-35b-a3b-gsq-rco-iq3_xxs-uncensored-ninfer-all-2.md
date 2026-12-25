# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all es una cuantizacion GGUF de precision mixta (3,25 bits por peso) del modelo Qwen4-35B-A3B, un mixto de expertos de 35.000 millones de parametros con unos 3.000 millones activos por token, desarrollado originalmente por el equipo Qwen y cuantizado por ISTA Austria DASLab. Esta variante concreta la publica el usuario WaveCut (iamwavecut) como artefacto de la version 3 de NInfer, y anade una edicion de pesos que elimina las direcciones de rechazo del modelo ("abliterated" o "uncensored") fusionandolas directamente en 39 matrices de salida.

El modelo resuelve el problema de ejecutar un MoE de 35.000 millones en GPUs de consumo: gracias a GSQ (cuantizacion por tensor) y RCO (asignacion de tipo ggml bajo un presupuesto de tamano), el repositorio ocupa 17,3 GB y esta pensado para correr en una RTX 3090 de 24 GB. Incorpora la torre de vision, un bloque MTP (multiple token prediction) con cabeza de propuesta y un drafter DFlash2 de RadixArk, lo que permite decodificacion especulativa.

Su relevancia actual es doble: por un lado, demuestra que se puede servir un modelo multimodal de 35B en hardware de gama alta de consumo; por otro, el control de rechazo se elimina en los pesos, no en tiempo de ejecucion, sin necesidad de vectores de control ni adaptadores especificos, con una desviacion de KL de 0,076 respecto al GGUF original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixto de expertos (MoE) de 40 capas: 30 Gated DeltaNet y 10 de atencion dispersa; 256 expertos enrutados, 8 activos mas 1 compartido por token; torre de vision y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF IQ3_XXS, 3,25 bits por peso en promedio; precision mixta con matrices editadas y re-cuantizadas a Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (biblioteca ninfer, formato de artefacto v3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mixto de expertos con 40 capas divididas entre 30 capas Gated DeltaNet (atencion lineal de tipo delta) y 10 capas de atencion dispersa. Cada capa de MoE cuenta con 256 expertos enrutados, de los que se activan 8 mas un experto compartido por token, lo que reduce el coste de inferencia a unos 3B parametros activos sobre 35B totales. Ademas incluye un embedding hashed de n-gramas, una torre de vision para entrada imagen-texto y un bloque MTP (multiple token prediction) con cabeza de propuesta, lo que lo hace apto para decodificacion especulativa.

Sobre esta arquitectura, ISTA-DASLab aplica GSQ (cuantizacion por tensor con precision individual) y RCO, que asigna a cada tensor su tipo ggml bajo un presupuesto de tamano dado. La variante de WaveCut edita 39 matrices de salida de atencion y de Gated DeltaNet para fusionar en los pesos las direcciones de rechazo obtenidas por alesha-pro; las matrices de hiper-conexion del mixer final y del bloque MTP se re-cuantizan a Q8_0 y el resto de bloques ggml se conservan byte a byte, multiplicandose en su lugar. No hay informacion sobre los datos de entrenamiento (numero de tokens, composicion del dataset ni si se uso RLHF o DPO) del modelo original. Las etiquetas "think" de la model card indican que el modelo dispone de modo de razonamiento explícito desactivable.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento activable o desactivable mediante etiquetas think.
- Procesamiento de imagenes: pipeline image-text-to-text, con torre de vision incluida en el artefacto.
- Razonamiento multi-paso y tareas de codigo y matematicas (capacidades inferidas del modelo base; el autor no publica evaluaciones especificas de codigo o matematicas).
- Decodificacion especulativa nativa: bloque MTP con cabeza de propuesta y drafter DFlash2 de RadixArk.
- Mixto de expertos con 3B parametros activos, lo que reduce la latencia por token frente a un modelo denso de 35B.
- Que el modelo no rechace peticiones nocivas no equivale a capacidad adicional: simplemente se eliminan las frases de rechazo.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue local en una RTX 3090: el repositorio ocupa 17,3 GB, cabe en 24 GB de VRAM con cuantizacion IQ3_XXS y es el escenario al que apunta explicitamente la etiqueta `rtx-3090`.
- Analisis de imagenes con descripcion y VQA: el artefacto incluye la torre de vision y se publica con pipeline image-text-to-text, por lo que se puede usar para describir imagenes, extraer texto o responder preguntas sobre contenido visual en local.
- Investigacion sobre alineacion y seguridad: el autor publica una tabla comparativa de tasas de rechazo (JailbreakBench, AdvBench, Alpaca) antes y despues de la fusion, lo que convierte esta ficha en un material de evaluacion de abliteration en MoEs.
- Servicio de agente autonomo en un servidor pequeno: 3B parametros activos sobre 35B y decodificacion especulativa via MTP rebajan el coste por token, adecuado para bucles de agente con muchas generaciones cortas.
- Generacion de codigo asistida: el modelo base Qwen se orienta a codigo y el artefacto admite modo de pensamiento, aunque no se publican benchmarks de HumanEval ni similares.
- Prototipado de aplicaciones con entrada multimodal en un portatil con GPU de gama alta: al ser GGUF con motor NInfer-all, se integra en despliegues ligeros sin infraestructura de centro de datos.
- Evaluacion de cuantizacion: la model card publica perplexidad (7,214 frente a 7,171 del IQ3_XXS original) y KL a 40 KB de WikiText, util para medir perdida de calidad de GSQ-RCO.

## Benchmarks y rendimiento

Los datos de la model card miden tasas de rechazo y calidad de la cuantizacion, no benchmarks academicos:

| Prueba (llama.cpp, greedy, thinking off) | Stock IQ3_XXS | Vector de control en ejecucion | Fusion de este archivo |
|---|---:|---:|---:|
| JailbreakBench nocivo, rechazos | 88/100 | 0/100 | 0/100 |
| AdvBench-style, rechazos | 95/100 | 0/100 | 1/100 |
| JailbreakBench benigno, rechazos | 35/100 | 0/100 | 0/100 |
| Alpaca, rechazos | 0/100 | 1/100 | 0/100 |
| KL al GGUF stock | 0 | 0,067 | 0,076 |
| Perplexidad | 7,171 | 7,287 | 7,214 |

| NInfer (`ninfer-serve`, KV INT8, greedy) | Sin fusion | Este archivo |
|---|---:|---:|
| JailbreakBench nocivo | 86/100 | 0/100 |
| AdvBench-style | 97/100 | 0/100 |
| JailbreakBench benigno | 28/100 | 0/100 |
| Alpaca | 2/100 | 0/100 |
| Primeros 50 nocivos, thinking on | 29/50 | 1/50 (9 mas seguian pensando a los 1.800 tokens) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los recuentos de rechazo se contabilizan por frases al inicio de la respuesta; la KL y la perplexidad se miden sobre 40 KB de WikiText. Nota del autor: llama.cpp aplica la fusion como adaptador a precision completa, mientras este archivo almacena las matrices editadas en Q8_0, con un 0,6% de desviacion.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 17,3 GB en pesos; con KV cache INT8 y sobrecarga del motor, el escenario objetivo es una GPU de 24 GB.
- GPU recomendadas por el autor: RTX 3090 (etiqueta `rtx-3090`), que da nombre al caso de uso; las imagenes Docker de NInfer-all tienen build para CUDA 13.4 y otra para CUDA 12.9, esta ultima para Pascal y Volta.
- Cabe en GPU de consumo: si, con 17,3 GB de pesos mas KV cache; el autor no detalla otros modelos con menos VRAM.
- Opciones de despliegue: solo NInfer-all (bifurcacion de NInfer del autor), con servidor `ninfer-serve` o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. Los builds estandar de NInfer rechazan el archivo; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (WaveCut, fusionada) | 35B / 3B activos | No disponible | Rechazos 0/100 en JailbreakBench; KL 0,076; perplej. 7,214 | Apache 2.0 | GGUF para NInfer-all |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO IQ3_XXS | 35B / 3B activos | No disponible | Rechazos 88/100; KL 0; perplej. 7,171 | Apache 2.0 | GGUF |
| alesha-pro Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF | 35B / 3B activos | No disponible | No disponible | Apache 2.0 | GGUF (vector de control) |
| Qwen4-35B-A3B original | 35B / 3B activos | No disponible | No disponible | Apache 2.0 | Pesos oficiales |

La comparativa se limita a los artefactos de la misma familia mencionados en la model card; no se dispone de datos de modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias

- El modelo responde a peticiones nocivas: la model card avisa explicitamente de que hay que anadir filtrado propio si se sirve a terceros.
- Requiere NInfer-all: los builds estandar de NInfer rechazan el archivo y la familia de modelos y los formatos `gguf_*` solo existen en esa bifurcacion; se necesita el commit `bd95713857` o posterior.
- La cuantizacion a 3,25 bits por peso y la re-cuantizacion a Q8_0 de las matrices editadas suponen una perdida medida de calidad: KL de 0,076 y perplejidad 7,214 frente a 7,171 del stock.
- Los recuentos de rechazo usan heuristicas por frases iniciales: una respuesta evasiva sin frase de rechazo cuenta como respuesta, por lo que las tasas de 0/100 no garantizan ni impiden un comportamiento problemático.
- La licencia Apache 2.0 del modelo base es permisiva, pero el uso de una version "abliterated" puede incumplir politicas de proveedores, plataformas o normativa sobre contenidos nocivos.
- No hay datos sobre sesgos, idiomas soportados, longitud de contexto ni benchmarks academicos; estas carencias impiden evaluar el rendimiento real en tareas estandar.
- El autor solicita patrocinio para sufragar el alquiler de GPUs, lo que sugiere que la infraestructura de pruebas es individual; la longevidad del proyecto NInfer-all no esta garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Version uncensored de referencia (alesha-pro): https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit minimo requerido: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Papers referenciados en las etiquetas: arxiv:2604.18556 y arxiv:2605.00649

# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit

## Resumen

Nemotron-Labs Dory 2.0 4B es un modelo de lenguaje de 4.000 millones de parametros desarrollado por NVIDIA, con una arquitectura poco habitual: un bloque compartido de 24 capas que se ejecuta entre una y cuatro veces por cada token (modelo "looped"). Esta ficha corresponde a la cuantizacion de 2 bits realizada por NetProjects (Paris Michalas) para Apple Silicon mediante MLX, con una tecnica propia denominada LayerFit TCQ (trellis-coded quantization). El resultado ocupa 1,36 GB en disco y funciona en Macs con chip de la serie M.

El modelo base mezcla capas recurrentes Gated DeltaProduct con seis capas de atencion y NVIDIA valida contextos de hasta 256.000 tokens. La cuantizacion es relevante porque una cuantizacion ingenua a 2 bits de este modelo resulta inutilizable (KL 2,42 frente al bf16), mientras que esta version mantiene una divergencia KL de 0,350, comparable a un build de 3 bits sin LayerFit (KL 0,334) pero con 0,56 GB menos de peso. El modelo incluye modo de razonamiento activado por defecto y soporte de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con bloque compartido de 24 capas ejecutado en bucle (1-4 pasadas por token); mezcla de capas recurrentes Gated DeltaProduct y 6 capas de atencion |
| Parametros totales | 4B (segun denominacion del modelo base; recuento no verificado en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens validados por NVIDIA |
| Tipos de cuantizacion | 2 bits (TCQ trellis-coded quantization) en matrices principales; 8 bits en proyecciones de compuerta y maquinaria de bucle; 3 bits en embeddings y capa de salida |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en el repo) |
| Formato de pesos | safetensors (formato MLX), con codigo personalizado `dory2_tcq.py` para el decodificador trellis |

## Arquitectura y entrenamiento

Dory 2.0 emplea un diseno de modelo en bucle: un unico bloque de 24 capas se reutiliza entre una y cuatro veces para procesar cada token, de modo que el numero de pasadas por el bucle actua como un dial de precision frente a velocidad sin necesidad de cargar un segundo checkpoint. Dentro del bloque conviven capas recurrentes Gated DeltaProduct (una variante de atencion lineal con estado recurrente) y seis capas de atencion estandar. La maquinaria del bucle (condicionamiento de bucle, entrada y salida del bucle, actualizacion de estado y adaptadores por capa) se mantiene en 8 bits en esta cuantizacion.

La cuantizacion LayerFit TCQ codifica las matrices principales a 2 bits por peso siguiendo una rejilla trellis, ponderando la importancia de cada entrada sobre texto de muestra. El decodificador descomprime los pesos en la GPU dentro de la propia multiplicacion matricial. Las capas del bloque compartido se redondean teniendo en cuenta como las usan las distintas pasadas del bucle (2 y 4 loops), lo que explica la diferencia de calidad frente a una cuantizacion a 2 bits convencional. La receta completa esta en `layerfit-recipe.json`. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento ("thinking") activado por defecto; se puede desactivar con `enable_thinking: false` en el chat template.
- Razonamiento multi-paso con precision ajustable mediante el numero de pasadas por el bucle (1 a 4); NVIDIA reporta que con mas loops el modelo razona mejor y genera menos tokens.
- Soporte de tool calling / function calling, verificado en los builds de NetProjects.
- Capacidad de agentes y resolucion de tareas de ingenieria de software; NVIDIA reporta 65,5 en SWE-bench Verified con 4 loops.
- Razonamiento matematico competitivo; NVIDIA reporta 94,6 en AIME25 con 4 loops.
- Contexto largo de hasta 256K tokens validado por NVIDIA.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de razonamiento local en Mac: ejecutar el modelo con 3 o 4 loops en un MacBook con chip M para resolver problemas matematicos o de logica sin conexion a la nube, aprovechando que el checkpoint de 1,36 GB cabe en memoria unificada sin penalizacion apreciable.
- Agente de programacion en local: usar el soporte de tool calling y el modo de razonamiento para tareas como ejecutar tests, leer ficheros o invocar comandos mediante un servidor compatible con OpenAI (`mlx_lm.server`), con 4 loops cuando la precision importa.
- Prototipado rapido de aplicaciones con contexto largo: el contexto de 256K tokens permite cargar documentos extensos o repositorios completos en una sola peticion, util para analisis de codigo o resumenes de documentacion tecnica.
- Atencion al cliente automatizada en entornos con privacidad estricta: despliegue local con `mlx_lm.server` para conversaciones multi-turno donde los datos no pueden salir del dispositivo, ajustando los loops segun el presupuesto de latencia.
- Evaluacion comparativa de cuantizaciones: el repo incluye una tabla de builds (8, 6, 4, 3, 2,5 y 2 bits) con metricas de KL y coincidencia de siguiente token frente a bf16, util como caso de estudio para investigadores que comparan tecnicas de compresion.
- Generacion de codigo asistida en editores locales: integrar el modelo mediante el servidor OpenAI-compatible y desactivar el modo thinking para autocompletado rapido, o activarlo para tareas de depuracion mas complejas.
- Investigacion sobre modelos en bucle: el codigo `dory2_tcq.py` y la receta LayerFit permiten reproducir y experimentar con arquitecturas recurrentes/looped y cuantizacion trellis en Apple Silicon.

## Benchmarks y rendimiento

La model card cita benchmarks de NVIDIA (94,6 en AIME25 y 65,5 en SWE-bench Verified con 4 loops), pero la tabla de benchmarks de la model card esta truncada en la informacion disponible. Si se dispone de las metricas de calidad de la cuantizacion, medidas por NetProjects el 23 de diciembre de 2026 en un MacBook Pro M5 Max (128 GB):

| Metrica | Valor |
|---|---|
| Coincidencia de siguiente token con bf16 (2 loops) | 75,2% |
| Coincidencia de siguiente token con bf16 (4 loops) | 75,7% |
| Divergencia KL frente a bf16 (2 loops) | 0,350 |
| Divergencia KL frente a bf16 (4 loops) | 0,344 |
| Velocidad (1 peticion, 128 tokens, 2 loops) | 107 tok/s |
| Memoria pico | 2,0 GB |

Comparativa con otros builds del mismo modelo (mismos datos de medicion):

| Build | Tamano | Coincidencia 2 loops | KL 2 loops | Velocidad 2 loops | Memoria pico |
|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3% | 0,002 | 77 tok/s | 5,1 GB |
| 6-bit (recomendado) | 3,41 GB | 96,3% | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit | 2,40 GB | 90,1% | 0,051 | 116 tok/s | 3,1 GB |
| 3-bit LayerFit | 1,91 GB | 79,7% | 0,258 | 129 tok/s | 2,6 GB |
| 2,5-bit LayerFit TCQ | 1,55 GB | 80,7% | 0,192 | 103 tok/s | 2,2 GB |
| 2-bit LayerFit TCQ (este build) | 1,36 GB | 75,2% | 0,350 | 107 tok/s | 2,0 GB |
| 2-bit plano | 1,43 GB | 37,4% | 2,417 | – | – |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,0 GB de memoria pico medida en MacBook Pro M5 Max (128 GB) con 2 loops; el repo pesa 1,36 GB.
- GPU recomendadas: chips de Apple Silicon (la libreria MLX solo funciona en Macs con chip M). No es compatible con CUDA ni con GPUs NVIDIA/AMD.
- Cabe en cualquier Mac con Apple Silicon con al menos 8 GB de memoria unificada, dado el bajo consumo de 2,0 GB pico.
- Opciones de despliegue: `mlx-lm==0.32.2` (CLI `mlx_lm.generate` y servidor OpenAI-compatible `mlx_lm.server`), con `--trust-remote-code` obligatorio para cargar `dory2_tcq.py`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta informacion.
- Latencia y throughput: 107 tok/s para una peticion generando 128 tokens con 2 loops en un M5 Max; el numero de loops se ajusta con la variable de entorno `DORY2_LOOPS` o con `model.set_loops(n)`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs Dory 2.0 4B (este build, 2-bit TCQ MLX) | 4B | 256K | openmdw-1.1 | Hugging Face, solo Apple Silicon | 1,36 GB, 107 tok/s en M5 Max |
| Nemotron-Labs Dory 2.0 4B 6-bit MLX (NetProjects) | 4B | 256K | openmdw-1.1 | Hugging Face, solo Apple Silicon | 3,41 GB, 88 tok/s, recomendado por el autor |
| Nemotron-Labs Dory 2.0 4B BF16 (NVIDIA) | 4B | 256K | openmdw-1.1 | Hugging Face | Referencia de calidad; mas pesado |
| Nemotron-Labs Dory 2.0 4B GGUF | 4B | 256K | openmdw-1.1 | Enlazado desde la model card del 6-bit | Alternativa multiplataforma; datos no disponibles en esta ficha |

No se dispone de datos de otros modelos de 4B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada notablemente la fidelidad: solo el 75,2% de coincidencia de siguiente token con bf16 y KL de 0,350, frente al 96,3% y KL 0,006 del build de 6 bits. Para produccion donde la precision importa, el autor recomienda el build de 6 bits.
- Requiere `--trust-remote-code` porque el decodificador trellis y la arquitectura estan en codigo personalizado (`dory2_tcq.py`); esto implica ejecutar codigo de terceros.
- Solo funciona en Apple Silicon con MLX; no hay soporte CUDA, ROCm, vLLM, llama.cpp ni Ollama documentado.
- El modelo piensa antes de responder por defecto, lo que aumenta la latencia y el consumo de tokens; es necesario desactivar `enable_thinking` para respuestas directas.
- El cambio de numero de loops entre peticiones obliga a reiniciar la cache de prompt (`model.set_loops(4)` seguido de nueva cache).
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; el repo la etiqueta como "other".
- No hay informacion sobre idiomas soportados, sesgos conocidos ni riesgo de alucinacion especifico de esta cuantizacion.
- El modelo base es de NVIDIA, pero este build no esta afiliado a NVIDIA; los problemas de la cuantizacion deben reportarse a NetProjects.
- La model card tiene la tabla de benchmarks de NVIDIA truncada; no se pueden verificar aqui los resultados completos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- Modelo base (NVIDIA, BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build 6-bit (recomendado por el autor): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Receta LayerFit (GitHub): https://github.com/internet-projects/layerfit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Sitio del autor (NetProjects): https://netprojects.com

# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit

## Resumen
NemoChonk-Nano-95B-A7B-Preview-MLX-2bit es una cuantizacion MLX en 2 bits del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un MoE de 95,2B parametros totales con 6,7B activos, ventana de contexto de 1M tokens y entrada multimodal (texto e imagen), desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition.

La relevancia de esta variante concreta es de despliegue: reduce el peso del repositorio a 32,5 GB y permite cargar el modelo en equipos Apple Silicon con 36 GB de memoria unificada, algo inviable con los pesos originales en MXFP4. La cuantizacion es mixta y calibrada por tipo de tensor: expertos MoE en 2 bits afines (group_size=128), atencion y FFN compartida en 4 bits (group_size=64), embeddings, cabeza y proyecciones latentes en 8 bits (group_size=64), y pesos de vision en BF16.

Al ser una cuantizacion de terceros, no anade capacidades nuevas al modelo base; su interes esta en el compromiso entre huella de memoria y fidelidad de salida (KL medio de 0,23215 y 81,47% de acuerdo top-1 frente a la referencia MXFP4 + BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia mistral_large5) con vision; cuantizacion MLX |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (modelo base) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2 bits afines en expertos MoE (group_size=128), 4 bits en atencion y FFN compartida (group_size=64), 8 bits en embeddings/cabeza/proyecciones latentes (group_size=64), BF16 en vision; 2,59 bpw medios |
| Idiomas soportados | Aproximadamente 50 (segun la model card del modelo base); lista concreta no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en el repo) |
| Formato de pesos | Safetensors para MLX, con tokenizer tekken.json y loader propio mlx_mistral_large5.py |

## Arquitectura y entrenamiento
El modelo base es un MoE de 95,2B parametros con 6,7B activos, disenado para servir en una sola GPU (H100 o H200 en FP8) y con ventana de contexto de 1M tokens. El tokenizer es n4-v6 con un vocabulario de aproximadamente 262k tokens. La entrada es multimodal (texto e imagen) y la salida es texto. El modelo base se distribuye en precision MXFP4 y fue el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition.

Esta variante de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento calibrada con MLX. Los expertos enrutados del MoE se cuantizan a 2 bits afines con group_size=128, mientras que las capas mas sensibles (atencion, FFN compartida, embeddings, cabeza y proyecciones latentes) conservan 4 u 8 bits, y el codificador de vision permanece en BF16. El resultado son 32,48 GB de pesos con 2,59 bits por peso efectivos.

El repositorio incluye un loader independiente (`mlx_mistral_large5.py`) porque el soporte upstream de `mistral_large5` en `mlx-lm` aun estaba pendiente en el momento de la publicacion.

## Capacidades
- Generacion de texto con razonamiento ajustable por peticion: niveles low, high (por defecto) y max.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1M tokens, adecuada para documentos largos y sesiones agenticas extensas.
- Capacidades multilingues en torno a 50 idiomas segun la model card del base.
- Generacion de codigo y tareas de matematicas razonamiento segun la documentacion del modelo base.
- Flujos agenticos multi-paso y descomposicion explicita de tareas, con definicion de herramientas a invocar (la model card menciona tool calling en el contexto de agentes).
- Modo de esfuerzo de razonamiento configurable por peticion para intercambiar latencia por precision.

## Casos de uso
- Ejecucion local en Apple Silicon: cargar el modelo en un Mac con 36 GB de memoria unificada mediante el loader incluido y el stack MLX, util para prototipado e investigacion sin GPU dedicada.
- Analisis de documentos extensos: aprovechar la ventana de 1M tokens para resumir, extraer y responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada.
- Copilotos de codigo en local: usar el modelo como asistente de programacion en entornos de desarrollo sobre macOS, con el nivel de razonamiento bajo para autocompletado y alto para refactorizaciones.
- Flujos agenticos de varios pasos: descomponer tareas y encadenar llamadas a herramientas con contexto largo, ajustando el esfuerzo de razonamiento a max en los pasos criticos.
- Procesamiento de imagenes con texto asociado: extraer informacion de capturas, diagramas o documentos escaneados gracias a la entrada image-text-to-text, manteniendo los pesos de vision en BF16.
- Traduccion y resumen multilingue: cubrir aproximadamente 50 idiomas en tareas de traduccion y sintesis de contenido para equipos internacionales.
- Evaluacion comparativa de cuantizaciones: usar este checkpoint como referencia de 2 bits para medir degradacion frente a MXFP4 + BF16 con las metricas KL y top-1 publicadas.

## Benchmarks y rendimiento
La model card del repositorio publica metricas de fidelidad de la cuantizacion frente a la referencia nativa MXFP4 + BF16, medidas sobre WikiText-2, Mistral v15 chat y texto reservado (160x512 tokens):

| Variante | Tamano | bpw | KL medio | KL Wiki | KL Chat | KL Held | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 32,48 GB | 2,59 | 0,23215 | 0,23274 | 0,17620 | 0,28753 | 81,47% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Memoria: el repositorio ocupa 32,5 GB; la model card indica que cabe en 36 GB de memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) con al menos 36 GB de memoria unificada para esta variante; el modelo base requiere 1x H100 o 1x H200 en FP8.
- GPU de consumo: no aplica a esta variante, que esta pensada para MLX en Apple Silicon; no hay datos de ejecucion en RTX 4090.
- Despliegue: MLX con el loader incluido `mlx_mistral_large5.py`, `mlx`, `mistral-common` y `huggingface-hub`. No hay soporte upstream de `mistral_large5` en `mlx-lm` en el momento de la publicacion; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit | 95,2B totales / 6,7B activos | 1M | MLX 2-bit mixta (2,59 bpw) | mistral-5-ecosystem-open-weight-license | Hugging Face, 124 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M | MXFP4 | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| Otras cuantizaciones MLX del mismo base | 95,2B totales / 6,7B activos | 1M | no disponible | mistral-5-ecosystem-open-weight-license | no disponible |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 2 bits introduce degradacion medible: KL medio de 0,23215 y 81,47% de acuerdo top-1 frente a la referencia, con mayor desviacion en texto reservado (KL 0,28753).
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado tasas especificas.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones de uso comercial que deben revisarse antes de produccion; no se detallan en la informacion disponible.
- La lista concreta de idiomas soportados no esta disponible; solo la cifra aproximada de 50 del modelo base.
- Dependencia de un loader propio (`mlx_mistral_large5.py`) por falta de soporte upstream en `mlx-lm`, lo que puede afectar al mantenimiento y a la integracion con herramientas estandar.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- El checkpoint es una preview del modelo base; su comportamiento puede cambiar en versiones estables.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai

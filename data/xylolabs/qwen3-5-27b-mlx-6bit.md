# Xylolabs/Qwen3.5-27B-MLX-6bit

## Resumen
Xylolabs/Qwen3.5-27B-MLX-6bit es una cuantizacion a 6 bits del modelo Qwen3.5-27B de Qwen, distribuida en formato MLX para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. La cuantizacion se ha realizado con OBS (Optimal Brain Surgeon) y aplica una asignacion de precision no uniforme: capas de embedding y atencion lineal por encima de la media en 8 bits, y matriz de atencion y MLP en 6 bits, manteniendo pesos de normalizacion y parametros de GatedDeltaNet en BF16/FP32.

El modelo base es un transformer hibrido escasamente activado en el que conviven Gated DeltaNet (atencion lineal) y atencion con compuertas, con un total de 27.000 millones de parametros y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000. Incorpora ademas un predictor multi-token (MTP) que permite decodificacion especulativa en `oMLX >= 0.8.6rc1`.

Es relevante porque permite ejecutar un modelo de 27B con calidad muy cercana a BF16 (97,97 % de acuerdo top-1 en WikiText-2 y 98,42 % en chat) en un espacio de disco de 23,0 GB, con licencia Apache 2.0 y sin salida de datos a la nube. El repositorio acumula 520 descargas desde su publicacion el 11 de diciembre de 2026.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Gated Attention, con MTP multi-paso |
| Parametros totales | 27B (modelo base Qwen3.5-27B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 6 bits grupo 64 (atencion lineal/MLP); 8 bits grupo 64 (embedding, lm_head y proyecciones in_proj_a/in_proj_b); BF16/FP32 para normas y parametros de GatedDeltaNet. Existen tambien variantes oficiales de Xylolabs en 4 y 8 bits |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base; el campo de idiomas del repositorio cuantizado no esta poblado |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`model-mtp.safetensors` para el drafter 8 bits); libreria `mlx-lm` |
| Tamano del repositorio | 23,0 GB |
| Capa destrezas / biblioteca | `mlx`, `text-generation`, `conversational`, `quantized` |

## Arquitectura y entrenamiento
El bloque base repite 16 veces la cascada `3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)` sobre 64 capas, con dimension oculta 5120 y un FFN de dimension intermedia 17.408. Gated DeltaNet emplea 48 cabezas para V y 16 para QK con dimension de cabeza 128; la Gated Attention emplea 24 cabezas Q y 4 KV con dimension de cabeza 256 y RoPE de dimension 64. El vocabulario esta troceado en 248.320 entradas (padded) y los embeddings de entrada y la cabeza `lm_head` no estan atados. En la parte cuantizada, los promedios de precision siguen el mapa anterior y los pesos de norma, A_log, dt_bias y conv1d permanecen en BF16/FP32 para evitar perdidas en la atencion lineal.

Qwen3.5 se entreno combinando preentrenamiento multimodal de fusion temprana y postentrenamiento, con una etapa de RL distribuida en entornos de hasta millones de agentes y con una eficiencia multimodal cercana al 100 % respecto a entrenamientos solo texto. La model card del modelo base cita un predictor multi-token entrenado con multiples pasos; Xylolabs publica el drafter asociado en safetensors de 8 bits para usarlo como decodificacion especulativa (MTP) en oMLX a partir de 0.8.6rc1. Los datos exactos de entrenamiento (numero de tokens, mezcla, uso de RLHF/DPO) no se detallan en la model card disponible.

## Capacidades
- Generacion de texto y conversacion multi-turno con ventana nativa de 262.144 tokens, extensible hasta 1.010.000.
- Razonamiento, matematicas y generacion de codigo segun la documentacion del modelo base.
- Capacidad multimodal de imagen, heredada del encoder de vision y del entrenamiento de fusion temprana; la model card del cuantizado no detalla el pipeline de vision dentro de MLX.
- Soporte de agentes y razonamiento multi-paso; el modelo base se entreno con RL sobre entornos de agentes a gran escala.
- Coherencia de comportamiento con respuestas sospechosamente alineadas al modelo base (98,42 % de acuerdo top-1 en el dataset de chat).
- Codificacion de 201 idiomas y dialectos en la model card del modelo base.
- Decodificacion especulativa por MTP: el repositorio incluye `model-mtp.safetensors` que se activa con `mtp_enabled = true` en oMLX >= 0.8.6rc1.
- Compatibilidad con `mlx-lm` de Apple; el modelo base lo es con Transformers, vLLM, SGLang y KTransformers, aunque esta cuantizacion concreta solo se ha preparado para MLX.

## Casos de uso
- Ejecucion local en Mac Apple Silicon para tareas de programacion asistida: con 23 GB en disco y una ventana de 262.144 tokens, el modelo cubre repositorios medianos en contexto sin recurrir a la nube; su calidad tras cuantizar (97,97 % top-1 en WikiText-2, 98,42 % en chat) reduce el riesgo de regresiones visibles respecto a BF16.
- Atencion al cliente automatizada en un portatil: las conversaciones largas y con politicas extensas caben dentro de la ventana nativa, y la cuantizacion de 6 bits permite servir el modelo en una maquinaria sin GPU dedicada.
- Procesamiento offline de documentos extensos (contratos, informes, expedientes): el contexto de 262.144 tokens, extensible hasta 1.010.000, permite pasar documentos completos en una sola llamada para extraccion de datos y resumen.
- Agentes multi-paso sobre herramientas: el modelo base se entreno con refuerzo sobre entornos de agentes y sigue patrones de tool calling; en MLX puede orquestarse desde un script local con la API de `mlx-lm`.
- Generacion y revision de codigo con foco en privacidad: al no depender de servicios externos, integrable en pipelines internos con datos sensibles, con licencia Apache 2.0 para uso corporativo.
- Investigacion comparativa de cuantizacion: el repo publica una matriz 4/6/8 bits con KL, top-1 y answer check (7/7 en las tres), lo que permite reproducir esludios de degradacion con el script de evaluacion asociado (`BENCHMARKS.md`).
- Despliegue de prototipos sobre libros blancos o bases de conocimiento largas: la combinacion de contexto grande y formato `mlx-lm` simplifica las pruebas en portatiles antes de mover la carga a servidores GPU.

## Benchmarks y rendimiento
Los datos publicados por el autor se limitan a metricas de fidelidad respecto a BF16 sobre NVIDIA H200 con `mlx-lm` (WikiText-2, dataset de chat y texto held-out). No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 22,998 | 0,003230 | 97,97 % | 0,001296 | 98,42 % | 0,001827 | 98,24 % | 7/7 |
| Xylolabs MLX 8-bit | 29,080 | 0,002319 | 98,41 % | 0,000775 | 98,69 % | 0,000902 | 98,64 % | 7/7 |
| Xylolabs MLX 4-bit | 15,995 | 0,017967 | 93,84 % | 0,013345 | 95,18 % | 0,019931 | 94,05 % | 7/7 |

## Requisitos de hardware
- Repositorio de 23 GB: requiere roughly 24 GB libres en disco para la descarga y el drafter asociado.
- Inferencia en Apple Silicon: el modelo esta en MLX 6 bits, disenado para memoria unificada; con 32 GB de RAM unificada se puede cargar, aunque 48 GB o mas recomienda para dejar espacio a un contexto largo.
- En GPU dedicada: la evaluacion oficial se hizo con NVIDIA H200 y `mlx-lm`; no hay cifras publicadas para RTX 4090, A100 u otros.
- Opciones de despliegue: `mlx-lm` (modelo principal) y `omlx serve` a partir de 0.8.6rc1 (con `mtp_enabled = true` para decodificacion especulativa por MTP). El modelo base soporta ademas Transformers, vLLM, SGLang y KTransformers, pero esta cuantizacion concreta no se ha empaquetado para esas pilas.
- Latencia y throughput: no publicados; el autor solo indica que la activacion de MTP en oMLX reduce latencia al usar el drafter de 8 bits.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato / Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-6bit | 27B | 262.144 (ext. 1.010.000) | MLX 6 bits, 23,0 GB | Apache 2.0 | 520 descargas |
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B | 262.144 (ext. 1.010.000) | MLX 8 bits, 29,1 GB | Apache 2.0 | Mejor fidelidad (98,41 % top-1), mas pesado |
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B | 262.144 (ext. 1.010.000) | MLX 4 bits, 16,0 GB | Apache 2.0 | Mas ligero, 93,84 % top-1 |
| Qwen/Qwen3.5-27B (base) | 27B | 262.144 (ext. 1.010.000) | BF16 safetensors | Apache 2.0 | Referencia de fidelidad |

No se han aportado datos comparativos con modelos de la misma categoria fuera de la familia Qwen3.5; no disponible.

## Limitaciones y advertencias
- Cuantizacion de 6 bits: las metricas top-1 rondan el 98 %, pero el KL no es cero; tareas de razonamiento o codigo pueden degradar de forma no uniforme respecto a BF16.
- La asignacion de precision es heterogenea (8 bits en embedding, lm_head e in_proj_a/b; 6 bits en atencion y MLP) y los pesos de norma en BF16/FP32; cualquier mezcla accidental de archivos del repo con otras cuantizaciones invalida el comportamiento medido.
- El recuento de parametros del repositorio aparece como "sin verificar" en Hugging Face; no se debe inferir el tamano de pesos ni la VRAM a partir de este campo.
- Solo aplicable a Apple Silicon: el formato MLX no funciona en CUDA ni ROCm; para servidores GPU hay que recurrir al modelo base o a otras cuantizaciones.
- La model card del cuantizado no documenta idiomas, sesgos ni riesgos de alucinacion especificos; lo declara el modelo base pero esta cuantizacion no publica evaluaciones por idioma.
- El MTP requiere `oMLX >= 0.8.6rc1` y `mtp_enabled = true`; el README indica que el drafter es de 8 bits, por lo que conviene probar el comportamiento con y sin el activado.
- La API de generacion y la portabilidad del pipeline de vision del modelo multimodal no estan validadas en `mlx-lm` segun la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero cualquier distribucion debe mantener los avisos de atribucion y las notas del proyecto Qwen.
- No hay benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion; cualquier evaluacion comparativa exige medirlos sobre el propio setup.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Cuantizacion 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Cuantizacion 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Benchmarks asociados: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit/blob/main/BENCHMARKS.md
- Imagen de precision media por tamano: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit/resolve/main/accuracy-mean-kl-dark.png
- Imagen de acuerdo top-1: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit/resolve/main/accuracy-top1-dark.png
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio del pipeline de cuantizacion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq/main
- Chat de Qwen: https://chat.qwen.ai

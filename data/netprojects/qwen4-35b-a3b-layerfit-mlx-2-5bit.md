# netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba Group), con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta ficha cubre la version cuantizada a 2,5 bits realizada por NetProjects con su metodo LayerFit, empaquetada en formato MLX para Apple Silicon.

La cuantizacion reduce los pesos a 27,8 GB repartidos en 6 shards, frente a los pesos BF16 originales. El proceso mantiene rutas criticas en 8 bits (proyecciones de atencion, expertos compartidos, mixers de hyper-conexion, tabla de embeddings y cabeza de salida) mientras comprime los expertos enrutados a 2 bits, con las proyecciones down de los 16 expertos mas sensibles en 3 bits. La tabla de n-gramas de 12,8 GB se cuantiza a 4 bits afin (grupo 32) y puede mapearse en memoria desde SSD.

El modelo conserva las capacidades del original: generacion de texto y vision (pipeline image-text-to-text), tool calling, una cabeza MTP (multi-token prediction) nativa y un embedding de n-gramas de 20.000 millones de parametros. Destaca como una opcion viabla para inferencia local en Mac con memoria unificada limitada, especialmente con las tecnicas de offload de expertos y de la tabla n-gramas que describe el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal/hibrida, hyper-conexiones, cabeza MTP y embedding de n-gramas |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5-bit LayerFit; rutas activas 8-bit; expertos enrutados 2-bit (grupo 64); expertos down 3-bit en 16 capas; tabla n-grama 4-bit afin (grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 6 shards, 27,8 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B parametros totales y 3B activos, disenado por el equipo Qwen. La model card menciona proyecciones de atencion y atencion lineal, expertos compartidos, hyper-conexion mixers, proyecciones key/value de n-gramas, una tabla de embedding de n-gramas de 20.000 millones de parametros y una cabeza MTP (multi-token prediction) nativa. El pipeline es image-text-to-text, por lo que el modelo admite entrada de imagen y texto.

La version de esta ficha no ha sido reentrenada: es una cuantizacion del modelo BF16 original (revision upstream `849378c8db0d4537b7c6731738147378729d8920`). La calibracion para el redondeo por matriz de importancia se realizo con 1.024 muestras de calibracion de 512 tokens, capa por capa, sobre los pesos BF16 originales. La herramienta empleada fue oMLX 0.8.5 (modo `eq`/enhanced con calibracion en streaming). Los pesos de la cabeza MTP se actualizaron el 8 de diciembre de 2026 a los publicados por Qwen el 7 de diciembre; el resto de pesos no cambio.

La fidelidad frente al BF16 original, medida con los mismos token IDs, es de 76,7% de acuerdo top-1 en texto plano y codigo (7.488 posiciones en 24 ventanas, KL media 0,283) y 83,8% en respuestas de chat (451 posiciones en 12 prompts, KL media 0,353).

## Capacidades

- Generacion de texto en conversacion multi-turno (pipeline conversational).
- Comprension de imagen y preguntas visuales (image-text-to-text).
- Tool calling y function calling; la model card indica que se probo una llamada estructurada y el uso del resultado de la herramienta.
- Cabeza MTP para decodificacion especulativa / multi-token prediction.
- Embedding de n-gramas de 20.000 millones de parametros integrado.
- Modo de razonamiento: no disponible en la informacion proporcionada.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac: el modelo puede ejecutarse en Apple Silicon mediante MLX-VLM 0.8.6+ u oMLX 0.8.5 gracias a los 27,8 GB de pesos y al mapeo de la tabla de n-gramas en memoria o SSD.
- Asistente visual en escritorio: con `--image` y el pipeline image-text-to-text, permite preguntas sobre capturas y fotos sin salir del equipo, con tool calling para acciones del sistema.
- Agente con llamadas a herramientas: soporta tool calling y uso del resultado de la herramienta, lo que permite construir agentes que combinen vision y APIs externas.
- Generacion de codigo asistida: el acuerdo top-1 con BF16 en texto y codigo es del 76,7%, suficiente para autocompletado y explicacion de codigo en entornos offline.
- Despliegue en Macs con poca memoria: con `moe_expert_offload_resident_fraction: 0.25` y `qwen4_ple_ssd_offload`, el pico de memoria MLX medido en un M5 Max fue de 6,8 GB, a ~29 tok/s.
- Evaluacion de calidad de cuantizaciones: el repositorio ofrece builds de 3, 4, 5, 6 y 8 bits y GGUF, utiles para comparar fidelidad frente a BF16 en un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Si se publican metricas de fidelidad de la cuantizacion (medidas por el autor frente al BF16):

| Prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 76,7% | 0,283 |
| Respuestas de chat (12 prompts) | 451 | 83,8% | 0,353 |

Rendimiento indicativo con offload de expertos (3-bit, M5 Max con limite MLX de 10 GB): 100% en memoria = 16,7 GB peak y ~100 tok/s; 25% = 6,8 GB y ~29 tok/s; 15% = 5,5 GB y ~24 tok/s. El autor advierte que, con routing sin cambios, la calidad se mantiene (dentro del redondeo) y la penalizacion es de velocidad.

## Requisitos de hardware

- Plataforma: Apple Silicon (MLX). No hay soporte documentado para CUDA en este repositorio; para GPUs NVIDIA y otros backends existe la version GGUF de NetProjects.
- Memoria: los pesos ocupan 27,8 GB en disco; la carga completa de la tabla n-gramas (12,8 GB) mas los expertos requiere ~16,7 GB de memoria peak MLX en el caso de 3-bit medido; con offload al 25% baja a 6,8 GB y con 15% a 5,5 GB.
- GPUs recomendadas: no disponible en la informacion proporcionada. Los datos se refieren a un Apple M5 Max.
- Despliegue: MLX-VLM 0.8.6+, oMLX 0.8.5 con runtime Qwen4, runner offline `run_qwen4.py`, y GGUF para llama.cpp en otra build.
- Latencia y throughput: ~100 tok/s con 100% de expertos en memoria; ~29 tok/s con 25%; ~24 tok/s con 15% (indicativos, M5 Max).

## Comparativa con modelos similares

No se dispone de benchmarks ni comparativas externas de modelos similares en la informacion proporcionada. Comparativa interna entre builds del mismo modelo (mismo autor):

| Build | Precision | Uso recomendado |
|---|---|---|
| LayerFit MLX 2.5-bit (esta) | 2,5-bit | Mac con memoria limitada, offload activado |
| LayerFit MLX 3-bit | 3-bit | Equilibrio fidelidad/velocidad (91,1% top-1 en chat vs BF16) |
| LayerFit MLX 4/5/6/8-bit | 4-8 bit | Mayor fidelidad, mas memoria |
| GGUF Qwen4-35B-A3B | IQ2_M a Q8_0 | llama.cpp y backends no MLX |

## Limitaciones y advertencias

- Fidelidad reducida: el acuerdo top-1 con el BF16 original cae al 76,7% en texto/codigo; no conviene usarlo donde los errores de un token en codigo o datos numericos sean criticos.
- Solo Apple Silicon: el repositorio esta empaquetado para MLX; para otros entornos hace falta la build GGUF u otra.
- Memoria: la tabla n-gramas de 12,8 GB debe residir en memoria o en SSD via oMLX; MLX-VLM la mantiene entera en RAM.
- Offload penaliza la velocidad: pasar del 100% al 25% de expertos en memoria reduce de ~100 a ~29 tok/s.
- Idiomas y contexto no documentados en esta ficha; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion: inherente a los modelos cuantizados a muy baja precision; conviene validar las salidas en produccion.
- Licencia Apache 2.0: permite uso comercial y modificaciones, con obligacion de incluir el aviso de licencia y atribucion al equipo Qwen.
- El proyecto no esta afiliado a Alibaba Group ni al equipo Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Builds 3-bit, 4-bit, 5-bit, 6-bit y 8-bit: https://huggingface.co/netprojects (por ejemplo, https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit)
- GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Autor: https://netprojects.com
- Commit de la cabeza MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.

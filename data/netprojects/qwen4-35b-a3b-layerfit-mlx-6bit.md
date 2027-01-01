# netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-6bit es una cuantizacion en 6 bits del modelo Qwen4-35B-A3B de Qwen (equipo de Alibaba), empaquetada por NetProjects para su ejecucion nativa en Apple Silicon mediante MLX. El modelo original es un modelo de lenguaje y vision de arquitectura mixture-of-experts (MoE): 35B parametros totales con 3B activos por token, una tabla de embeddings n-gram de 20B parametros y una cabeza MTP (multi-token prediction) nativa. Esta variante suma una capa de decodificacion especulativa mediante dicha cabeza MTP y cubre tanto entrada de texto como de imagen, ademas de tool calling.

La cuantizacion LayerFit 6-bit aplica un esquema de precision mixta: las rutas siempre activas (proyecciones de atencion y atencion lineal, expertos compartidos, mixers de hyper-connection, proyecciones clave/valor del n-gram, tabla de embeddings y cabeza de salida) se mantienen en 8 bits, mientras que los expertos ruteados (la mayor parte de los parametros, con solo 8 de 256 activos por token) se cuantizan a 6 bits con round-a-fondo basado en una matriz de importancia calculada con 1.024 muestras de calibracion de 512 tokens. El resultado pesa 48,7 GB en 10 shards y mantiene una alta fidelidad frente al modelo BF16 original (92,9% de acuerdo top-1 en texto y codigo, 94,5% en respuestas de chat).

Es relevante porque representa una de las pocas alternativas publicas para ejecutar un modelo MoE multimodal de 35B con contexto de tablas n-gram en ordenadores Apple con memoria unificada, incluyendo opciones de offload de la tabla n-gram y de expertos a SSD para equipos con menos RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) multimodal con atencion lineal, hyper-connections, tabla de embeddings n-gram de 20B y cabeza MTP nativa; inferencia con MLX |
| Parametros totales | 35B (modelo base) + 20B (tabla n-gram) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit 6-bit (rutas activas 8-bit, expertos ruteados 6-bit grupo 64, tabla n-gram affine 6-bit grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 10 shards, 48,7 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba, emplea una arquitectura MoE con atencion lineal y hyper-connections, ademas de una tabla de embeddings n-gram de 20B parametros (17,9 GB en esta cuantizacion) y una cabeza nativa de multi-token prediction (MTP) orientada a decodificacion especulativa. Solo 8 de los 256 expertos ruteados se activan por token, lo que reduce la computo activo a 3B parametros frente a los 35B totales. Segun la model card, el modelo base se publico en diciembre de 2026 y su cabeza MTP se actualizo el 7 de diciembre de 2026 (commit e45bb95).

La cuantizacion LayerFit de NetProjects es una compresion de precision mixta en 6 bits aplicada sobre pesos BF16 originales: usa una matriz de sensibilidad calculada por capa con 1.024 muestras de calibracion de 512 tokens cada una (recogidas sobre los pesos BF16), round-a-fondo basado en importancia, 8 bits para todas las rutas siempre activas y 6 bits (grupo 64) para los expertos ruteados. La tabla n-gram de 17,9 GB se cuantiza a affine 6-bit (grupo 32) y puede mapearse en memoria. El proceso se realizo con oMLX 0.8.5 en modo mejorado con calibracion en streaming. No se dispone de informacion sobre los datos de entrenamiento originales del modelo base, composicion del dataset, tokens vistos ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Entrada multimodal de imagen (pipeline image-text-to-text).
- Tool calling y function calling estructurado, segun la model card el paquete se probo con generacion de texto, pregunta sobre imagen, tool call estructurado y uso del resultado de la herramienta.
- Razonamiento con cabeza MTP para decodificacion especulativa (aceleracion de la generacion).
- Capacidades multilingues: no detalladas en la informacion proporcionada.
- Ejecucion en Apple Silicon via MLX-VLM (0.8.6 o superior) y oMLX 0.8.5 (runtime Qwen4).
- Decodificacion greedy en el runner offline incluido (`run_qwen4.py`), una peticion a la vez.
- Uso offline: el paquete incluye tokenizer y chat processor locales en `processor/`.
- No se especifica una capacidad de thinking mode ni de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en Mac: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar bases de datos o APIs internas, ejecutandose localmente en un Mac Studio sin dependencia de la nube y sin enviar datos de usuario fuera del equipo.
- Analisis de imagenes con preguntas en lenguaje natural: a partir de la entrada image-text-to-text, se puede usar para describir capturas, extraer informacion de documentos escaneados o responder preguntas sobre fotografias desde un Mac con MLX-VLM.
- Generacion de codigo y asistencia a programadores en local: con tool calling y 3B parametros activos, es adecuado para autocompletado, explicacion de codigo y uso de herramientas de desarrollo en un portatil Apple con memoria unificada.
- Agentes multi-paso en escritorio Apple: la cabeza MTP permite acelerar la generacion en tareas de razonamiento encadenado, y las opciones de offload permiten trabajar en equipos con 10-16 GB de memoria unificada sacrificando velocidad por capacidad.
- Prototipado de aplicaciones multimodales: un desarrollador puede evaluar un modelo VLM MoE de 35B sin GPU dedicada usando MLX-VLM u oMLX y, si los resultados convencen, pasar a los builds GGUF del mismo autor para llama.cpp.
- Investigacion de cuantizacion: la publicacion de metricas de fidelidad frente al modelo BF16 (acuerdo top-1 y KL media) permite estudiar el impacto de precisiones mixtas en modelos MoE de forma reproducible con los datos y scripts publicados.
- Despliegue en entornos con restricciones de datos: al ser Apache 2.0 y ejecutarse en local, es util en sectores donde no se permite enviar informacion a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card si reporta metricas de fidelidad frente a los pesos BF16 originales del modelo base:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 92,9% | 0,022 |
| Respuestas de chat (12 prompts) | 451 | 94,5% | 0,043 |

## Requisitos de hardware

- El repositorio pesa 48,7 GB en 10 shards; los pesos deben residir en memoria unificada (o mapearse parcialmente) para inferir.
- MLX-VLM mantiene la tabla n-gram de 17,9 GB en memoria; en Macs pequenos la model card recomienda oMLX con offload.
- oMLX 0.8.5 permite mantener la tabla n-gram en SSD (`qwen4_ple_ssd_offload: true`) y descargar parte de los expertos ruteados (`moe_expert_offload_enabled: true`, `moe_expert_offload_resident_fraction: 0.25`), leyendo el resto cuando el router los selecciona; el ruteo no cambia, pero baja la velocidad.
- Como referencia, en el hermano 3-bit el 25% de residencia de expertos uso 6,8 GB de pico en un M5 Max con limite de memoria MLX de 10 GB; el build 6-bit necesita mas memoria que ese valor.
- No se especifican GPUs CUDA recomendadas: el modelo esta empaquetado para Apple Silicon (MLX). Para CUDA existe la version GGUF del mismo autor para llama.cpp.
- Opciones de despliegue probadas: MLX-VLM (>=0.8.6) y oMLX 0.8.5 con runtime Qwen4, ambos en macOS con Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-6bit (este) | 35B totales, 3B activos (+ 20B n-gram) | no disponible | 92,9% acuerdo top-1 (texto/codigo), 94,5% (chat) frente a BF16 | apache-2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | 35B totales, 3B activos | no disponible | no disponible | apache-2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-LayerFit-MLX-8bit | 35B totales, 3B activos | no disponible | no disponible | apache-2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-GGUF (NetProjects) | 35B totales, 3B activos | no disponible | 9 tamanos de IQ2_M a Q8_0 con projector de imagen | apache-2.0 | llama.cpp / multiplataforma |

## Limitaciones y advertencias

- Al ser una cuantizacion, introduce perdida frente a BF16: 92,9% de acuerdo top-1 en texto y codigo y 94,5% en chat; no es un modelo equivalente bit a bit al original.
- La tabla n-gram de 17,9 GB domina el uso de memoria y fuerza offload en equipos con menos de 48 GB de memoria unificada, lo que penaliza la velocidad.
- El recuento de parametros aparece sin verificar en el repositorio; los requisitos de memoria deben medirse en hardware real.
- Riesgo de alucinacion: no se dispone de evaluaciones de veracidad ni de benchmarks; la cabeza MTP acelera la decodificacion pero no garantiza hechos.
- Idiomas soportados no declarados en la informacion proporcionada; el comportamiento multilingue debe validarse empíricamente.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero el autor aclara que no esta afiliado a Alibaba ni al equipo Qwen.
- El runner offline incluido usa decodificacion greedy y una peticion a la vez; para cargas concurrentes en produccion hay que usar oMLX o MLX-VLM.
- La cabeza MTP se actualizo el 8 de diciembre de 2026; los pesos principales no cambiaron, pero conviene verificar la version runtime (oMLX 0.8.5 con runtime Qwen4) para evitar incompatibilidades.
- Pendiente de versiones: MLX-VLM requiere 0.8.6 o superior y el procesador usa transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0 y torchvision 0.29.2.

## Enlaces

- Hugging Face (este build): https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de la cabeza MTP (7 de diciembre de 2026): https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Builds hermanos LayerFit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit , https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit , https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit , https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit , https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Build GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com

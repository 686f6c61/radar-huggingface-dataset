# Xylolabs/Ornith-1.5-9B-MLX-3bit

## Resumen

Ornith-1.5-9B-MLX-3bit es una cuantizacion de 3 bits del modelo denso Ornith-1.5-9B, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base lo desarrolla ornith-ai y se presenta como el miembro mas ligero de la familia Ornith-1.5, construida a partir de Qwen3.5 y Gemma4 con preentrenamiento continuado y un bucle de auto-mejora por refuerzo. Esta version cuantizada reduce el peso de los parametros por debajo de 4,5 bits, lo que permite desplegar un modelo de 9B en equipos con memoria unificada limitada.

La relevancia de esta ficha concreta reside en el trabajo de cuantizacion: Xylolabs aplica Full-Hessian Block-OBS combinado con GPTQ intra-bloque y un mapa de precision mixta, preservando ciertas capas en 8 bits y BF16 para limitar la degradacion. El resultado ocupa 3,836 GB y mantiene una tasa de acuerdo top-1 del 81,87 % en WikiText-2 frente a la referencia BF16 en PyTorch.

El modelo base es un transformer denso de 8.953.803.264 parametros con arquitectura hibrida que combina atencion estandar y GatedDeltaNet (atencion lineal), segun se deduce del mapa de precision publicado. La licencia es MIT, lo que facilita su uso comercial, aunque la informacion disponible sobre contexto, idiomas y datos de entrenamiento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida: self_attn y linear_attn (GatedDeltaNet) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine (group_size 64 y 128), 4-bit affine (lm_head), 8-bit affine (proyecciones de atencion lineal), BF16/FP32 (normas y parametros de GatedDeltaNet) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer denso que integra capas de atencion estandar (`self_attn`) junto con capas de atencion lineal basadas en GatedDeltaNet (`linear_attn`), una variante de atencion lineal con estado recurrente. El mapa de precision de la cuantizacion revela esta estructura hibrida: las proyecciones `in_proj_a` e `in_proj_b` de la atencion lineal se mantienen en 8 bits, mientras que `in_proj_qkv`, `in_proj_z` y `out_proj` bajan a 3 bits. Los pesos de normalizacion y los parametros `A_log`, `dt_bias` y `conv1d` de GatedDeltaNet se conservan en BF16/FP32.

Segun la model card del autor base, Ornith-1.5 amplia el bucle de auto-mejora de Ornith-1.0 (desarrollado sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training) para optimizar conjuntamente la generacion de tareas, la construccion de scaffolds y los rollouts de soluciones mediante aprendizaje por refuerzo, en lugar de depender de tareas fijas curadas manualmente. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO.

La cuantizacion de Xylolabs emplea Full-Hessian en dos pasadas con reconstruccion por bloques (Block-OBS) y GPTQ intra-bloque, evaluada contra una referencia exacta en PyTorch BF16 con control de auto-KL nulo y evaluacion en fp16 para las variantes de 8 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de tareas, segun el enfoque de auto-mejora del modelo base.
- Generacion de codigo: la model card del autor base incluye una seccion de benchmarks de coding.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante MLX.

## Casos de uso

- Desarrollo local en Mac con memoria unificada limitada: el modelo ocupa 3,836 GB, por lo que puede ejecutarse en equipos Apple Silicon de gama media-alta sin GPU dedicada, usando `mlx_lm.generate`.
- Prototipado rapido de asistentes conversacionales: la ventana de contexto no esta documentada, pero el modelo esta orientado a conversacion multi-turno y permite iterar sobre prompts sin coste de infraestructura en la nube.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la degradacion de un 3-bit frente a las variantes de 4, 6 y 8 bits del mismo autor, con metricas KL y top-1 publicadas.
- Generacion de codigo en entornos con recursos restringidos: al ser un modelo de 9B denso con benchmarks de coding en la model card base, puede integrarse en editores o scripts locales para autocompletado y explicacion de codigo.
- Fine-tuning ligero o LoRA sobre la version cuantizada: la licencia MIT permite adaptar los pesos a dominios concretos sin restricciones comerciales.
- Despliegue en dispositivos edge o moviles: el autor base menciona una variante Mobile cuantizada, lo que sugiere que la familia esta pensada para escenarios de baja memoria; esta version MLX es un paso intermedio para escritorio.
- Educacion e investigacion: permite estudiar el efecto de la precision mixta (3/4/8 bits) en capas de atencion lineal frente a atencion estandar en un modelo real.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por Xylolabs, medidas contra la referencia exacta en PyTorch BF16 sobre WikiText-2 (80x512), chat en texto plano (37x512) y prosa reservada (40x512):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 3,836 | 0,171576 | 81,87 % | 0,137884 | 85,07 % | 0,176864 | 82,12 % | 6/7 |
| MLX 4-bit | 5,141 | 0,046265 | 90,18 % | 0,032751 | 92,47 % | 0,046145 | 90,61 % | 6/7 |
| MLX 6-bit | 7,276 | 0,005471 | 96,83 % | 0,003193 | 97,86 % | 0,004809 | 97,25 % | 6/7 |
| MLX 8-bit | 9,515 | 0,002737 | 97,41 % | 0,001107 | 98,42 % | 0,001484 | 98,12 % | no disponible |

La model card del autor base incluye una tabla de benchmarks con secciones de coding y comparaciones frente a Ornith-1.0-9B, Qwen3.5-9B, Qwen3.6-35B-A3B y Gemma-4-31B, pero los valores numericos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,836 GB para los pesos en 3 bits; anadir memoria para KV cache y overhead de MLX.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada suficiente; no es compatible de forma nativa con CUDA sin conversion a otro formato.
- Cabe en GPU consumer: si, en equipos Apple con al menos 8 GB de memoria unificada (recomendable 16 GB para margen de contexto).
- Opciones de despliegue: `mlx-lm` (libreria oficial del repo), con el comando `mlx_lm.generate --model Xylolabs/Ornith-1.5-9B-MLX-3bit --prompt "Hello"`. Otras opciones como vLLM, llama.cpp, Ollama o TGI requeririan conversion previa a GGUF u otro formato, no documentada en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MLX-3bit | 8,95B denso | no disponible | 3-bit MLX | MIT | Hugging Face |
| Ornith-1.5-9B-MLX-4bit | 8,95B denso | no disponible | 4-bit MLX | MIT | Hugging Face |
| Ornith-1.5-9B-MLX-8bit | 8,95B denso | no disponible | 8-bit MLX | MIT | Hugging Face |
| Ornith-1.5-9B (base) | 8,95B denso | no disponible | BF16 | MIT | Hugging Face |

Las alternativas de otros desarrolladores (Qwen3.5-9B, Gemma-4-31B, Qwen3.6-35B-A3B) aparecen en los benchmarks de la model card base, pero no se dispone de sus especificaciones completas ni de resultados numericos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad: la KL en WikiText-2 es 0,171576 frente a 0,002737 en 8 bits, y el acuerdo top-1 cae al 81,87 %. No es recomendable para tareas que exijan alta precision.
- El mapa de precision mixta mantiene algunas capas en 8 bits y BF16, por lo que el rendimiento real puede variar segun el hardware y la implementacion de MLX.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de factualidad publicadas para esta version cuantizada.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales (Qwen3.5, Gemma4) antes de desplegar en produccion.
- El modelo esta pensado para MLX y Apple Silicon; su uso en CUDA requiere conversion no documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La fecha de creacion (2026-12-11) y la referencia a modelos como Qwen3.5, Qwen3.6 y Gemma-4 indican que se trata de un ecosistema posterior a los modelos publicos actuales; verificar la disponibilidad real de las dependencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Version 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Version 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Version 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit/blob/main/BENCHMARKS.md

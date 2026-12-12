# Xylolabs/Nemotron-3-Nano-4B-MLX-3bit

## Resumen

Nemotron-3-Nano-4B-MLX-3bit es una cuantizacion a 3 bits del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, desarrollado originalmente por NVIDIA Corporation y convertido por Xylolabs para su uso con la libreria MLX en hardware Apple Silicon. El modelo base es un SLM (small language model) de aproximadamente 3.974 millones de parametros, entrenado desde cero por NVIDIA y disenado como modelo unificado para tareas de razonamiento y no razonamiento, con la particularidad de generar una traza de razonamiento antes de la respuesta final, controlable mediante system prompt.

La relevancia de esta version concreta reside en su reduccion de tamano: el repositorio ocupa 1.8 GB y los pesos cuantizados a 3 bits ocupan 1.741 GB, lo que permite ejecutar un modelo de casi 4000 millones de parametros en equipos con memoria unificada limitada. La cuantizacion emplea una tecnica de Full-Hessian Block-OBS combinada con GPTQ intra-bloque, con reconstruccion por bloques y dos pasadas, manteniendo en BF16/F32 las capas criticas de Mamba (conv1d, A_log, D, dt_bias) y las RMSNorm.

El modelo base pertenece a la familia Nemotron 3 de NVIDIA, con arquitectura hibrida Nemotron-H (Mamba + atencion), y esta publicado bajo la licencia NVIDIA Nemotron Open Model License. Esta version MLX esta pensada especificamente para inferencia en Mac mediante `mlx-lm`, y su interes principal es ofrecer un equilibrio entre fidelidad respecto al BF16 de referencia y un consumo de memoria muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H hibrida (Mamba + atencion), segun tags y mapa de precision |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine con group size 64; existen variantes 4-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (pesos); Apache-2.0 para el codigo de configuracion y modelado |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida Nemotron-H que combina capas Mamba con capas de atencion, tal como refleja el mapa de precision del repositorio: las proyecciones `in_proj`, `out_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj` y `down_proj` del mixer, asi como `lm_head` y `embeddings`, se cuantizan a 3 bits, mientras que los parametros especificos de Mamba (`conv1d`, `A_log`, `D`, `dt_bias`) y las RMSNorm se mantienen en BF16 o F32 sin perdida. El modelo fue entrenado desde cero por NVIDIA entre diciembre de 2025 y enero de 2026, con datos de preentrenamiento con fecha de corte en septiembre de 2024.

La cuantizacion aplicada por Xylolabs utiliza Full-Hessian Block-OBS con GPTQ intra-bloque, en dos pasadas, con reconstruccion por bloques, lo que permite minimizar la divergencia KL respecto al BF16 de referencia. El modelo base esta disenado como modelo unificado de razonamiento y no razonamiento: genera una traza de razonamiento antes de la respuesta final, y este comportamiento puede controlarse mediante system prompt para que el modelo responda directamente sin razonamiento intermedio. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento explicito: el modelo genera una traza de razonamiento antes de la respuesta final.
- Control del modo de razonamiento mediante system prompt (razonamiento o respuesta directa).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad especial: modo de razonamiento controlable (thinking mode), segun la model card del modelo base.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: gracias a sus 1.741 GB de pesos a 3 bits, el modelo puede ejecutarse en equipos Apple Silicon con 8-16 GB de memoria unificada mediante `mlx-lm`, permitiendo prototipado y pruebas sin GPU dedicada.
- Asistente conversacional en local: el modelo gestiona dialogos multi-turno y, al ser un SLM, puede desplegarse en entornos de escritorio o portatiles para asistentes personales que no requieren conexion a la nube.
- Razonamiento con control de coste: al poder desactivar la traza de razonamiento mediante system prompt, es adecuado para pipelines donde se quiere razonamiento solo en consultas complejas y respuestas directas en las simples, reduciendo latencia y tokens generados.
- Evaluacion y experimentacion con cuantizacion: util para investigadores que comparan la fidelidad de distintas cuantizaciones (3, 4, 6 y 8 bits) del mismo modelo base usando las metricas KL y top-1 publicadas por el autor.
- Generacion de texto en aplicaciones embebidas o de borde: el reducido tamano del repositorio (1.8 GB) facilita su integracion en aplicaciones de escritorio con requisitos de memoria estrictos.
- Educacion y demostraciones de modelos hibridos Mamba-atencion: permite estudiar el comportamiento de una arquitectura Nemotron-H cuantizada en hardware de consumo Apple.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs miden la fidelidad de la cuantizacion respecto al BF16 de referencia en `mlx-lm`, no el rendimiento absoluto del modelo en tareas estandar. Se presentan a continuacion:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 1.741 | 0.092511 | 83.89% | 0.102855 | 85.31% | 0.092186 | 84.03% | 6/7 |
| MLX 4-bit | 2.237 | 0.020118 | 91.87% | 0.021866 | 92.60% | 0.019649 | 91.97% | 6/7 |
| MLX 6-bit | 3.230 | 0.001872 | 97.41% | 0.001837 | 97.96% | 0.001803 | 97.65% | 6/7 |
| MLX 8-bit | 4.223 | 0.000697 | 98.41% | 0.000639 | 98.88% | 0.000662 | 98.55% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1.741 GB de pesos a 3 bits; con overhead de ejecucion, se recomienda al menos 4-6 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y posteriores) con memoria unificada suficiente; la libreria es MLX, no CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA consumer en este formato.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano 3-bit | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-MLX-3bit | 3.974 M | no disponible | 1.741 GB | NVIDIA Nemotron Open Model License | Hugging Face (MLX) |
| Nemotron-3-Nano-4B-MLX-4bit | 3.974 M | no disponible | 2.237 GB | NVIDIA Nemotron Open Model License | Hugging Face (MLX) |
| Nemotron-3-Nano-4B-MLX-8bit | 3.974 M | no disponible | 4.223 GB | NVIDIA Nemotron Open Model License | Hugging Face (MLX) |
| NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | 3.974 M | no disponible | no disponible (BF16) | NVIDIA Nemotron Open Model License | Hugging Face |

Las tres variantes cuantizadas comparten el mismo modelo base y licencia; la diferencia principal es el equilibrio entre tamano y fidelidad (KL y top-1). El BF16 de referencia se usa como control con KL cero.

## Limitaciones y advertencias

- Perdida de fidelidad notable a 3 bits: la divergencia KL es de 0.092511 en WikiText-2 y 0.102855 en chat, con un top-1 del 83.89% y 85.31% respectivamente, muy por debajo de las variantes 6-bit y 8-bit; no es adecuada para tareas que exijan alta fidelidad.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se indican en la informacion disponible.
- Restricciones de licencia: los pesos se rigen por la NVIDIA Nemotron Open Model License, que puede imponer condiciones para uso comercial; es necesario revisar el texto completo antes de un despliegue en produccion. El codigo de configuracion y modelado esta bajo Apache-2.0.
- Dependencia de hardware Apple: el formato MLX no es portable a GPUs NVIDIA u otras plataformas sin conversion.
- Fecha de corte de datos: septiembre de 2024, por lo que el modelo no conoce informacion posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-3bit/blob/main/BENCHMARKS.md
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Coleccion de datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Coleccion de datasets de postentrenamiento: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq

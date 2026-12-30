# Xylolabs/GLM-4.7-Flash-MLX-4bit

## Resumen

GLM-4.7-Flash-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs el 4 de diciembre de 2026. Su propósito es facilitar la ejecución local del modelo base en hardware Apple Silicon mediante el framework MLX (`mlx-lm`), reduciendo el peso del repositorio hasta 18,4 GB frente a los 31,8 GB de la variante de 8 bits del mismo autor.

La arquitectura declarada en los metadatos es `glm4_moe_lite`, lo que indica un transformer con mezcla de expertos (MoE), aunque la model card no detalla el número total de parámetros ni los parámetros activos. El paquete emplea cuantización mixta con precisión de 4, 6 y 8 bits (afín con grupo de tamaño 64 y normas, escalas y sesgos en BF16), lo que permite conservar una fidelidad relativamente alta respecto a la referencia BF16: una divergencia KL media de 0,058 en WikiText-2 y una coincidencia top-1 del 91,48 %.

Es relevante para desarrolladores que necesitan desplegar modelos conversacionales de tipo MoE en MacBook Pro o Mac Studio sin acceso a GPU dedicadas, o en GPU NVIDIA con MLX CUDA (con la restricción documentada de ejecutar un prompt a la vez). La licencia MIT facilita su uso comercial, aunque la model card no documenta capacidades multilingües, tool calling ni benchmarks de tareas específicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`glm4_moe_lite`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantización | 4-bit/6-bit/8-bit mixto (afín, grupo g=64; normas, escalas y sesgos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base es `zai-org/GLM-4.7-Flash` (revisión `7dd20894`), etiquetado en los metadatos como `glm4_moe_lite`, es decir, una variante MoE de la familia GLM 4.7. Xylolabs aplica una cuantización mixta post-entrenamiento con precisión de 4, 6 y 8 bits, cuantizando los pesos con grupo de tamaño 64 y manteniendo normas, escalas y sesgos en BF16. El repositorio incluye el método OBS (referenciado en la tabla como "MLX 4-bit OBS"), lo que sugiere optimización basada en observaciones de activación o similares para minimizar la deriva respecto al modelo original.

No se documentan en la información disponible los detalles del preentrenamiento del modelo base: número de tokens, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones de inferencia. La model card simplemente referencia el modelo original y proporciona métricas de fidelidad de la cuantización: KL media de 0,05846 y coincidencia top-1 del 91,48 % en WikiText-2, y 0,06253 / 92,36 % en prosa reservada. La variante de 8 bits mejora a 0,03065 / 93,69 % y 0,05128 / 94,25 % respectivamente.

## Capacidades

- Generación de texto conversacional, etiquetada como `text-generation` y `conversational`.
- Razonamiento y generación de código: capacidades inferidas del modelo base GLM-4.7-Flash, no documentadas explícitamente en la model card.
- Capacidades de agentes: la model card incluye una sección "Quickstart with agents" con una instrucción para agentes de programación, lo que sugiere compatibilidad con flujos agénticos.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Desarrollo local en Apple Silicon: ejecución de un modelo conversacional MoE en MacBook Pro de 36 GB o Mac mini de 48 GB con contexto de 32K, sin GPU dedicada.
- Prototipado de asistentes conversacionales en macOS: integración mediante `mlx-lm.generate` para pruebas de prompts y generación de respuestas en aplicaciones de escritorio.
- Evaluación de agentes de programación en local: uso de la instrucción "Quickstart with agents" para que un agente de código lance y pruebe el modelo sin configuración manual.
- Investigación sobre cuantización: análisis de la degradación introducida por cuantización mixta 4/6/8 bits comparando las variantes de 4 y 8 bits sobre WikiText-2 y prosa reservada.
- Inferencia en Mac Studio de 64-256 GB: despliegue de un modelo de 18,4 GB con contexto de 32K para tareas de razonamiento y generación de código en escritorio.
- Servicios internos con GPU NVIDIA: despliegue bajo MLX CUDA con procesamiento de un prompt a la vez, adecuado para cargas de baja concurrencia.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 18,38 GB | 0,05846 | 91,48 % | 0,06253 | 92,36 % |
| Xylolabs MLX 8-bit | 31,82 GB | 0,03065 | 93,69 % | 0,05128 | 94,25 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 18,38 GB de pesos; la model card indica un ajuste en Mac con 36 GB de memoria unificada para contexto de 32K.
- GPU recomendadas: Apple Silicon (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra). En NVIDIA, MLX CUDA funciona con la advertencia de ejecutar un único prompt a la vez.
- Compatibilidad con GPU de consumo: sí, en equipos Apple con al menos 36 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (instalación mediante `pip install -U mlx-lm`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | WikiText-2 KL | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Xylolabs GLM-4.7-Flash-MLX-4bit | 18,38 GB | 4-bit/6-bit/8-bit mixto | 0,05846 | MIT | Hugging Face |
| Xylolabs GLM-4.7-Flash-MLX-8bit | 31,82 GB | 8-bit | 0,03065 | MIT | Hugging Face |
| zai-org/GLM-4.7-Flash (BF16) | no disponible | BF16 | referencia | MIT (base del repo) | Hugging Face |

No se dispone de comparaciones con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 4-bit introduce degradación medible: KL de 0,058 frente a la referencia BF16, con una coincidencia top-1 del 91,48 %; la variante de 8 bits es más fiel pero casi duplica el tamaño.
- En GPU NVIDIA con MLX CUDA 0.32.5 y 0.33.0 el modelo mezcla solicitudes concurrentes, por lo que debe ejecutarse un prompt a la vez.
- La model card no documenta idiomas, tool calling, contexto máximo efectivo ni sesgos conocidos; el contexto de 32K procede de la tabla de hardware y puede ser conservador.
- El recuento de parámetros no está verificado en los metadatos, por lo que las estimaciones de VRAM deben basarse en el tamaño del repositorio (18,4 GB).
- La licencia MIT del modelo cuantizado es permisiva, pero conviene verificar que el modelo base conserve la misma licencia antes de uso comercial.
- Riesgo de alucinación: no cuantificado en la model card; aplican las limitaciones habituales de modelos generativos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante 8-bit: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/glm-4.7-flash-mlx-4bit/
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq

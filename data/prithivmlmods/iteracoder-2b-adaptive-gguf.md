# prithivMLmods/IteraCoder-2B-Adaptive-GGUF

## Resumen

IteraCoder-2B-Adaptive-GGUF es la distribucion cuantizada en formato GGUF del modelo IteraCoder-2B-Adaptive, un modelo multimodal de codigo y uso de herramientas de 2B parametros desarrollado por IteraCompute. Parte del modelo base Qwen/Qwen3.5-2B y se ha afinado mediante un pipeline de dos etapas: un ajuste supervisado con LoRA (`r=16, alpha=32`) seguido de una optimizacion de preferencias ORPO (Odds Ratio Preference Optimization) sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO.

El modelo esta disenado especificamente para tareas de agente de software (SWE-agent), tool calling, function calling y razonamiento adaptativo. Su innovacion principal es el "adaptive reasoning": aprende a cerrar la etiqueta think de forma temprana en invocaciones directas de herramientas de un solo paso, reduciendo en un 1,1% los tokens de razonamiento en tareas de nivel "fast" manteniendo un 91,7% de precision en uso estructurado de herramientas y un 38,9% de Pass@1 global en un benchmark deterministico de 36 tareas.

Esta version GGUF, mantenida por prithivMLmods, conserva los 297 tensores de vision (`model.visual.*`) y los 15 tensores de Multi-Token Prediction (`mtp.*`) para decodificacion especulativa integrada, lo que permite acelerar la inferencia local sin necesidad de un modelo borrador separado. Se distribuye bajo licencia Apache 2.0 en multiples cuantizaciones, desde IQ3_XXS (1,01 GB) hasta BF16 (3,9 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-2B, con cabezales de vision y Multi-Token Prediction (MTP) |
| Parametros totales | 1.942.653.248 (~1,94B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q4_K_XL |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en BF16, NVFP4 y MXFP4 en el modelo base) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-2B, un transformer multimodal con backbone de lenguaje y torre de vision. El fine-tuning se realizo en dos etapas sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, compuesto por 1.199 ventanas de SFT y 505 pares contrastivos de eficiencia de longitud. La primera etapa aplica LoRA (`r=16, alpha=32`) sobre las 150 proyecciones del backbone de lenguaje; la segunda aplica ORPO monolitico para alinear preferencias hacia respuestas mas concisas en tareas de invocacion directa de herramientas. Los deltas LoRA se fusionaron directamente sobre los shards de Safetensors en bruto, preservando intactos los 297 tensores de vision y los 15 tensores MTP (632 tensores totales, 4,24 GiB).

La innovacion tecnica mas destacable es la integracion de Multi-Token Prediction (MTP) como mecanismo de decodificacion especulativa embebido en los propios pesos: cabezales adicionales predicen multiples tokens futuros en una sola pasada, eliminando la necesidad de un modelo borrador externo. El modelo conserva ademas capacidad de vision (pipeline image-text-to-text) y soporta el parser de tool calling `qwen3_xml` y el parser de razonamiento `qwen3` en vLLM.

## Capacidades

- Generacion de texto y razonamiento adaptativo con cierre temprano de la etiqueta think en tareas directas.
- Generacion y edicion de codigo orientada a agentes de software (SWE-agent).
- Tool calling y function calling estructurado (91,7% de precision reportada).
- Razonamiento multi-paso para agentes.
- Capacidades multimodales de imagen a texto (image-text-to-text).
- Decodificacion especulativa integrada via MTP.
- Soporte bilingue: ingles y chino.
- Modo de razonamiento adaptativo segun la dificultad de la tarea (niveles "fast" y otros).

## Casos de uso

- Agente de resolucion de incidencias en repositorios: el modelo puede interpretar issues, localizar ficheros relevantes e invocar herramientas de edicion y test en un bucle multi-paso, apoyado por su entrenamiento especifico en SWE-agent y su tool calling estructurado.
- Asistente de CI/CD con function calling: integrado en pipelines para invocar comandos de build, parsear salidas y proponer correcciones, con el parser `qwen3_xml` de vLLM gestionando las llamadas.
- Automatizacion de tareas de refactorizacion local: su tamano de 2B permite ejecutarlo en portatiles con cuantizacion IQ4_XS (~1,27 GB) para sugerencias de codigo en el editor sin conexion.
- Procesamiento de capturas de pantalla o diagramas de arquitectura: gracias a los tensores de vision preservados, puede describir imagenes tecnicas y traducirlas a codigo o documentacion.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q3_K_S (1,05 GB) e IQ3_XXS (1,01 GB) permiten inferencia en dispositivos con poca RAM o GPUs de gama baja.
- Generacion de codigo bilingue (ingles/chino): util para equipos que trabajan con documentacion o bases de codigo en ambos idiomas.
- Prototipado rapido de agentes de razonamiento adaptativo: el modo de cierre temprano de la etiqueta think reduce latencia y coste en invocaciones simples de herramientas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision en tool use estructurado | 91,7% |
| Pass@1 global (benchmark deterministico de 36 tareas) | 38,9% |
| Reduccion de tokens think en tareas "fast" | -1,1% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~1,1 GB (IQ3_XXS) hasta ~4 GB (BF16), incluyendo overhead de contexto y vision.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos profesionales, A100 o H100 no son necesarias por el reducido tamano.
- Cabe holgadamente en GPUs consumer; las cuantizaciones de 3-4 bits caben incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp, llama-cli, Ollama, vLLM (con `--tool-call-parser qwen3_xml --reasoning-parser qwen3`), Transformers, text-generation-inference.
- Latencia y throughput: no disponibles de forma explicita; el MTP integrado acelera la decodificacion especulativa respecto a un modelo de 2B sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-2B-Adaptive-GGUF | ~1,94B | no disponible | Apache 2.0 | GGUF | Multimodal, MTP, tool use |
| Qwen3.5-2B (base) | ~2B | no disponible | no disponible | Safetensors | Modelo base sin fine-tuning de agente |
| Modelos de codigo 2B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en castellano no esta garantizado.
- Pass@1 global del 38,9% en el benchmark de 36 tareas: adecuado para asistencia, no para autonomia total en produccion sin supervision.
- Riesgo de alucinacion inherente a modelos de 2B, especialmente en tareas de razonamiento complejo.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la procedencia del modelo base Qwen3.5-2B.
- El cierre temprano de la etiqueta think puede degradar el razonamiento en tareas que requieren analisis profundo si se fuerza el modo "fast".
- El repo ocupa 37,5 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.
- Los tensores de vision y MTP deben preservarse para mantener las capacidades multimodales y de decodificacion especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/IteraCoder-2B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive
- Dataset: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Modelo Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B

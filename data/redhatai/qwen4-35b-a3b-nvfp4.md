# RedHatAI/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una versión cuantizada del modelo multimodal Qwen4-35B-A3B, publicada por RedHatAI bajo licencia Apache 2.0. Se trata de un transformer de tipo mezcla de expertos (MoE) con capacidad de entrada de texto, imagen y vídeo, y salida exclusivamente de texto. El checkpoint original lo desarrolla Qwen; RedHatAI se limita a aplicar cuantización de precisión reducida para abaratar el almacenamiento y la inferencia.

La optimización aplica NVFP4 a los pesos y activaciones de los expertos enrutados del bloque de lenguaje, FP8 dinámico al resto de capas lineales elegibles y FP8 a las proyecciones de expertos enrutados de la capa MTP (multi-token prediction), manteniendo el resto de pesos MTP en BF16. Según la model card, la recuperación media no ponderada frente al modelo BF16 en cuatro tareas (GPQA Diamond, MMLU 5-shot, SWE-bench Verified y DeepSWE 1.1) es del 103,97 %, es decir, el cuantizado iguala o supera ligeramente al original en esas pruebas.

El modelo resulta relevante porque permite servir un MoE multimodal de unos 40.700 millones de parámetros totales con un consumo de memoria sensiblemente menor que BF16, manteniendo decodificación especulativa mediante MTP y compatibilidad con vLLM. Está pensado para despliegues en producción donde el coste por token y la latencia importan, no tanto para investigación de precisión completa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE multimodal con capa MTP) |
| Parámetros totales | 40.717.134.483 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (pesos y activaciones de expertos enrutados), FP8 dinámico (resto de lineales y expertos MTP), BF16 (resto de pesos MTP y capas no cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors y transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con módulo visual, capaz de procesar texto, imagen y vídeo y generar texto. La nomenclatura Qwen4MoeForConditionalGeneration y los 40.700 millones de parámetros totales confirman la naturaleza MoE, aunque el número de parámetros activos por token no se detalla en la información disponible. Incluye una capa MTP (multi-token prediction) que actúa como cabecera de decodificación especulativa, configurable en vLLM con tres tokens especulativos.

El checkpoint cuantizado se generó con LLM Compressor mediante GPTQ sobre 1.024 ejemplos barajados del dataset PerfectBlend, en una única llamada `oneshot` que aplica NVFP4 a los expertos enrutados y FP8 dinámico al resto de capas. La cuantización excluye `lm_head`, el módulo visual, la capa MTP completa (salvo las proyecciones de expertos enrutados, que pasan a FP8), las conexiones hiper y el `ngram_embedding`. No se documentan en la información disponible detalles sobre el número de tokens de preentrenamiento del modelo original, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto a partir de entradas multimodales: texto, imagen y vídeo.
- Razonamiento de varios pasos, con soporte de modo de razonamiento y parser dedicado en vLLM (`--reasoning-parser qwen4`).
- Generación y edición de código, incluyendo tareas agénticas de resolución de issues (evaluado en SWE-bench Verified y DeepSWE 1.1).
- Tool calling y function calling, con `--enable-auto-tool-choice` y `--tool-call-parser qwen4` en vLLM.
- Decodificación especulativa mediante MTP con hasta tres tokens especulativos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de contexto largo: la longitud exacta no está disponible, pero los benchmarks agénticos muestran entradas y salidas acumuladas de más de 100.000 tokens por caso en DeepSWE, lo que sugiere una ventana amplia.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir el estado del repositorio, ejecutar llamadas a herramientas y proponer parches; su rendimiento en SWE-bench Verified (74,80 %) y DeepSWE 1.1 (63,72 %) lo hace apto para pipelines de CI que generan pull requests.
- Asistentes de código en IDE: con tool calling y decodificación especulativa MTP, se integra en servidores vLLM para autocompletado y refactorización con latencia reducida.
- Análisis de documentos con imágenes y vídeo: al aceptar image-text-to-text, puede extraer información de capturas, gráficos o fotogramas y responder en texto, útil en back office documental.
- Razonamiento científico asistido: GPQA Diamond al 82,32 % permite usarlo en herramientas de apoyo a investigación que requieren respuestas justificadas con cadenas de razonamiento.
- Agentes autónomos multi-paso: la combinación de parser de razonamiento, tool calling y MTP encaja en orquestadores tipo ReAct para tareas de larga duración.
- Atención al cliente técnica: conversaciones multi-turno con contexto largo y capacidad de invocar APIs internas mediante function calling.
- Moderación y clasificación de contenido multimodal: al procesar imagen y texto conjuntamente, sirve para revisar publicaciones con imágenes y generar informes textuales.

## Benchmarks y rendimiento

Resultados publicados en la model card (entre paréntesis, aciertos sobre total):

| Categoría | Benchmark | Qwen4-35B-A3B BF16 | RadixArk NVFP4 | RedHatAI NVFP4 |
|---|---|---|---|---|
| Razonamiento | GPQA Diamond (198) | 83,84 % (166/198) | 82,83 % (164/198) | 82,32 % (163/198) |
| Instrucciones | MMLU 5-shot (14.015) | 90,47 % (12.680/14.015) | 90,14 % (12.633/14.015) | 90,15 % (12.635/14.015) |
| Código | SWE-bench Verified (500) | 74,80 % (374/500) | 75,20 % (376/500) | 74,80 % (374/500) |
| Código | DeepSWE 1.1 (113) | 53,98 % (61/113) | 56,64 % (64/113) | 63,72 % (72/113) |

Recuperación media no ponderada frente a BF16: 103,97 % para este checkpoint y 100,97 % para RadixArk. En latencia y throughput, la model card incluye una comparativa MBPP en una NVIDIA B200 con vLLM y tres tokens especulativos MTP, pero no se ofrecen cifras numéricas en el texto disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 66,9 GB en safetensors; en inferencia con NVFP4/FP8 y caché KV en NVFP4 se reduce respecto a BF16, aunque la cifra exacta no está disponible.
- GPU recomendadas: NVIDIA B200 es la plataforma usada en las pruebas publicadas; se requiere hardware con soporte de NVFP4 (Blackwell o superior) para aprovechar la cuantización de los expertos.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en su configuración nativa; no hay información sobre variantes GGUF para llama.cpp u Ollama.
- Despliegue: vLLM con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8` y configuración especulativa MTP; también es cargable con transformers y compressed-tensors.
- Latencia y throughput: la model card muestra una comparativa MBPP (latencia media por petición frente a throughput de tokens de salida) en una B200, sin cifras concretas en el texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RedHatAI/Qwen4-35B-A3B-NVFP4 | 40,7 B totales | no disponible | Apache 2.0 | safetensors NVFP4/FP8 | Cuantizado, MTP FP8, recuperación 103,97 % |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 40,7 B totales (base) | no disponible | Apache 2.0 | safetensors NVFP4 | Cuantizado alternativo, recuperación 100,97 % |
| Qwen/Qwen4-35B-A3B | 40,7 B totales | no disponible | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4/FP8 puede degradar tareas no evaluadas; los benchmarks publicados solo cubren cuatro pruebas.
- GPQA Diamond baja 1,52 puntos respecto a BF16 (83,84 % frente a 82,32 %), lo que indica cierta pérdida en razonamiento científico.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Idiomas soportados no disponibles: no se puede garantizar calidad fuera de los idiomas evaluados.
- Requiere hardware con soporte NVFP4 para aprovechar la cuantización; en GPUs sin esa capacidad el rendimiento puede no ser óptimo.
- Dependencia de `--trust-remote-code` y de la pila compressed-tensors/LLM Compressor para la carga correcta.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B por si añaden restricciones adicionales.
- El número de descargas (2) y likes (1) en el momento de la ficha es muy bajo, lo que limita la validación comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- LLM Compressor: https://github.com/vllm-project/llm-compressor

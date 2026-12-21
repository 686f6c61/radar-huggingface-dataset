# Xylolabs/kanana-2-3b-instruct-NVFP4

## Resumen

kanana-2-3b-instruct-NVFP4 es una cuantización en formato NVFP4 (4 bits) del modelo kakaocorp/kanana-2-3b-instruct, un SLM de 3.000 millones de parámetros desarrollado por Kakao y publicado originalmente en julio de 2026. La versión cuantizada la produce Xylolabs mediante su pipeline tensix-bfp-gptq, y está pensada para reducir el peso de los pesos a 2,92 GB manteniendo la fidelidad respecto al checkpoint BF16 de referencia.

El modelo base pertenece a la segunda generación de Small Language Models de Kakao (serie Kanana-2), preentrenada desde cero en clústeres de TPU y refinada con supervisión y aprendizaje por refuerzo. Soporta contextos nativos de hasta 32.768 tokens gracias a una arquitectura híbrida con Sliding Window Attention (SWA) en proporción 3:1 respecto a capas de atención completa, y su tokenizador mejora más de un 30 % la eficiencia en coreano frente a la generación anterior.

La relevancia de esta ficha radica en que combina un modelo compacto con un formato de cuantización de 4 bits orientado a GPUs NVIDIA modernas (NVFP4), lo que permite desplegarlo en hardware de gama media con vLLM y una longitud de contexto de 32K. No obstante, la cuantización introduce degradación medible en modo W4A4, por lo que conviene evaluar el modo W4A16 para cargas sensibles a la precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Sliding Window Attention (SWA) en proporción 3:1 (3 capas SWA por 1 de atención completa); YaRN en capas de atención completa, RoPE en capas SWA |
| Parametros totales | 3.000 millones (modelo base kanana-2-3b-instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | NVFP4 (4 bits) con modos W4A16 y W4A4; tags del repo indican 8-bit y modelopt |
| Idiomas soportados | no disponible en la model card; el tokenizador está optimizado para coreano (mejora >30 % frente a la generación anterior) |
| Licencia | kanana-open-license (licencia "other") |
| Formato de pesos | safetensors (repo de 2,9 GB) |

## Arquitectura y entrenamiento

El modelo base kanana-2-3b-instruct emplea un transformer con atención híbrida: un diseño 3:1 de capas con Sliding Window Attention (ventana de 1024 tokens) y capas de atención completa. Las capas SWA usan RoPE y las de atención completa aplican YaRN para extender el contexto. Según la model card, este esquema reduce el uso de KV-cache hasta un ~72,7 % a 32K tokens frente a un modelo solo de atención completa, manteniendo el alcance de contexto largo.

El preentrenamiento se realizó desde cero sobre clústeres de TPU, seguido de un post-entrenamiento con supervised fine-tuning y aprendizaje por refuerzo. Kakao declara que no se usó ningún dato de usuarios de Kakao en preentrenamiento ni post-entrenamiento. La cuantización NVFP4 de Xylolabs se generó con su pipeline tensix-bfp-gptq y se evaluó frente al checkpoint BF16 de referencia sobre 154 fragmentos de 512 tokens (WikiText-2, chat en inglés y prosa reservada) en una GPU NVIDIA H200.

## Capacidades

- Generación de texto conversacional en modo instruct.
- Razonamiento y seguimiento de instrucciones, reforzados mediante SFT y RL.
- Contexto largo nativo de hasta 32.768 tokens.
- Tokenización optimizada para coreano (más de 30 % de mejora en eficiencia).
- Compatibilidad con text-generation-inference y endpoints_compatible según los tags del repo.
- Capacidades multilingües: no detalladas en la información disponible.
- Tool calling, function calling, agentes y visión: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en coreano: el tokenizador específico para coreano y el modo instruct lo hacen adecuado para chatbots de atención al cliente en ese idioma, con menor coste de tokens por mensaje.
- Procesamiento de documentos largos: con 32K tokens de contexto y KV-cache reducida por SWA, permite resumir o extraer información de contratos, informes o hilos de conversación extensos en una sola pasada.
- Despliegue en GPUs de gama media: el peso cuantizado de 2,92 GB cabe en tarjetas consumer con 8-16 GB de VRAM, lo que facilita servir el modelo en entornos con presupuesto limitado.
- Generación de código asistida en local: un SLM de 3B cuantizado puede integrarse en editores o pipelines de CI/CD para autocompletado y revisión básica sin depender de APIs externas.
- Clasificación y extracción de entidades en lotes: el tamaño reducido y la ventana de 32K permiten procesar grandes volúmenes de texto por lotes con vLLM y `--quantization modelopt_fp4`.
- Prototipado de agentes multi-paso: el modo instruct y el contexto largo sirven para experimentar con cadenas de razonamiento y herramientas antes de escalar a modelos mayores.
- Evaluación comparativa de cuantizaciones: el repo incluye tablas de KL y Top-1 frente a BF16, útil para decidir entre W4A16 y W4A4 según la tolerancia a la degradación.

## Benchmarks y rendimiento

La model card del modelo cuantizado publica métricas de fidelidad respecto al checkpoint BF16 de referencia (medidas en una NVIDIA H200 sobre 154 fragmentos de 512 tokens):

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 2,92 GB | 0,03888 | 0,05614 | 0,05589 | 0,05030 | 89,51 % | 6/7 |
| Xylolabs NVFP4 (W4A4) | 2,92 GB | 0,60904 | 0,61120 | 0,59413 | 0,60479 | 65,87 % | 5/7 |

La model card del modelo base (kanana-2-3b-base) incluye resultados parciales de MMLU a 5-shot: 62,77 para kanana-2-3b-base, 56,49 para kanana-2-1.3b-base y 62,32 para Qwen3-1.7B-Base. No se han publicado en la información disponible resultados de benchmarks completos (HumanEval, GSM8K, etc.) para la versión instruct cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 2,92 GB en NVFP4, por lo que la carga de pesos requiere alrededor de 3 GB; el KV-cache a 32K tokens se reduce hasta un ~72,7 % gracias a SWA frente a atención completa.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de precisión); NVFP4 está orientado a GPUs NVIDIA con soporte FP4 (arquitecturas Blackwell y posteriores).
- Cabe en GPU consumer: sí, en tarjetas con al menos 8-16 GB de VRAM, siempre que el runtime soporte NVFP4; en GPUs sin soporte nativo de FP4 habrá que recurrir a kernels de emulación o a otra cuantización.
- Opciones de despliegue: vLLM con `vllm serve Xylolabs/kanana-2-3b-instruct-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`; también es compatible con text-generation-inference y endpoints_compatible según los tags.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-NVFP4 (este) | 3B (cuantizado NVFP4) | 32K | Mean KL 0,05030 (W4A16) / 0,60479 (W4A4) frente a BF16 | kanana-open-license | Hugging Face, repo de 2,92 GB |
| kanana-2-3b-instruct (BF16) | 3B | 32K | Referencia de fidelidad | kanana-open-license | Hugging Face |
| kanana-2-1.3b-instruct | 1,3B | 32K | MMLU 56,49 (base, 5-shot) | kanana-open-license | Hugging Face |
| Qwen3-1.7B-Base | 1,7B | no disponible | MMLU 62,32 (5-shot) | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantización W4A4 degrada notablemente la fidelidad (Mean KL 0,60479 y Top-1 65,87 % frente a 0,05030 y 89,51 % en W4A16); para producción se recomienda W4A16 salvo que la tolerancia a errores sea alta.
- El soporte de NVFP4 depende de GPUs NVIDIA con kernels FP4; en hardware anterior puede no ejecutarse o hacerlo con menor rendimiento.
- La licencia kanana-open-license es de tipo "other": es necesario revisar el archivo LICENSE del repositorio antes de usar el modelo comercialmente.
- Los idiomas soportados no están detallados en la model card; solo se confirma la optimización del tokenizador para coreano.
- No hay datos publicados de benchmarks completos (HumanEval, GSM8K, etc.) para la versión instruct cuantizada.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; como SLM de 3B, conviene validar salidas en tareas críticas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Colección Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-NVFP4/blob/main/accuracy-by-size.csv

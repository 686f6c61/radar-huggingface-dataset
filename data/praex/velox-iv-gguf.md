# praex/Velox-IV-GGUF

## Resumen

Velox-IV-GGUF es la distribucion cuantizada en formato GGUF del modelo Velox-IV, un modelo de lenguaje multimodal (texto e imagen) orientado a programacion y uso como agente, desarrollado por Praex. Se construye sobre Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, y se distribuye con pesos fusionados enviados en BF16 y convertidos a diversas cuantizaciones para ejecucion local.

El modelo incorpora atencion hibrida (lineal + dispersa), embeddings PLE basados en n-gramas y decodificacion especulativa MTP, con una ventana de contexto nativa de hasta 1M tokens. Incluye un proyector de vision en FP16 (0,90 GB) para entradas de imagen en llama-server y LM Studio, y esta pensado para integrarse con Ollama, llama.cpp y LM Studio.

La relevancia de esta publicacion radica en su proceso de verificacion: cada cuantizacion publicada se ejecuto en llama-server sobre los 164 problemas Python de HumanEval-164 con tests reales, obteniendo 148/164 (90,24%) en Q4_K_M, 151/164 (92,07%) en Q6_K y 149/164 (90,85%) en Q8_0, con cero errores de sintaxis. La licencia Apache-2.0 y la disponibilidad de un proyector de vision lo hacen atractivo para despliegues locales de agentes de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B): atencion hibrida lineal + dispersa, embeddings PLE basados en n-gramas, decodificacion especulativa MTP |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el autor indica 35B totales y 3B activos de Qwen4-35B-A3B |
| Parametros activos | 3B (segun el autor, Qwen4-35B-A3B) |
| Longitud de contexto | Hasta 1M nativo (131k en el servicio alojado Praex); recomendado configurar al menos 64.000 en Ollama |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (y BF16 fusionado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con mmproj-F16.gguf para vision) |

## Arquitectura y entrenamiento

Velox-IV se construye sobre la arquitectura Qwen4-35B-A3B: MoE de 35B totales con 3B activos por token, atencion hibrida (lineal + dispersa), embeddings PLE basados en n-gramas y decodificacion especulativa MTP. Segun la model card, la adaptacion se realizo mediante SFT y GRPO sobre el modelo base, seguida de la fusion exacta con acumulacion FP32 a BF16 de 40 capas LoRA de atencion (r=64, lora_alpha=128, proyecciones q/k/v/o_proj) procedentes de praex/Velox-IV.

La distribucion GGUF incluye un proyector de vision en FP16 (mmproj-F16.gguf, 0,90 GB) para entrada de imagenes. El model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros de SFT/GRPO. Como innovacion operativa, la publicacion aplica una pasada de verificacion de cuantizacion ejecutando codigo real en HumanEval-164 para detectar regresiones de sintaxis introducidas por la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento general en modo conversacional.
- Programacion: generacion de codigo Python con verificacion operativa sobre HumanEval-164.
- Capacidad de agente y razonamiento multi-paso, con soporte de tool calling/function calling (el model card menciona uso como coding-agent).
- Modo de pensamiento (think-on) y modo sin pensamiento (think-off).
- Entrada de imagen (image-text-to-text) mediante el proyector de vision en llama-server y LM Studio.
- Despliegue local mediante Ollama, llama.cpp (llama-server) y LM Studio; integracion con la CLI de Praex.
- Capacidades multilingues: no disponibles (idiomas no especificados).

## Casos de uso

- Asistente de codigo en local: ejecucion de Velox-IV-GGUF en llama-server con `--jinja` y contexto de 32.768 tokens para autocompletado y generacion de funciones Python, con un resultado verificado de 148-151/164 en HumanEval-164 segun cuantizacion y cero errores de sintaxis.
- Agente de programacion autonomo: integracion con la CLI de Praex mediante endpoint compatible con OpenAI (`http://localhost:8080/v1`) para tareas multi-paso con tool calling, aprovechando el modo sin pensamiento para reducir latencia.
- Revision de imagenes y diagramas tecnicos: uso del proyector de vision (mmproj-F16.gguf) para interpretar capturas de error, diagramas de arquitectura o interfaces y generar codigo asociado.
- Despliegue en VPC europea o entorno aislado: la licencia Apache-2.0 y la guia de self-hosting de Praex permiten instalar el modelo en infraestructura privada sin conexion externa, adecuado para pipelines de CI/CD que no pueden enviar codigo a APIs publicas.
- Generacion de codigo con ventana de contexto amplia (hasta 1M tokens): analisis de repositorios enteros o sesiones largas de edicion, configurando OLLAMA_CONTEXT_LENGTH o `-c` en llama-server para evitar el truncado silencioso por defecto (4.096 tokens en GPU de menos de 24 GB).
- Asistente de atencion al cliente multimodal: conversaciones multi-turno que requieren contexto largo y entrada de imagenes (capturas, formularios), desplegado en Ollama o llama-server sin dependencia de nube.
- Comparativa y evaluacion de cuantizaciones: uso de los datos de HumanEval-164 por cuantizacion para decidir el equilibrio entre tamano (36-60 GB) y precision en produccion.

## Benchmarks y rendimiento

Resultados de HumanEval-164 con ejecucion real de codigo (temperature=0, modo sin pensamiento), segun el model card:

| Variante | Tamano | HumanEval-164 (ejecutado, think-off) | Errores de sintaxis |
|---|---|---|---|
| Velox-IV-GGUF Q4_K_M | 36,08 GB | 148/164 (90,24%) | 0 |
| Velox-IV-GGUF Q6_K | 51,31 GB (2 shards) | 151/164 (92,07%) | 0 |
| Velox-IV-GGUF Q8_0 | 59,99 GB (2 shards) | 149/164 (90,85%) | 0 |
| Referencia (praex/Velox-IV, FP8 + LoRA sin fusionar) | 53 MB LoRA | 152/164 (92,68%) think-off / 154/164 (93,90%) think-on | 0 |

No se han publicado otros resultados de benchmarks (MMLU, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas overhead de contexto. Q4_K_M ocupa 36,08 GB, Q6_K 51,31 GB y Q8_0 59,99 GB en disco; la carga en VRAM debe contemplar dichas cifras mas el KV cache. El model card advierte que en GPUs con menos de 24 GB Ollama asigna por defecto 4.096 tokens de contexto y trunca sin error.
- GPU recomendadas: no especificadas por el autor. Por tamano de pesos, Q4_K_M requiere VRAM de al menos 36-40 GB en su forma publicada; no cabe en GPUs de consumo de 24 GB sin offload partial a RAM.
- Cabe en GPU de consumo: no con los ficheros publicados tal cual; requeriria cuantizaciones menores no publicadas o descarga parcial a CPU/RAM mediante llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/praex/Velox-IV-GGUF:Q4_K_M`, requiere Ollama 0.40.21 o superior), llama.cpp (`llama-server -hf praex/Velox-IV-GGUF:Q4_K_M --jinja -c 32768 --flash-attn on`), LM Studio y la CLI de Praex mediante endpoint compatible con OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velox-IV-GGUF | 35B totales / 3B activos (Qwen4-35B-A3B) | Hasta 1M nativo | HumanEval-164: 90,24%-92,07% en GGUF | Apache-2.0 | Hugging Face, Ollama, llama.cpp, LM Studio |
| praex/Velox-IV (LoRA de referencia) | Base Qwen4-35B-A3B + LoRA | Hasta 1M nativo | HumanEval-164: 92,68% think-off, 93,90% think-on | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | Hasta 1M nativo | No disponible en la informacion | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion suministrada.
- Riesgo de alucinacion: no cuantificado; el model card no reporta evaluaciones mas alla de HumanEval-164.
- Sesgo de cuantizacion: Q4_K_M y Q8_0 obtienen resultados ligeramente inferiores al Q6_K (90,24% y 90,85% frente a 92,07%), por lo que la eleccion de cuantizacion afecta al rendimiento en codigo.
- Configuracion de contexto: en GPUs con menos de 24 GB, Ollama asigna 4.096 tokens y descarta el resto del prompt sin error; hay que fijar al menos 64.000 tokens manualmente.
- Idiomas soportados: no especificados; no se puede asumir cobertura multilingue sin verificacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; no se han identificado restricciones adicionales en la informacion disponible.
- Separacion de vision: la entrada de imagen requiere cargar ademas el archivo mmproj-F16.gguf (0,90 GB); no es funcional en despliegues que solo carguen el GGUF principal.
- Consistencia de metadatos: el Hub declara 56.376.690.560 parametros totales mientras la model card indica 35B totales para Qwen4-35B-A3B; conviene verificar antes de planificar tamaño de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/praex/Velox-IV-GGUF
- Modelo base / LoRA de referencia: https://huggingface.co/praex/Velox-IV
- Modelo base original: Qwen/Qwen4-35B-A3B (referenciado en los metadatos; sin URL explicita)
- Blog tecnico Gen 3: https://praex.ai/blog/gen-3-faber-iii-velox-iv
- Coleccion Praex Open Coding Models: https://huggingface.co/collections/praex/praex-open-coding-models
- Praex CLI (MIT): https://github.com/ailucius/praex-cli
- Guia de self-hosting y VPC europea: https://praex.ai/self-hosted
- Descarga de Praex CLI y Desktop: https://praex.ai/download
- Comparativa frente a Claude Code, Codex CLI, Aider y OpenCode: https://praex.ai/compare
- Praex Tune (post-entrenamiento para VPC): https://praex.ai/tune
- Sitio oficial y servicio alojado: https://praex.ai

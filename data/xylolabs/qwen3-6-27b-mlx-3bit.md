# Xylolabs/Qwen3.6-27B-MLX-3bit

## Resumen

Xylolabs/Qwen3.6-27B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen3.6-27B de Alibaba Qwen, publicada por Xylolabs el 5 de diciembre de 2026. El modelo base es un transformer causal de 27.000 millones de parametros con atencion hibrida: combina 48 bloques con Gated DeltaNet (atencion lineal) y 16 bloques con Gated Attention clasica, con 64 capas en total, dimension oculta de 5120 y contexto nativo de 262.144 tokens, extensible hasta 1.010.000. El checkpoint reduce el repositorio a 13,9 GB para su uso en Apple Silicon mediante la libreria mlx-lm.

La relevancia de esta variante reside en que comprime un modelo de 27B a menos de 4,5 bits por peso manteniendo una fidelidad declarada del 88,78 % de top-1 en WikiText-2 y 6/7 en la comprobacion de respuestas frente al BF16 de referencia. Es una compresion agresiva: Xylolabs la etiqueta explicitamente como opcion para entornos con memoria limitada y la situa por debajo de su propia variante de 4 bits (94,11 % de top-1 en conjunto held-out, 15,995 GB). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), 64 capas |
| Parametros totales | 27B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 3-bit affine (g64) en la mayoria de proyecciones; 6-bit affine (g64) en v_proj e in_proj_{a,b}; 8-bit affine (g64) en embed_tokens y lm_head; norms en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx / mlx-lm) |

## Arquitectura y entrenamiento

El modelo base presenta una disposicion hibrida poco comun: por cada cuatro bloques, tres utilizan Gated DeltaNet con 48 cabezas lineales para V y 16 para QK (dimension de cabeza 128) y uno utiliza Gated Attention clasica con 24 cabezas de Q, 4 de KV y dimension de cabeza 256, con RoPE de dimension 64. La red feed-forward tiene dimension intermedia de 17408, el vocabulario esta acolchado a 248.320 tokens y el modelo fue entrenado con multi-step MTP (multi-token prediction) para habilitar decodificacion especulativa. Segun la model card original, el modelo incluye codificador de vision, aunque esta variante MLX se describe como solo texto.

En cuanto al entrenamiento, la informacion disponible indica pre-entrenamiento y post-entrenamiento, con soporte de "thinking preservation" (retencion del contexto de razonamiento en mensajes historicos) y mejoras en coding agentico y razonamiento a nivel de repositorio. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Codigo y flujos de trabajo agenticos a nivel de repositorio, con especial enfasis declarado en frontend.
- Razonamiento iterativo con retencion del contexto de razonamiento de mensajes previos (etiquetas think, segun la model card upstream).
- Soporte de decodificacion especulativa mediante MTP (multi-token prediction), activable en oMLX >= 0.8.6rc1.
- Capacidad de vision declarada en el modelo base (el codificador de vision aparece en la model card upstream; esta variante MLX es solo texto).
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Desarrollo asistido en local sobre Apple Silicon: el checkpoint de 13,9 GB cabe en un Mac con 24 GB de memoria unificada, permitiendo autocompletado, refactorizacion y revision de codigo sin conexion ni coste por token en API.
- Agentes de coding en repositorio: la combinacion de 262.144 tokens de contexto y el entrenamiento en razonamiento a nivel de repositorio permite cargar varios ficheros de un proyecto y ejecutar tareas multi-paso de edicion.
- Iteracion conversacional con estado de razonamiento: la retencion del contexto think reduce el coste de repetir razonamientos entre turnos, util en sesiones largas de depuracion.
- Analisis de documentos extensos: el contexto nativo de 262K admite ingerir informes o bases de codigo completas, y la extension hasta 1M cubre casos puntuales con coste de memoria mayor.
- Prototipado de pipelines de decodificacion especulativa: al incluir pesos MTP, sirve para evaluar mejoras de latencia en oMLX o mlx-lm sin depender de servicios externos.
- Despliegue en entornos sin GPU dedicada: permite servir un modelo de 27B en portatiles Apple como backend de tareas internas, asistentes de documentacion o generacion de pruebas unitarias.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de 3 bits frente a las variantes de 4, 6 y 8 bits del mismo autor en la propia carga de trabajo.

## Benchmarks y rendimiento

Benchmarks del checkpoint cuantizado frente al BF16 de referencia (step=1024), segun la model card:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 | 0,002949 | 98,00 | no disponible | no disponible | 0,001016 | 98,56 | 7/7 |
| Xylolabs MLX 6-bit | 22,357 | 0,005205 | 97,56 | 0,002666 | 98,25 | 0,003258 | 98,03 | 7/7 |
| Xylolabs MLX 4-bit | 15,995 | 0,028544 | 93,56 | no disponible | no disponible | 0,036375 | 94,11 | 7/7 |
| **Xylolabs MLX 3-bit** | **13,901** | **0,081288** | **88,78** | **0,115968** | **88,80** | **0,114786** | **88,72** | **6/7** |

La model card upstream referencia una imagen con resultados comparativos (MMLU, HumanEval, GSM8K, etc.) frente a Qwen3.5-27B, Qwen3.5-397B-A17B, Gemma4-31B y Claude 4.5 Opus, pero los valores numericos completos no estan disponibles en el texto extraido; no se reproducen cifras concretas de esos benchmarks.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 13,9 GB; con la sobrecarga de la KV cache y el runtime de MLX, se recomienda al menos 16 GB de memoria unificada, y 24-32 GB para contextos largos.
- GPU recomendadas: exclusivamente Apple Silicon (series M1-Pro/Max/Ultra en adelante), dado que MLX solo se ejecuta en macOS con chips Apple. No es ejecutable en NVIDIA ni en CUDA.
- Cabe en GPU consumer: si, en Mac con 16 GB o mas de memoria unificada; tambien en la mayoria de portatiles M-series de gama media con cuantizacion de 4 o 3 bits, aunque la 3-bit es la opcion con menor huella.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX (servidor local con soporte MTP en >= 0.8.6rc1) y `hf download` para descarga local. No es compatible con vLLM, SGLang, llama.cpp ni Ollama sin reconvertir los pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Tamano | Licencia | Fidelidad top-1 declarada |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-3bit | 27B | 262.144 (hasta 1M) | MLX 3-bit | 13,9 GB | Apache 2.0 | 88,72 % (held-out) |
| Xylolabs MLX 4-bit del mismo base | 27B | 262.144 | MLX 4-bit | 15,995 GB | Apache 2.0 | 94,11 % (held-out) |
| Xylolabs MLX 8-bit del mismo base | 27B | 262.144 | MLX 8-bit | 29,080 GB | Apache 2.0 | 98,56 % (held-out) |
| Qwen/Qwen3.6-27B (BF16) | 27B | 262.144 | safetensors/Transformers | no disponible en la info | Apache 2.0 | referencia |

La comparativa con modelos de otros ecosistemas (Gemma4-31B, Qwen3.5-27B) carece de datos numericos de fidelidad en la informacion proporcionada; la model card upstream solo incluye una imagen con resultados por tarea cuya lectura numerica no esta disponible.

## Limitaciones y advertencias

- Degradacion notable frente a 4 bits: la caida de top-1 pasa de 94,11 % (4-bit) a 88,72 % (3-bit) en held-out, casi 5,4 puntos; el autor recomienda explicitamente esta variante solo cuando la memoria es el factor limitante.
- Solo Apple Silicon: el formato MLX no carga en frameworks CUDA; migrar a vLLM, llama.cpp o Ollama requiere reconvertir desde el modelo cuadruple original o una cuantizacion GGUF equivalente.
- La comprobacion de respuestas pasa de 7/7 a 6/7 en 3 bits, lo que indica al menos un caso de fallo en evaluacion cualitativa reducida.
- Codificador de vision omitido: el modelo base es multimodal, pero esta distribucion es solo texto; tareas de vision requieren el modelo upstream.
- Idioma y sesgos: los idiomas soportados no estan declarados, lo que limita el seguro despliegue en otros idiomas sin evaluacion propia; los sesgos del modelo base no se documentan en la informacion disponible.
- Riesgo de alucinacion: como cualquier LLM de 27B, incrementado potencialmente por la cuantizacion agresiva; no hay evaluaciones de calibracion frente a BF16.
- Contexto extensible a 1M: la extension hasta 1.010.000 tokens depende de configuracion adicional de RoPE, y la memoria de KV cache crece de forma proporcional; no se detalla comportamiento frente a degradacion de calidad mas alla de 262K.
- Licencia Apache 2.0: permite uso comercial sin restricciones particulares; no se identifican clausulas adicionales en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3.6-27b-mlx-3bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.6-27B: https://qwen.ai/blog?id=qwen3.6-27b
- Chat de Qwen: https://chat.qwen.ai

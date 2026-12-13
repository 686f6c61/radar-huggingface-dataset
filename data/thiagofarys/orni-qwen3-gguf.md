# Thiagofarys/orni-qwen3-gguf

## Resumen

Orni Qwen3 GGUF es una familia de modelos derivados de Qwen3 (Qwen3-1.7B, 4B, 8B y 14B) ajustados mediante SFT y DPO por el autor Thiagofarys para el proyecto "Orni Local AI". El objetivo declarado es especializar los modelos base en llamada de herramientas mediante el formato Hermes (`<tool_call>`), lectura y edicion segura de archivos, rechazo sin alucinacion ante peticiones no realizables y conversacion en portugues de Brasil. La publicacion se distribuye en formato GGUF cuantizado Q4_K_M, pensada para ejecucion local con llama.cpp y Ollama.

La relevancia de esta ficha concreta (`Thiagofarys/orni-qwen3-gguf`) radica en que el repositorio agrupa los cuatro tamanos de la familia bajo una misma licencia Apache 2.0 y con checksums SHA-256 verificados, lo que facilita su despliegue en entornos de desarrollo con hardware modesto. El modelo base es Qwen3-4B, un transformer denso de la familia Qwen3, aunque la model card no detalla la arquitectura interna ni el proceso de entrenamiento mas alla de mencionar SFT (`v6`/`v8`/`v9`) y DPO (`v1`).

Los datos disponibles no permiten confirmar la longitud de contexto nativa, el numero exacto de tokens de entrenamiento ni la composicion del dataset. La model card incluye un benchmark propio de 125 casos con resultados de hasta 123/125 (98,4%) en el modelo de 14B, pero no aporta resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3); detalles internos no disponibles |
| Parametros totales | 1.720.574.976 (dato de safetensors; corresponde al modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unico publicado en el repo) |
| Idiomas soportados | Portugues (pt, pt-br) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La familia se construye sobre los modelos Qwen3 en versiones 1.7B, 4B, 8B y 14B, que son transformers densos con atencion por bloques y soporte de modo "thinking" (etiquetas think). El autor aplica SFT en varias iteraciones (`v6`, `v8`, `v9`) seguidas de DPO (`v1`) para alinear el comportamiento hacia el formato Hermes de tool calling, la lectura y edicion segura de archivos, la refusal sin alucinacion y la conversacion en portugues de Brasil. La model card no especifica el volumen de tokens de entrenamiento, la composicion del dataset ni los hiperparametros de SFT/DPO.

Como innovacion practica, la familia se distribuye exclusivamente en GGUF Q4_K_M con checksums SHA-256 publicados, lo que permite verificar la integridad de las descargas. El ejemplo de despliegue con `llama-server` desactiva el modo thinking mediante `--chat-template-kwargs '{"enable_thinking":false}'` y fija `--top-k 1`, `--repeat-penalty 1.05` y `-fa on`, lo que sugiere que el autor recomienda decodificacion determinista para tareas de tool calling. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles.
- Llamada de herramientas en formato Hermes (`<tool_call>`), con 125/125 aciertos en la suite propia del autor para los cuatro tamanos.
- Lectura y edicion segura de archivos, orientada a agentes locales que manipulan el sistema de archivos.
- Rechazo sin alucinacion ante peticiones no realizables (4/4 en la prueba multi-turno del autor).
- Razonamiento multi-turno con contexto conversacional.
- Compatibilidad con endpoints OpenAI (`/v1`) via `llama-server`, lo que facilita su integracion en pipelines existentes.
- Soporte de modo thinking heredado de Qwen3, desactivable por plantilla de chat.
- Capacidades multilingues limitadas a portugues e ingles segun la model card.

## Casos de uso

- Agentes locales de automatizacion de escritorio: el modelo puede invocar herramientas en formato Hermes para leer, crear y editar archivos, lo que encaja en asistentes que operan sobre el sistema de archivos del usuario sin depender de la nube.
- Integracion en pipelines de CI/CD: al exponer una API compatible con OpenAI mediante `llama-server`, se puede conectar a herramientas existentes que esperan el esquema `/v1/chat/completions` para tareas de revision o generacion de codigo acotadas.
- Atencion al cliente en portugues de Brasil: el ajuste conversacional y la ventana de contexto configurable (por ejemplo 8192 tokens en el ejemplo del autor) permiten gestionar conversaciones multi-turno con historial.
- Asistente de documentacion tecnica bilingue pt/en: la familia cubre ambos idiomas y puede redactar o resumir documentacion con llamadas a herramientas de busqueda.
- Entornos con hardware limitado: la variante 1.7B en Q4_K_M ocupa 1,03 GiB y alcanza 30,17 tok/s en un Ryzen 7 5700G, lo que la hace viable en portatiles sin GPU dedicada.
- Prototipado de agentes con tool calling: la tasa declarada de 125/125 en el formato `<tool_call>` permite validar rapidamente flujos de agente antes de migrar a modelos mayores.
- Despliegue en Ollama para pruebas de concepto: el comando `ollama run hf.co/Thiagofarys/orni-qwen3-gguf:...` reduce la friccion de adopcion en equipos de desarrollo.

## Benchmarks y rendimiento

La model card solo publica una suite propia congelada de 125 casos y una prueba multi-turno de 4 casos. No hay resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Modelo | Archivo GGUF | Tamano | Suite 125 | `<tool_call>` | Multi-turno / rechazo | Velocidad (Ryzen 7 5700G) |
|---|---|---:|---:|---:|---:|---:|
| Orni 1.7B (Exp #018) | Qwen3-1.7B-Orni-Exp018-Q4_K_M.gguf | 1,03 GiB | 119/125 (95,2%) | 125/125 | 4/4 (100%) | 30,17 tok/s |
| Orni 4B (Exp #019) | Qwen3-4B-Orni-Exp019-Q4_K_M.gguf | 2,33 GiB | 120/125 (96,0%) | 125/125 | 4/4 (100%) | 13,53 tok/s |
| Orni 8B (Exp #020b) | Qwen3-8B-Orni-Exp020b-Q4_K_M.gguf | 4,68 GiB | 121/125 (96,8%) | 125/125 | 4/4 (100%) | 6,97 tok/s |
| Orni 14B (Exp #020) | Qwen3-14B-Orni-Exp020-Q4_K_M.gguf | 8,38 GiB | 123/125 (98,4%) | 125/125 | 4/4 (100%) | 3,72 tok/s |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 1,2-1,5 GiB para el 1.7B, 2,5-3 GiB para el 4B, 5-5,5 GiB para el 8B y 9-10 GiB para el 14B (incluyendo overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB o superior para el 8B y 14B; RTX 4090 o A100/H100 para despliegues con contexto largo o mayor concurrencia; el 1.7B y el 4B caben en GPUs consumer de 4-8 GB.
- Cabe en GPU consumer: si, todas las variantes en Q4_K_M; el 14B requiere al menos 12 GB de VRAM para contexto moderado.
- Opciones de despliegue: llama.cpp (`llama-server` con API OpenAI `/v1`), Ollama (`ollama run hf.co/...`), y cualquier runtime compatible con GGUF (por ejemplo, LM Studio o text-generation-webui). No se menciona soporte de vLLM ni TGI en la model card.
- Latencia y throughput: medidos por el autor en CPU (Ryzen 7 5700G) a 30,17 tok/s (1.7B), 13,53 tok/s (4B), 6,97 tok/s (8B) y 3,72 tok/s (14B). No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Orni Qwen3 4B (este) | 4B aprox. (base Qwen3-4B) | No disponible (ejemplo 8192) | GGUF Q4_K_M | Apache 2.0 | Ajustado para tool calling Hermes y pt-br |
| Qwen3-4B (base) | 4B | No disponible en la informacion | Safetensors, GGUF | Apache 2.0 | Modelo base sin ajuste especifico de tool calling |
| Qwen3-8B (base) | 8B | No disponible en la informacion | Safetensors, GGUF | Apache 2.0 | Mayor capacidad general, sin especializacion pt-br |
| Qwen3-14B (base) | 14B | No disponible en la informacion | Safetensors, GGUF | Apache 2.0 | Referencia de mayor calidad dentro de la familia |

No se dispone de datos de benchmarks estandar para comparar el rendimiento frente a los modelos base Qwen3 ni frente a otras alternativas de la misma categoria. La comparativa se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al derivar de Qwen3, puede heredar sesgos presentes en los datos de entrenamiento del modelo base.
- Riesgo de alucinacion: aunque el ajuste incluye rechazo sin alucinacion, no hay evaluacion independiente que lo confirme fuera de la suite propia del autor.
- Cobertura idiomatica limitada a portugues e ingles; el castellano no figura entre los idiomas declarados.
- No se especifica la longitud de contexto nativa; el ejemplo de despliegue usa 8192 tokens, lo que puede ser insuficiente para tareas de contexto largo.
- Solo se publica cuantizacion Q4_K_M; no hay versiones Q8_0, Q5_K_M ni FP16 en el repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el comportamiento en el dominio propio antes de produccion.
- El repositorio tiene 0 likes y 1682 descargas en el momento de la consulta, lo que indica adopcion limitada y poca validacion por parte de la comunidad.
- La fecha de creacion (2026-12-09) y actualizacion (2026-12-10) en Hugging Face resulta anomala y conviene verificarla antes de confiar en el repositorio.
- El pipeline no esta declarado en Hugging Face, lo que puede afectar a la integracion automatica con algunas herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thiagofarys/orni-qwen3-gguf
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.

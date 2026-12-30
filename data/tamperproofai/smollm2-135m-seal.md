# tamperproofai/SmolLM2-135M-seal

## Resumen

SmolLM2-135M-seal es un paquete cifrado (formato `.seal`) del modelo de lenguaje causal SmolLM2-135M de HuggingFaceTB, distribuido por tamperproofai. No es un modelo nuevo: es el mismo modelo base de 135 millones de parametros empaquetado con pesos cifrados en reposo, verificacion de integridad fail-closed y recibos firmados (`X-Seal-Receipt`) por cada llamada de inferencia, sin necesidad de TEE en CPU o GPU.

El paquete esta orientado a inferencia local en portatiles, con soporte para Apple Silicon (Metal via MLX) y CPU/CUDA, y expone una API compatible con Ollama (`/api/*`) y OpenAI (`/v1/*`, incluyendo chat completions, completions, embeddings y streaming SSE/NDJSON). La cuantizacion indicada es Q8 con una similitud coseno de al menos 0,999 respecto al modelo original.

Su relevancia reside en la capa de proteccion del artefacto: permite desplegar un LLM pequeno en entornos donde la integridad y la confidencialidad de los pesos en reposo son requisito, integrándose directamente en herramientas como Ollama, Open WebUI, LM Studio, Jan o Msty sin cambios en el cliente. El repositorio ocupa 0,3 GB y el fichero `model.seal` pesa 256,10 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base SmolLM2-135M) |
| Parametros totales | 135 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8 (coseno >= 0,999 respecto al modelo original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete cifrado `SEALPKG1` (`model.seal`, 256,10 MiB), libreria MLX |

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM2-135M, un transformer causal de 135 millones de parametros de HuggingFaceTB. Sobre ese modelo, tamperproofai aplica un empaquetado propietario en formato `SEALPKG1` que cifra los pesos en reposo (entropia aproximada de 8,00 bits por byte), incorpora verificacion de integridad fail-closed y emite un recibo firmado `X-Seal-Receipt` en cada llamada de inferencia.

No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones de arquitectura propias del empaquetado mas alla de la capa criptografica y de verificacion. El artefacto tiene SHA-256 `832d557772f61cbfa0e6c5d48f2f9e9d1ea4b3e28e70ccad4dfe5ccab03720da`, lo que permite comprobar la integridad del fichero descargado.

## Capacidades

- Generacion de texto autoregresiva con un modelo causal de 135M parametros.
- Servidor local compatible con la API de Ollama (`/api/*`) y con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/embeddings`).
- Streaming mediante SSE y NDJSON.
- Integracion directa con Ollama, Open WebUI, AnythingLLM, LM Studio, Jan, Msty, llama-server, LocalAI y KoboldCpp apuntando a la URL base personalizada.
- Ejecucion en Apple Silicon mediante MLX (`mlx_lm.server` como sustituto directo) y en CPU o CUDA.
- Proteccion de pesos en reposo con cifrado y verificacion de integridad fail-closed.
- Recibo firmado `X-Seal-Receipt` por llamada de inferencia para trazabilidad.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Despliegue local en portatil con Ollama: arrancando `seal serve --seal-file model.seal --port 11434 --hf-tokenizer HuggingFaceTB/SmolLM2-135M` y apuntando `OLLAMA_HOST` a `http://127.0.0.1:11434`, se obtiene un endpoint de generacion de texto sin depender de la nube y con los pesos cifrados en disco.
- Prototipado de aplicaciones de chat con la API de OpenAI: al exponer `/v1/chat/completions` y streaming SSE, permite sustituir un cliente OpenAI existente por un servidor local sin reescribir el codigo, util para pruebas de integracion.
- Generacion de embeddings locales: el endpoint `/v1/embeddings` habilita busqueda semantica y recuperacion sobre documentos pequenos sin salida de datos a servicios externos.
- Inferencia en Apple Silicon con MLX: el paquete se integra como sustituto de `mlx_lm.server` en el puerto 8080, aprovechando Metal en equipos Mac para tareas de generacion de texto cortas.
- Distribucion de modelos con requisitos de integridad: el SHA-256 publicado y la verificacion fail-closed permiten a un equipo verificar que el artefacto desplegado no ha sido manipulado antes de servir peticiones.
- Auditoria de inferencias: el recibo firmado `X-Seal-Receipt` por llamada permite registrar y verificar que cada respuesta procede de una ejecucion legitima del modelo, util en entornos con requisitos de trazabilidad.
- Integracion en interfaces de escritorio: LM Studio, Jan y Msty pueden apuntar su URL base personalizada a `http://127.0.0.1:11434/v1` para usar el modelo desde una interfaz grafica sin configuracion adicional.
- Automatizacion de tareas de texto ligeras: clasificacion, resumenes breves o generacion de plantillas en un portatil, aprovechando el tamano reducido del modelo y su ejecucion en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica reportada es la similitud coseno de la cuantizacion Q8 respecto al modelo original, con un valor de al menos 0,999.

## Requisitos de hardware

- VRAM estimada: el artefacto `model.seal` pesa 256,10 MiB en Q8; la huella en memoria sera del orden de unos cientos de MB, aunque no se publica una cifra exacta de VRAM.
- GPU recomendadas: no se especifican modelos concretos; la model card indica compatibilidad con CPU, Apple Silicon (Metal) y CUDA.
- GPU de consumo: por el tamano del modelo (135M parametros en Q8), es apto para ejecucion en portatiles y GPU de consumo; no se detallan modelos concretos.
- Opciones de despliegue: servidor propio `seal serve` con API Ollama y OpenAI, `mlx_lm.server` en Apple Silicon, Ollama, Open WebUI, AnythingLLM, LM Studio, Jan, Msty, llama-server, LocalAI y KoboldCpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Proteccion de pesos |
|---|---|---|---|---|---|
| SmolLM2-135M-seal | 135M | no disponible | Apache 2.0 | Paquete cifrado `SEALPKG1` | Cifrado en reposo, verificacion fail-closed, recibo firmado |
| SmolLM2-135M (base) | 135M | no disponible en esta ficha | Apache 2.0 | Safetensors (modelo original) | No incluida |
| Otros modelos de 135M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta documentada en la informacion proporcionada; el unico punto de referencia seguro es el propio modelo base SmolLM2-135M, del que este paquete es una distribucion cifrada con la misma licencia.

## Limitaciones y advertencias

- Modelo de 135M parametros: su capacidad de razonamiento, conocimiento factual y generacion de codigo es muy limitada en comparacion con modelos de miles de millones de parametros.
- Riesgo de alucinacion alto por el tamano reducido del modelo; no debe usarse en tareas que exijan precision factual sin verificacion.
- No se documentan los idiomas soportados; no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles.
- No se publica la longitud de contexto, por lo que no se puede planificar el uso en conversaciones multi-turno largas sin medirla.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el formato `SEALPKG1` y las herramientas `seal` son propietarios de tamperproofai y sus condiciones de uso no se detallan en la informacion disponible.
- El artefacto requiere el runtime `seal` y un tokenizer descargado por separado (`--hf-tokenizer HuggingFaceTB/SmolLM2-135M`), lo que introduce una dependencia de red en el primer arranque.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.
- El cifrado protege los pesos en reposo, pero no se especifica el esquema criptografico ni la gestion de claves en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/tamperproofai/SmolLM2-135M-seal
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Documentacion: https://tamperproof.io/docs/
- SDK e integraciones de servidor local: https://tamperproof.io/docs/reference/sdk/

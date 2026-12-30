# tamperproofai/Qwen3.5-4B-Q4_0-seal

## Resumen

Qwen3.5-4B-Q4_0-seal es un paquete cifrado en formato `SEALPKG1` que empaqueta el modelo Qwen/Qwen3.5-4B (4.000 millones de parametros, segun el nombre del checkpoint) en una cuantizacion Q4_0/`Q4_MOD16` con `group_size=32`. Lo publica tamperproofai, la organizacion de Tamper Proof AI, y su proposito no es mejorar las capacidades del modelo base, sino ejecutarlo en local sin pesos en texto plano en disco ni en RAM masiva, y sin necesidad de TEE (CPU o GPU). El artefacto `model.seal` ocupa 2,47 GiB y es compatible con macOS Apple Silicon y Linux x86_64 con 8 GB de RAM o mas.

La relevancia de este paquete es de seguridad e integridad, no de rendimiento: aplica cifrado autenticado ChaCha20-Poly1305 (RFC 8439), un esquema de reparto modular 2-de-2 de los pesos, un esqueleto GGUF cifrado y una comprobacion `ProbeGuard`, con verificacion fail-closed de SHA-256 contra `seal-manifest.json` en cada arranque. El autor declara 14 de 14 ataques de criptoanalisis bloqueados con una entropia de 8,0000 b/B. El servidor `seal serve` anade una cabecera firmada `X-Seal-Receipt` a cada respuesta de inferencia.

El modelo base hereda la arquitectura y las capacidades de Qwen3.5-4B, pero la model card no documenta nada sobre contexto, idiomas, datos de entrenamiento ni benchmarks, por lo que esas especificaciones se recogen como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B); empaquetado en contenedor `SEALPKG1` con backend GGUF (`--backend ggml`) |
| Parametros totales | 4B (segun el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (`Q4_MOD16`, `group_size=32`), derivada de `Qwen3.5-4B-Q4_0.gguf` de `unsloth/Qwen3.5-4B-GGUF` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.seal` (`SEALPKG1`, GGUF cifrado); no se distribuyen safetensors ni GGUF en claro |
| Tamano del artefacto | 2,47 GiB (`model.seal`); 2,6 GB de repositorio |
| SHA-256 del artefacto | `6218b86958cb20d8414c17ff49dbdae38c156df7fda6f0505b7633d164c2ebcf` |
| Hardware soportado | macOS Apple Silicon y Linux x86_64, 8 GB de RAM o mas |
| Criptografia | RFC 8439 ChaCha20-Poly1305 AEAD, reparto modular 2-de-2, esqueleto GGUF cifrado, ProbeGuard |
| Claves privadas incluidas | No (`false`, bundle auditado como limpio) |
| Libreria | `mlx` (segun metadatos); despliegue efectivo via `seal-runtime` |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.000 millones de parametros. La model card del paquete no aporta ningun detalle sobre el entrenamiento de ese modelo base: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO, ni innovaciones de atencion. La unica informacion tecnica adicional es la cuantizacion aplicada: Q4_0 (`Q4_MOD16`) con grupo de 32, obtenida del GGUF Q4_0 publicado por unsloth.

La innovacion propia del paquete es el contenedor de seguridad. Los pesos se dividen en dos cuotas (split-share 2-de-2), se cifran con clave ligada al modulo y se almacenan junto a un esqueleto GGUF tambien cifrado. Al arrancar, `seal serve` descarga `model.seal`, verifica el SHA-256 contra `seal-manifest.json` y falla de forma cerrada ante un unico bit alterado; despues carga el tokenizer y expone un endpoint compatible con OpenAI/Ollama/MLX. Cada respuesta lleva una cabecera firmada `X-Seal-Receipt` para trazabilidad. El autor sostiene que este diseno evita los TEE en CPU o GPU y bloquea 14 de 14 ataques de criptoanalisis con la mencionada entropia de 8,0000 b/B.

## Capacidades

- Generacion de texto autoregresiva mediante pipeline `text-generation` con tokenizer Qwen3.5.
- Compatibilidad de API con `/v1/completions` (SSE), `/v1/chat/completions` y `/v1/models` al servir con `seal serve`.
- Interfaz Ollama (`/api/generate`) en el puerto 11434 y cliente OpenAI-compatible en los puertos 8000, 8080 y 1234.
- Inferencia local aislada: los pesos nunca se materializan en texto plano en disco ni en RAM masiva, y no hay claves privadas en el bundle.
- Integridad y trazabilidad: verificacion SHA-256 fail-closed y cabecera `X-Seal-Receipt` firmada en cada respuesta.
- Capacidades concretas del modelo base Qwen3.5-4B (razonamiento, codigo, matematicas, tool calling, multilingue, modo thinking): no documentadas en la model card, por lo que no se pueden confirmar para este paquete.

## Casos de uso

- Despliegue de IA generativa en entorno regulado: `seal serve --seal-file hf://tamperproofai/Qwen3.5-4B-Q4_0-seal --port 8000` expone un endpoint compatible OpenAI sobre un artefacto cifrado y verificado; encaja en organizaciones que exigen que los pesos no esten accesibles en claro en disco.
- Integracion con Ollama y Open WebUI: el paquete se sirve como backend Ollama en el puerto 11434 y permite a equipos existentes consumir el modelo sin reescribir sus clientes.
- Aplicacion de escritorio con LM Studio, Jan o Msty: configurando una Base URL OpenAI custom (`http://127.0.0.1:1234/v1`) sobre `seal serve`, un usuario individual ejecuta el modelo en su Mac Apple Silicon o Linux x86_64.
- Auditoria de cadena de custodia de modelos: el SHA-256 fijado y la cabecera `X-Seal-Receipt` permiten registrar que un artefacto concreto genero una salida, util en trazabilidad de pipelines internos.
- Distribucion de modelos a terceros con licencia comercial: al no incluir claves privadas y cifrar el esqueleto GGUF, el paquete reduce el riesgo de extraccion directa de pesos por parte de quien lo descarga.
- Pruebas de concepto en maquina local: 2,47 GiB de artefacto y un minimo de 8 GB de RAM hacen viable ejecutar un modelo de 4B en portatiles Apple Silicon o estaciones x86_64 sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica del modelo base ni del paquete cifrado. La unica cifra de seguridad declarada es una entropia de 8,0000 b/B y 14 de 14 ataques de criptoanalisis bloqueados.

## Requisitos de hardware

- RAM/VRAM estimada: minimo declarado de 8 GB de RAM tanto en macOS Apple Silicon como en Linux x86_64; el artefacto cifrado ocupa 2,47 GiB.
- GPU recomendadas: no disponibles; el autor no publica lista de GPUs validas. El material soportado se limita a Apple Silicon (macOS 13 o superior, ARM64) y x86_64 Linux con glibc compatible con `manylinux_2_28`.
- Encaje en GPU de consumo: no disponible como recomendacion explicita; el requisito de 8 GB de RAM es compatible con configuraciones de consumo, pero no se documenta rendimiento.
- Opciones de despliegue: `seal-runtime` v0.1.0 como runtime obligatorio, exponiendo endpoints compatibles con Ollama, MLX LM (`mlx_lm.server`), LM Studio, Jan, Msty, llama.cpp (`llama-server`), vLLM y SGLang mediante cliente OpenAI. No se distribuye GGUF en claro, por lo que no es posible cargar el archivo directamente en llama.cpp o vLLM sin `seal serve` por delante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de rendimiento ni de contexto del paquete, por lo que la comparativa se limita a formato, licencia y disponibilidad frente a las alternativas habituales de 4B cuantizado en Q4.

| Modelo | Parametros | Contexto | Formato | Licencia | Reparto de pesos |
|---|---|---|---|---|---|
| Qwen3.5-4B-Q4_0-seal (este paquete) | 4B | No disponible | `SEALPKG1` (GGUF cifrado) | Apache-2.0 | Cifrado, 2-de-2, sin claves privadas |
| Qwen/Qwen3.5-4B | 4B | No disponible | Safetensors | Apache-2.0 | Pesos en claro |
| unsloth/Qwen3.5-4B-GGUF (Q4_0) | 4B | No disponible | GGUF | Apache-2.0 | Pesos en claro |
| Otros modelos 4B Q4 (p. ej. de la familia Llama o Gemma) | ~4B | No disponible en esta ficha | GGUF / MLX | Licencias propias del autor | Pesos en claro |

Las alternativas de la ultima fila no se concretan porque no se dispone de datos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion y sesgos: no documentados ni medidos en la model card; se heredan los del modelo base Qwen3.5-4B, que tampoco se detallan.
- Contexto e idiomas: no disponibles; no es posible verificar ventana de contexto ni cobertura linguistica.
- Restriccion de licencia: la licencia declarada es Apache-2.0, pero compilar nuevos archivos `.seal` con `seal compile` requiere una licencia de Seal de pago; la ejecucion de modelos precintados usa el paquete gratuito `seal-runtime`.
- Dependencia de terceros: el artefacto solo se ejecuta a traves del `seal-runtime` distribuido desde GitHub; no hay pesos en claro, de modo que no es portable sin ese binario y su version v0.1.0.
- Plataformas: unicamente macOS 13 o superior en ARM64 y Linux x86_64 con glibc compatible; no hay soporte documentado para Windows ni para GPU dedicada con CUDA.
- Rendimiento no verificado: no hay latencia, throughput ni benchmarks publicados; las afirmaciones de seguridad (14/14 ataques bloqueados, 8,0000 b/B) provienen unicamente del autor y no de una auditoria independiente disponible en la informacion.
- Adopcion: el repositorio figura con 0 descargas y 0 likes y fue creado el 2026-12-29, por lo que no existe evidencia de uso en produccion.
- El afinado del modelo base (`base_model:finetune:Qwen/Qwen3.5-4B`) aparece en las etiquetas, lo que sugiere algun tipo de ajuste sobre el checkpoint base no descrito en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tamperproofai/Qwen3.5-4B-Q4_0-seal
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Fuente de la cuantizacion GGUF: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Sitio del autor: https://tamperproof.io
- Documentacion de inicio rapido: https://tamperproof.io/docs/quickstart/
- Referencia del SDK: https://tamperproof.io/docs/reference/sdk/
- Contacto para licencias de Seal: https://tamperproof.io/contact/
- Repositorio y releases de `seal-runtime`: https://github.com/tamperproofai/seal-runtime/releases/download/v0.1.0/

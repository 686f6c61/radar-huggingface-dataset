# tamperproofai/Voxtral-Mini-3B-Q4_K_M-seal

## Resumen

Voxtral-Mini-3B-Q4_K_M-seal es un paquete cifrado `SEALPKG1` del modelo Voxtral-Mini-3B-2507 de Mistral AI, compilado por Tamper Proof AI. Se trata de una distribucion protegida del modelo de reconocimiento automatico del habla y comprension de audio de Mistral, cuantizado en Q4_K_M (grupo de tamano 32) y empaquetado en un artefacto `model.seal` de 2,35 GiB. El objetivo es permitir inferencia local con pesos que no existen en texto plano en disco ni en RAM masiva, sin requerir TEE de CPU o GPU.

El modelo base es Voxtral-Mini, un modelo de ~3 mil millones de parametros orientado a tareas de audio y ASR, con capacidad para recibir audio como entrada y generar texto, incluyendo transcripcion, comprension y razonamiento sobre contenido hablado. El paquete SEAL anade capas de proteccion criptografica: cifrado AEAD ChaCha20-Poly1305 (RFC 8439), reparto modular 2-de-2 de los pesos, esqueleto GGUF cifrado y un mecanismo ProbeGuard, con verificacion de SHA-256 fail-closed y una cabecera firmada `X-Seal-Receipt` en cada respuesta de inferencia.

Es relevante ahora porque combina la familia Voxtral (modelos abiertos de audio de Mistral) con un esquema de distribucion de pesos protegidos que no exige hardware de enclave seguro. Esto resulta atractivo para despliegues locales en macOS Apple Silicon y Linux x86_64 con 8 GB o mas de RAM, integrandose con Ollama, llama.cpp, vLLM, SGLang, MLX LM, LM Studio, Jan y Msty mediante un runtime propietario (`seal-runtime`). La informacion disponible no detalla idiomas ni resultados de benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Voxtral-Mini-3B; paquete SEAL sobre GGUF) |
| Parametros totales | ~3B (segun nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (Q4_MOD16, group_size=32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.seal` (SEALPKG1, empaquetado sobre GGUF) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Voxtral-Mini-3B-2507: no se especifica si usa transformer puro, atencion completa o alguna variante, ni se describen datos de entrenamiento, numero de tokens, composicion del corpus ni si hubo RLHF o DPO. Lo unico verificable a partir del paquete es que el artefacto SEAL envuelve un GGUF Q4_K_M producido desde `ggml-org/Voxtral-Mini-3B-2507-GGUF`, con backend universal `--backend ggml`.

En cuanto a la capa SEAL, la model card detalla que los pesos se cifran con ChaCha20-Poly1305 AEAD (RFC 8439), se aplica un reparto modular 2-de-2 (split-share) de los pesos, el esqueleto GGUF se cifra y se incorpora ProbeGuard. Segun el autor, se bloquearon 14 de 14 ataques de criptoanalisis ensayados (8.0000 b/B). El bundle auditado no incluye claves privadas. El runtime `seal-runtime` descarga el artefacto, verifica SHA-256 contra `seal-manifest.json` con comportamiento fail-closed ante cualquier alteracion de un bit, carga el tokenizador y expone endpoints compatibles con OpenAI y Ollama.

## Capacidades

- Reconocimiento automatico del habla (pipeline declarado: `automatic-speech-recognition`).
- Comprension de audio y generacion de texto asociada al modelo base Voxtral-Mini-3B-2507.
- Inferencia local protegida con pesos cifrados y sin TEE de CPU/GPU.
- Exposicion de API compatible con OpenAI (`/v1/completions`, `/v1/chat/completions`, `/v1/models`) y con Ollama (`/api/generate`).
- Cabecera firmada `X-Seal-Receipt` en cada respuesta de inferencia para trazabilidad.
- Verificacion de integridad SHA-256 fail-closed en la carga del modelo.
- Compatibilidad declarada con Ollama, llama.cpp (`llama-server`), vLLM, SGLang, MLX LM, LM Studio, Jan y Msty.
- Soporte de streaming SSE en el endpoint de completions.
- Capacidades de tool calling, agentes, razonamiento multi-paso, modo thinking o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion local protegida: desplegar transcripcion de audio en macOS o Linux por encima de 8 GB de RAM con `seal serve` y consumir `/v1/chat/completions` o `/api/generate` desde una aplicacion interna, manteniendo los pesos cifrados en disco y evitando exponerlos en claro.
- Sistemas de audio bajo acuerdo de confidencialidad: en entornos donde el acuerdo con el cliente o la normativa interna impide almacenar pesos en texto plano, el paquete SEAL permite distribuir el modelo como un artefacto verificable con SHA-256 y receipts firmados.
- Integracion con Ollama y Open WebUI: lanzar `seal serve --seal-file hf://tamperproofai/Voxtral-Mini-3B-Q4_K_M-seal --port 11434` y configurar `OLLAMA_HOST` para exponer el modelo a interfaces conversacionales ya existentes.
- Pipelines de ASR en estaciones de trabajo en escritorio: usar LM Studio, Jan o Msty con una Base URL local (`http://127.0.0.1:1234/v1`) para pruebas y evaluaciones sin salir del equipo, con verificacion de integridad al arranque.
- Despliegue detras de SDKs OpenAI: apuntar cualquier cliente OpenAI a `http://127.0.0.1:8000/v1` para integrar ASR en herramientas de codigo existentes sin cambiar la libreria cliente.
- Auditoria de cadena de custodia: comparar el SHA-256 del `model.seal` contra `seal-manifest.json` en cada despliegue y archivar los `X-Seal-Receipt` de las respuestas para evidenciar la integridad del modelo en ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM minima: 8 GB o mas, segun la model card, tanto en macOS Apple Silicon como en Linux x86_64.
- Artefacto en disco: 2,35 GiB (`model.seal`).
- VRAM estimada para inferencia: no disponible de forma explicita; dada una cuantizacion Q4_K_M de un modelo de ~3B, el paquete requiere al menos el espacio de los pesos mas overhead, pero las cifras concretas no estan publicadas.
- GPU recomendadas: no disponibles. La model card solo indica plataformas (macOS Apple Silicon y Linux x86_64) y el requisito de 8+ GB de RAM.
- Encaje en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: `seal-runtime` (`seal serve`) con endpoints compatibles con Ollama, OpenAI/MLX LM, llama.cpp (`llama-server`), vLLM y SGLang; clientes probados: Ollama/Open WebUI/AnythingLLM, LM Studio/Jan/Msty.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Voxtral-Mini-3B-Q4_K_M-seal | ~3B | no disponible | Apache 2.0 | Paquete SEAL, runtime propietario para compilar | Pesos cifrados, verificacion SHA-256 e inferencia local protegida |
| mistralai/Voxtral-Mini-3B-2507 | ~3B | no disponible | no disponible en esta ficha | Hugging Face (modelo base) | Modelo base sin empaquetado SEAL |
| ggml-org/Voxtral-Mini-3B-2507-GGUF | ~3B | no disponible | no disponible en esta ficha | Hugging Face (GGUF comunitario) | Origen del GGUF Q4_K_M usado en el paquete SEAL |

Otros modelos comparables, como versiones de Whisper, no aparecen en la informacion proporcionada; la comparativa se limita a las variantes del propio Voxtral-Mini-3B y al GGUF de origen.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos del modelo base; no disponibles.
- Riesgo de alucinacion en transcripcion y comprension de audio: no evaluado en la informacion disponible; en modelos ASR conviene validar con datos propios antes de produccion.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible; no se deben asumir ventanas largas sin verificar sobre el modelo base.
- La licencia del paquete es Apache 2.0, pero la compilacion de nuevos `.seal` con `seal compile` requiere una licencia de Seal comercial; el uso de modelos ya empaquetados se realiza con el `seal-runtime` gratuito.
- Runtime propietario: `seal-runtime` esta distribuido como ruedas en GitHub Releases (v0.1.0) para macOS arm64 y Linux x86_64; no hay paquetes para Windows ni para otras arquitecturas en la informacion disponible.
- El modelo se sirve a traves de `seal serve`; las alternativas habituales (Ollama, vLLM, SGLang, llama.cpp) se usan a traves de los endpoints compatibles del runtime, no cargando directamente el artefacto `.seal`.
- Dependencia de conexion de red o de un archivo local con el SHA-256 correcto: la carga es fail-closed, por lo que cualquier alteracion de un bit impide el arranque.
- El modelo base tiene ~3B de parametros en Q4, lo que limita la calidad frente a modelos mayores en tareas de razonamiento o transcripcion complicada; no hay benchmarks publicados para cuantificarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tamperproofai/Voxtral-Mini-3B-Q4_K_M-seal
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-3B-2507
- GGUF de origen (referenciado en la model card): https://huggingface.co/ggml-org/Voxtral-Mini-3B-2507-GGUF
- Tamper Proof AI: https://tamperproof.io
- Documentacion de inicio rapido: https://tamperproof.io/docs/quickstart/
- Referencia del SDK: https://tamperproof.io/docs/reference/sdk/
- Contacto para licencias de compilacion: https://tamperproof.io/contact/
- Repositorio y releases de `seal-runtime`: https://github.com/tamperproofai/seal-runtime/releases/download/v0.1.0/

# tamperproofai/gemma-4-12B-it-qat-q4_0-seal

## Resumen

`gemma-4-12B-it-qat-q4_0-seal` es un paquete cifrado en formato `SEALPKG1` que encapsula el modelo `google/gemma-4-12B-it` de Google, compilado por Tamper Proof AI. El objetivo no es tanto el modelo base como la capa de proteccion: distribuye los pesos cuantizados en Q4 (`Q4_MOD16`, group_size=32) dentro de un contenedor cifrado que evita que existan pesos en texto plano en disco o en RAM masiva, sin requerir TEE de CPU o GPU.

El paquete se sirve mediante el runtime publico `seal-runtime` (CLI `seal serve`), que actua como pasarela local compatible con endpoints OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) y con el protocolo de Ollama, de modo que herramientas como Ollama, Open WebUI, LM Studio, Jan, Msty o cualquier SDK de OpenAI pueden conectarse a la pasarela sin cambiar codigo. Cada respuesta de inferencia incluye una cabecera firmada `X-Seal-Receipt`.

La relevancia es de indole de seguridad y compliance: permite desplegar un modelo de 12B cuantizado en entornos Apple Silicon o Linux x86_64 de consumo (16+ GB de RAM) con integridad verificable mediante SHA-256 y rechazo fail-closed ante cualquier manipulacion de un bit. El repo ocupa 7,5 GB y el artefacto `model.seal` 6,95 GiB. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base `google/gemma-4-12B-it`) |
| Parametros totales | No disponible en la informacion proporcionada (nombre del modelo indica 12B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (`Q4_MOD16`, group_size=32), procedente de `google/gemma-4-12B-it-qat-q4_0-gguf` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `SEALPKG1` (`model.seal`, 6,95 GiB); backend GGUF/ggml internamente |
| SHA-256 del artefacto | `d96fa3055147bee9845834a79b74fd13e561dd1d85fcde13c38f8f4c451181d9` |
| Hardware soportado | macOS Apple Silicon (16+ GB RAM unificada) y Linux x86_64 (16+ GB RAM) |
| Criptografia | RFC 8439 ChaCha20-Poly1305 AEAD, split-share 2-of-2, esqueleto GGUF cifrado, ProbeGuard, rechazo 1-bit fail-closed |
| Incluye claves privadas | No (`false`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base en la documentacion disponible: ni tipo de transformer, ni parametros exactos, ni composicion del dataset, ni procesos de entrenamiento (RLHF, DPO, etc.). Los unicos datos derivables son los del paquete entregado: un modelo de tipo text-generation de 12B (segun el identificador) cuantizado en Q4 con group size 32 a partir de la version QAT GGUF de Google.

La innovacion tecnica destacable es la capa de proteccion del paquete `SEALPKG1`, compilada con el backend universal `--backend ggml`: cifrado autenticado AEAD (ChaCha20-Poly1305, RFC 8439), pesos divididos en dos participaciones modulares (2-of-2), esqueleto GGUF cifrado, mecanismo ProbeGuard y verificacion de integridad con SHA-256 contra `seal-manifest.json` que rechaza la carga ante manipulacion de un solo bit. El runtime expone una cabecera firmada `X-Seal-Receipt` en cada respuesta de inferencia como prueba de origen.

## Capacidades

- Generacion de texto: pipeline `text-generation`, heredada del modelo base `google/gemma-4-12B-it`.
- Servidor local compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) y con el endpoint `/api/generate` de Ollama.
- Compatibilidad como backend para Ollama, Open WebUI, AnythingLLM, LM Studio, Jan, Msty, llama.cpp (`llama-server`), vLLM y SGLang a traves del proxy local `seal serve`.
- Streaming SSE en el endpoint `/v1/completions`.
- Verificacion criptografica de integridad en cada carga y recibo firmado por inferencia.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes, vision o multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia en un portatil Apple Silicon con 16+ GB de RAM unificada: basta con `pip install` del wheel `seal-runtime` y `seal serve --seal-file hf://tamperproofai/gemma-4-12B-it-qat-q4_0-seal`, sin GPU dedicada ni TEE.
- Integracion en un stack de chat local con Open WebUI o AnythingLLM: el runtime expone el protocolo de Ollama en `http://127.0.0.1:11434` y estas aplicaciones se conectan sin modificaciones.
- Sustitucion transparente de un backend OpenAI: configurando una Custom OpenAI Base URL `http://127.0.0.1:1234/v1` en LM Studio, Jan o Msty, los clientes existentes funcionan contra el modelo sellado.
- Uso en pipelines que ya hablan con un SDK de OpenAI en Python o Rust: apuntando el SDK a `http://127.0.0.1:8000/v1` (vLLM/llama.cpp/SGLang), sin reescribir el codigo cliente.
- Distribucion de modelos a terceros sin exponer pesos en claro: el paquete se transporta como `model.seal` cifrado con SHA-256 publicado; el receptor verifica el hash contra `seal-manifest.json` al cargar.
- Comprobacion de cadena de custodia en auditoria: cada respuesta incluye la cabecera `X-Seal-Receipt` firmada, lo que permite registrar orgien y version del artefacto que ha atendido cada peticion.
- Entorno de evaluacion de seguridad de modelos: las garantias fail-closed y ProbeGuard permiten detectar manipulaciones del artefacto antes de que se ejecute inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM minima indicada por el autor: 16+ GB, tanto en macOS Apple Silicon (memoria unificada) como en Linux x86_64.
- Tamano del artefacto `model.seal`: 6,95 GiB; el repo completo en Hugging Face ocupa 7,5 GB.
- GPU recomendadas: no se documentan; el autor cifra el soporte a Apple Silicon y Linux x86_64, sin mencionar NVIDIA, A100, H100 ni RTX 4090.
- Cabe en hardware de consumo: si, en equipos Apple Silicon con 16+ GB de RAM unificada o en Linux x86_64 con 16+ GB de RAM.
- Opciones de despliegue: `seal-runtime` (CLI `seal serve`) como pasarela compatible con Ollama, MLX LM, LM Studio, Jan, Msty, llama.cpp (`llama-server`), vLLM y SGLang.
- Latencia y throughput: no disponibles.
- Para compilar nuevos modelos sellados con `seal compile` se requiere una licencia de Seal; ejecutar modelos ya sellados no la requiere.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Distribucion | Proteccion de pesos |
|---|---|---|---|---|---|---|
| `tamperproofai/gemma-4-12B-it-qat-q4_0-seal` | 12B (segun identificador) | Q4 (Q4_MOD16, group 32) | No disponible | Apache 2.0 | `SEALPKG1` + `seal-runtime` | Cifrado AEAD, split-share, SHA-256, recibo firmado |
| `google/gemma-4-12B-it` (modelo base) | No disponible | No disponible | No disponible | No disponible en la documentacion recibida | Pesos en claro | Ninguna |
| `google/gemma-4-12B-it-qat-q4_0-gguf` (fuente de la cuantizacion) | No disponible | Q4 (Q4_MOD16, group 32) | No disponible | No disponible en la documentacion recibida | GGUF | Ninguna |

Otras alternativas de la misma categoria no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No existe informacion en la documentacion recibida sobre sesgos, riesgo de alucinacion, idiomas efectivos ni longitud de contexto del modelo base.
- La cuantizacion Q4 supone perdida de precision frente a pesos en 16 bits; no se publican evaluaciones que mida esta degradacion.
- El formato `SEALPKG1` y el runtime `seal-runtime` son propietarios: solo funciona en macOS Apple Silicon y Linux x86_64, y no es un formato estandar compatible directamente con llama.cpp, vLLM u Ollama sin pasar por `seal serve`.
- La compilacion de modelos sellados propios con `seal compile` requiere licencia de Seal; el uso de artefactos pre-sellados, segun el autor, es libre.
- La licencia Apache 2.0 corresponde al paquete publicado, pero no se detalla en la documentacion recibida la licencia del modelo base de Google ni los terminos de redistribucion derivados.
- El autor declara que no se incluyen claves privadas en el bundle (`false`), pero no se aporta auditoria externa independiente en la informacion disponible.
- El rechazo fail-closed ante manipulacion de un bit protege la integridad del artefacto, pero no impide que el modelo produzca salidas incorrectas una vez cargado correctamente.
- El repositorio presenta 0 descargas y 1 me gusta en el momento de la consulta: no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tamperproofai/gemma-4-12B-it-qat-q4_0-seal
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Web de Tamper Proof AI: https://tamperproof.io
- Documentacion de inicio rapido: https://tamperproof.io/docs/quickstart/
- Referencia del SDK: https://tamperproof.io/docs/reference/sdk/
- Contacto para licencias Seal: https://tamperproof.io/contact/
- Repositorio de `seal-runtime`: https://github.com/tamperproofai/seal-runtime
- Wheel macOS ARM64: https://github.com/tamperproofai/seal-runtime/releases/download/v0.1.0/seal_runtime-0.1.0-py3-none-macosx_13_0_arm64.whl
- Wheel Linux x86_64: https://github.com/tamperproofai/seal-runtime/releases/download/v0.1.0/seal_runtime-0.1.0-py3-none-manylinux_2_28_x86_64.whl

# tamperproofai/bge-small-en-v1.5-seal

## Resumen

`tamperproofai/bge-small-en-v1.5-seal` es un paquete cifrado en formato `SEALPKG1` del modelo de embeddings `BAAI/bge-small-en-v1.5`, compilado por Tamper Proof AI. No es un modelo nuevo: reproduce el comportamiento del BGE-small-en-v1.5 original, pero con los pesos almacenados en un contenedor cifrado que permite ejecutar inferencia local sin pesos en claro en disco ni en RAM masiva, y sin necesidad de TEE (Trusted Execution Environment) de CPU o GPU.

El objetivo es proteger la propiedad intelectual de modelos propietarios o de pesos sensibles en despliegues locales. El paquete usa un backend ONNX universal con cuantización Q8 (`Q8_MOD256`, group_size=32) y protecciones criptográficas basadas en ChaCha20-Poly1305 AEAD (RFC 8439) y GEMM partido en micro-tiles.

Es relevante ahora para equipos que despliegan modelos de embeddings en entornos controlados (Ollama, LM Studio, MLX LM, llama.cpp, vLLM) y necesitan garantías de integridad (verificación SHA-256 fail-closed) y de confidencialidad de pesos, requisitos habituales en sectores regulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (base: BAAI/bge-small-en-v1.5), compilado a contenedor SEALPKG1 sobre backend ONNX |
| Parametros totales | No disponible (el modelo base BGE-small-en-v1.5 suele tener ~33M, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 (`Q8_MOD256`, group_size=32), `cos = 0.9998` frente a FP32 |
| Idiomas soportados | No disponible (el base es `bge-small-en-v1.5`, orientado a ingles por el sufijo `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.seal` (SEALPKG1 cifrado, 68,70 MiB, SHA-256 `d7dff1a0e1403fbbed5ea48f18bcbe67d0ce6883f6290227a98b8d26d09adf30`) |

## Arquitectura y entrenamiento

El modelo es un envoltorio cifrado de `BAAI/bge-small-en-v1.5`. La arquitectura subyacente es la del modelo base (transformer para generación de embeddings de frases), compilada mediante el backend ONNX de Tamper Proof AI a un paquete `SEALPKG1` con operadores `com.seal::SealedLinear`. Los pesos se almacenan cifrados y se descifran en micro-tiles durante el GEMM mediante un esquema 2-of-2 split-share, lo que evita exponer pesos en claro en memoria a granel.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO en la información proporcionada; el entrenamiento corresponde al modelo base BAAI/bge-small-en-v1.5, no documentado en esta ficha. La innovación principal no es de modelado, sino de empaquetado: cifrado autenticado (RFC 8439 ChaCha20-Poly1305 AEAD), grafo ONNX cifrado, verificación de integridad fail-closed mediante SHA-256 y bloqueo de 14/14 ataques de criptoanálisis según el autor (`8.0000 b/B`).

## Capacidades

- Generación de embeddings para búsqueda semántica, similitud y recuperación (pipeline `feature-extraction`).
- Uso como modelo de embeddings en pipelines RAG y motores de búsqueda vectorial.
- Ejecución local con verificación de integridad del artefacto y recibo firmado (`X-Seal-Receipt`) en cada respuesta.
- Compatibilidad con endpoints compatibles con OpenAI (`/v1/embeddings`, `/v1/models`) y con la API de Ollama (`/api/embed`).
- Despliegue mediante `seal serve` conectable a Ollama, Open WebUI, AnythingLLM, MLX LM, LM Studio, Jan, Msty, llama.cpp, vLLM y SGLang.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo razonamiento.

## Casos de uso

- Búsqueda semántica en aplicaciones locales: usar el endpoint `/v1/embeddings` para indexar y consultar documentos sin salir del entorno del usuario, con la ventaja de que los pesos nunca residen en claro.
- RAG en entornos regulados: desplegar como servicio de embeddings junto a un almacén vectorial local; la verificación SHA-256 fail-closed garantiza que un artefacto manipulado no se cargue.
- Protección de propiedad intelectual de modelos propietarios: equipos que quieren distribuir embeddings a clientes sin exponer los pesos en claro, apoyándose en el cifrado SEALPKG1 y el backend sin TEE.
- Integración con asistentes locales (Open WebUI, AnythingLLM): apuntar `OLLAMA_HOST` al servidor `seal serve` para habilitar búsqueda semántica en asistentes de sobremesa.
- Auditoría y trazabilidad de inferencia: el encabezado firmado `X-Seal-Receipt` permite verificar procedencia y autenticidad de cada respuesta en pipelines con requisitos de cumplimiento.
- Evaluación rápida de modelos de embeddings en macOS Apple Silicon o Linux x86_64: sustituir el BGE-small-en-v1.5 original por la versión sellada en pruebas de similitud semántica con cuantización Q8 (cos 0,9998 frente a FP32).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada por el autor es la similitud coseno de la cuantización Q8 frente a FP32 (`cos = 0.9998`).

## Requisitos de hardware

- El artefacto ocupa 68,70 MiB, por lo que es viable en equipos de sobremesa con CPU y poca memoria; la RAM necesaria exacta no está documentada.
- Hardware soportado explícitamente: macOS Apple Silicon (GCD + ARM64 NEON) y Linux `x86_64`.
- No requiere TEE de CPU ni de GPU.
- Opciones de despliegue: `seal serve` como servidor compatible con Ollama, MLX LM, LM Studio, llama.cpp, vLLM y SGLang; cliente OpenAI SDK apuntando a `http://127.0.0.1:<puerto>/v1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tamperproofai/bge-small-en-v1.5-seal | No disponible (base ~33M no confirmado) | No disponible | SEALPKG1 cifrado | Apache-2.0 | Hugging Face, runtime `seal-runtime` |
| BAAI/bge-small-en-v1.5 (modelo base) | ~33M (referencia, no confirmado en la ficha) | No disponible | safetensors/ONNX (según repo oficial) | MIT (según repo oficial; no confirmado aquí) | Hugging Face |
| Otras variantes de BGE-small | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un modelo de embeddings: no genera texto ni realiza razonamiento conversacional.
- El nombre del base (`bge-small-en-v1.5`) indica orientación al inglés; los idiomas soportados no están documentados explícitamente en la ficha.
- La longitud de contexto y los parámetros exactos no se indican en la información disponible.
- No se reportan benchmarks de calidad (MTEB u otros), por lo que no hay evidencia de rendimiento más allá de la fidelidad de cuantización Q8.
- Requiere instalar el paquete `seal-runtime` (whl desde GitHub Releases v0.1.0) y el CLI `seal serve`; compilar modelos propios `.seal` requiere licencia de Seal.
- Sólo hay soporte declarado para macOS Apple Silicon (ARM64) y Linux `x86_64`; Windows no está soportado explícitamente.
- Las afirmaciones de seguridad (14/14 ataques bloqueados, 8.0000 b/B) provienen del autor y no se ha verificado de forma independiente en la información disponible.
- Riesgo de alucinación no aplica en sentido generativo, pero la cuantización Q8 introduce una pequeña deriva numérica (`cos = 0.9998` frente a FP32) en los vectores producidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tamperproofai/bge-small-en-v1.5-seal
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Web del autor: https://tamperproof.io
- Documentación quickstart: https://tamperproof.io/docs/quickstart/
- Referencia SDK: https://tamperproof.io/docs/reference/sdk/
- Contacto (licencia Seal): https://tamperproof.io/contact/
- Releases del runtime: https://github.com/tamperproofai/seal-runtime/releases/download/v0.1.0/seal_runtime-0.1.0-py3-none-macosx_13_0_arm64.whl y https://github.com/tamperproofai/seal-runtime/releases/download/v0.1.0/seal_runtime-0.1.0-py3-none-manylinux_2_28_x86_64.whl

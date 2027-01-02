# tamperproofai/ms-marco-MiniLM-L6-v2-seal

## Resumen

`tamperproofai/ms-marco-MiniLM-L6-v2-seal` es un paquete cifrado en formato `SEALPKG1` del cross-encoder `cross-encoder/ms-marco-MiniLM-L6-v2`, publicado por Tamper Proof AI. El artefacto (`model.seal`, 57,26 MiB) contiene los pesos del modelo base en cuantización Q8 y una grafo ONNX cifrado, de modo que la inferencia se ejecuta sin pesos en claro en disco ni en memoria masiva y sin requerir un TEE de CPU o GPU.

El modelo subyacente es un cross-encoder MiniLM-L6 orientado a *text-classification* y reordenamiento (reranking) de pasajes, entrenado originalmente sobre MS MARCO. Este paquete no cambia la tarea: sigue siendo un modelo de puntuación de pares consulta-documento, pero se distribuye con protecciones criptográficas (ChaCha20-Poly1305 AEAD y GEMM por micro-tiles con reparto 2-de-2) y verificación de integridad mediante SHA-256 en `seal-manifest.json`.

Es relevante ahora porque propone una vía práctica para desplegar modelos localmente en entornos con requisitos de confidencialidad —sin confiar en el sistema operativo del host— usando el runtime público `seal-runtime`, compatible con clientes OpenAI, Ollama, LM Studio, MLX y llama.cpp. El paquete está bajo licencia Apache 2.0 y tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder MiniLM-L6 (transformer) sobre grafo ONNX; encapsulado como `SEALPKG1` con `com.seal::SealedLinear` |
| Parametros totales | no disponible (modelo base MiniLM-L6; ~22,7 M en la referencia upstream, no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (`Q8_MOD256`, group_size=32), coseno 1,0000 frente a FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.seal` (`SEALPKG1`, backend ONNX cifrado); no se publican safetensors ni GGUF |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Tamano del artefacto | 57,26 MiB (`model.seal`) |
| SHA-256 | `13c3c5a256815b76878a18b9a3abaf07d1e74e39195c590399ef5d5fc3308eca` |
| Tamano del repositorio | 0,1 GB |
| Hardware soportado | macOS Apple Silicon (GCD + ARM64 NEON) y Linux `x86_64` |
| Protecciones criptograficas | RFC 8439 ChaCha20-Poly1305 AEAD, GEMM con micro-tiles de reparto 2-de-2, grafo ONNX cifrado, 14/14 ataques de criptoanalisis bloqueados (8,0000 b/B) |
| Claves privadas incluidas | `false` (bundle auditado) |
| Libreria | mlx |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder MiniLM-L6: un transformer ligero que recibe conjuntamente consulta y documento y produce una puntuación de relevancia, en lugar de generar representaciones independientes como un bi-encoder. Se entrena (upstream) sobre MS MARCO para reordenamiento de resultados de búsqueda.

El paquete `seal` no modifica la arquitectura, sino que la envuelve: los pesos se compilan a un grafo ONNX cifrado, las capas lineales se sustituyen por `SealedLinear` y la ejecución se realiza mediante GEMM sobre micro-tiles con secreto repartido 2-de-2. La cuantización Q8 con group_size=32 mantiene una similitud coseno de 1,0000 frente a FP32 según el autor. El runtime verifica el SHA-256 contra `seal-manifest.json` de forma *fail-closed* y adjunta una cabecera firmada `X-Seal-Receipt` a cada respuesta de inferencia.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Puntuación de relevancia consulta-documento (cross-encoding) para reordenamiento de resultados de búsqueda.
- Clasificación de texto (`text-classification` en la pipeline de Hugging Face).
- Exposición de endpoints compatibles con OpenAI (`/v1/completions`, `/v1/chat/completions`, `/v1/models`, `/v1/embeddings`) y con Ollama (`/api/embed`) a través de `seal serve`.
- Verificación de integridad en tiempo de carga (SHA-256, *fail-closed* ante alteración de un bit).
- Emisión de recibos firmados (`X-Seal-Receipt`) en cada respuesta de inferencia.
- Ejecución local sin TEE de CPU/GPU y sin pesos en claro en disco o en RAM masiva.
- Soporte de múltiples clientes: Ollama, Open WebUI, AnythingLLM, MLX LM, LM Studio, Jan, Msty, llama.cpp (`llama-server`), vLLM y SGLang (vía compatibilidad OpenAI).
- Capacidades multilingües: no disponibles.
- Generación de texto, tool calling, agentes o razonamiento multi-paso: no aplicables o no disponibles para este modelo.

## Casos de uso

- **Reordenamiento en un RAG local seguro**: el modelo puntúa pares consulta-pasaje dentro de un pipeline de recuperación en el que los documentos son sensibles; al no haber pesos en claro en disco ni en RAM masiva, se reduce la superficie de fuga en equipos no confiables.
- **Búsqueda interna con requisitos de confidencialidad**: despliegue en estaciones Apple Silicon o servidores Linux `x86_64` de una empresa que necesita ranking de documentos sin enviar datos a la nube ni exponer el modelo.
- **Validación de integridad de artefactos en producción**: el runtime verifica el SHA-256 al cargar y firma cada respuesta, lo que permite auditar que el modelo servido no ha sido manipulado.
- **Prototipado con clientes OpenAI/Ollama**: `seal serve --port 11434` expone el modelo a Ollama/Open WebUI y `--port 1234` a LM Studio, de modo que se integra en herramientas existentes sin reescribir el cliente.
- **Despliegue en macOS Apple Silicon**: uso de GCD y ARM64 NEON para inferencia local en portátiles con chip Apple sin GPU dedicada.
- **Cumplimiento y trazabilidad**: el recibo firmado `X-Seal-Receipt` por respuesta facilita la trazabilidad en auditorías de sistemas de IA locales.
- **Evaluación de la tecnología SEAL**: comparar latencia y consumo de memoria de un modelo sellado frente al mismo modelo en safetensors/ONNX sin sellar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad reportado por el autor es la similitud coseno de la cuantización Q8 frente a FP32 (`cos = 1,0000`).

## Requisitos de hardware

- VRAM/RAM estimada: no se publica una cifra concreta; el artefacto ocupa 57,26 MiB y el modelo base MiniLM-L6 es de tamaño pequeño, por lo que debería caber holgadamente en cualquier GPU de consumo o incluso en CPU.
- Hardware soportado explícitamente: macOS Apple Silicon (GCD + ARM64 NEON) y Linux `x86_64`.
- GPU recomendadas: no disponibles; por el tamaño del modelo no se requieren GPU de datacenter.
- Compatibilidad con GPU de consumo: previsiblemente sí (MiniLM-L6 es un modelo pequeño), aunque el autor no lista GPUs concretas.
- Opciones de despliegue: `seal-runtime` (paquete Python) como runtime; expone servidor compatible con OpenAI y Ollama, e integraciones con LM Studio, Jan, Msty, llama.cpp, vLLM y SGLang mediante ese endpoint.
- Instalación del runtime: wheels públicas para macOS 13+ ARM64 y Linux `manylinux_2_28 x86_64` (v0.1.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Proteccion de pesos |
|---|---|---|---|---|---|
| `tamperproofai/ms-marco-MiniLM-L6-v2-seal` | no disponible (base MiniLM-L6) | no disponible | `SEALPKG1` cifrado (ONNX) | Apache 2.0 | Si (AEAD ChaCha20-Poly1305 + integridad SHA-256) |
| `cross-encoder/ms-marco-MiniLM-L6-v2` | ~22,7 M (referencia upstream) | no disponible en la ficha | safetensors / PyTorch | Apache 2.0 | No |
| MiniLM-L12 y variantes cross-encoder ms-marco | no disponible en la ficha | no disponible | safetensors | Apache 2.0 | No |

El principal diferenciador de este paquete es la protección criptográfica de los pesos y la verificación de integridad, no el rendimiento del modelo, que corresponde al cross-encoder MiniLM-L6 upstream.

## Limitaciones y advertencias

- El modelo es un cross-encoder de reordenamiento: no es un modelo generativo ni soporta tool calling, agentes o conversación multi-paso.
- No se detallan sesgos conocidos ni riesgos de alucinación específicos; al ser un modelo de puntuación de relevancia, el riesgo principal es de ranking incorrecto en dominios fuera de MS MARCO.
- Idiomas soportados: no disponibles. El entrenamiento upstream está orientado principalmente a inglés.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero la compilación de nuevos modelos `.seal` con `seal compile` requiere una licencia comercial de Tamper Proof AI.
- Dependencia de un runtime propietario (`seal-runtime`) y de un formato no estándar (`SEALPKG1`): no se puede cargar directamente con transformers, vLLM o llama.cpp sin pasar por `seal serve`.
- Soporte de plataforma limitado a macOS Apple Silicon y Linux `x86_64`.
- El modelo tiene 0 descargas y 1 like; no hay evidencia externa de uso en producción.
- No se publican benchmarks ni métricas de latencia, lo que dificulta la comparación objetiva con alternativas.
- La cuantización Q8 con group_size=32 introduce pérdida potencial frente a FP32, aunque el autor reporta coseno 1,0000.

## Enlaces

- Hugging Face: https://huggingface.co/tamperproofai/ms-marco-MiniLM-L6-v2-seal
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Sitio del fabricante: https://tamperproof.io
- Quickstart y guías de servidor local: https://tamperproof.io/docs/quickstart/
- Referencia SDK (Python, Rust, C, OpenAI, Ollama, MLX): https://tamperproof.io/docs/reference/sdk/
- Contacto y licencias de compilación: https://tamperproof.io/contact/
- Repositorio del runtime (releases v0.1.0): https://github.com/tamperproofai/seal-runtime/releases/download/v0.1.0/

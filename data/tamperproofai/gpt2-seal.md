# tamperproofai/gpt2-seal

## Resumen

gpt2-seal es un paquete cifrado `SEALPKG1` que empaqueta los pesos del modelo openai-community/gpt2 (el conocido transformer decodificador de 124 millones de parámetros) bajo el esquema de protección de Tamper Proof AI. Su objetivo no es ofrecer capacidades nuevas, sino permitir inferencia local con pesos cifrados y sin necesidad de entornos de ejecución confiables (TEE) de CPU o GPU: el artefacto `model.seal` (284,15 MiB) integra el grafo ONNX cifrado y los pesos en formato Q8, y el runtime verifica su SHA-256 de forma fail-closed antes de cargar nada.

La propuesta resulta relevante para despliegues en local donde se quiera reducir el riesgo de extracción de pesos, copia no autorizada o manipulación del artefacto: la runtime comprueba la integridad bit a bit y añade una cabecera firmada `X-Seal-Receipt` en cada respuesta. El modelo base es GPT-2, con arquitectura transformer estándar y 1024 tokens de contexto; gpt2-seal aporta la capa de custodia criptográfica, no mejoras de calidad del modelo.

La ficha corresponde a un repositorio con 0 descargas y 1 like en el momento de la consulta, con licencia Apache 2.0 (la del modelo base) y librería `mlx`. El backend de compilación es ONNX con cuantización Q8 (grupo de 32), lo que reduce el artefacto a 284,15 MiB frente al tamaño original del modelo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (GPT-2) empaquetado en contenedor cifrado `SEALPKG1` con backend ONNX (`com.seal::SealedLinear`) |
| Parametros totales | 124 millones (heredados de openai-community/gpt2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto estándar de GPT-2) |
| Tipos de cuantizacion | Q8 (`Q8_MOD256`, group_size=32; coseno >= 0,999 frente a FP32) |
| Idiomas soportados | No disponible (modelo base entrenado principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.seal` (contenedor cifrado `SEALPKG1`; grafo ONNX cifrado) |
| Tamaño del artefacto | 284,15 MiB |
| Hash SHA-256 del artefacto | `5af80b42d6d54b14e1aed109ab54e243aac0c755e6db314927ba98139a1d3e13` |
| Hardware soportado | macOS Apple Silicon (GCD + ARM64 NEON) y Linux x86_64 |
| Protecciones criptográficas | RFC 8439 ChaCha20-Poly1305 AEAD, micro-tile GEMM con reparto 2 de 2, grafo ONNX cifrado |
| Claves privadas incluidas | No (bundle auditado limpio) |

## Arquitectura y entrenamiento

gpt2-seal no entrena un modelo nuevo: empaqueta openai-community/gpt2 (transformer decodificador de 124 M de parámetros, 12 capas, 768 dimensiones de embebido y 12 cabezas de atención, con contexto de 1024 tokens) mediante el compilador de Tamper Proof AI. El resultado es un artefacto `SEALPKG1` con backend ONNX en el que las capas lineales se sustituyen por `com.seal::SealedLinear`, y tanto el grafo como los pesos se almacenan cifrados. La cuantización aplicada es Q8 con group_size=32 (`Q8_MOD256`), que según la model card mantiene una similitud coseno >= 0,999 respecto a FP32.

Las innovaciones son de seguridad más que de aprendizaje. La confidencialidad se sostiene sobre ChaCha20-Poly1305 AEAD (RFC 8439), un esquema de micro-tile GEMM con reparto de secretos 2 de 2 que evita reunir los pesos en claro en memoria y un grafo ONNX cifrado; la documentación del autor afirma que el esquema bloquea las 14 de 14 pruebas de criptoanálisis realizadas (`8,0000 b/B`). No hay datos de entrenamiento, RLHF ni DPO asociados a este artefacto: los provienen del GPT-2 original. El bundle no incluye claves privadas y la runtime verifica el SHA-256 contra `seal-manifest.json` antes de cargar el modelo.

## Capacidades

- Generación de texto autoregresiva con el estilo y la capacidad de GPT-2 (redacción de continuaciones cortas, completado de texto).
- Completado de prompts cortos y tareas de continuación textual básica.
- Integración con APIs compatibles con OpenAI a través de `seal serve` (`/v1/completions`, `/v1/chat/completions`, `/v1/models`, SSE).
- Integridad verificable de los pesos: comprobación fail-closed del SHA-256 y cabecera firmada `X-Seal-Receipt` en cada respuesta de inferencia.
- Inferencia local en macOS Apple Silicon y Linux x86_64, con pesos cifrados en disco y sin TEE de CPU/GPU.
- Compatibilidad con clientes y servidores habituales: Ollama, Open WebUI, AnythingLLM, LM Studio, Jan, Msty, MLX LM, llama.cpp, vLLM y SGLang (todos mediante el proxy local de `seal serve`).
- No dispone de tool calling, function calling, modo razonamiento, visión, audio ni capacidades de agentes multi-paso: el modelo base es GPT-2.

## Casos de uso

- Protección de la propiedad intelectual en entornos locales: un equipo puede distribuir o ejecutar un modelo sin exponer los pesos en claro en disco; `seal serve` verifica la integridad del paquete y evita la extracción trivial de archivos de pesos.
- Entornos regulados sin TEE: en máquinas macOS o Linux donde no se dispone de enclaves de ejecución confiables, gpt2-seal ofrece una capa criptográfica que dificulta el volcado bulk de pesos en RAM y el análisis del grafo.
- Prototipado local de servidores compatibles con OpenAI: con `seal serve --port 11434` se obtiene un endpoint Ollama o con `--port 8000` un `/v1` utilizable por SDK de OpenAI, útil para validar pipelines de integración sin costo de API externa.
- Aplicaciones de demostración cualitativas del contenedor cifrado: dado su origen en GPT-2, se puede usar en demos de integración con LM Studio, Jan o AnythingLLM para mostrar el flujo de verificación de integridad y la recibida firmada de cada inferencia.
- Test de referencia para evaluar el coste de la capa SEAL: gpt2-seal sirve para medir la penalización de latencia y memoria que introduce el backend ONNX cifrado frente a un despliegue estándar de GPT-2 en la misma máquina.
- Evaluación de cadenas de suministro de paquetes de modelos: la verificación SHA-256 y la ausencia de claves privadas en el bundle permiten montar pruebas de detección de manipulación del artefacto en pipelines de despliegue.
- Aplicaciones de completado de texto muy cortas en local donde no sea crítico el idioma (principalmente inglés) y la calidad de un modelo de 124 M de parámetros sea suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica de calidad numérica publicada en la model card es la similitud coseno de la cuantización Q8 respecto a FP32: `cos >= 0,999`.

## Requisitos de hardware

- Tamaño del artefacto: 284,15 MiB (`model.seal`). Con cuantización Q8 se espera una huella de memoria del orden de unos cientos de MiB para pesos y grafo, aunque el autor no publica una cifra exacta de VRAM.
- Plataformas soportadas: macOS Apple Silicon (ARM64, GCD + NEON) y Linux x86_64.
- Cabe en GPU de consumo: sí, es un modelo de 124 M de parámetros en Q8, de modo que cualquier GPU con unos cientos de MiB libres debería poder alojarlo; la documentación no enumera modelos concretos (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: la runtime `seal-runtime` (ruedas para macOS 13+ ARM64 y Linux manylinux_2_28 x86_64) se instala con `pip` y expone `seal serve`; ese servidor puede conectarse a Ollama, LM Studio, Jan, Msty, MLX LM, llama.cpp, vLLM o SGLang mediante `OLLAMA_HOST` o una base URL compatible con OpenAI. No se ofrece un GGUF ni safetensors directamente.
- Latencia y throughput: no disponibles en la información publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-seal (tamperproofai) | 124 M | 1024 | Sin benchmarks publicados; Q8 con coseno >= 0,999 frente a FP32 | Apache 2.0 | Hugging Face, runtime `seal-runtime` |
| openai-community/gpt2 | 124 M | 1024 | Referencia de GPT-2 | Apache 2.0 | Hugging Face |
| GPT-2 de diálogo o variantes mayores del mismo tamaño | no disponible | 1024 | no disponible | varía según variante | Hugging Face |

La comparación relevante es frente al propio openai-community/gpt2: gpt2-seal no introduce mejoras de calidad (los pesos y la arquitectura son los mismos), sino cifrado de los pesos, cuantización Q8, verificación de integridad y un runtime compatible con APIs locales. Como no se han publicado benchmarks, no es posible comparar numéricamente su calidad de generación con otros modelos de su tamaño. Para otras alternativas de la misma categoría (121-124 M de parámetros), los datos de rendimiento no están disponibles en la documentación consultada.

## Limitaciones y advertencias

- Capacidad intrínseca de GPT-2: el modelo de 124 M de parámetros tiene un contexto de 1024 tokens y una calidad de generación muy limitada para tareas complejas, de razonamiento o de código.
- Riesgo alto de alucinación y de continuaciones incoherentes en prompts largos; no dispone de RLHF, tool calling ni seguimiento de instrucciones.
- Soporte de idiomas no declarado explícitamente; el modelo base está entrenado mayoritariamente en inglés y su rendimiento en español es bajo.
- Licencia Apache 2.0, compatible con uso comercial, pero las condiciones del compilador `seal compile` (necesario para sellar modelos propios) requieren una licencia de Tamper Proof AI independiente.
- La seguridad del enclave depende de la implementación del runtime `seal-runtime` (v0.1.0), que se instala desde URLs de release en GitHub y requiere confianza en el binario distribuido.
- El soporte de hardware se limita a macOS Apple Silicon y Linux x86_64; no se declara soporte para Windows ni GPUs de otros ecosistemas.
- El repositorio tenía 0 descargas y 1 like en la fecha de consulta (creado el 29 de diciembre de 2026), de modo que la madurez y el ecosistema de usuarios son mínimos.
- No se publican datos de latencia, throughput ni huella de VRAM exacta; cualquier estimación de producción debe medirse en el entorno objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tamperproofai/gpt2-seal
- Modelo base: https://huggingface.co/openai-community/gpt2
- Sitio del autor: https://tamperproof.io
- Quickstart y guías de servidor local: https://tamperproof.io/docs/quickstart/
- Referencia del SDK: https://tamperproof.io/docs/reference/sdk/
- Contacto para licencias de Seal: https://tamperproof.io/contact/
- Repositorio `seal-runtime`: https://github.com/tamperproofai/seal-runtime
- Release de `seal-runtime` v0.1.0: https://github.com/tamperproofai/seal-runtime/releases/download/v0.1.0/

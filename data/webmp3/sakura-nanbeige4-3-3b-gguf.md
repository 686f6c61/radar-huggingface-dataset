# webmp3/Sakura-Nanbeige4.3-3B-GGUF

## Resumen

Sakura-Nanbeige4.3-3B-GGUF es una cuantización comunitaria en formato GGUF del modelo Nanbeige4.3-3B, desarrollado originalmente por Nanbeige. El modelo base es un transformer de aproximadamente 4.170 millones de parámetros (4,17B) orientado a conversación, con soporte declarado para inglés y chino. Esta versión, publicada por el usuario webmp3 bajo licencia Apache 2.0, no es una release oficial del autor original, sino una recuantización independiente realizada con matriz de importancia (imatrix) a partir del GGUF BF16 de origen.

La relevancia de esta ficha reside en que permite ejecutar un modelo de casi 4B parámetros en hardware de consumo mediante cuantizaciones de 1,8 a 3,0 GB (Q2_K a Q5_K_M), con métricas de fidelidad medidas frente al fuente BF16 (perplejidad, divergencia KL y coincidencia del token top-1). Es una opción práctica para despliegue local en llama.cpp, Ollama o LM Studio, siempre que la build de llama.cpp soporte la arquitectura `nanbeige`.

No se dispone de información sobre la longitud de contexto, la composición del dataset de entrenamiento ni benchmarks de tareas del modelo base en la documentación proporcionada. Los únicos datos cuantitativos publicados son las métricas de degradación por cuantización que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nanbeige` (transformer, según etiqueta de arquitectura del GGUF) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M (con imatrix) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 9,5 GB |
| Modelo base | Nanbeige/Nanbeige4.3-3B |
| Fuente de cuantizacion | Nanbeige4.3-3B-BF16.gguf (commit `fe50591c889c2beeb957f0bc39a9bec23783846f`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta `nanbeige` que figura en los metadatos del GGUF y de su naturaleza de transformer. No se especifican número de capas, dimensiones ocultas, tipo de atención, ni si emplea técnicas como atención lineal o decodificación especulativa. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: se realizó una recuantización a partir del GGUF BF16 existente (no una conversión directa desde safetensors), usando las herramientas estándar de llama.cpp con una matriz de importancia calculada mediante `llama-imatrix` sobre un texto de calibración fijo de 6144 bytes (inglés, alemán y chino, código y formatos de datos, 24 fragmentos de 128 tokens). La matriz se aplicó con `llama-quantize --imatrix`. El autor advierte que el texto de calibración es corto y que no se reclama mejora de calidad sin benchmark. Se incluyen hashes SHA-256 de cada archivo y del texto de calibración para verificación de procedencia.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los idiomas declarados en la model card.
- Conversación multi-turno (etiqueta `conversational` en los metadatos).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`), lo que permite integrarlo como backend en aplicaciones que usen la API compatible de llama.cpp.
- Ejecución local mediante llama.cpp, llama-server, Ollama y LM Studio.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- No se documenta explícitamente soporte de generación de código o matemáticas, aunque el texto de calibración incluye código.

## Casos de uso

- Chat local en hardware de consumo: con la cuantización Q4_K_M (2,6 GB) el modelo cabe en GPUs con 4-6 GB de VRAM y permite conversaciones en inglés y chino sin conexión a servicios externos.
- Prototipado rápido de asistentes conversacionales: el servidor de llama.cpp expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, lo que permite sustituir un backend en la nube por este modelo local durante el desarrollo.
- Evaluación de cuantizaciones: las métricas de perplejidad, divergencia KL y coincidencia top-1 publicadas permiten estudiar el compromiso entre tamaño y fidelidad al modelo fuente en un caso real de 4B parámetros.
- Despliegue en entornos con recursos limitados: la versión Q2_K (1,8 GB) permite ejecutar el modelo en dispositivos con poca memoria, aceptando la degradación documentada (61,08 % de coincidencia top-1 frente al BF16).
- Aplicaciones bilingües inglés-chino: atención al cliente o asistentes de documentación en ambos idiomas, aprovechando el soporte declarado de `en` y `zh`.
- Integración en pipelines de CI o scripts de línea de comandos: `llama-cli` permite invocar el modelo de forma no interactiva para tareas de generación por lotes.
- Base para ajuste fino o experimentación: al ser Apache 2.0 y estar disponible en GGUF, sirve como punto de partida para pruebas de inferencia local antes de invertir en versiones mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización frente al fuente BF16, medidas con `llama-perplexity` sobre *Pride and Prejudice* (inglés) y *Hongloumeng* (chino), 4 ventanas de 512 tokens. La perplejidad del BF16 fuente en ese texto es 35,390.

| Cuantizacion | Perplejidad | Ratio frente al fuente | Divergencia KL media | Coincidencia top-1 |
|---|---:|---:|---:|---:|
| Q2_K | 36,982 | 1,0450 ± 0,0522 | 0,77608 | 61,08 % |
| Q3_K_M | 32,921 | 0,9302 ± 0,0320 | 0,32555 | 70,78 % |
| Q4_K_M | 34,776 | 0,9827 ± 0,0223 | 0,13024 | 82,35 % |
| Q5_K_M | 36,442 | 1,0297 ± 0,0152 | 0,06091 | 86,57 % |

El propio autor advierte que estos números describen únicamente la concordancia con el fuente en ese texto y no son benchmarks de tareas ni dicen nada sobre otros idiomas o tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,2 GB para Q2_K, 2,4-2,6 GB para Q3_K_M, 2,8-3,0 GB para Q4_K_M y 3,2-3,5 GB para Q5_K_M, sumando el tamaño del archivo y el overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q2_K/Q3_K_M; 6 GB o más para Q4_K_M/Q5_K_M con contexto moderado. GPUs de datacenter como A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070 o superiores; también en equipos con 8 GB de RAM unificada en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/webmp3/Sakura-Nanbeige4.3-3B-GGUF:Q4_K_M`), LM Studio. Es necesario que la build incluya soporte para la arquitectura `nanbeige`; el autor indica que no ha probado Ollama ni LM Studio.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Nanbeige4.3-3B ni de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, se indica la relación con el modelo del que deriva:

| Modelo | Parametros | Formato | Licencia | Relacion |
|---|---:|---|---|---|
| Nanbeige/Nanbeige4.3-3B | 4,17B | safetensors/BF16 | Apache 2.0 | Modelo base original |
| Nanbeige/Nanbeige4.3-3B-GGUF | 4,17B | GGUF BF16 | Apache 2.0 | GGUF oficial del que se parte |
| webmp3/Sakura-Nanbeige4.3-3B-GGUF | 4,17B | GGUF Q2_K a Q5_K_M | Apache 2.0 | Recuantización comunitaria con imatrix |

Comparativa con otros modelos de ~4B (Qwen, Llama, Phi, Gemma): no disponible en la información proporcionada.

## Limitaciones y advertencias

- No es una release oficial: es una cuantización comunitaria independiente; los autores originales conservan la licencia y atribución, pero no avalan esta versión.
- Solo se declaran los idiomas inglés y chino; el rendimiento en castellano no está documentado y no debería asumirse.
- La longitud de contexto no está especificada; el ejemplo de servidor usa `-c 8192`, pero no se confirma que sea el máximo soportado.
- Riesgo de alucinación: no cuantificado en la información disponible; como en cualquier modelo de lenguaje, debe validarse la salida en producción.
- Sesgos conocidos: no documentados.
- La cuantización Q2_K muestra una degradación notable (61,08 % de coincidencia top-1 y KL de 0,776); para uso en producción se recomienda Q4_K_M o Q5_K_M.
- El texto de calibración de la imatrix es corto (6144 bytes) y el autor no reclama mejora de calidad sin benchmark.
- Requiere una build de llama.cpp que soporte la arquitectura `nanbeige`; versiones antiguas o herramientas no actualizadas pueden fallar al cargar el modelo.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución y los avisos de licencia del modelo original.
- No se han publicado benchmarks de tareas, por lo que no hay evidencia pública de rendimiento en razonamiento, código o matemáticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficial del que se parte: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Model card del commit de origen: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF/blob/fe50591c889c2beeb957f0bc39a9bec23783846f/README.md
- llama.cpp: https://github.com/ggml-org/llama.cpp

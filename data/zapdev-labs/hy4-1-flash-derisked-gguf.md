# Zapdev-Labs/Hy4.1-flash-DERISKED-GGUF

## Resumen

Hy4.1-flash-DERISKED-GGUF es una cuantización en formato GGUF (IQ4_XS con matriz de calibración imatrix) del modelo Blackfrost-Research/Hy4.1-flash-DERISKED, una variante "derisked" del modelo Hy4.1-flash de la familia Hunyuan. La publicación corre a cargo de Zapdev-Labs y está orientada a su ejecución en llama.cpp, incluyendo el proyector de visión en F16 para tareas image-text-to-text.

El modelo cuenta con unos 218.938 millones de parámetros totales según los metadatos del Hub, con arquitectura MoE de 42 capas, 512 expertos enrutados por capa y 16 seleccionados por token, además de 4 tablas Engram. Los idiomas declarados son inglés y chino. La licencia es la Tencent HY License, por lo que no es una licencia open source convencional y su uso comercial requiere revisar los términos.

Su relevancia ahora radica en que permite desplegar localmente un modelo MoE multimodal de gran tamaño con visión y razonamiento en llama.cpp, con una cuantización que reduce el peso a 123,11 GB (114,66 GiB) frente al BF16 de referencia, manteniendo una perplejidad en WikiText-2 muy cercana (26,4039 frente a 26,6732).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tablas Engram (42 capas, 512 expertos enrutados por capa, 16 por token, 4 tablas Engram) |
| Parametros totales | 218.938.353.741 (según metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la ejempplo de uso arranca llama-server con -c 16384) |
| Tipos de cuantizacion | IQ4_XS (texto, 4 shards) y F16 para el proyector de visión (mmproj) |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | GGUF (llama.cpp) |
| Pipeline | image-text-to-text |
| Tamaño del repo | 124,1 GB |
| Build de llama.cpp | a08d6ab (requiere soporte hy_v4_flash) |
| Matriz imatrix | bartowski/Hy4.1-flash-GGUF (SHA-256 f25a6844…a13b77) |
| Modelo base | Blackfrost-Research/Hy4.1-flash-DERISKED |

## Arquitectura y entrenamiento

La model card describe una arquitectura MoE de 42 capas con 512 expertos enrutados por capa, de los cuales se activan 16 por token, complementada con 4 tablas Engram. El checkpoint base de Blackfrost Research se denomina "Curvature-Weighted DWM" y fue convertido a GGUF por Zapdev Labs con una build concreta de llama.cpp (a08d6ab). La cuantización emplea la matriz de calibración imatrix de bartowski para Hy4.1-flash, no una calibración propia sobre el modelo modificado.

Durante la conversión se conservaron los 1.380 tensores de texto con sus nombres y formas originales, y se respetaron 777 asignaciones explícitas de precisión, incluyendo embeddings de entrada/salida en Q8_0, pesos Engram en Q4_0 y el mezclador de salida en F32. El mapa de precisión amplía el layout de bartowski con `output_hc_fn.weight`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento configurable mediante `reasoning_effort` (`high` o `no_think` en `chat_template_kwargs`).
- Capacidad de visión (image-text-to-text) mediante el proyector F16 `mmproj-Hy4.1-flash-DERISKED-f16.gguf` de 971,9 MB y 441 tensores; en las pruebas del autor leyó el texto "Zapdev Labs" de un banner e identificó un círculo rojo sobre fondo azul.
- Soporte de tool calling / function calling a través del campo `tools` compatible con OpenAI; en las pruebas se ejecutó una llamada `get_stock_price` con el ticker `NVDA`.
- Conversación multi-turno con recuperación de contexto: recordó "GLACIER-409" en una prueba de multi-turno y recuperó "ZEBRA-914" en un prompt de 8.298 tokens.
- Generación de código: en las pruebas se generó una función `is_prime` en Python, verificada con una comprobación de patrón de sintaxis (no ejecución real).
- Aritmética y matemáticas básicas: en la prueba en vivo se respondieron "391" (probablemente 17×23) y "105" (tiempo transcurrido).
- Idiomas: inglés y chino según los metadatos.

## Casos de uso

- Asistente multimodal local para análisis de documentos e imágenes: combinando el modelo de texto IQ4_XS con el proyector F16 se pueden procesar capturas, diagramas y banners extrayendo texto OCR, útil en entornos con requisitos de privacidad donde no se pueden usar servicios en la nube.
- Atención al cliente automatizada en inglés o chino: el soporte multi-turno y la memoria de contexto verificada (retener identificadores como "GLACIER-409") permiten gestionar conversaciones con estado sin salir del servidor local.
- Razonamiento de recuperación de información en documentos extensos: la ventana de contexto arrancada en 16.384 tokens en llama-server y la prueba de "needle" en 8.298 tokens lo hacen adecuado para preguntas sobre manuales técnicos o contratos.
- Generación de código asistida en pipelines de desarrollo: el soporte de tool calling con el campo `tools` compatible con OpenAI permite integrarlo en orquestaciones que invocan herramientas externas (APIs, bases de datos) desde el propio modelo.
- Automatización de tareas con llamadas a funciones: útil para agentes que consultan precios de acciones, bases de datos internas u otras APIs representadas como herramientas en formato OpenAI.
- Evaluación de cuantizaciones y despliegue en infraestructura propia: el paquete incluye el mapa de precisión, el layout IQ4_XS y las sumas SHA-256, lo que facilita auditar la reproducibilidad de la conversión y comparar calidad frente a BF16 en tareas internas.
- Prototipado de asistentes de visión en llama.cpp: al ser una cuantización GGUF con servidor OpenAI-compatible, sirve para validar integraciones `llama-server`/`llama-mtmd-cli` en flujos experimentales antes de pasar a soluciones de mayor rendimiento.

## Benchmarks y rendimiento

| Modelo / Medicion | Resultado | Cambio relativo |
|---|---|---|
| BF16 de referencia — WikiText-2 PPL | 26,6732 ± 2,60373 | línea base |
| IQ4_XS — WikiText-2 PPL | 26,4039 ± 2,54469 | -1,01% |

Ambas ejecuciones usaron el primer lote de 8 fragmentos completos de 512 tokens del test de WikiText-2 raw, batch 4096, en una VM CPU Beam; la métrica de `llama-perplexity` puntúa solo la segunda mitad de cada fragmento y la diferencia es descriptiva, no un test de significancia.

Comprobaciones en vivo del autor:
- Aritmética y tiempo transcurrido: respuestas "391" y "105".
- Código: generación de `is_prime` en Python aprobada por comprobación de patrón de sintaxis (no de ejecución).
- Tool calling: `get_stock_price` con ticker `NVDA`.
- Memoria multi-turno: "GLACIER-409".
- Recuperación tipo needle: "ZEBRA-914" en un prompt de 8.298 tokens.
- Visión: lectura de "Zapdev Labs" en el banner y detección de un círculo rojo sobre fondo azul.
- Decodificación en CPU (AMD Ryzen 9 9950X, 32 vCPU, 64 GiB RAM, un slot de servidor): mediana de 2,59 tok/s en 8 peticiones. El autor advierte que son tiempos de humo, no estimaciones de rendimiento en GPU.

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/RAM para pesos: 123,11 GB (114,66 GiB) para los 4 shards IQ4_XS; el proyector de visión F16 añade 971,9 MB. Para un setup completamente residente el autor aconseja presupuestar más de 114,7 GiB solo en pesos, más la caché KV, buffers de cómputo, sistema operativo y visión opcional.
- Despliegue en disco con mmap: es posible con menos RAM, pero puede ser mucho más lento.
- GPU recomendadas: no se publican datos de rendimiento en GPU en la información disponible. Por el tamaño de pesos (~115 GiB), se necesitan configuraciones multi-GPU (por ejemplo, varios A100/H100) o servidores con memoria suficiente; no cabe en una RTX 4090 ni en consumer GPU convencionales.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-mtmd-cli`) con soporte `hy_v4_flash` de la build `a08d6ab`. El proyecto no aporta configuración para vLLM, TGI ni Ollama en la información disponible.
- Parámetros de ejemplo: `--jinja -np 1 -c 16384 --temp 0.9 --top-p 1.0 --top-k 0`; se puede pasar `chat_template_kwargs` con `reasoning_effort` (`high` o `no_think`).
- Latencia y throughput: solo se reporta una mediana de 2,59 tok/s en CPU-only (Ryzen 9 9950X, 32 vCPU, 64 GiB RAM), que es un smoke test, no un dato de producción ni de GPU.

## Comparativa con modelos similares

| Modelo | Tamaño / cuantización | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-DERISKED-GGUF (Zapdev-Labs) | 218.938M parámetros totales, MoE 42 capas × 512 expertos, 16/token, 4 Engram; IQ4_XS 123,11 GB | no disponible | WikiText-2 PPL 26,4039 | Tencent HY License (other) | GGUF en Hugging Face, llama.cpp |
| Blackfrost-Research/Hy4.1-flash-DERISKED | pesos no cuantizados del base | no disponible | referencia BF16 PPL 26,6732 | Tencent HY License | Hugging Face |
| bartowski/Hy4.1-flash-GGUF | GGUF de Hy4.1-flash estándar con imatrix | no disponible | no disponible en la información consultada | Tencent HY License (probable, no confirmado) | Hugging Face |

No se identifican en la información disponible otras alternativas directas comparables de la misma categoría (MoE multimodal de ~200B con Engram); se omite comparación con modelos como DeepSeek o Qwen porque no hay datos en la ficha de origen.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia es la Tencent HY License 1.0 ("license: other"). Revisar el archivo LICENSE antes de cualquier uso comercial; los términos no son open source.
- Calibración heredada: la cuantización usa la matriz imatrix de bartowski/Hy4.1-flash-GGUF, no una calibración sobre el modelo DERISKED modificado. Esto puede afectar ligeramente la calidad en dominios no cubiertos por esa matriz.
- Idiomas limitados: solo se declaran inglés y chino; no hay soporte declarado para castellano ni otros idiomas, con riesgo de baja calidad fuera de esos idiomas.
- Riesgo de alucinación: como modelo de razonamiento con modo `high`, las respuestas pueden incluir cadenas de razonamiento extensas; la model card no aporta tasas de alucinación medidas.
- Contexto: no se especifica la longitud máxima de contexto, aunque el ejemplo usa `-c 16384`; las pruebas de needle solo cubren 8.298 tokens.
- Rendimiento en CPU: los 2,59 tok/s medidos en CPU indican inviabilidad práctica para producción en hardware sin GPU; se requiere infraestructura con memoria suficiente para >114,7 GiB.
- Pruebas de humo, no benchmarks: la generación de `is_prime` solo pasó una comprobación de patrón de sintaxis y no se ejecutó; los datos de rendimiento no son comparables con benchmarks estándar (MMLU, HumanEval, GSM8K).
- Requiere build específica de llama.cpp (`a08d6ab` o con soporte `hy_v4_flash`), lo que limita la portabilidad a versiones antiguas o forks.
- Los metadatos de "parametros activos" no están disponibles, lo que dificulta estimar el coste real de cómputo por token.
- Repo grande (124,1 GB): descarga costosa y verificación mediante SHA256SUMS necesaria antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/Zapdev-Labs/Hy4.1-flash-DERISKED-GGUF
- Modelo base: https://huggingface.co/Blackfrost-Research/Hy4.1-flash-DERISKED
- Matriz imatrix de bartowski: https://huggingface.co/bartowski/Hy4.1-flash-GGUF/blob/4f4b40828727616c0a47fd9d5ae2ab2e5484c03b/Hy4.1-flash-imatrix.gguf
- Layouts de bartowski: https://huggingface.co/bartowski/Hy4.1-flash-GGUF/tree/main/layouts
- llama.cpp (build a08d6ab): https://github.com/ggml-org/llama.cpp/tree/a08d6ab729313aececdd998b2c803edce9600b87
- Dataset WikiText-2 raw: https://huggingface.co/datasets/ggml-org/ci/blob/main/wikitext-2-raw-v1.zip
- Licencia (dentro del repo): https://huggingface.co/Zapdev-Labs/Hy4.1-flash-DERISKED-GGUF/blob/main/LICENSE
- Evidencias de benchmarks: https://huggingface.co/Zapdev-Labs/Hy4.1-flash-DERISKED-GGUF/blob/main/evidence/gguf_ladder_verified_summary.json
- Registro de respuestas y tiempos: https://huggingface.co/Zapdev-Labs/Hy4.1-flash-DERISKED-GGUF/blob/main/evidence/smoke.json
- Auditoría de tensores: https://huggingface.co/Zapdev-Labs/Hy4.1-flash-DERISKED-GGUF/blob/main/evidence/tensor_audit.json
- Mapa de precisión IQ4_XS: https://huggingface.co/Zapdev-Labs/Hy4.1-flash-DERISKED-GGUF/blob/main/evidence/layout_IQ4_XS.txt
- Sumas de verificación: https://huggingface.co/Zapdev-Labs/Hy4.1-flash-DERISKED-GGUF/blob/main/SHA256SUMS
- Plantilla de chat: https://huggingface.co/Zapdev-Labs/Hy4.1-flash-DERISKED-GGUF/blob/main/chat_template.jinja

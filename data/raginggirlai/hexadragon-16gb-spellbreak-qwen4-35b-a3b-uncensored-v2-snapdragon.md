# RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon

## Resumen

HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon es una cuantización GGUF del modelo Spellbreak-Qwen4-35B-A3B-uncensored-v2, publicada por RagingGirlAI, pensada para ejecutar un modelo MoE de gran tamaño en equipos con 16 GB de memoria, específicamente ordenadores con Qualcomm Snapdragon X y Linux arm64, aunque los ficheros son GGUF estándar compatibles con llama.cpp (build b13489 o superior).

El modelo base es una variante "abliterated" y sin censura de Qwen4-35B-A3B, con arquitectura MoE (35B parámetros totales, 3B activos según la nomenclatura) y capacidades de imagen-texto (pipeline image-text-to-text, con un proyector de visión incluido en el repositorio). La cuantización se realizó con una receta obtenida mediante "recursive self-improvement" (RSI), cuyo resultado es el build RSI16-486.

Su relevancia radica en que propone una vía práctica para ejecutar un modelo de esta escala en hardware de consumo con 16 GB de RAM, combinando llama.cpp con una tabla n-gram de 11,5 GB que permanece en SSD (`--lazy-mode on`) y un motor propio (HexaDragon) que aprovecha CPU y NPU del Snapdragon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos), tipo Transformer; datos concretos de capas y expertos: no disponibles |
| Parámetros totales | 55.518.065.792 (metadatos del Hub); el nombre del modelo indica 35B totales / 3B activos |
| Parámetros activos | 3B (según nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo con `-c 32768`; contexto máximo nativo: no disponible) |
| Tipos de cuantización | IQ2_S (cuantización principal), Q8_0 (proyector de visión), 2.0 bits (modelo draft) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (sharded, 2 ficheros), fichero `.hd16` para modelo draft, `mmproj` GGUF para visión |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: un transformer con mezcla de expertos donde, de los 35B parámetros totales, aproximadamente 3B están activos por token (según la nomenclatura del nombre). Los metadatos del Hub reportan 55.518.065.792 parámetros en los pesos completos, un dato inconsistente con la nomenclatura y cuyo motivo exacto no está documentado. El modelo base es una versión "abliterated" (sin mecanismos de rechazo) y uncensored de Qwen4, publicada por spellbreak.

RagingGirlAI realizó únicamente la compresión, usando una receta generada por un agente de IA en un proceso de mejora recursiva (RSI) aplicado previamente al modelo Hermano HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon (build RSI16-486). Para este modelo concreto no hubo RSI propio, solo la aplicación de esa receta, con verificación breve; las mediciones completas se realizaron sobre Chiseled. El repositorio incluye un proyector de visión `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (0,6 GB) para habilitar entrada de imágenes, y un modelo draft de 0,2 GB que permite decodificación especulativa en el motor propio HexaDragon.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y respuesta multi-turno con contexto configurable hasta 32.768 tokens.
- Entrada de imágenes (pipeline image-text-to-text) mediante proyector de visión Q8_0.
- Modelo "abliterated" y uncensored: no aplica rechazo ni salvaguardas, genera contenido sin filtros de seguridad.
- Decodificación especulativa mediante modelo draft (`mtp-...hd16`) en el motor HexaDragon.
- Ejecución en dispositivo ("on-device") sobre Qualcomm Snapdragon X con Linux arm64, usando CPU y NPU simultáneamente en el motor propio.
- Compatibilidad con llama.cpp estándar (build b13489 o superior) para CPU/GPU convencionales.
- Tool calling, function calling y capacidades de agente: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátiles Snapdragon X con 16 GB: el modelo se ejecuta con llama-server y modo `--lazy-mode on`, manteniendo la tabla n-gram (11,5 GB) en SSD y aproximadamente 3,1 GB de RAM fija, lo que permite tener un asistente sin conexión con un modelo MoE de escala 35B.
- Análisis de imágenes en el dispositivo: el proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (0,6 GB) habilita entrada image-text-to-text para tareas como descripción de capturas, extracción de texto de documentos fotografiados o preguntas sobre imágenes, todo local.
- Prototipado de aplicaciones de visión en Linux arm64: desarrolladores que necesiten evaluar modelos multimodal en quipos ARM sin GPU dedicada pueden integrar el GGUF con llama.cpp b13489+ y el proyector Q8_0.
- Evaluación de técnicas de cuantización extrema: el repositorio combina IQ2_S, tabla n-gram externa en SSD y decodificación especulativa, lo que lo convierte en una referencia práctica para investigar la frontera de modelos de 35B en 16 GB de memoria.
- Generación de texto sin restricciones para investigación en seguridad: por su condición abliterated/uncensored, es útil para estudiar comportamiento de modelos sin salvaguardas, siempre en entornos de investigación controlados.
- Uso como motor de chat local en entornos air-gapped: al ser ficheros GGUF compatibles con llama.cpp, puede desplegarse en máquinas sin acceso a Internet ni APIs externas, útil en instalaciones con requisitos de privacidad estrictos.
- Base para portar el motor HexaDragon a Windows: el repositorio busca colaboradores para portar el motor (Rust) al sistema de Microsoft, por lo que sirve como banco de pruebas para desarrollo de inferencia con NPU Snapdragon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica mediciones de memoria: 3,1 GB de RAM fija bajo Linux, 11,6 GB del fichero principal y 11,5 GB de tabla n-gram que permanece en SSD.

## Requisitos de hardware

- VRAM/RAM para inferencia: diseño objetivo 16 GB de memoria (3,1 GB de RAM fija + 11,6 GB del fichero principal residentes en RAM, resto desde SSD con `--lazy-mode on`).
- Hardware recomendado: ordenadores Qualcomm Snapdragon X con 16 GB de RAM y Linux arm64 (probado bajo Omarchy Linux). Para 32 GB de memoria, el autor recomienda la variante HexaDragon-32GB.
- GPU dedicada: no disponible; el diseño usa CPU y NPU del Snapdragon a través del motor HexaDragon. Compatibilidad con CUDA/ROCm vía llama.cpp no está documentada.
- Opciones de despliegue: llama.cpp (`llama-server`) versión b13489 o superior; motor propio HexaDragon (`engine-omarchy-v2` para GGUF, `engine-omarchy-v1` con formato propio). `engine-windows` está vacío. No se mencionan Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card menciona que el modelo draft acelera la escritura mediante predicción de siguientes tokens, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon | 35B totales / 3B activos (55,5B según metadatos) | 32.768 (configurado) | Apache 2.0 | GGUF + motor HexaDragon para Snapdragon X Linux |
| Spellbreak/Qwen4-35B-A3B-uncensored (base) | 35B totales / 3B activos | no disponible | no disponible | Pesos originales del modelo base |
| HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon | Mismo modelo base | no disponible | Apache 2.0 | Variante para 32 GB de memoria, mismo autor |
| HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon | Mismo modelo base (Chiseled) | no disponible | no disponible | Variante hermana cuyas mediciones completas se aplicaron por receta RSI |

Rendimiento comparativo: no disponible.

## Limitaciones y advertencias

- Modelo uncensored y abliterated: no tiene salvaguardas; las respuestas pueden ser erróneas, ofensivas o dañinas, según advierte el propio autor.
- Solo soporta inglés de forma declarada; el rendimiento en castellano no está documentado.
- La cuantización IQ2_S es muy agresiva: la pérdida de calidad frente al modelo base no está cuantificada para este modelo (solo se midió completamente Chiseled), por lo que conviene validar la calidad en cada caso de uso.
- Discrepancia de parámetros: los metadatos del Hub indican 55,5B parámetros mientras que el nombre y la model card señalan 35B/3B; el motivo no se explica.
- Rendimiento dependiente del almacenamiento: la tabla n-gram de 11,5 GB debe permanecer en SSD; si se fuerza a RAM el requisito de memoria aumenta y puede superarse el objetivo de 16 GB.
- Compatibilidad de llama.cpp limitada a la versión b13489 o superior; versiones anteriores pueden no soportar el formato.
- El motor propio solo está disponible para Linux arm64 (probado en Omarchy); la carpeta `engine-windows` está vacía y no hay port oficial.
- `inference: false` en los metadatos del Hub: no está soportada la inferencia gestionada en la plataforma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe consultar el fichero NOTICE para los créditos y las condiciones heredadas del modelo base, cuya licencia no aparece detallada en la información disponible.
- El proceso RSI de la receta no se aplicó específicamente a este modelo, solo se reutilizó del build `RSI16-486` de Chiseled, con verificación breve: puede haber diferencias de comportamiento no detectadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon
- Modelo base: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Modelo hermano para 32 GB: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon
- Modelo Chiseled: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/blob/main/LICENSE
- Créditos (NOTICE): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/blob/main/NOTICE
- Motor HexaDragon v2: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/tree/main/engine-omarchy-v2
- Motor HexaDragon v1: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/tree/main/engine-omarchy-v1
- Carpeta del motor para Windows: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/tree/main/engine-windows
- Tablón de discusión: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/discussions
- Distribución Omarchy Linux: https://omarchy.org

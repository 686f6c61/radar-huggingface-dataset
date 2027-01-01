# RadixArk/MAGI-2-INT4

## Resumen

MAGI-2-INT4 es una versión cuantizada a INT4 mediante GPTQ del modelo MAGI-2 de Sand AI, un modelo de generación conjunta de vídeo y audio a partir de texto (text-to-video y audio-generation). El repositorio está publicado por RadixArk como modificación no oficial destinada a evaluación privada, y se basa en el checkpoint público `sand-ai/MAGI-2`. Su arquitectura es de tipo mixture-of-experts (MoE): la variante V1 mantiene un transformer Base de 482.000 millones de parámetros con los expertos MoE comprimidos a 4 bits.

La cuantización reduce el checkpoint del transformer a aproximadamente 291 GB (271 GiB), distribuidos en 41 shards safetensors. Según la model card, con el prefetch de expertos de SGLang es posible generar un clip de 5 segundos a 720p con audio en una única GPU RTX 5090 (32 GB) o RTX PRO 6000 Blackwell (96 GB), y también mediante streaming de pesos INT4 desde un SSD NVMe local.

Es relevante porque demuestra la viabilidad práctica de ejecutar un modelo de generación de vídeo y audio de escala masiva en hardware de consumo o de estación de trabajo mediante cuantización agresiva combinada con carga selectiva de expertos. La licencia MAGI Model Community License v1.0 restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE); expertos cuantizados a INT4 mediante GPTQ |
| Parámetros totales | 482.000 millones (transformer Base de la versión V1) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 (GPTQ), con expertos empaquetados en grupos asimétricos de 64 con escalas y puntos cero; los expertos se desempaquetan a BF16 para el cálculo |
| Idiomas soportados | no disponible (la model card incluye ejemplos de prompt en inglés y chino, sin listado oficial de idiomas) |
| Licencia | MAGI Model Community License Agreement v1.0 (solo uso no comercial) |
| Formato de pesos | safetensors (41 shards: 36 de expertos `experts-02` a `experts-37` y 5 densos `dense-0` a `dense-4`) |

## Arquitectura y entrenamiento

MAGI-2-INT4 es una cuantización del modelo base `sand-ai/MAGI-2`. La variante V1 contiene el transformer Base de 482.000 millones de parámetros con los expertos MoE cuantizados mediante GPTQ a INT4: los pesos de experto se almacenan empaquetados con grupos asimétricos de 64, escalas y puntos cero, y se desempaquetan a BF16 en tiempo de ejecución. Los tensores restantes se reempaquetaron en cinco ficheros densos sin modificar sus valores.

La calibración de GPTQ se realizó con ocho ejemplos de texto a audio-vídeo; no se emplearon entradas de imagen ni de referencia para la calibración de V1. La conversión usó el conversor de SGLang en la revisión `98ad4dc96a`, con revisión upstream `3cd23d8bcd29870370a6c2a0c722c712ff446507` (ya no resoluble públicamente). No se han publicado datos sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO) en la información disponible.

El modelo es multimodal en salida: genera vídeo y audio estéreo de forma conjunta. La model card cita componentes auxiliares en el checkpoint (`text_encoder/`, `vae/`, `ear_vae/`, `turbo_vae/` y `audio_latent_stats.safetensors`, este último descargado por separado del repositorio original). El pipeline admite pasos de denoising configurables (los ejemplos usan 16 pasos), FlashAttention y la opción Cache-DiT.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución 1280 × 720, 25 fps y 126 frames (5 segundos) en los ejemplos publicados.
- Generación conjunta de audio estéreo sincronizado con el vídeo, incluyendo diálogo hablado y sonido ambiente.
- Prompting multilingüe: la model card demuestra prompts en inglés y en chino.
- Control mediante semilla (seed) para reproducibilidad.
- Ejecución en una sola GPU mediante SGLang con prefetch de expertos por capas (`--layerwise-prefetch-size experts=1`).
- Streaming de pesos INT4 de expertos desde SSD NVMe local mediante SGLang.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión de entrada ni modo thinking.

## Casos de uso

- Evaluación privada de modelos de vídeo generativo: investigadores y equipos pueden probar un modelo de escala 482B en una única GPU con cuantización INT4 para comparar calidad frente al checkpoint BF16.
- Generación de clips cortos con diálogo sincronizado: el modelo produce vídeo de 720p con audio estéreo y voz hablada, adecuado para prototipos de escenas con personajes que hablan.
- Investigación en eficiencia de inferencia: sirve como banco de pruebas para técnicas de prefetch de expertos, streaming desde NVMe y cuantización GPTQ en modelos MoE de gran tamaño.
- Producción de material audiovisual de bajo coste en entornos académicos o sin ánimo de lucro, aprovechando la licencia no comercial.
- Pruebas de prompts multilingües (inglés y chino) para evaluar la coherencia entre texto, vídeo y sonido generados.
- Exploración de pipelines de difusión con SGLang: los ejemplos y comandos de la model card permiten validar integraciones con el loader GPTQ INT4 para Hopper (SM90) y RTX Blackwell (SM120).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta mediciones de VRAM máxima en generación de un clip de 5 segundos a 720p con 126 frames y 16 pasos de denoising:

| GPU única | VRAM máxima |
|---|---:|
| RTX 5090 (32 GB) | 28,45 GiB |
| RTX PRO 6000 Blackwell (96 GB) | 69,51 GiB |

## Requisitos de hardware

- VRAM para inferencia en una sola GPU con prefetch de expertos de SGLang: 28,45 GiB en RTX 5090 y 69,51 GiB en RTX PRO 6000 Blackwell para un clip de 5 segundos a 720p.
- Checkpoint en disco: aproximadamente 291 GB (271 GiB) para los 41 shards del transformer; el streaming desde NVMe requiere almacenar el checkpoint Base de 271 GiB y los componentes auxiliares en SSD.
- GPUs recomendadas: RTX 5090 (32 GB), RTX PRO 6000 Blackwell (96 GB) y H200; los ejemplos de la model card se generaron con cuatro H200.
- Compatibilidad de cálculo: el loader GPTQ INT4 de SGLang (PR #62561) soporta NVIDIA Hopper (SM90) y RTX Blackwell (SM120), desempaquetando expertos a BF16 para el cálculo.
- Opciones de despliegue: SGLang (único runtime documentado), con `--quality high --tp-size 1` y `--ulysses-degree` igual al número de GPUs. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte de que, si la RAM del host no puede cachear los pesos, las lecturas repetidas desde NVMe pueden ralentizar la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Ejecución en una GPU | Licencia |
|---|---|---|---|---|
| MAGI-2-INT4 (RadixArk) | 482B (transformer Base) | INT4 GPTQ | Sí, RTX 5090 (32 GB) con prefetch de expertos | MAGI Model Community License v1.0 (no comercial) |
| sand-ai/MAGI-2 | 482B (transformer Base) | BF16 (original) | No disponible en la información | No disponible en la información |
| Otros modelos de generación de vídeo y audio | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos de generación de vídeo con audio en la información proporcionada, por lo que no es posible establecer comparativas de rendimiento.

## Limitaciones y advertencias

- Licencia no comercial: la MAGI Model Community License Agreement v1.0 prohíbe el uso comercial, incluida la evaluación interna y el I+D por o para organizaciones con ánimo de lucro, el uso comercial de las salidas y la inferencia alojada para terceros aunque sea gratuita. El uso comercial requiere una licencia escrita separada de Sand AI (opensource@sand.ai).
- Desarrollo de modelos: usar el modelo o sus salidas para desarrollar o mejorar otros modelos de IA requiere autorización escrita previa y específica, salvo derivados no comerciales basados en los pesos o parámetros de MAGI-2.
- Redistribución: exige conservar licencia, copyright y aviso, identificar modificaciones y asegurar que los destinatarios cumplen las restricciones.
- Versión no oficial: se trata de una modificación no oficial para evaluación privada; la atribución al modelo original no implica respaldo de Sand AI.
- Reproducibilidad de la conversión: la revisión upstream usada en la conversión (`3cd23d8bcd29870370a6c2a0c722c712ff446507`) ya no es resoluble públicamente; la model card indica que los tamaños y SHA-256 de los 41 shards coinciden con la release pública de MAGI-2.
- Calibración limitada: la calibración GPTQ de V1 usó solo ocho ejemplos de texto a audio-vídeo, sin entradas de imagen ni de referencia, lo que puede afectar a la fidelidad en dominios fuera de la distribución de calibración.
- Rendimiento en disco: sin cacheo de pesos en RAM del host, las lecturas repetidas desde NVMe pueden degradar la velocidad de generación.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; no debe asumirse fidelidad literal de texto, voz o sonido en producciones.
- Idiomas: no hay listado oficial de idiomas soportados; solo se demuestran prompts en inglés y chino.

## Enlaces

- [Modelo en Hugging Face: RadixArk/MAGI-2-INT4](https://huggingface.co/RadixArk/MAGI-2-INT4)
- [Modelo base: sand-ai/MAGI-2](https://huggingface.co/sand-ai/MAGI-2)
- [Licencia MAGI Model Community License Agreement v1.0](https://huggingface.co/RadixArk/MAGI-2-INT4/blob/main/LICENSE)
- [NOTICE](https://huggingface.co/RadixArk/MAGI-2-INT4/blob/main/NOTICE)
- [Metadatos de calibración](https://huggingface.co/RadixArk/MAGI-2-INT4/blob/main/v1/calibration.json)
- [SGLang MAGI-2 Cookbook](https://docs.sglang.io/cookbook/diffusion/SandAI/MAGI-2)
- [SGLang PR #62561 (loader GPTQ INT4)](https://github.com/sgl-project/sglang/pull/62561)
- [SGLang PR #62942 (prefetch de expertos)](https://github.com/sgl-project/sglang/pull/62942)
- [Release público de MAGI-2 (revisión de referencia)](https://huggingface.co/sand-ai/MAGI-2/tree/43a3c128df8df62625dde2742306ce401c3cef34)
- Contacto para licencias comerciales: opensource@sand.ai

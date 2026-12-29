# RadixArk/MAGI-2-INT4

## Resumen

MAGI-2-INT4 es una cuantización no oficial en GPTQ INT4 de MAGI-2, el modelo base de generación de vídeo y audio de Sand AI (repositorio original: `sand-ai/MAGI-2`). La modificación, publicada por RadixArk el 28 de diciembre de 2026, convierte el transformer Base de 482 000 millones de parámetros a pesos expertos en INT4 empaquetado, reduciendo el almacenamiento del componente principal a 41 shards que ocupan aproximadamente 291 GB (271 GiB). El modelo resuelve el problema de la inferencia de un MoE de vídeo-audio de gran escala en hardware de centro de datos con memoria limitada, manteniendo el pipeline de texto-a-vídeo con audio estéreo.

La pieza clave es que los expertos MoE se cuantizan a INT4 con grupos asimétricos de 64, escalas y puntos cero, mientras que el resto de tensores se reempaquetan sin modificar sus valores. Durante la ejecución, el cargador de SGLang desempaqueta los expertos a BF16 para el cálculo, de modo que la ganancia está en el ancho de banda de memoria y en el tamaño del checkpoint, no en la precisión numérica de la capa. Su relevancia es limitada: se trata de una modificación privada para evaluación, con cero descargas y cero likes en el momento de la consulta, y bajo una licencia comunitaria que restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión con mezcla de expertos (MoE); pipeline texto-a-vídeo con audio |
| Parametros totales | 482 000 millones (transformer Base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ INT4 para expertos MoE; tensores densos reempaquetados sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (solo uso no comercial) |
| Formato de pesos | safetensors (41 shards + índice) |

## Arquitectura y entrenamiento

El componente principal es el transformer Base de 482 000 millones de parámetros de MAGI-2, con expertos organizados en una arquitectura MoE. En esta modificación, los expertos de los shards `experts-02.safetensors` a `experts-37.safetensors` se almacenan como pesos INT4 empaquetados con grupos asimétricos de 64, escalas y puntos cero, mientras que `dense-0.safetensors` a `dense-4.safetensors` recogen el resto de tensores reempaquetados sin cambios de valor. El índice de pesos refleja la nueva disposición.

La conversión se realizó con el conversor de SGLang en la revisión `98ad4dc96a`, sobre la revisión upstream `3cd23d8bcd29870370a6c2a0c722c712ff446507`, que ya no es resoluble públicamente. Los metadatos de descarga de los 41 shards y de las estadísticas de audio coinciden en tamaño y SHA-256 con la publicación pública de MAGI-2 (revisión `43a3c128df8df62625dde2742306ce401c3cef34`). La calibración registrada en `v1/calibration.json` consta de ocho ejemplos texto-a-audio-vídeo; no se usaron entradas de imagen ni de referencia. No se dispone de información sobre el número de tokens de entrenamiento del modelo original, la composición de su dataset ni si aplicó RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto con resolución de 1280 × 720 a 25 fps; los ejemplos publicados constan de 126 fotogramas por clip.
- Generación de audio estéreo sincronizado con el vídeo, con instrucciones tanto de diálogo hablado como de sonido ambiente («A steady tick is audible», viento y olas en el ejemplo en chino).
- Seguimiento de instrucciones complejas de cinematografía: plano medio cerrado, encuadre, movimiento de cámara estable («follow shot» en el ejemplo del cometa).
- Capacidad multilingüe en los prompts: hay ejemplos en inglés y en chino.
- Inferencia con 16 pasos de eliminación de ruido y Cache-DiT desactivado en los ejemplos publicados.
- No consta soporte de tool calling, agentes ni razonamiento multi-paso: el modelo es generativo de medios, no un LLM conversacional.

## Casos de uso

- Producción de clips publicitarios cortos: prompts detallados de plano, vestuario y diálogo generan clips de 126 fotogramas a 720p con audio estéreo, suficiente para piezas de redes sociales sin cadena de postproducción adicional.
- Doblaje y sonorización automatizada: la generación conjunta de vídeo y audio con diálogo hablado más ambiente permite sustituir pistas de audio en piezas existentes sin herramientas separadas de TTS y foley.
- Prototipado de guiones gráficos (animática) para cine o televisión: permite validar encuadres, ritmo y texto hablado en inglés o chino antes del rodaje, a coste de GPU por hora en lugar de producción física.
- Evaluación de modelos de vídeo en investigación: es un checkpoint INT4 útil para medir la pérdida de calidad frente al BF16 original con el mismo seed (17 en ambos ejemplos publicados) y 16 pasos de eliminación de ruido.
- Generación de material didáctico localizado: la combinación de prompts en varios idiomas con diálogo y ambiente permite producir demostraciones para aulas o cursos internos en inglés y chino.
- Pruebas de integración de pipelines de difusión en SGLang: el cargador GPTQ INT4 para Hopper (SM90) y RTX Blackwell (SM120) sirve para validar despliegues `sglang generate` con `--quality high --tp-size 1` y `--ulysses-degree` igual al número de GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento son cualitativos: ambos vídeos de ejemplo (semilla 17, 16 pasos de eliminación de ruido, Cache-DiT desactivado) se generaron en cuatro GPU H200 con FlashAttention.

## Requisitos de hardware

- Almacenamiento: 291 GB (271 GiB) para los 41 shards e índice del transformer más los componentes adicionales (`text_encoder/`, `vae/`, `ear_vae/`, `turbo_vae/`) y `audio_latent_stats.safetensors`, que deben descargarse aparte.
- GPUs verificadas: cuatro NVIDIA H200 con FlashAttention, según los ejemplos publicados. El cargador de SGLang documenta soporte para NVIDIA Hopper (SM90) y RTX Blackwell (SM120).
- Memoria: no es viable en GPU de consumo de gama media; cualquier despliegue real requiere Hopper o Blackwell y multiproceso `--ulysses-degree` igual al número de GPUs.
- Despliegue: exclusivamente mediante `sglang generate` con el cargador GPTQ INT4 de SGLang PR #62561. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Los expertos se desempaquetan a BF16 para computar, por lo que el ahorro de VRAM depende del empaquetado en disco y no de un cálculo en INT4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-INT4 (este) | 482B en transformer Base, MoE en INT4 | no disponible | cualitativo: 126 fotogramas a 1280×720 y 25 fps con audio estéreo en 4× H200 | MAGI Model Community License v1.0, solo no comercial | HF, 0 descargas y 0 likes en el momento de la consulta |
| sand-ai/MAGI-2 (BF16 original) | 482B | no disponible | referencia cuantitativa, no publicada | MAGI Model Community License v1.0 | HF, publicación oficial |
| Alternativas texto-a-vídeo de escala comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una modificación no oficial de Sand AI, para evaluación privada: la atribución identifica el origen pero no implica respaldo del autor original.
- Licencia solo no comercial: cualquier uso comercial, incluida evaluación interna o I+D de una organización con ánimo de lucro, uso comercial de las salidas o inferencia alojada para terceros aunque sea gratuita, requiere licencia escrita separada de Sand AI (opensource@sand.ai).
- El desarrollo de modelos con este checkpoint está sujeto a la Sección V.2: formar o mejorar otros modelos de IA con el modelo o sus salidas exige autorización previa y específica; la única excepción cubre trabajo no comercial sobre derivados de los pesos de MAGI-2.
- La redistribución está sujeta a la Sección IV: conservar licencia, copyright y NOTICE, identificar modificaciones y obligar a los destinatarios a cumplir las restricciones.
- La calibración solo usó ocho ejemplos texto-a-audio-vídeo sin entradas de imagen ni de referencia; la calidad en esos modos no está verificada.
- La revisión upstream `3cd23d8bcd29870370a6c2a0c722c712ff446507` ya no es resoluble públicamente, lo que limita la reproducibilidad exacta de la conversión.
- Los expertos se desempaquetan a BF16 en tiempo de ejecución: la efectividad del ahorro depende del cargador de SGLang PR #62561 y de las arquitecturas SM90/SM120.
- No hay datos de sesgos, tasa de alucinación, idiomas oficialmente soportados ni de contexto; la documentación solo demuestra prompts en inglés y chino.
- El modelo no es un LLM: no existen capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RadixArk/MAGI-2-INT4
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Revisión pública del base: https://huggingface.co/sand-ai/MAGI-2/tree/43a3c128df8df62625dde2742306ce401c3cef34
- Licencia: https://huggingface.co/RadixArk/MAGI-2-INT4/blob/main/LICENSE
- NOTICE: https://huggingface.co/RadixArk/MAGI-2-INT4/blob/main/NOTICE
- Metadatos de calibración: ./v1/calibration.json (en el repositorio)
- Ejemplo de vídeo (relojero): https://huggingface.co/RadixArk/MAGI-2-INT4/resolve/main/samples/int4-watch.mp4
- Ejemplo de vídeo (cometa): https://huggingface.co/RadixArk/MAGI-2-INT4/resolve/main/samples/int4-kite.mp4
- Cookbook de SGLang para MAGI-2: https://docs.sglang.io/cookbook/diffusion/SandAI/MAGI-2
- Preparación del checkpoint: https://docs.sglang.io/cookbook/diffusion/SandAI/MAGI-2#prepare-the-checkpoint
- PR de SGLang con el cargador GPTQ INT4: https://github.com/sgl-project/sglang/pull/62561
- Contacto de licencias comerciales: opensource@sand.ai

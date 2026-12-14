# patrick2077/my-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

my-Qwen4-35B-A3B-Uncensored-GGUF es un repositorio de cuantizaciones GGUF publicadas por el usuario patrick2077, derivadas del modelo base Qwen/Qwen4-35B-A3B y de la versión sin censura (uncensored) distribuida por AtomicChat. El modelo es una variante de Qwen4 de 35.000 millones de parámetros totales con arquitectura MoE (35B-A3B), es decir, 35B totales con aproximadamente 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. La model card indica que el proceso de "uncensoring" se realizó mediante abliteration, técnica que elimina direcciones de rechazo en los pesos, y que las cuantizaciones emplean imatrix para mejorar la calidad en bits bajos.

El repositorio ofrece cuantizaciones en dos versiones (v1.8 original y v6 actual con un Repair LoRA separado) y en varios formatos (AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS, entre otros), pensadas para ejecutarse en llama.cpp y en Atomic Chat. La relevancia actual radica en que permite desplegar localmente un modelo multimodal (pipeline image-text-to-text) de 35B con consumo de VRAM reducido gracias al diseño MoE y a las cuantizaciones de 2 a 4 bits, aunque el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; nombre 35B-A3B indica 35B totales y ~3B activos |
| Parámetros totales | 35B (según el nombre del modelo; no verificado en la model card) |
| Parámetros activos | ~3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS y otras variantes GGUF; también Safetensors BF16, FP8 y NVFP4 (versión 1.8) y MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), Safetensors y MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite obtener la capacidad de un modelo grande con el coste computacional de uno mucho menor. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base; esa información no está disponible en la documentación proporcionada.

La variante "Uncensored" se obtiene mediante abliteration, una técnica que identifica y elimina la dirección de rechazo en el espacio de activaciones para reducir la tendencia del modelo a negarse a responder. Las cuantizaciones GGUF se generan con imatrix (importance matrix), que calibra la cuantización según la importancia de cada peso. La versión v6 incorpora además un Repair LoRA separado que, según la model card, reduce un 19,1 % los tokens de salida y un 17,1 % el tiempo de respuesta frente a la versión 1.8 en 2.400 ejecuciones emparejadas.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes junto con texto (visión).
- Generación de código y matemáticas (capacidad heredada del modelo base Qwen4).
- Soporte de conversaciones multi-turno (chat).
- Modo "uncensored": menor probabilidad de rechazo ante peticiones sensibles.
- Compatibilidad con llama.cpp y Atomic Chat para ejecución local.
- Soporte de cuantizaciones de 2 a 4 bits para reducir requisitos de VRAM.
- No se documenta soporte explícito de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: el modelo puede ejecutarse en llama.cpp con cuantizaciones de 2 a 4 bits, lo que permite usar un modelo de 35B en GPUs de consumo con VRAM limitada.
- Análisis de imágenes con descripción textual: al ser image-text-to-text, puede usarse para generar descripciones, extraer información o responder preguntas sobre imágenes en aplicaciones de accesibilidad o catalogación.
- Asistentes de chat sin filtros restrictivos: la variante uncensored es adecuada para entornos de investigación o creación de contenido donde se necesita menor tasa de rechazo, siempre con las advertencias de seguridad correspondientes.
- Prototipado de aplicaciones multimodales: permite integrar visión y lenguaje en un único modelo sin depender de APIs externas.
- Investigación sobre abliteration y cuantización: el repositorio documenta comparativas entre versiones (v1.8 y v6) y formatos, útil para estudiar el impacto de la cuantización en modelos MoE.
- Evaluación de modelos MoE en producción: el bajo número de parámetros activos (~3B) reduce la latencia frente a modelos densos de 35B, adecuado para servicios con presupuesto computacional ajustado.
- Generación de código en local: hereda las capacidades de Qwen4 para tareas de programación, ejecutable sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una comparativa interna entre las versiones v1.8 y v6 del propio modelo (19,1 % menos tokens de salida y 17,1 % menos tiempo en 2.400 ejecuciones emparejadas con el Repair LoRA), sin datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio ocupa 517,5 GB en total, pero ese tamaño incluye todas las cuantizaciones y versiones; no debe inferirse el tamaño de una cuantización concreta a partir de él.
- Como referencia orientativa para un MoE de 35B con ~3B activos: las cuantizaciones de 2 bits (AD-IQ2_XS, AD-IQ2_XXS) suelen requerir del orden de 10-12 GB de VRAM, las de 3 bits (AD-IQ3_S) alrededor de 14-16 GB y las de 4 bits (AD-IQ4_XS) en torno a 18-20 GB; estos valores son estimaciones generales, no datos publicados en la model card.
- GPU recomendadas: no disponible en la documentación. Por tamaño, cabría en GPUs de consumo como RTX 4090 (24 GB) con cuantizaciones de 4 bits o inferiores, y en GPUs profesionales como A100 (40/80 GB) o H100 (80 GB) con cuantizaciones mayores.
- Opciones de despliegue: llama.cpp (formato GGUF), Atomic Chat, y MLX 4-bit para Apple Silicon. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card solo indica una mejora relativa del 17,1 % en tiempo para la versión v6 con Repair LoRA frente a v1.8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| my-Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face (oficial) |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face (MLX 4-bit) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación comunitaria ni evidencia de calidad en producción.
- El proceso de abliteration puede degradar capacidades del modelo (razonamiento, coherencia, seguridad) respecto al modelo base; no se documentan evaluaciones que cuantifiquen esa pérdida.
- La variante uncensored reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino o inapropiado; debe usarse con salvaguardas externas en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas de mitigación específicas.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la planificación de despliegues multilingües o de contexto largo.
- El tamaño del repositorio (517,5 GB) incluye múltiples cuantizaciones y versiones; descargar el repositorio completo no es necesario, pero requiere seleccionar los shards concretos.
- La model card indica que v6 requiere un Repair LoRA separado para reproducir los resultados comparativos; usar v6 sin el LoRA puede dar un comportamiento distinto.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante uncensored puede conllevar riesgos legales y de reputación según la jurisdicción y el caso de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/patrick2077/my-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de AtomicChat (referenciado en la model card): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Colección Uncensored de AtomicChat: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Versión MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Repair LoRA (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq

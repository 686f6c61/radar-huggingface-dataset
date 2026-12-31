# Sorihon/Radiant-Dawn-V2-26B-A4B

## Resumen

Radiant-Dawn-V2-26B-A4B es un modelo de lenguaje multimodal (image-text-to-text) publicado por el usuario Sorihon en Hugging Face, obtenido mediante la fusión de 16 modelos derivados de la familia Gemma 4 de 26B con arquitectura Mixture-of-Experts (A4B indica aproximadamente 4B de parámetros activos). La fusión se ha realizado con la herramienta mergekit aplicando el método Karcher Mean, un promedio ponderado sobre la variedad de Riemann de matrices, descrito en el paper arXiv:2603.04972.

El modelo combina checkpoints orientados a rol (roleplay), ficción, razonamiento y versiones "uncensored" o "heretic" de la base Gemma 4 26B-A4B-it, lo que sugiere un ajuste orientado a reducir rechazos y mejorar la calidad narrativa y de personajes. Su relevancia radica en que demuestra el ecosistema de merges comunitarios sobre arquitecturas MoE modernas y en que, al conservar el pipeline image-text-to-text, mantiene capacidades de visión además de generación de texto.

No se dispone de información detallada sobre datos de entrenamiento, benchmarks ni licencia explícita en la model card; la ficha se limita a los datos verificables del repositorio y a las implicaciones técnicas de la configuración de fusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Gemma 4, variante A4B) |
| Parametros totales | 26.544.133.710 (26,5B) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repositorio) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 53,1 GB |
| Metodo de fusion | Karcher Mean (mergekit) |
| Modelos fusionados | 16 checkpoints derivados de Gemma 4 26B-A4B |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es el resultado de una fusión de pesos (weight merging) de 16 checkpoints mediante mergekit con el método Karcher Mean y dtype bfloat16. Los checkpoints de origen son variantes comunitarias de Gemma 4 26B-A4B-it, entre ellas versiones orientadas a rol y ficción (Erebus-RP-Engine, Wicked-Stuff, Orion, Kithos, Gemma-4-Irrlicht-Untied, gemma4-26b-fiction-bf16), variantes "uncensored" o "heretic" (gemma-4-26B-A4B-it-uncensored, G4-MeroMero-26B-A4B-it-uncensored-heretic, waifu-heretic-26b-a4b) y checkpoints de razonamiento (Pantheon-Reasoning-26B-A4B-1.1-V2). La arquitectura subyacente es la de Gemma 4 en su variante MoE de 26B totales con aproximadamente 4B de parámetros activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño.

El método Karcher Mean calcula una media geométrica de los tensores sobre una variedad de Riemann, lo que en la práctica busca un punto de consenso entre los checkpoints fusionados en lugar de una media aritmética simple. Este enfoque suele preservar mejor las capacidades individuales de cada modelo fuente que un SLERP o un linear merge, aunque no existe documentación en el repositorio sobre evaluación cuantitativa del resultado. No se indica si hubo etapas posteriores de fine-tuning, RLHF o DPO tras la fusión, ni se detalla la composición del dataset original de Gemma 4.

## Capacidades

- Generación de texto multimodal: el pipeline declarado es image-text-to-text, por lo que el modelo acepta imágenes y texto como entrada y produce texto.
- Generación de texto y razonamiento: hereda las capacidades de la familia Gemma 4, incluyendo variantes de razonamiento procedentes de Pantheon-Reasoning.
- Escritura creativa y roleplay: la mayoría de checkpoints fusionados están orientados a ficción y personajes, por lo que se espera un rendimiento destacado en narrativa y diálogo de personaje.
- Reducción de rechazos: varios modelos fuente son versiones "uncensored" o "heretic", lo que implica una menor tendencia a negarse a responder en temas sensibles.
- Capacidades multilingües: no disponibles de forma explícita; dependen de la base Gemma 4.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación; parcialmente sugerido por la presencia de un checkpoint de razonamiento.
- Modo de pensamiento (etiquetas think): no disponible en la documentación.

## Casos de uso

- Escritura creativa y narrativa interactiva: el modelo está optimizado para roleplay y ficción gracias a la fusión de checkpoints como Erebus-RP-Engine, Orion y Wicked-Stuff, lo que lo hace adecuado para generar historias, diálogos de personaje y continuaciones coherentes en sesiones largas.
- Asistentes de personaje en aplicaciones de ocio: al combinar variantes "uncensored" y de rol, puede integrarse en plataformas de chat con personajes donde se requiere menor tasa de rechazo y consistencia de voz narrativa.
- Descripción de imágenes y generación de texto guiada por visión: el pipeline image-text-to-text permite usarlo para captioning, descripción de escenas o generación de texto condicionada por una imagen.
- Prototipado de modelos MoE en investigación: con 26,5B totales y ~4B activos, sirve como caso de estudio de fusiones Karcher Mean sobre arquitecturas MoE y para comparar métodos de merging en entornos académicos.
- Generación de ficción asistida por imagen: combinando entrada visual y contexto narrativo, puede usarse para generar escenas o descripciones a partir de ilustraciones de referencia.
- Evaluación comparativa de merges comunitarios: útil para investigadores que quieran medir el efecto de fusionar 16 checkpoints heterogéneos frente a un único modelo base, siempre que se disponga de un conjunto de evaluación propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 53 GB de pesos, por lo que se necesita al menos una GPU con 80 GB (A100 80GB, H100 80GB) o repartir el modelo entre varias GPU.
- VRAM estimada con cuantización a 8 bits: alrededor de 27-30 GB, viable en una RTX 4090 de 24 GB solo con cuantización a 4 bits (aproximadamente 14-16 GB de pesos).
- GPU recomendadas: A100 80GB, H100 80GB o H200 para bfloat16; RTX 4090 o RTX 3090 para cuantizaciones 4-bit con llama.cpp o vLLM.
- Cabe en GPU de consumo: sí, en cuantizaciones 4-bit (Q4_K_M o similar) en tarjetas de 24 GB; en 8-bit requiere al menos 32 GB.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp y Ollama para cuantizaciones GGUF; el repositorio no incluye pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~4B activos, el throughput esperado es superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sorihon/Radiant-Dawn-V2-26B-A4B | 26,5B | no disponible (~4B por nomenclatura) | no disponible | no disponible | Hugging Face |
| spellbreak/gemma-4-26B-A4B-it-uncensored | ~26B | ~4B | no disponible | no disponible | Hugging Face |
| Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2 | ~26B | ~4B | no disponible | no disponible | Hugging Face |
| TheDrummer/Orion-26B-A4B-v1.1 | ~26B | ~4B | no disponible | no disponible | Hugging Face |

Los tres modelos comparables son checkpoints individuales que forman parte de la fusión; se incluyen porque comparten base Gemma 4 26B-A4B y permiten evaluar si el merge aporta valor frente a usar un único checkpoint. No se dispone de datos de benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Licencia no especificada en el repositorio: antes de uso comercial es imprescindible verificar la licencia de la base Gemma 4 y de cada uno de los 16 checkpoints fusionados, ya que pueden tener términos distintos.
- Al ser una fusión de 16 modelos con orientaciones heterogéneas (rol, ficción, razonamiento, uncensored), el comportamiento puede ser inconsistente y difícil de predecir.
- La reducción de rechazos procedente de variantes "uncensored" y "heretic" implica mayor riesgo de generar contenido sensible o inapropiado; requiere filtros o moderación en producción.
- Riesgo de alucinación: no hay benchmarks publicados que cuantifiquen la fiabilidad factual del modelo.
- No se documentan idiomas soportados ni longitud de contexto; no asumir capacidades multilingües o de contexto largo sin verificación empírica.
- La fusión Karcher Mean no garantiza que se preserven todas las capacidades de cada checkpoint fuente; puede haber degradación en tareas específicas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validación comunitaria.
- No se proporcionan pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio; el despliegue en hardware de consumo exige cuantizar manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/Sorihon/Radiant-Dawn-V2-26B-A4B
- mergekit: https://github.com/cg123/mergekit
- Paper Karcher Mean: https://arxiv.org/abs/2603.04972
- spellbreak/gemma-4-26B-A4B-it-uncensored: https://huggingface.co/spellbreak/gemma-4-26B-A4B-it-uncensored
- EldritchLabs/Aura-Prototype-26B-A4B: https://huggingface.co/EldritchLabs/Aura-Prototype-26B-A4B
- Vortex5/Fenrir-X-26B-A4B: https://huggingface.co/Vortex5/Fenrir-X-26B-A4B
- Naphula/Erebus-RP-Engine-26B-A4B: https://huggingface.co/Naphula/Erebus-RP-Engine-26B-A4B
- Naphula/Kerberos-26B-A4B: https://huggingface.co/Naphula/Kerberos-26B-A4B
- Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- limloop/waifu-heretic-26b-a4b: https://huggingface.co/limloop/waifu-heretic-26b-a4b
- Sorihon/Potential-Unleashed-26B-A4B: https://huggingface.co/Sorihon/Potential-Unleashed-26B-A4B
- electroglyph/gemma4-26b-fiction-bf16: https://huggingface.co/electroglyph/gemma4-26b-fiction-bf16
- Sorihon/Lunar-Memories-V2-26B-A4B: https://huggingface.co/Sorihon/Lunar-Memories-V2-26B-A4B
- 26B-Suite/Gemory-26B-A4B-SOMPOA: https://huggingface.co/26B-Suite/Gemory-26B-A4B-SOMPOA
- ReadyArt/Wicked-Stuff-26B-A4B-Final: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-Final
- llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic: https://huggingface.co/llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic
- TheDrummer/Orion-26B-A4B-v1.1: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2: https://huggingface.co/Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2
- SubMaroon/Kithos-26B-A4B: https://huggingface.co/SubMaroon/Kithos-26B-A4B

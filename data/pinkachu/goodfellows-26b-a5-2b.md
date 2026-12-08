# pinkachu/Goodfellows-26B-A5.2B

## Resumen

Goodfellows-26B-A5.2B es un modelo de lenguaje de tipo mezcla de expertos (MoE) obtenido mediante la fusión de ocho finetunes de la familia Gemma 4 de 26B parámetros, orientados a rol (roleplay) y narración de historias. Lo desarrolla el usuario pinkachu y se distribuye en Hugging Face bajo licencia Apache 2.0. El modelo parte de una arquitectura Gemma 4 MoE y, mediante la técnica de fusión Karcher, eleva el número de expertos activos de 8 a 16, lo que da lugar a un modelo con 25.999.063.326 parámetros totales y aproximadamente 5.2B parámetros activos por token.

La propuesta del modelo es combinar las capacidades de varios finetunes especializados (algunos de ellos marcados como "heretic" o "uncensored") para producir un modelo conversacional con un tono narrativo y creativo muy marcado. No se trata de un modelo de propósito general ni de un modelo orientado a tareas de razonamiento técnico, sino de un merge pensado para generación creativa, diálogo de personajes y ficción interactiva.

Es relevante ahora porque ejemplifica una práctica habitual en la comunidad open source: la fusión de modelos (model merging) para combinar fortalezas de distintos finetunes sin reentrenar desde cero. El uso de Karcher como método de merge y el aumento de expertos activos son las innovaciones técnicas destacables de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), merge Karcher |
| Parametros totales | 25.999.063.326 |
| Parametros activos | ~5.2B (16 expertos activos de 8 originales) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un merge de tipo Karcher (referenciado en el paper arXiv:2603.04972) sobre ocho finetunes de Gemma 4 de 26B parámetros en configuración MoE. La particularidad del merge es que incrementa el número de expertos activos de 8 a 16, lo que eleva los parámetros activos hasta aproximadamente 5.2B por token y, en teoría, aumenta la capacidad efectiva del modelo sin disparar el coste computacional a los niveles de un modelo denso de 26B.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si hubo etapas de RLHF o DPO en los modelos fuente. Al tratarse de un merge, el "entrenamiento" se limita al proceso de fusión de pesos; las capacidades proceden de los ocho modelos base, que incluyen finetunes de ficción, rol, variantes "heretic" y "uncensored". No se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá de las propias de la arquitectura Gemma 4.

## Capacidades

- Generación de texto conversacional y creativo, con énfasis en rol y narración.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text), heredada de la arquitectura Gemma 4.
- Generación de ficción, diálogo de personajes y storytelling multi-turno.
- Soporte de conversaciones largas (sujeto a la longitud de contexto de Gemma 4, no confirmada en la información disponible).
- Capacidades multilingües: no confirmadas en la información disponible.
- Tool calling / function calling: no documentado en la información disponible.
- Modo thinking: no documentado en la información disponible.
- Al ser un merge de variantes "uncensored" y "heretic", el modelo tiende a producir contenido sin los filtros de seguridad habituales de los modelos alineados.

## Casos de uso

- Roleplay y diálogo de personajes: el modelo está específicamente fusionado a partir de finetunes de rol, por lo que es adecuado para chatbots de personajes con personalidad consistente y conversaciones multi-turno.
- Escritura de ficción interactiva: sirve para generar narrativa ramificada, descripciones de escena y diálogos en proyectos de novela interactiva o videojuegos narrativos.
- Generación de guiones y storytelling: útil para producir borradores de relatos, tramas y arcos de personajes en herramientas de escritura asistida.
- Prototipado de asistentes creativos: al ser Apache 2.0 y ejecutable con transformers, se puede desplegar en entornos de investigación para experimentar con merges y comportamiento creativo.
- Investigación sobre model merging: como ejemplo reproducible de fusión Karcher con aumento de expertos activos, sirve para estudiar el efecto del merge en modelos MoE.
- Generación de contenido sin restricciones para entornos controlados: en contextos de investigación donde se requiere evaluar el comportamiento de modelos sin alineación de seguridad, siempre con las salvaguardas adecuadas.
- Entrada multimodal imagen-texto: para tareas que combinen una imagen con una instrucción textual, aunque no se documenta el rendimiento en esta modalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 52 GB solo para los pesos (tamaño del repo), por lo que requiere GPUs de 80 GB (A100, H100) o multi-GPU para ejecución completa en precisión nativa.
- En cuantización de 8 bits, la huella se reduce aproximadamente a la mitad (~26 GB), lo que permite ejecución en una RTX 4090 de 24 GB solo si se aplica cuantización de 4 bits o se recurre a offloading.
- En cuantización de 4 bits, la huella estimada ronda los 13-15 GB, lo que sí cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080.
- Al ser MoE con ~5.2B parámetros activos, el coste de cómputo por token es menor que el de un modelo denso de 26B, lo que mejora el throughput en comparación con modelos densos del mismo tamaño.
- Opciones de despliegue: transformers (soporte nativo según la model card), y previsiblemente vLLM, TGI o llama.cpp si se generan cuantizaciones GGUF, aunque no se confirman en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Goodfellows-26B-A5.2B | 26B | ~5.2B | no disponible | Apache 2.0 | Merge Karcher de 8 finetunes de rol |
| Gemma 4 26B-A4B (base) | 26B | ~4B | no disponible | Gemma license | Modelo original de Google, alineado |
| Finetunes fuente (p. ej. Wicked-Stuff, Dark-Scarlett) | 26B | ~4B | no disponible | variable | Especializados en rol/ficción |

La comparativa con alternativas de la misma categoría (merges de rol de 26B MoE) es limitada porque no se dispone de datos de rendimiento ni de contexto de los modelos fuente en la información proporcionada.

## Limitaciones y advertencias

- Al proceder de finetunes "uncensored" y "heretic", el modelo carece de las salvaguardas de seguridad de los modelos alineados; puede generar contenido sensible, ofensivo o inapropiado sin filtros.
- Riesgo de alucinación elevado en tareas factuales, dado su enfoque creativo y de rol.
- No se documentan sesgos específicos, pero al derivar de modelos entrenados con datos web es probable que herede sesgos sociales y culturales.
- Longitud de contexto e idiomas soportados no confirmados; no se debe asumir un contexto largo sin verificarlo.
- Aunque la licencia es Apache 2.0, los modelos fuente pueden tener licencias o restricciones adicionales (algunos finetunes de Gemma 4 pueden heredar la licencia Gemma); conviene revisar cada modelo base antes de uso comercial.
- El modelo tiene muy pocas descargas (88) y likes (8), por lo que su validación por la comunidad es escasa.
- No hay benchmarks publicados, por lo que no se puede comparar su rendimiento de forma objetiva.
- El tamaño del repo (52 GB) implica requisitos de almacenamiento y ancho de banda considerables para su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pinkachu/Goodfellows-26B-A5.2B
- Paper Karcher: https://arxiv.org/abs/2603.04972
- Modelo base 26B-Suite/Gemory-26B-A4B-SOMPOA: https://huggingface.co/26B-Suite/Gemory-26B-A4B-SOMPOA
- Modelo base electroglyph/gemma4-26b-fiction-bf16: https://huggingface.co/electroglyph/gemma4-26b-fiction-bf16
- Modelo base limloop/waifu-heretic-26b-a4b: https://huggingface.co/limloop/waifu-heretic-26b-a4b
- Modelo base llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic: https://huggingface.co/llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic
- Modelo base rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored: https://huggingface.co/rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored
- Modelo base ReadyArt/Wicked-Stuff-26B-A4B-v3.0-Final: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-v3.0-Final
- Modelo base SubMaroon/Boulesis-v2.1-26B-A4B-HeadTune: https://huggingface.co/SubMaroon/Boulesis-v2.1-26B-A4B-HeadTune
- Modelo base Vortex5/Gemma-4-26B-A4B-Animus-V14.1-FFT-heretic: https://huggingface.co/Vortex5/Gemma-4-26B-A4B-Animus-V14.1-FFT-heretic

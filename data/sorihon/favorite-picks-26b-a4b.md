# Sorihon/Favorite-Picks-26B-A4B

## Resumen

Favorite-Picks-26B-A4B es un modelo de lenguaje multimodal (image-text-to-text) de arquitectura Gemma 4, publicado por el usuario Sorihon en Hugging Face. Se trata de un *merge* de siete modelos derivados de la familia Gemma-4-26B-A4B, combinados mediante la técnica Karcher Mean implementada en mergekit. El resultado es un modelo de aproximadamente 26.500 millones de parámetros totales, con una configuración de tipo Mixture-of-Experts en la que solo una fracción de los parámetros está activa por token (indicado por el sufijo A4B).

El modelo fusiona checkpoints afinados para distintos estilos y dominios (narrativa, estilo conversacional, ficción), lo que sugiere un objetivo de obtener un modelo generalista con buena calidad de escritura y conversación. Es relevante para la comunidad porque demuestra el uso de métodos de media geométrica (Karcher Mean) para fusionar modelos grandes de forma más estable que las medias ponderadas clásicas, y porque hereda la ventana de contexto y capacidades multimodales de la familia Gemma 4.

No obstante, la información pública disponible es muy limitada: no hay model card detallada, ni licencia declarada, ni resultados de benchmarks, ni idiomas especificados. Cualquier evaluación de producción debe partir de pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), configuración Mixture-of-Experts (sufijo A4B) |
| Parametros totales | 26.544.133.710 (~26,5 mil millones) |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4 mil millones activos, dato no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el repositorio ocupa 53,1 GB) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |
| Pipeline | image-text-to-text |
| Método de fusión | Karcher Mean (mergekit) |
| Modelos fusionados | 7 checkpoints de la familia Gemma-4-26B-A4B |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es un *merge* de siete checkpoints preentrenados y afinados, todos ellos derivados de la arquitectura Gemma-4-26B-A4B. La fusión se realizó con mergekit usando el método Karcher Mean (referenciado en el paper arXiv:2603.04972), una generalización de la media geométrica aplicada a los tensores de los modelos, que busca un punto de consenso entre los checkpoints fusionados con mayor estabilidad numérica que las medias aritméticas ponderadas. El dtype de salida es bfloat16.

Los siete modelos fusionados son: Gryphe/Gemma-4-26B-A4B-StyleTune-V2, TheDrummer/Orion-26B-A4B-v1.1, EldritchLabs/Aura-Prototype-26B-A4B, ReadyArt/Wicked-Stuff-26B-A4B-v3.0-Final, electroglyph/gemma4-26b-fiction-bf16, Vortex5/Fenrir-X-26B-A4B y Sorihon/Incandescent-Sunlight-26B-A4B. La mayoría de estos checkpoints parecen estar afinados para estilos narrativos y conversacionales, lo que orienta el comportamiento resultante hacia la generación creativa y el diálogo. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo etapas de RLHF o DPO en los modelos base.

## Capacidades

- Generación de texto conversacional y creativo, orientada a estilos narrativos y de ficción por la naturaleza de los modelos fusionados.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado de la arquitectura Gemma 4 multimodal.
- Razonamiento y generación de código: no confirmado en la información disponible, aunque la familia Gemma 4 suele cubrir estas tareas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas en la model card).
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Escritura creativa y narrativa: el modelo está fusionado a partir de checkpoints afinados en ficción y estilo, por lo que es adecuado para generar relatos, diálogos y textos con voz literaria consistente.
- Asistente conversacional con entrada de imagen: al soportar image-text-to-text, puede recibir una imagen y un prompt de texto para describir, analizar o continuar una conversación sobre el contenido visual.
- Prototipado de personajes y roleplay: la combinación de modelos de estilo conversacional permite mantener personalidades y registros en conversaciones multi-turno, siempre que la ventana de contexto (no disponible) sea suficiente.
- Generación de descripciones de producto a partir de imágenes: útil en flujos de comercio electrónico donde se adjunta una foto y se requiere texto descriptivo con tono comercial.
- Reescritura y adaptación de estilo: el merge de múltiples estilos permite pedir variaciones de registro (formal, narrativo, técnico) sobre un mismo texto.
- Experimentación en investigación sobre fusiones de modelos: sirve como caso de estudio reproducible del método Karcher Mean aplicado a modelos MoE multimodales de ~26B.
- Evaluación comparativa de merges: útil como baseline para medir si la fusión de siete checkpoints supera a los modelos individuales en tareas de escritura y conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 53 GB de pesos, por lo que se necesitan del orden de 60 GB de VRAM para cargar el modelo completo sin cuantizar.
- Con cuantización de 8 bits: alrededor de 27 GB de VRAM.
- Con cuantización de 4 bits: alrededor de 14 GB de VRAM (estimación basada en el tamaño de pesos; no confirmada para esta arquitectura MoE).
- GPU recomendadas para bfloat16 completo: A100 80GB, H100 80GB o configuraciones multi-GPU.
- GPU consumer: posible en RTX 4090 (24 GB) solo con cuantización agresiva (4 bits) y siempre que la arquitectura MoE permita descargar expertos; no confirmado.
- Opciones de despliegue: transformers (librería declarada). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sorihon/Favorite-Picks-26B-A4B | ~26,5B (MoE, A4B) | no disponible | no disponible | Hugging Face |
| Gryphe/Gemma-4-26B-A4B-StyleTune-V2 | ~26B (MoE) | no disponible | no disponible | Hugging Face |
| TheDrummer/Orion-26B-A4B-v1.1 | ~26B (MoE) | no disponible | no disponible | Hugging Face |
| electroglyph/gemma4-26b-fiction-bf16 | ~26B (MoE) | no disponible | no disponible | Hugging Face |

Los modelos comparables son los propios checkpoints fusionados, todos de la misma familia Gemma-4-26B-A4B. La diferencia principal es que Favorite-Picks-26B-A4B integra siete de ellos mediante Karcher Mean, mientras que cada checkpoint individual está afinado para un estilo o dominio concreto. No hay datos de benchmarks que permitan afirmar superioridad de la fusión.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una fusión de modelos afinados en ficción y conversación, es probable que herede sesgos estilísticos y de contenido de los checkpoints originales.
- Riesgo de alucinación: no evaluado; los modelos de la familia Gemma pueden generar contenido plausible pero incorrecto, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados, lo que impide garantizar un comportamiento multilingüe.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial. Es imprescindible verificar la licencia de los modelos base (Gemma 4) y de cada checkpoint fusionado antes de usarlo en producción.
- Caveat de producción: al ser un merge no validado con benchmarks, el rendimiento real es incierto; se recomienda evaluar con un conjunto propio antes de desplegarlo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El método Karcher Mean puede producir degradaciones si los checkpoints fusionados tienen distribuciones de pesos muy divergentes; no hay información sobre validación de la fusión.

## Enlaces

- Hugging Face: https://huggingface.co/Sorihon/Favorite-Picks-26B-A4B
- mergekit: https://github.com/cg123/mergekit
- Paper del método Karcher Mean: https://arxiv.org/abs/2603.04972
- Gryphe/Gemma-4-26B-A4B-StyleTune-V2: https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2
- TheDrummer/Orion-26B-A4B-v1.1: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- EldritchLabs/Aura-Prototype-26B-A4B: https://huggingface.co/EldritchLabs/Aura-Prototype-26B-A4B
- ReadyArt/Wicked-Stuff-26B-A4B-v3.0-Final: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-v3.0-Final
- electroglyph/gemma4-26b-fiction-bf16: https://huggingface.co/electroglyph/gemma4-26b-fiction-bf16
- Vortex5/Fenrir-X-26B-A4B: https://huggingface.co/Vortex5/Fenrir-X-26B-A4B
- Sorihon/Incandescent-Sunlight-26B-A4B: https://huggingface.co/Sorihon/Incandescent-Sunlight-26B-A4B

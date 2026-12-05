# zibaandishi/Qwen4-35B-A3B-Marketing-NVFP4

## Resumen

Qwen4-35B-A3B-Marketing-NVFP4 es un ajuste fino (fine-tune) de dominio del modelo Qwen4-35B-A3B de Alibaba, especializado en marketing, publicidad y comunicación comercial. Lo desarrolla Ziba Andishi, que se presenta como científico de marketing y estratega de IA, y se publica bajo licencia Apache 2.0. El modelo base es una arquitectura Mixture-of-Experts (MoE) con aproximadamente 35 000 millones de parámetros nominales y unos 3 000 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos sparse eficientes en cómputo.

El ajuste se ha realizado mediante SFT con LoRA sobre un conjunto de datos propio orientado a copywriting, email marketing, publicidad de pago, estrategia de marca, SEO, marketing B2B, optimización de conversión y contenidos multicanal. La intención declarada es que el modelo entienda la relación entre audiencia, mensaje, canal y resultado de negocio, no solo que genere texto fluido.

Esta edición concreta del repositorio está cuantizada en NVFP4 (FP4 de 4 bits con escalado por bloques, formato de NVIDIA ModelOpt pensado para GPUs Blackwell), lo que reduce el peso en disco a unos 46,9 GB. Existe también una edición GGUF publicada por el mismo autor. Es relevante ahora porque permite autohospedar un modelo especializado en marketing con requisitos de memoria muy inferiores a los de un modelo denso de tamaño comparable, aunque su adopción es aún nula (0 descargas, 0 likes en el momento de la ficha) y la documentación técnica publicada es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, base Qwen4-35B-A3B |
| Parametros totales | 56 823 261 843 (según safetensors del repo); nominal ~35B en el nombre del modelo base |
| Parametros activos | ~3B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, ModelOpt); edición GGUF separada disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (NVFP4); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B: una red de expertos dispersa en la que solo se activa una fracción de los parámetros por token (~3B), lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño total. El autor no detalla en la model card el número de expertos, la dimensión oculta, la estrategia de enrutamiento ni la longitud de contexto nativa del modelo base.

El ajuste se realizó mediante SFT con LoRA sobre un dataset de marketing propio descrito de forma cualitativa: comunicación persuasiva, mensajería segmentada por audiencia, consistencia de marca, ideación creativa, planificación estratégica, psicología del consumidor e intención de compra, desarrollo de contenido multicanal, formatos publicitarios y posicionamiento de producto. No se publican el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO posteriores al SFT. Tampoco se documentan innovaciones técnicas propias más allá de la cuantización NVFP4 con ModelOpt para despliegue en GPUs Blackwell.

## Capacidades

- Generación de texto orientada a marketing: titulares, copy de ventas, landing pages, propuestas de valor y llamadas a la acción.
- Email marketing: secuencias de captación en frío, newsletters, nurturing y emails de ciclo de vida.
- Publicidad de pago: variaciones creativas para Google Ads, Meta Ads y LinkedIn Ads, ganchos y hooks.
- Estrategia de marca: posicionamiento, tono de voz, marcos de mensajería y narrativas de marca.
- E-commerce: descripciones de producto, copy de categoría y campañas promocionales.
- SEO y search marketing: briefs, intención de búsqueda, esquemas de contenido y metadatos.
- Social media: contenido adaptado por plataforma, captions y calendarios de campaña.
- Marketing B2B: materiales de venta, account-based marketing y personalización de outreach.
- Experimentación: hipótesis de A/B testing y diseño de experimentos creativos.
- Inteligencia de cliente: personas, pain points, customer journeys e insights cualitativos.
- Growth marketing: ideas de adquisición, análisis de embudo y estrategias de activación y retención.
- Relaciones públicas: notas de prensa, pitches a medios y comunicaciones de marca.
- Razonamiento y modo conversacional multi-turno (etiquetas de la model card: conversational, reasoning).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Capacidades de agente y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Generación de copy publicitario a escala: el modelo produce variantes de titulares y anuncios para Google, Meta y LinkedIn, lo que permite alimentar pipelines de testing creativo con decenas de variantes por campaña sin depender de APIs propietarias.
- Email marketing automatizado: redacción de secuencias de captación en frío y nurturing con tono adaptado a la audiencia, aprovechando la especialización en comunicación persuasiva del fine-tune.
- Descripciones de producto en e-commerce: generación de fichas de producto consistentes con la voz de marca para catálogos grandes, donde el coste por descripción con APIs propietarias resulta prohibitivo.
- Estrategia de marca y mensajería: elaboración de marcos de posicionamiento, tono de voz y narrativas de lanzamiento de producto, un caso de uso de nivel estratégico que el autor incluye explícitamente en el dataset de entrenamiento.
- SEO y planificación de contenido: generación de briefs editoriales, esquemas de artículos y metadatos alineados con la intención de búsqueda, integrable en un CMS o en un pipeline de publicación.
- Personalización de outreach B2B: generación de mensajes personalizados por cuenta y rol dentro de estrategias de account-based marketing, con el modelo autohospedado para mantener los datos de clientes dentro de la infraestructura propia.
- Experimentación y optimización de conversión: propuesta de hipótesis de A/B testing, análisis de objeciones y redacción de mensajes orientados a reducir fricción en el embudo.
- Asistencia a agencias: despliegue self-hosted para que una agencia genere borradores de campañas para múltiples clientes con distintas voces de marca, sin coste por token variable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 46,9 GB en NVFP4, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos; con overhead de KV cache y activaciones, un despliegue realista requiere del orden de 50-60 GB de VRAM.
- GPU recomendadas: GPUs NVIDIA Blackwell (serie B200, RTX 50xx) son el objetivo natural del formato NVFP4 según los tags del repo; también cabe en A100 80 GB y H100 80 GB, aunque sin las ventajas de aceleración FP4 nativa.
- Cabe en consumer GPU: no en GPUs de 24 GB (RTX 4090) con esta cuantización; para consumer conviene usar la edición GGUF con cuantizaciones más agresivas (Q4, Q3), cuyo tamaño exacto no está documentado en la información disponible.
- Opciones de despliegue: vLLM y SGLang (ambos listados en los tags del repositorio), además de llama.cpp/Ollama vía la edición GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Marketing-NVFP4 | ~35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors NVFP4, GGUF | Fine-tune de marketing; sin benchmarks publicados |
| Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo generalista del que deriva; sin especialización de dominio |
| Qwen4-35B-A3B-Marketing-GGUF | ~35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Misma especialización, orientada a CPU y GPUs de consumo |
| Alternativas de marketing de otros autores | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- El modelo está entrenado y documentado únicamente en inglés; no se garantiza calidad en castellano ni en otros idiomas.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de la mejora frente al modelo base en tareas de marketing.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar datos de producto, cifras de mercado, claims publicitarios o referencias que no existen, lo que en marketing tiene implicaciones legales (publicidad engañosa).
- El dataset de entrenamiento no está documentado en composición ni tamaño, lo que impide evaluar sesgos de dominio (por ejemplo, sesgos culturales anglosajones o de sector).
- La cuantización NVFP4 puede degradar ligeramente la calidad frente a los pesos originales; no se han publicado evaluaciones comparativas.
- El formato NVFP4 requiere herramientas y GPUs compatibles (ModelOpt, Blackwell); en hardware no Blackwell el despliegue puede no ser eficiente o no estar soportado.
- El modelo tiene 0 descargas y 0 likes: no hay validación comunitaria ni casos de producción documentados.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegar en producción.
- Ausencia de documentación sobre tool calling y comportamiento agéntico: no se recomienda asumir soporte de function calling sin validación previa.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/zibaandishi/Qwen4-35B-A3B-Marketing-NVFP4
- Edición GGUF: https://huggingface.co/zibaandishi/Qwen4-35B-A3B-Marketing-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/zibaandishi
- Web del autor: https://zibaandishi.com/
- GitHub del autor: https://github.com/zibaandishi
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Papers referenciados en los tags: arXiv 2405.09673, arXiv 2312.03732, arXiv 2401.13586, arXiv 2310.05914, arXiv 2305.11206

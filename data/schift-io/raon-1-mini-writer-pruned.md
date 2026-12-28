# schift-io/Raon-1-mini-writer-pruned

## Resumen

Raon-1-mini-writer-pruned es un modelo de lenguaje especializado en escritura y corrección de textos en coreano, desarrollado por schift-io a partir del modelo base KRAFTON/Raon-1-mini. El modelo ha sido sometido a un proceso de poda de expertos MoE del 50% (de 128 a 64 expertos enrutados más 1 compartido), reduciendo el total de parámetros de aproximadamente 28,8B a unos 16,1B, manteniendo los parámetros activos en torno a 4,3B. El checkpoint resultante ocupa 19,5 GB en formato MXFP8/BF16, lo que supone una reducción del 40,5% respecto al original.

La relevancia de este modelo radica en su enfoque vertical: no es un modelo generalista, sino una herramienta afinada para cinco estilos de escritura profesional en coreano (prosa, informes, UX writing, copy de marketing y lenguaje hablado), controlable mediante un esquema de cabeceras de tres ejes (tarea, estilo y fuerza) que permite generar, editar o revisar textos con instrucciones explícitas. La arquitectura subyacente es un transformer híbrido de 25 capas (18 RDA + 7 MLA) con MoE, y se distribuye bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 25 capas (18 RDA + 7 MLA) con MoE |
| Parámetros totales | ~16,1B (64 expertos enrutados + 1 compartido) |
| Parámetros activos | ~4,3B (top-6 expertos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP8, BF16 |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de KRAFTON/Raon-1-mini, un transformer híbrido de 25 capas que combina 18 capas RDA (atención con decaimiento lineal) y 7 capas MLA (atención multi-cabeza latente), con una capa MoE de 128 expertos enrutados (top-6) más 1 experto compartido en 24 capas. Sobre esta base, schift-io aplicó un proceso de ajuste fino orientado a cinco estilos de escritura profesional en coreano, seguido de una poda del 50% de los expertos MoE (de 128 a 64 expertos enrutados), eliminando aquellos no utilizados en tareas de escritura y corrección. Posteriormente se realizó una fusión sin pérdida de los routers de las 24 capas y de los adaptadores LoRA.

El modelo se controla mediante un esquema unificado de cabeceras en el mensaje del usuario con tres ejes: `task` (generate, edit, review), `style` (prose, report, ui, marketing, spoken) y `strength` (low, medium, high, solo para edit), más campos opcionales `slot`, `tone` y `max_chars`. El autor reporta una cobertura de enrutamiento de estilos del 94,21% (frente al 100% del modelo original), con un rango por estilo de 92,3% a 95,2%. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en coreano para cinco estilos profesionales: prosa (artículos, columnas, ensayos), informes (estructura con conclusiones anticipadas), UX writing (botones, toasts, errores, onboarding), copy de marketing (landing, tarjetas de features, CTAs) y lenguaje hablado (conversación, FAQ, atención al cliente).
- Edición y corrección de textos existentes con tres niveles de intensidad: mínima (low), estándar (medium) y reescritura profunda (high, con compresión del 15-50%).
- Revisión de textos con diagnóstico de defectos de estilo, ortografía y palabras prohibidas, con formato de salida estructurado.
- Control de longitud mediante el parámetro `max_chars` para forzar salidas breves en slots de UI y marketing.
- Control de tono mediante cinco registros: plain (해라체), formal (합쇼체), polite (해요체), nominal (개조식) y casual (반말).
- Soporte de conversación multi-turno mediante plantilla de chat, con modo no-thinking obligatorio (`enable_thinking=False`).
- Capacidad de seguir instrucciones mediante cabeceras estructuradas en el mensaje del usuario.

## Casos de uso

- Corrección y pulido de documentación técnica en coreano: el modelo puede recibir borradores de documentación con `task: edit` y `strength: medium` para eliminar traducciones literales, pasivas innecesarias y expresiones vacías, manteniendo la estructura y los hechos del original. Es adecuado porque su entrenamiento específico en corrección evita las reformulaciones genéricas de modelos generalistas.
- Generación de microcopy para interfaces de producto: con `style: ui` y slots como `button`, `toast` o `error`, el modelo produce textos de 10 a 60 caracteres respetando el límite `max_chars`. Resulta útil para equipos de producto que necesitan cientos de cadenas consistentes en tono y longitud.
- Redacción de informes ejecutivos y de políticas: con `style: report` y `tone: nominal`, el modelo genera documentos con estructura de conclusión anticipada, resumen de puntos clave y análisis de cuestiones, siguiendo el formato de informe coreano de negocios.
- Creación de copy de marketing para landings y campañas: con `style: marketing` y slots como `landing_hero` o `banner_cta`, el modelo produce titulares y CTAs de 55 a 95 caracteres, evitando superlativos vacíos y priorizando valores concretos y cifras.
- Revisión automatizada de textos antes de publicación: con `task: review`, el modelo identifica defectos de estilo y palabras prohibidas (puntos medios, guiones largos, expresiones como "층위", "계기", "양상") y devuelve una lista de correcciones con justificación, integrable en pipelines editoriales.
- Atención al cliente en coreano con respuestas en lenguaje natural: con `style: spoken` y `tone: polite` o `casual`, el modelo genera respuestas conversacionales sin markdown ni registro escrito, adecuadas para FAQs y respuestas de soporte.
- Generación de contenido editorial y columnas: con `style: prose` y `tone: plain`, el modelo redacta artículos y ensayos con ritmo de frase completo y conexión lógica, eliminando traducciones literales y clichés abstractos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la cobertura de enrutamiento de estilos del 94,21% (rango 92,3%-95,2% por estilo), frente al 100% del modelo base sin podar.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en MXFP8/BF16 ocupa 19,5 GB, por lo que se requiere al menos 20-24 GB de VRAM para cargarlo completo en BF16. Con cuantización adicional (no especificada por el autor) podría reducirse, pero no hay datos disponibles.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para carga completa en BF16. En GPUs con menos de 24 GB sería necesaria cuantización adicional no documentada.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con carga completa en BF16; en GPUs de 16 GB requeriría cuantización no disponible en la información proporcionada.
- Opciones de despliegue: el modelo usa `custom_code` y se ejecuta con `transformers` (código de ejemplo incluido en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| schift-io/Raon-1-mini-writer-pruned | ~16,1B / ~4,3B | No disponible | Apache-2.0 | Escritura y corrección en coreano (5 estilos) |
| KRAFTON/Raon-1-mini | ~28,8B / ~4,3B | No disponible | Apache-2.0 | Modelo base generalista coreano |
| Otros modelos coreanos especializados | No disponible | No disponible | No disponible | No disponible |

La comparativa más directa es con el modelo base KRAFTON/Raon-1-mini: el pruned reduce parámetros totales un 44% (de 28,8B a 16,1B) y tamaño de checkpoint un 40,5% (de 32,7 GB a 19,5 GB), manteniendo los parámetros activos (~4,3B) y sacrificando un 5,79% de cobertura de enrutamiento de estilos (de 100% a 94,21%). No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado en coreano; aunque declara soporte de inglés, su entrenamiento y control de estilos están orientados al coreano, por lo que el rendimiento en inglés no está documentado.
- La poda del 50% de expertos MoE reduce la cobertura de enrutamiento de estilos del 100% al 94,21%, lo que implica que aproximadamente un 5,8% de las solicitudes pueden no enrutarse al estilo solicitado.
- El modelo requiere el uso de cabeceras estructuradas específicas y system prompts concretos para funcionar correctamente; fuera de ese esquema su comportamiento no está garantizado.
- Es obligatorio el modo no-thinking (`enable_thinking=False` y `set_reasoning_effort("none")`); no se documenta el comportamiento en modo thinking.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados que cuantifiquen la fidelidad factual.
- La longitud de contexto no está especificada, lo que dificulta planificar casos de uso con documentos largos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener restricciones adicionales no detalladas.
- El modelo tiene 119 descargas y 0 likes en el Hub, con fecha de creación 2026-12-25, lo que indica una validación comunitaria muy limitada.
- El uso de `custom_code` implica que la carga requiere `trust_remote_code=True`, con los riesgos de seguridad asociados.

## Enlaces

- Hugging Face: https://huggingface.co/schift-io/Raon-1-mini-writer-pruned
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini

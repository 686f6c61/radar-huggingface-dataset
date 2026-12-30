# omegaschwyz/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF

## Resumen

Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF es una cuantización GGUF en formato de múltiples archivos publicada por el usuario omegaschwyz, derivada del modelo base DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP, un ajuste fino multietapa y con fusión de modelos sobre Qwen 3.5 9B realizado por DavidAU y Nightmedia. El objetivo declarado del ajuste es elevar la inteligencia general y el seguimiento de instrucciones, además de eliminar los mecanismos de rechazo ("abliteration" o "heretic") para obtener respuestas sin filtros de contenido.

Con 8.953.803.264 parámetros de pesos según los metadatos del Hub, es un modelo de 9B orientado a inferencia local con cuantizaciones NEO Imatrix (regulares y MTP). El repositorio pesa 204,9 GB porque agrupa múltiples variantes de cuantización en un mismo espacio. La licencia declarada es Apache 2.0 y el pipeline es image-text-to-text, con etiqueta bfloat16 en los metadatos.

Su relevancia en el ecosistema open source es doble: por un lado, demuestra que la fusión y el ajuste de modelos de 9B pueden, según los benchmarks aportados por el autor, superar a modelos base de mayor tamaño en algunas tareas de razonamiento; por otro, ilustra el creciente uso de estos modelos sin censura para casos de uso de escritura creativa, rol y aplicaciones donde se quiere evitar el rechazo sistemático de consultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen 3.5) con capacidades multimodales según pipeline image-text-to-text; arquitectura interna no detallada en la información disponible |
| Parametros totales | 8.953.803.264 (≈8,95B) |
| Parametros activos | no disponible (no MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF NEO Imatrix en múltiples variantes, incluyendo MTP GGUF y cuantizaciones regulares; BF16/16-bit MTP GGUF; MTP Q6/Q8; referencias a mxfp8 y mxfp4 en los benchmarks |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en esta ficha) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino multietapa y una fusión multietapa (multi-stage merge) sobre Qwen 3.5 9B, realizado en hardware local por DavidAU y Nightmedia. El autor indica que se emplearon varios de sus propios ajustes finos de Qwen 3.5 9B como componentes de la fusión. El proceso incluye un paso de "Heretic" (abliteration) seguido de entrenamiento posterior, lo que se describe como "trained post Heretic'ing", de modo que el modelo no aplica rechazo de instrucciones.

Los metadatos del Hub indican el tag bfloat16 y el pipeline image-text-to-text, lo que sugiere soporte multimodal de entrada de imagen junto a texto, aunque la información disponible no detalla la arquitectura exacta del proyector visual ni los datos de entrenamiento. El autor menciona además una compactación del bloque de razonamiento (etiquetas think), con un análisis más intenso en modo thinking, y modos de razonamiento e instruct conmutables en la versión "plusIQ" del modelo base; no se aporta información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modo thinking y modo instruct.
- Redacción creativa, ficción y roleplay según las etiquetas declaradas (creative, writing, fiction, roleplaying).
- Programación (tag coder).
- Seguimiento de instrucciones reforzado mediante el ajuste multietapa.
- Conversación multi-turno (tag conversational).
- Capacidades multimodales de entrada texto-imagen según el pipeline declarado (image-text-to-text).
- Soporte de 16 idiomas: árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita.
- Modelo "uncensored/abliterated": no aplica rechazos ni filtros de contenido.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Escritura creativa y ficción: el modelo está específicamente ajustado para ficción y roleplay y no aplica rechazos de contenido, lo que lo hace adecuado para novelas, guiones o narrativa interactiva donde otros modelos censuran.
- Roleplay y mantenimiento de personajes: gracias a la etiqueta roleplaying y al ajuste de instrucciones, puede encarnar personajes en conversaciones multi-turno sin salirse del rol por políticas de seguridad.
- Generación de código local: el tag coder y el despliegue GGUF permiten ejecutarlo en estaciones de trabajo con GPU de consumo para autocompletado, revisión de código y scripts de automatización.
- Razonamiento asistido con presupuesto de cómputo controlado: el modo thinking compactado permite elegir entre razonamiento con etiquetas think y modo instruct sin razonamiento explícito según la tarea.
- Procesamiento multilingüe en 16 idiomas: atención al cliente, traducción y generación de contenido en español, árabe, chino, hindi y otros idiomas soportados.
- Análisis de imágenes con texto (image-text-to-text): clasificación, descripción y diálogo sobre imágenes en aplicaciones que integren el pipeline declarado.
- Experimentación en investigación sobre abliteration: el modelo sirve como referencia para estudiar el efecto del ajuste post-abliteration comparando con el Qwen3.5-9B-Instruct base cuyos resultados se publican.

## Benchmarks y rendimiento

Los resultados aportados por el autor en la model card se midieron en modo instruct con el arnés de pruebas habitual. La primera fila corresponde al nombre del modelo sin sufijo de cuantización (BF16).

| Modelo | Cuantización | ARC-C | ARC-E | BoolQ | HellaSwag | OBKQA | PIQA | WinoGrande |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic | BF16 | 0,649 | 0,832 | 0,895 | 0,713 | 0,482 | 0,783 | 0,699 |
| Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic | mxfp8 | 0,647 | 0,836 | 0,895 | 0,706 | 0,460 | 0,784 | 0,695 |
| Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic | mxfp4 | 0,640 | 0,824 | 0,886 | 0,703 | 0,468 | 0,780 | 0,691 |
| Qwen3.5-9B-Instruct (base, no heretic) | mxfp8 | 0,571 | 0,719 | 0,895 | 0,683 | 0,426 | 0,770 | 0,671 |
| Qwen3.8-27B (base, no heretic) | mxfp8 | 0,591 | 0,782 | 0,896 | 0,746 | 0,448 | 0,801 | 0,711 |
| Qwen3.8-27B (base, no heretic) | mxfp4 | 0,581 | 0,771 | 0,889 | 0,738 | 0,442 | 0,798 | 0,713 |
| Qwen3.6-27B-Instruct (base, no heretic) | mxfp8 | 0,647 | 0,803 | 0,910 | 0,773 | 0,450 | 0,806 | 0,742 |
| Qwen3.5-27B-Instruct (base, no heretic) | mxfp8 | 0,557 | 0,711 | 0,868 | 0,533 | 0,452 | 0,706 | 0,695 |
| Qwen3.6-35B-A3B-Instruct (base, no heretic) | mxfp8 | 0,581 | 0,757 | 0,892 | 0,751 | 0,428 | 0,803 | 0,688 |

El autor indica que el modelo supera las siete métricas frente a Qwen3.5-9B-Instruct y Qwen3.5-27B-Instruct, y que en algunas métricas iguala o supera a Qwen3.6-27B-Instruct y Qwen3.6-35B-A3B-Instruct, siempre con la salvedad de que eso no implica superar a los modelos de 27B en todas las tareas. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de ≈8,95B en GGUF, la memoria viene determinada por la cuantización elegida (Q6/Q8 en el rango alto y las variantes mxfp4/mxfp8 más ligeras según la model card).
- El repositorio completo ocupa 204,9 GB porque contiene múltiples cuantizaciones; descargar solo la variante deseada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabida en GPU de consumo: no confirmada en la información disponible; las variantes de cuantización reducidas están pensadas para despliegue local según el contexto del proyecto.
- Opciones de despliegue: llama.cpp y compatible con endpoints (tag endpoints_compatible); vLLM, Ollama y TGI no se mencionan explícitamente.
- Latencia y throughput estimados: no disponibles; el autor destaca las variantes MTP (Multi-Token Prediction) como opción rápida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks (ARC-C / HellaSwag) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Defiant Fable 9B, GGUF) | ≈8,95B | no disponible | 0,647–0,649 / 0,703–0,713 | apache-2.0 | Hugging Face (GGUF) |
| Qwen3.5-9B-Instruct | 9B | no disponible | 0,571 / 0,683 (mxfp8) | no disponible | base no heretic |
| Qwen3.5-27B-Instruct | 27B | no disponible | 0,557 / 0,533 (mxfp8) | no disponible | base no heretic |
| Qwen3.6-27B-Instruct | 27B | no disponible | 0,647 / 0,773 (mxfp8) | no disponible | base no heretic |

La comparación se basa exclusivamente en las tablas de benchmarks publicadas por el autor del ajuste; no se dispone de datos de contexto ni de otros modelos comparables de la misma categoría sin censura.

## Limitaciones y advertencias

- El modelo está "abliterated/heretic" y entrenado después de eliminar los rechazos: responde a instrucciones sin aplicar filtros de seguridad, lo que supone un riesgo en producción si no se acompaña de moderación externa.
- Riesgo de alucinación no cuantificado en la información disponible; como cualquier modelo ajustado mediante fusión, puede producir contenido plausible pero incorrecto.
- Longitud de contexto no especificada.
- El autor advierte explícitamente de que superar algunas métricas de Qwen3.5-27B no implica un rendimiento superior en todas las tareas.
- Los benchmarks están medidos en modo instruct con un arnés concreto; el propio autor señala que en modo thinking los resultados cambian y no reflejan todo su potencial.
- Licencia Apache 2.0 declarada en el Hub, pero el modelo deriva de Qwen 3.5 y de ajustes de terceros: conviene revisar las condiciones de los modelos base antes de uso comercial.
- Descargas y likes en 0 en el momento de la consulta: sin validación comunitaria previa.
- Repositorio de 204,9 GB con múltiples cuantizaciones: es necesario seleccionar archivos concretos para evitar descargas innecesarias.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/omegaschwyz/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Perfil del autor del ajuste: https://huggingface.co/DavidAU
- Colecciones de DavidAU: https://huggingface.co/DavidAU/collections
- Modelos en tendencia de DavidAU: https://huggingface.co/models?sort=trending&search=DavidAU
- FAQs y soporte: https://huggingface.co/DavidAU/support
- Modelo de 27B mencionado por el autor: https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF

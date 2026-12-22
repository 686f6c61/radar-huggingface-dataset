# TheDrummer/Amuse-Glummer-30B-v1

## Resumen

Amuse Glummer 30B v1 es un ajuste fino (finetune) del modelo base Muse Glimmer 1.5 30B de Meta, publicado por el usuario TheDrummer en Hugging Face. Su objetivo declarado es mejorar la escritura creativa —prosa, narrativa y adherencia a personajes— ampliando al mismo tiempo la capacidad del modelo para abordar temáticas y temas más difíciles o sensibles. El modelo cuenta con 29.776.626.688 parámetros (aproximadamente 30B) en pesos safetensors, con un tamaño de repositorio de 59,6 GB, lo que indica pesos en precisión de 16 bits.

La relevancia de este lanzamiento reside en su especialización: no es un modelo generalista, sino un derivado orientado a generación creativa de alta fidelidad, con soporte de razonamiento mediante etiquetas think y un template de chat específico ("Muse chat template") cuyo esfuerzo por defecto se ha fijado en `medium`. Al estar construido sobre un modelo base de 30B, ofrece un equilibrio entre capacidad expresiva y requisitos de hardware moderados para su escala.

La información pública disponible es limitada: la model card no detalla la licencia, los idiomas soportados ni los datos de entrenamiento, y no se han publicado resultados de benchmarks. Esta ficha recoge únicamente los datos verificables de los metadatos del Hub y de la model card, marcando explícitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Muse Glimmer 1.5 30B; tag de arquitectura `muse_glimmer`) |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existe version GGUF publicada por bartowski |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica "Contact me for commercial use") |
| Formato de pesos | safetensors (pesos completos); GGUF disponible en repo de terceros |

## Arquitectura y entrenamiento

El modelo es un finetune del modelo base `meta-models/Muse-Glimmer-1.5-30B`, según los metadatos del Hub (`base_model:finetune`). No se proporciona en la model card información sobre la arquitectura interna (tipo de transformer, mecanismos de atención, si emplea MoE o arquitectura híbrida), ni sobre el número de tokens de entrenamiento, la composición del dataset o el uso de técnicas como RLHF o DPO.

La model card sí menciona que el modelo utiliza un template de chat propio ("Muse chat template") con niveles de esfuerzo de razonamiento, y que el esfuerzo por defecto se cambió a `medium`. Se advierte que el razonamiento funciona, pero que el nivel `xhigh` podría presentar problemas. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto orientada a escritura creativa: prosa, narrativa y storywriting, según la descripción del autor.
- Adherencia a personajes (character adherence), pensada para roleplay y ficción con personajes consistentes.
- Manejo ampliado de temáticas difíciles o sensibles respecto al modelo base.
- Razonamiento mediante etiquetas think, con niveles de esfuerzo configurables (por defecto `medium`; `xhigh` puede dar problemas).
- Template de chat específico ("Muse chat template") para formatear conversaciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.
- Modo thinking: sí, con niveles de esfuerzo (ver arriba).

## Casos de uso

- Escritura creativa y narrativa: el modelo está específicamente ajustado para mejorar prosa y storywriting, por lo que es adecuado para generar relatos, capítulos o borradores literarios con coherencia estilística.
- Roleplay y personajes de ficción: la adherencia a personajes es uno de los objetivos declarados del finetune, lo que lo hace útil en aplicaciones de chat con personajes persistentes.
- Asistencia a guionistas y autores: como herramienta de generación de diálogos y escenas, aprovechando su capacidad para mantener voces de personaje diferenciadas.
- Exploración de temáticas complejas: el autor indica que amplía la capacidad de trabajar con temas difíciles, lo que resulta útil en ficción adulta o narrativa de género oscuro.
- Prototipado de aplicaciones de chat con razonamiento: el soporte de etiquetas think y niveles de esfuerzo permite integrarlo en flujos donde se requiera razonamiento visible, con la precaución de no usar `xhigh`.
- Experimentación e investigación en finetunes: al ser un modelo derivado de 30B con pesos safetensors y GGUF disponibles, sirve como base para estudiar técnicas de ajuste orientadas a estilo y creatividad.
- Despliegue local con cuantización: la existencia de una versión GGUF publicada por bartowski facilita su uso en entornos con GPU de consumo mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Por el tamaño de parámetros (~30B) y el tamaño del repo (59,6 GB en safetensors), la inferencia en 16 bits requeriría del orden de 60 GB de VRAM; en cuantizaciones GGUF de 4-8 bits el requisito se reduciría aproximadamente a 16-32 GB, aunque estos valores son estimaciones basadas en el tamaño y no cifras publicadas por el autor.
- GPU recomendadas: no disponible. Por escala, serían necesarias GPUs de datacenter (A100 80GB, H100) para precisión completa, o GPUs de consumo de gama alta con cuantización.
- ¿Cabe en consumer GPU?: no confirmado; con cuantización GGUF podría caber en GPUs de 24 GB o superiores, pero no hay datos oficiales.
- Opciones de despliegue: existe versión GGUF (bartowski/TheDrummer_Amuse-Glummer-30B-v1-GGUF), lo que habilita llama.cpp y Ollama. Soporte de vLLM o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Amuse Glummer 30B v1 | ~30B | no disponible | no disponible (contacto para uso comercial) | Hugging Face (safetensors + GGUF de terceros) | Finetune creativo de Muse Glimmer 1.5 30B |
| Muse Glimmer 1.5 30B (base) | ~30B | no disponible | no disponible | Hugging Face (meta-models) | Modelo base del que deriva |
| Alternativas de 30B para escritura creativa | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría; los datos de rendimiento, contexto y licencia de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos específicos.
- Riesgo de alucinación: no cuantificado; al ser un modelo orientado a ficción, la generación de contenido inventado es esperable por diseño.
- Limitaciones de contexto o idioma: no disponible; no se especifica ventana de contexto ni idiomas soportados.
- Restricciones de licencia: la licencia no está declarada en el Hub y el autor indica explícitamente "Contact me for commercial use", por lo que el uso comercial requiere contacto previo con el autor.
- El nivel de esfuerzo de razonamiento `xhigh` "might have issues" según la model card; se recomienda usar `medium` (valor por defecto) o niveles inferiores.
- El modelo está etiquetado con `region:us` y no tiene descargas registradas en el momento de la consulta; su adopción y soporte comunitario son limitados.
- Es un finetune de un modelo base de terceros (Meta), por lo que las restricciones del modelo base podrían aplicar adicionalmente, aunque no se detallan.
- No hay benchmarks publicados que permitan evaluar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Hugging Face (GGUF, bartowski): https://huggingface.co/bartowski/TheDrummer_Amuse-Glummer-30B-v1-GGUF
- Repositorio del autor: https://huggingface.co/TheDrummer
- Demo / prueba en línea (BeaverNet): https://net.beaverai.org/
- Discord de BeaverAI: https://discord.gg/BeaverAI
- Patreon del autor: https://www.patreon.com/TheDrummer
- Kitani (API serverless): https://kitani.ai/
- Canales de contacto del autor: https://linktr.ee/thelocaldrummer
- Hoja de samplers comunitarios: https://docs.google.com/spreadsheets/d/1wil6YEHTnQP3DO9EF35ImQMY3lbmRt5_ns-LJavUqwQ
- Formulario para compartir samplers: https://docs.google.com/forms/d/e/1FAIpQLSfeiOeLbNt-xc8tr0BopJ4KawMm3YrLGD5mYLjZqg8ehl35BQ/viewform
- Feedback en Discord: https://discord.com/channels/1238219753324281886/1584180790705520741

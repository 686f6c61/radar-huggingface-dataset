# SicariusSicariiStuff/Catgirl_Assistant_30B

## Resumen

Catgirl_Assistant_30B es un ajuste fino (fine-tune) de un modelo base de aproximadamente 30B de parámetros, publicado por SicariusSicariiStuff en Hugging Face el 31 de diciembre de 2026. El modelo está orientado a la creación de un asistente conversacional con persona de "catgirl" (nekomimi), focalizado en chat, roleplay, escritura creativa y generación de historias, con una etiqueta explícita de "uncensored" que sugiere ausencia de filtros de contenido habituales.

El modelo se distribuye en formato safetensors y bfloat16, con un tamaño de repositorio de 59,6 GB y 29.776.626.688 parámetros totales. La arquitectura declarada en los metadatos de la model card es "muse_glimmer", un identificador que no corresponde a ninguna arquitectura de transformer pública ampliamente conocida, y el campo `base_model` contiene un marcador de plantilla sin sustituir (`YOUR_ORG/YOUR_30B_BASE_MODEL`), lo que impide determinar el modelo progenitor.

La relevancia de esta ficha es limitada: el modelo registra 0 descargas y 1 like en el momento de la consulta, no dispone de benchmarks, y su model card está incompleta ("Model card soon to come"). Se documenta por completitud y como ejemplo de ajustes finos de nicho, pero no se recomienda su uso en entornos de producción sin validación exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (identificador no estandarizado; no disponible como arquitectura concreta) |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

No se ha publicado información técnica sobre la arquitectura interna del modelo. El campo `architectures` de los metadatos del Hub indica "muse_glimmer", pero no aparece documentación que describa si se trata de un transformer denso, un modelo de mezcla de expertos (MoE) o una arquitectura híbrida. Con 29,8B de parámetros y pesos en bfloat16, el modelo tiene un tamaño en disco de aproximadamente 59,6 GB, coherente con un modelo denso de esa escala.

Tampoco se detallan los datos de entrenamiento: la model card cita como dataset `SicariusSicariiStuff/UBW_Tapestries`, pero no se especifica composición, número de tokens, ni si se aplicaron técnicas de alineación como RLHF o DPO. El campo `base_model` contiene un marcador de plantilla sin sustituir, por lo que se desconoce el modelo preentrenado sobre el que se realizó el ajuste. No se documenta ninguna innovación técnica (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en inglés orientada a chat y roleplay con persona de catgirl.
- Escritura creativa y generación de historias (tags "creative writing", "fiction writing", "story generation").
- Descripción de personaje con rasgos tipo nekomimi/kemonomimi, kawaii y tsundere, según los tags del modelo.
- Modo "uncensored": el autor etiqueta el modelo como sin censura, lo que implica menor restricción en contenido sensible.
- Razonamiento matemático, visión, audio, tool calling y function calling: no documentados; no hay indicios en los metadatos de que los soporte.
- Capacidades multilingües: limitadas a inglés según el campo `language`.
- Capacidades de agente y razonamiento multi-paso: no disponibles.

## Casos de uso

- Asistente conversacional de personaje para entornos lúdicos: el modelo puede mantener diálogos multi-turno en inglés con una persona consistente de catgirl, adecuado para aplicaciones de chat de entretenimiento.
- Roleplay narrativo en plataformas de ficción interactiva: por su orientación a "roleplaying" y "story generation", encaja en aplicaciones donde el usuario coescribe una historia con un personaje.
- Generación de ficción corta en inglés: puede producir relatos y escenas creativas, aunque sin datos de calidad ni benchmarks que respalden el rendimiento.
- Prototipado de personajes para videojuegos o visual novels: permite generar diálogos con voz de personaje de forma iterativa durante el diseño.
- Experimentación académica sobre ajustes finos de modelos de 30B con personas de nicho: útil como caso de estudio de fine-tuning sobre datasets propios (en este caso, `UBW_Tapestries`).
- Base para ajustes posteriores de la comunidad: con licencia Apache 2.0 y pesos en safetensors, puede servir de punto de partida para otros fine-tunes, siempre que se valide primero su calidad.
- Atención al cliente o generación de código: no se recomienda; no hay soporte documentado de tool calling ni benchmarks que avalen precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 60 GB solo para pesos, más overhead de contexto y estados KV; en la práctica, más de 64 GB.
- VRAM estimada con cuantización de 8 bits: en torno a 30-32 GB, viable en una A6000 48GB o A100 40GB (no verificado, al no haber versiones cuantizadas publicadas).
- VRAM estimada con cuantización de 4 bits: en torno a 16-18 GB, viable en una RTX 4090 de 24 GB; no obstante, no existen conversiones GGUF oficiales en el repositorio.
- GPU recomendadas para bfloat16 nativo: A100 80GB, H100 80GB o configuraciones multi-GPU.
- GPU de consumo: no cabe en RTX 3090/4070/4080 sin cuantización agresiva; en RTX 4090 solo con cuantización de 4 bits no oficial.
- Opciones de despliegue: vLLM, TGI o llama.cpp podrían servir los pesos safetensors si la arquitectura "muse_glimmer" resulta compatible con transformers; no se documenta ninguna integración específica y la viabilidad no está confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Catgirl_Assistant_30B | ~29,8B | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Fine-tunes de rol/creativo de ~30B (p. ej. derivados de LLaMA 30B/Mistral 32B) | 7B-32B | 4K-32K típicamente | variable | no disponible como comparación concreta |
| Modelos de personaje en 7B-13B de la comunidad | 7B-13B | 4K-8K típicamente | variable | no disponible como comparación concreta |

No se dispone de modelos comparables concretos con datos verificables en la información proporcionada; los identificadores de la comparativa son genéricos y no deben tomarse como benchmarks.

## Limitaciones y advertencias

- La model card está marcada como "Model card soon to come": no hay documentación técnica, instrucciones de uso ni ejemplos de prompting.
- El campo `base_model` contiene un marcador sin sustituir (`YOUR_ORG/YOUR_30B_BASE_MODEL`), lo que impide rastrear el modelo base y verificar su procedencia.
- La arquitectura declarada ("muse_glimmer") no es estándar; es posible que los pesos no carguen en frameworks convencionales sin código personalizado.
- Modo "uncensored": mayor riesgo de contenido no deseado, dañino o sensible; no se recomienda su despliegue sin filtros adicionales.
- Idiomas: solo inglés; no hay soporte documentado de castellano u otras lenguas.
- Sin benchmarks publicados ni validación de calidad; 0 descargas y 1 like indican ausencia de escrutinio de la comunidad.
- Riesgo de alucinación: no cuantificado; no hay información sobre calibración ni pruebas de fidelidad.
- Licencia Apache 2.0: permite uso comercial, pero no exime de responsabilidad sobre el contenido generado ni sobre la procedencia de los datos de entrenamiento (no documentada).
- El dataset de entrenamiento (`UBW_Tapestries`) no está descrito en la información disponible; se desconoce su composición, tamaño o posibles restricciones.
- En producción, la ausencia de documentación sobre contexto, cuantización y compatibilidad de frameworks limita la planificación de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/SicariusSicariiStuff/Catgirl_Assistant_30B
- Dataset citado: https://huggingface.co/datasets/SicariusSicariiStuff/UBW_Tapestries
- Colección "Most of my models - in order": https://huggingface.co/collections/SicariusSicariiStuff/most-of-my-models-in-order
- Colección "Impish-models": https://huggingface.co/collections/SicariusSicariiStuff/impish-models

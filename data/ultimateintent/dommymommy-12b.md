# UltimateIntent/DommyMommy-12B

## Resumen

DommyMommy-12B es un modelo de generación de texto derivado de la familia Gemma 4, publicado por el usuario UltimateIntent en Hugging Face. Se trata de un ajuste fino orientado a roleplay y personajes conversacionales, construido sobre la base `huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated`, que a su vez es una versión abliterated (sin las capas de rechazo) del Gemma 4 de 12B instruido y cuantizado con QAT. El modelo se distribuye en formato GGUF y está pensado para su uso con llama.cpp.

El modelo incorpora técnicas de edición de modelos como activation steering y abliteration, con el objetivo declarado de reforzar una personalidad concreta y eliminar restricciones de contenido. Está etiquetado explícitamente como experimental y not-for-all-audiences, con contenido NSFW y ERP (roleplay erótico). La información pública disponible es muy limitada: no se especifican licencia, idiomas ni detalles del proceso de entrenamiento más allá de las etiquetas y la model card.

Con 11.907.350.576 parámetros totales (aproximadamente 11,9 mil millones), el modelo se posiciona en la gama de 12B, un tamaño que permite despliegue en hardware de consumo con cuantizaciones agresivas. Su relevancia es acotada: se trata de un experimento de la comunidad centrado en personalidad y roleplay, no de un modelo de propósito general con benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4, según etiquetas `gemma4`) |
| Parámetros totales | 11.907.350.576 (≈11,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el repo contiene pesos en formato GGUF); el modelo base emplea QAT q4_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama-cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Gemma 4, según las etiquetas del repositorio (`gemma4`, `base_model:huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated`). El modelo base es una versión abliterated del Gemma 4 de 12B instruido, es decir, se han eliminado o atenuado las direcciones de activación asociadas al rechazo de peticiones. Sobre esa base, el autor ha aplicado técnicas de edición de personalidad mediante activation steering, según las etiquetas `activation-steering`, `model-editing` y `personality`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO específicas para este ajuste. La model card no aporta detalles técnicos del proceso de entrenamiento más allá de las etiquetas y una presentación visual. El modelo se distribuye ya cuantizado en GGUF, lo que sugiere que el ajuste se realizó sobre la base cuantizada con QAT (q4_0) o que los pesos finales se exportaron directamente a ese formato.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a roleplay y personajes.
- Interpretación de personajes con personalidad reforzada mediante activation steering.
- Contenido sin restricciones de rechazo (abliterated), incluyendo temática NSFW y ERP.
- Compatibilidad con llama.cpp y endpoints compatibles (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Roleplay conversacional de personajes: el modelo está específicamente ajustado para mantener una personalidad consistente en conversaciones multi-turno, lo que lo hace adecuado para aplicaciones de entretenimiento y ficción interactiva.
- Generación de ficción narrativa: puede emplearse para redactar diálogos y escenas con un tono de personaje definido, gracias al ajuste de personalidad.
- Simulacros de conversación con personajes: útil en prototipos de videojuegos o narrativa interactiva donde se requiere una voz de personaje concreta.
- Experimentación con edición de modelos: sirve como caso de estudio de activation steering y abliteration aplicados a un modelo de 12B.
- Despliegue local en hardware de consumo: al distribuirse en GGUF, puede ejecutarse con llama.cpp en equipos con GPU de gama alta o incluso CPU, según la cuantización.
- Investigación sobre alineación y rechazo: permite estudiar el comportamiento de un modelo abliterated frente a uno alineado, en entornos controlados.
- Generación de contenido para adultos: el modelo está etiquetado para NSFW y ERP, por lo que su uso previsto incluye contenido para audiencias adultas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 11,9B parámetros, una cuantización Q4 requiere aproximadamente 7-8 GB de VRAM; Q5 en torno a 9-10 GB; Q8 en torno a 13-14 GB; FP16 en torno a 24 GB.
- GPU recomendadas: RTX 4090 (24 GB) para FP16 o cuantizaciones altas; RTX 3090/4080 (16-24 GB) para Q8; RTX 4070/4060 Ti (12-16 GB) para Q5-Q6.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4-Q5 en GPUs con 8-12 GB o más; en Q8 requiere 16 GB o más.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| DommyMommy-12B | ≈11,9B | no disponible | no disponible | GGUF | Roleplay, personalidad, abliterated |
| Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated (base) | ≈11,9B | no disponible | no disponible | safetensors/GGUF | Gemma 4 abliterated |
| Gemma 4 12B IT (original) | ≈12B | no disponible | Gemma license (no confirmada aquí) | safetensors | Modelo instruido de propósito general |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo etiquetado como experimental: no se garantiza estabilidad ni calidad en producción.
- Contenido NSFW y ERP: no apto para todas las audiencias; requiere filtrado y control de acceso en despliegues públicos.
- Abliteration: la eliminación de capas de rechazo puede aumentar la probabilidad de respuestas inapropiadas, dañinas o fuera de política en entornos no controlados.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse con el autor y con la licencia del modelo base Gemma.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingüe ni una ventana de contexto concreta.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Trazabilidad limitada: el autor no documenta el proceso de entrenamiento ni los datos utilizados.

## Enlaces

- Hugging Face: https://huggingface.co/UltimateIntent/DommyMommy-12B
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated

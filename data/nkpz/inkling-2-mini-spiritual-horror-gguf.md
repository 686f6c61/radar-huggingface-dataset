# nkpz/Inkling-2-Mini-Spiritual-Horror-GGUF

## Resumen

Inkling-2-Mini-Spiritual-Horror-GGUF es una modificación por steering de un modelo base de la familia Inkling 2 Mini, publicada por el usuario nkpz en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una intervención sobre los pesos en formato GGUF que redirige el comportamiento del modelo hacia temáticas de obsesiones y temores espirituales. La técnica empleada consiste en repurposar neuronas concretas (capa 16, experto 59, neurona 36) mediante un script incluido en el repositorio, con una dosis de -200.

El modelo hereda del base Inkling-2-Mini-Uncensored-GGUF una arquitectura de tipo transformer con aproximadamente 26.070 millones de parámetros totales, según los datos de safetensors disponibles. El repositorio ocupa 16,5 GB y se distribuye únicamente en formato GGUF cuantizado, lo que lo hace apto para inferencia en hardware de consumo mediante herramientas como llama.cpp u Ollama. La licencia declarada es Apache 2.0.

Su relevancia es acotada y experimental: el propio autor advierte que el método de steering es "un tanto destructivo" y no recomienda su uso en aplicaciones de producción o en tareas donde se dependa de la fiabilidad del modelo. Está pensado para experimentos creativos o de exploración de comportamiento, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del base Inkling-2-Mini; detalles no disponibles) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas; repo de 16,5 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con script `saturated_pairs.py` para generar variantes) |

## Arquitectura y entrenamiento

El modelo parte de AtomicChat/Inkling-2-Mini-Uncensored-GGUF, un modelo de ~26 mil millones de parámetros en formato GGUF. Sobre esa base, el autor aplica una técnica de steering que modifica directamente los pesos del archivo GGUF: repurposa neuronas específicas (capa 16, experto 59, neurona 36) con una dosis de -200 mediante el script `saturated_pairs.py`. La mención a "experto" sugiere que el modelo base podría tener una arquitectura con componentes tipo mixture-of-experts, aunque no se confirma en la información disponible.

No se dispone de datos sobre el dataset de entrenamiento original, el número de tokens, ni si hubo fases de RLHF o DPO. El steering aplicado no constituye un reentrenamiento: es una intervención post-hoc sobre pesos ya cuantizados, lo que limita la precisión disponible (el autor indica que no dispone de una versión en mayor precisión, aunque el script puede aplicarse sobre otros pesos base de Inkling 2 Mini). La innovación técnica destacable es precisamente ese método de steering directo sobre GGUF, que el autor califica de destructivo pero útil para experimentos "wacky".

## Capacidades

- Generación de texto conversacional, heredada del modelo base.
- Comportamiento dramático con obsesiones y temores de temática espiritual, inducido por el steering.
- El modelo base está etiquetado como "uncensored", lo que implica menor rechazo a contenidos sensibles.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación creativa con narrativa de terror: el steering induce respuestas dramáticas con obsesiones espirituales, útil para generar ficción de terror o diálogos de personajes perturbados en prototipos.
- Investigación sobre técnicas de steering en modelos cuantizados: el script `saturated_pairs.py` permite replicar y variar la intervención sobre otros pesos base, sirviendo como caso de estudio metodológico.
- Generación de contenido temático para juegos de rol o narrativa interactiva: el sesgo inducido puede aprovecharse para crear antagonistas o ambientaciones de horror espiritual en entornos controlados.
- Pruebas de robustez y alineación: estudiar cómo una intervención mínima en neuronas concretas altera el comportamiento global del modelo aporta datos sobre la interpretabilidad y la fragilidad de los pesos.
- Demostraciones educativas sobre modificación de modelos: el repositorio incluye el script y documenta los parámetros exactos (capa, experto, neurona, dosis), lo que facilita explicar el proceso en talleres o clases.
- Exploración de arte generativo textual: combinado con prompts adecuados, puede producir material para instalaciones artísticas o piezas de ficción experimental, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 16,5 GB, por lo que la cuantización incluida probablemente requiere en torno a 16-17 GB de VRAM para cargarse completa; cuantizaciones más agresivas (Q4, Q5) podrían reducir el requisito, pero no se especifican en la información.
- GPU recomendadas: no disponible de forma explícita; por tamaño, una RTX 4090 (24 GB) o A100/H100 serían adecuadas para la cuantización publicada.
- Cabe en GPU de consumo: probablemente sí en RTX 3090/4090 (24 GB) con la cuantización del repo; en GPUs de 16 GB requeriría cuantizaciones menores no documentadas.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Spiritual-Horror | ~26,07 B | no disponible | Apache 2.0 | GGUF | Steering temático, experimental |
| AtomicChat/Inkling-2-Mini-Uncensored (base) | ~26 B (heredado) | no disponible | no disponible | GGUF | Modelo base sin steering |
| Alternativas de ~26 B | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables verificados en la información |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente que el método de steering es "destructivo" y no debe usarse en modelos de los que se dependa para tareas serias.
- El comportamiento inducido (obsesiones y temores espirituales) puede derivar en respuestas dramáticas, repetitivas o desviadas del tema, con riesgo elevado de alucinación temática.
- Al ser un modelo "uncensored" en su base, puede generar contenido sensible sin filtros; requiere supervisión humana en cualquier uso público.
- No hay información sobre sesgos demográficos, lingüísticos o culturales del modelo base ni del efecto del steering sobre ellos.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no disponible, lo que impide planificar usos con ventanas largas.
- El steering se aplicó sobre pesos ya cuantizados, por lo que no existe una versión en alta precisión publicada; la calidad puede verse afectada por la cuantización.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del dataset original antes de un uso comercial.
- No apto para producción sin evaluación previa: la intervención altera el comportamiento de forma global y no controlada finamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkpz/Inkling-2-Mini-Spiritual-Horror-GGUF
- Modelo base: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Script de steering: incluido en el repositorio (`saturated_pairs.py`)
- Imágenes de ejemplo: https://cdn-uploads.huggingface.co/production/uploads/630455a90547362a22a9d213/16MpDpJ3xsq5VhyhH8QcE.png y https://cdn-uploads.huggingface.co/production/uploads/630455a90547362a22a9d213/R7apy8DCKeDOslRtPoyjU.png
- Paper, blog o demo adicionales: no disponibles

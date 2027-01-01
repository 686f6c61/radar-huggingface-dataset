# SLM-Records/DedeProGames__cosmo.0

## Resumen

cosmo.0 es un modelo de lenguaje de arquitectura Llama con 34,6 millones de parámetros, publicado en Hugging Face bajo el identificador SLM-Records/DedeProGames__cosmo.0, que apunta como repositorio original a DedeProGames/cosmo.0. Se trata de un modelo de generación de texto orientado a conversación, entrenado sobre 5.000 millones de tokens procedentes de los conjuntos FineWeb-Edu y DCLM-Edu, ambos corpus educativos en inglés diseñados para el entrenamiento de modelos pequeños con datos de alta calidad.

Su relevancia radica en su escala reducida: con 34,6 M de parámetros y un repositorio de 0,1 GB en formato safetensors, está pensado para experimentación, prototipado rápido, investigación en modelos de lenguaje pequeños (SLM) y despliegue en entornos con recursos muy limitados, incluidos dispositivos de un solo núcleo o GPUs de gama baja. No obstante, la model card no proporciona información sobre longitud de contexto, licencia, idiomas ni cuantizaciones disponibles, lo que limita su evaluación para producción.

El modelo se publica sin métricas de benchmarks ni detalles de entrenamiento más allá del volumen y la fuente de los datos, por lo que cualquier uso en producción requeriría una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 34.611.712 (34,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

cosmo.0 emplea una arquitectura Llama estándar, es decir, un transformer decoder-only con atención causal y normalización RMSNorm, según se desprende de la etiqueta `llama` de la model card. Con 34,6 millones de parámetros, se sitúa en la categoría de modelos de lenguaje muy pequeños, sin mezcla de expertos ni componentes híbridos. No se especifican número de capas, dimensión del modelo, número de cabezas de atención ni tamaño de vocabulario.

El entrenamiento se realizó sobre 5.000 millones de tokens extraídos de FineWeb-Edu y DCLM-Edu, dos colecciones de texto educativo en inglés filtradas por calidad. No se indica la proporción entre ambos conjuntos, la duración del entrenamiento, el hardware utilizado, ni si hubo fases de ajuste fino supervisado, RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional como decodificación especulativa, atención lineal o ventana deslizante.

## Capacidades

- Generación de texto autoregresiva en inglés (según la fuente de entrenamiento; no confirmado oficialmente).
- Orientación conversacional, según la etiqueta `conversational` del repositorio.
- Capacidad muy limitada para razonamiento complejo, matemáticas y código debido al tamaño del modelo.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; los datos de entrenamiento son únicamente en inglés.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Prototipado de pipelines de generación de texto: por su tamaño (34,6 M de parámetros) y formato safetensors, permite cargar el modelo en una fracción de segundo y probar flujos de inferencia en local antes de escalar a modelos mayores.
- Investigación en modelos de lenguaje pequeños: adecuado como línea base para estudiar curvas de escalado, efectos del filtrado de datos educativos (FineWeb-Edu, DCLM-Edu) o técnicas de destilación.
- Experimentos de ajuste fino en entornos académicos: con 0,1 GB de pesos, el fine-tuning completo cabe en una GPU de consumo, lo que facilita clases prácticas y experimentos reproducibles.
- Generación de texto en dispositivos con recursos restringidos: puede ejecutarse en CPU para tareas de completado corto o generación de texto exploratoria en entornos sin GPU.
- Evaluación comparativa de corpus educativos: sirve para medir cómo afectan distintas mezclas de FineWeb-Edu y DCLM-Edu a la calidad del texto generado en modelos de escala reducida.
- Filtrado o preprocesado de datos con modelos diminutos: para tareas de puntuación rápida de textos o generación de metadatos simples en lotes grandes, donde el coste por token prima sobre la calidad.
- Demostraciones educativas de arquitectura Llama: al ser un transformer Llama pequeño en safetensors, es útil para ilustrar el funcionamiento interno de la arquitectura con pesos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 138 MB solo de pesos (34,6 M × 4 bytes), más activaciones y caché KV, que dependen de la longitud de contexto no documentada.
- VRAM estimada en fp16/bf16: aproximadamente 70 MB de pesos; en int8, unos 35 MB.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU de consumo (GTX 1060, RTX 3060, RTX 4090) es sobrada para inferencia.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos con al menos unos cientos de MB de memoria libre, siempre que la longitud de contexto sea moderada.
- Opciones de despliegue: al estar en safetensors con arquitectura Llama, es compatible con bibliotecas estándar como Transformers, vLLM (si la arquitectura y configuración lo permiten) y, tras conversión a GGUF, con llama.cpp y Ollama. No se proporcionan pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles; con 34,6 M de parámetros se espera una generación muy rápida en CPU y prácticamente instantánea en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cosmo.0 | 34,6 M | no disponible | no disponible | Hugging Face (safetensors) | Entrenado en FineWeb-Edu + DCLM-Edu |
| SmolLM2-135M | 135 M | 8.192 tokens (según documentación pública de HuggingFaceTB) | Apache 2.0 (según documentación pública) | Hugging Face | ~4 veces más grande; benchmarks públicos |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens (según documentación pública) | Apache 2.0 (según documentación pública) | Hugging Face | Escala muy superior; no comparable directamente |
| Modelos comparables de 30-50 M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

La comparación directa con modelos de la misma escala (30-50 M de parámetros) no está disponible en la información proporcionada; los modelos citados son referencias de escala superior cuyos datos provienen de documentación pública y deben verificarse antes de usarse.

## Limitaciones y advertencias

- Capacidad muy limitada: con 34,6 M de parámetros, el modelo no puede abordar razonamiento complejo, matemáticas avanzadas, generación de código fiable ni conversaciones largas con coherencia sostenida, tal como reconoce la propia model card.
- Riesgo alto de alucinación y de texto incoherente en prompts largos o dominios fuera del corpus educativo.
- Sesgos conocidos: no documentados; al entrenarse sobre corpus web educativos filtrados, puede heredar sesgos de esas fuentes, pero no hay análisis publicado.
- Idioma: los datos de entrenamiento son en inglés (FineWeb-Edu y DCLM-Edu); no hay evidencia de capacidades multilingües y la model card no declara idiomas soportados.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, por lo que no se puede garantizar el comportamiento en prompts largos.
- Licencia no disponible: no se indica la licencia, lo que impide confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue en producción.
- Sin benchmarks: no existen métricas publicadas que permitan estimar su calidad frente a alternativas.
- Repositorio de terceros: el identificador SLM-Records/DedeProGames__cosmo.0 parece ser un espejo o espejo de agregación del repositorio original DedeProGames/cosmo.0; conviene verificar la procedencia y la integridad de los pesos.
- Fecha de creación muy reciente (31 de diciembre de 2026) y cero descargas: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/SLM-Records/DedeProGames__cosmo.0
- Repositorio original citado en la model card: https://huggingface.co/DedeProGames/cosmo.0
- FineWeb-Edu (fuente de datos): no disponible en la información proporcionada
- DCLM-Edu (fuente de datos): no disponible en la información proporcionada

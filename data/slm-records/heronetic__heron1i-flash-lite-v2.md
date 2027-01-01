# SLM-Records/Heronetic__heron1i-flash-lite-v2

## Resumen

heron1i-flash-lite-v2 es un modelo de lenguaje de base de 9,9 millones de parámetros desarrollado desde cero por Heronetic LLC (autora: Marissa Tanner). Se trata de un transformer decoder-only de arquitectura personalizada, entrenado para continuar texto en inglés y código, y publicado en Hugging Face bajo el identificador `SLM-Records/Heronetic__heron1i-flash-lite-v2`. Es relevante ahora porque representa el extremo más ligero de la familia heron1, pensada para entornos con recursos muy limitados, y porque su carga requiere código remoto propio (`trust_remote_code=True`), lo que lo convierte en un caso de estudio sobre modelos diminutos y despliegue en hardware de gama baja.

No es un modelo instruido: es una base model sin ajuste por instrucciones, por lo que su uso natural es la continuación de texto y el preentrenamiento experimental, no el diálogo ni las tareas de seguimiento de órdenes. Su tamaño (9,9 M de parámetros) lo sitúa muy por debajo de los modelos pequeños habituales (0,5-3 B), lo que condiciona tanto sus puntuaciones como sus posibles aplicaciones.

Esta versión v2 mantiene la misma arquitectura que heron1i-flash-lite y consiste en un entrenamiento adicional sobre la v1, según indica la model card. La información pública disponible es escasa: no se detallan la longitud de contexto, los datos de entrenamiento ni los idiomas soportados más allá de la mención a inglés y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, arquitectura personalizada (requiere `trust_remote_code=True`) |
| Parametros totales | 9.924.188 (aprox. 9,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés y código (según model card); no se detalla una lista formal |
| Licencia | other (licencia personalizada; condiciones no especificadas en la información disponible) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 0,0 GB (según metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con una arquitectura propia definida por el autor (denominada heron1 en los tags y en el nombre del modelo). Al no seguir una configuración estándar del Hub, su carga exige `trust_remote_code=True`, y solo depende de `torch` y `transformers`. La model card no especifica número de capas, dimensiones ocultas, cabezas de atención, función de activación ni tipo de normalización.

Fue entrenado desde cero (no es un fine-tuning de otro modelo) por Heronetic LLC. La model card indica que es un modelo de base, que continúa texto y que no está ajustado por instrucciones; no se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO o alguna fase de alineamiento. La versión v2 corresponde a un entrenamiento adicional sobre heron1i-flash-lite, manteniendo la misma arquitectura. El idioma de entrenamiento declarado es inglés, con código incluido.

## Capacidades

- Generación de texto en inglés mediante continuación de contexto (base model, no instruido).
- Continuación de código, ya que el modelo declara entrenamiento en código además de inglés.
- Capacidad de completar secuencias y realizar predicciones token a token en tareas tipo language modeling.
- No soporta tool calling ni function calling según la información disponible.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso documentadas.
- No se documenta soporte multilingüe formal más allá de inglés y código.
- No se documentan capacidades especiales (modo think, visión, audio ni multimodalidad).
- No es un chat model: carece de ajuste por instrucciones y de plantilla de conversación documentada.

## Casos de uso

- Prototipado y experimentación en investigación sobre modelos de lenguaje diminutos: sirve para validar pipelines de entrenamiento desde cero, estudiar el escalado a escala de millones de parámetros y probar ideas de arquitectura personalizada sin coste computacional elevado.
- Pruebas de integración con `transformers` y código remoto: útil para desarrolladores que quieran verificar el flujo `trust_remote_code=True`, la carga de safetensors personalizados y la compatibilidad con versiones concretas de transformers y torch.
- Evaluación comparativa de aritmética y comprensión básica: sus puntuaciones en HellaSwag, ARC, PIQA y ArithMark-3 permiten usarlo como línea base (baseline) de referencia para nuevos modelos pequeños en el mismo rango de parámetros.
- Generación de completado de texto en entornos de recursos ultralimitados: al ocupar apenas decenas de megabytes, puede ejecutarse en CPU o en GPUs integradas para tareas de continuación de texto sin requisitos de memoria relevantes.
- Educación y demostraciones didácticas: resulta adecuado para explicar cómo funciona un transformer decoder-only desde cero, qué es una base model y por qué el ajuste por instrucciones es necesario para obtener un asistente.
- Filtrado o puntuación de texto mediante probabilidades: al ser un modelo de lenguaje, puede usarse para calcular log-probabilidades de secuencias en tareas de scoring o detección de anomalías lingüísticas sencillas, aunque su calidad es limitada.
- Investigación sobre datos de entrenamiento y tokenizadores: permite probar tokenizadores y esquemas de datos propios a bajo coste antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (zero-shot, `acc_norm`, evaluados con lm-evaluation-harness y el script oficial de ArithMark-3):

| Benchmark | Puntuacion |
|---|---:|
| HellaSwag | 28,86 |
| ARC-Easy | 38,89 |
| ARC-Challenge | 23,38 |
| PIQA | 58,54 |
| ArithMark-3 | 36,70 |
| Intelligence Index | 11,11 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 9,9 M de parámetros, los pesos en precisión completa (FP32) ocupan aproximadamente 40 MB y en FP16/BF16 unos 20 MB; con cuantizaciones de 8 y 4 bits se reduciría a unos 10 MB y 5 MB respectivamente (estimación calculada a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de megabytes libres es suficiente; no se requieren A100, H100 ni RTX 4090. Una GPU integrada o incluso CPU es viable.
- Cabe en cualquier GPU de consumo (RTX 3050, RTX 3060, RTX 4090, GPUs integradas Intel/AMD, entre otras) y también en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `torch` (los únicos requisitos declarados). No hay información sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato publicado es safetensors con código remoto, por lo que las herramientas que exigen configuraciones estándar podrían no soportarlo.
- Latencia y throughput estimados: no disponibles. Por el tamaño de los pesos, se espera baja latencia en CPU y muy baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No hay una comparativa oficial publicada. Como referencia de la misma familia, la model card menciona heron1i-flash-lite, del que esta versión v2 es un entrenamiento adicional con la misma arquitectura:

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heron1i-flash-lite-v2 | 9,9 M | No disponible | HellaSwag 28,86; ARC-Easy 38,89; ARC-Challenge 23,38; PIQA 58,54; ArithMark-3 36,70; Intelligence Index 11,11 | other | Hugging Face (SLM-Records) |
| heron1i-flash-lite | No disponible | No disponible | No disponibles | No disponible | Hugging Face (Heronetic) |

No se dispone de datos de otros modelos comparables del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue órdenes ni mantiene conversaciones; usarlo como asistente directamente dará resultados deficientes.
- Tamaño muy reducido (9,9 M de parámetros): los benchmarks son bajos (HellaSwag 28,86; ARC-Challenge 23,38), lo que implica alta probabilidad de incoherencias, alucinaciones y errores factuales.
- No se documenta la longitud de contexto, por lo que no se garantiza el comportamiento más allá de secuencias cortas.
- Idiomas: solo se declara entrenamiento en inglés y código; no hay garantía de calidad en castellano ni en otros idiomas.
- Licencia "other": las condiciones de uso comercial no están detalladas en la información disponible; es necesario consultar el texto completo de la licencia antes de cualquier uso en producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor: riesgo de seguridad y de compatibilidad con versiones futuras de `transformers`.
- Sesgos: no hay documentación sobre sesgos, composición del dataset ni datos de entrenamiento; al ser un modelo pequeño y no instruido, los sesgos del corpus pueden amplificarse sin filtros de alineamiento.
- No hay evidencia de soporte para tool calling, agentes ni tareas de razonamiento multi-paso; no es apto para flujos de producción que requieran esas capacidades.
- El repo figura con 0 descargas, 0 likes y tamaño de 0,0 GB en los metadatos, y un creado y actualizado el mismo día (2026-12-31): señales de publicación muy reciente o de materialización incompleta de los pesos, aspectos a verificar antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/Heronetic__heron1i-flash-lite-v2
- Modelo base mencionado en la model card: https://huggingface.co/Heronetic/heron1i-flash-lite
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.

# OmniJev/OneJev1.7g-31B

## Resumen

OneJev1.7g-31B es un modelo de decisión de "Sistema Uno" desarrollado por OmniJev, construido como un ajuste fino de google/gemma-4-31B-it. A diferencia de un modelo generativo al uso, recibe un texto de entrada junto con un conjunto de preguntas tipadas (binarias, de elección múltiple o de puntuación) y devuelve, en un único forward pass, una probabilidad calibrada para cada opción. El objetivo es sustituir la generación autoregresiva por una clasificación estructurada y calibrada cuando la tarea consiste en tomar decisiones discretas sobre un texto.

Con 31.273.086.512 parámetros (31B) y un repositorio de 62,6 GB en safetensors, hereda la arquitectura de Gemma 4 en su variante instruct y multimodal (etiqueta image-text-to-text), aunque el pipeline declarado es text-classification. La propuesta encaja en flujos de enrutamiento, triaje y puntuación donde se necesita una distribución de probabilidad fiable en lugar de una respuesta en lenguaje natural.

Es relevante por su enfoque de "decisión calibrada" frente a la generación: permite integrar el modelo en pipelines deterministas, con salidas numéricas interpretables (probabilidad de sí, vector de probabilidades por opción, nivel esperado) y una API tipada servida mediante la herramienta Flide del propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4, multimodal image-text-to-text) |
| Parámetros totales | 31.273.086.512 (31B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-31B-it |
| Pipeline declarado | text-classification |
| Tamaño del repositorio | 62,6 GB |
| Librería | transformers |
| Descargas / likes | 44 / 0 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer multimodal de 31B parámetros, y se presenta como un ajuste fino orientado a la toma de decisiones estructurada ("System One decision model"). La innovación declarada no está en la arquitectura de red, sino en la interfaz y el objetivo de entrenamiento: en lugar de generar texto, el modelo produce probabilidades calibradas para preguntas tipadas en un solo forward pass. La model card menciona explícitamente la calibración como propiedad buscada, aunque no detalla el procedimiento (temperatura, ajuste post-hoc, función de pérdida o datos de calibración).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación adicionales sobre el modelo base. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. La integración práctica se realiza a través de Flide, que expone la API "TypeSafe's System One" y devuelve estructuras tipadas (`answers.refund.noul`, `answers.team.probabilities`, `answers.urgency.score`).

## Capacidades

- Clasificación binaria calibrada (tipo `noul`): devuelve la probabilidad de "sí" para una condición descrita en lenguaje natural.
- Elección múltiple con criterios: devuelve una probabilidad por cada opción definida por el usuario.
- Puntuación ordinal (tipo `score`): devuelve el nivel esperado sobre una escala de criterios (por ejemplo, low/medium/high/critical).
- Procesamiento de texto de entrada con múltiples preguntas simultáneas en una sola pasada.
- Herencia multimodal del modelo base (etiqueta image-text-to-text), aunque la model card solo documenta uso sobre texto.
- Salida estructurada y determinista, adecuada para integración en pipelines.
- Servicio mediante API compatible con endpoints (`endpoints_compatible`) y servidor Flide.
- No se documentan capacidades de tool calling, agentes multi-paso, generación de código ni matemáticas en la información disponible.

## Casos de uso

- Triaje de tickets de soporte: clasificar cada ticket por equipo (billing, tech, shipping, sales) y urgencia, como muestra el ejemplo de la model card, devolviendo probabilidades por opción en lugar de una etiqueta rígida.
- Enrutamiento de solicitudes de reembolso: usar la pregunta binaria (`noul`) para estimar la probabilidad de que el cliente quiera dinero de vuelta y priorizar la cola correspondiente.
- Moderación de contenido con umbral calibrado: definir preguntas binarias sobre categorías de riesgo y aplicar umbrales sobre la probabilidad devuelta para decidir revisión humana.
- Puntuación de leads o intenciones comerciales: usar preguntas de tipo `score` para asignar un nivel esperado de intención de compra sobre una escala ordinal.
- Clasificación multietiqueta en pipelines de datos: lanzar varias preguntas tipadas sobre el mismo texto en una sola pasada para etiquetar documentos con coste de inferencia reducido frente a múltiples llamadas generativas.
- Automatización de decisiones con auditoría: al devolver probabilidades numéricas, permite registrar la confianza de cada decisión y establecer políticas de escalado a revisión humana cuando la calibración es baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): en torno a 62 GB solo para pesos, más overhead de activaciones y KV cache; requiere GPUs de 80 GB (A100 80GB, H100 80GB) o multi-GPU.
- Cuantización: no se documentan tipos de cuantización; el despliegue en GPUs de consumo (RTX 4090 de 24 GB) no es viable sin cuantización, que no está publicada en el repositorio.
- Opciones de despliegue: transformers como librería base y Flide (`flide serve --model OmniJev/OneJev1.7g-31B`) como servidor de la API System One. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneJev1.7g-31B | 31B | no disponible | Clasificación calibrada / decisión | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | 31B | no disponible | Generación multimodal instruct | Términos de Gemma | Hugging Face |
| Clasificadores BERT de decisión | 0,1B-1B | 512-8k típicamente | Clasificación supervisada | variable | Hugging Face |

La comparación principal es con su modelo base: OneJev1.7g-31B reemplaza la generación por salidas probabilísticas tipadas, a costa de perder la generación libre. Frente a clasificadores BERT pequeños, ofrece mucha mayor capacidad semántica y contexto presumiblemente mayor, pero con un coste de hardware muy superior (31B frente a cientos de millones de parámetros). No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al derivar de Gemma 4, puede heredar sesgos del modelo base.
- Riesgo de calibración deficiente fuera de las distribuciones de entrenamiento: las probabilidades pueden no ser fiables en dominios no vistos.
- No se especifican idiomas soportados; la model card está en inglés y los ejemplos también, por lo que el rendimiento en castellano no está garantizado.
- No se documenta la longitud de contexto, lo que impide planificar entradas largas con seguridad.
- Licencia Apache 2.0 declarada en el repositorio, pero al derivar de Gemma 4 conviene verificar la compatibilidad con los términos de uso del modelo base para uso comercial.
- Modelo con muy poca adopción (44 descargas, 0 likes) y sin benchmarks publicados: no recomendable para producción sin evaluación propia.
- Dependencia de la herramienta Flide y de la API System One para el uso previsto; no es un modelo generativo al uso.
- El pipeline declarado (text-classification) y la etiqueta multimodal del modelo base no están reconciliados en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/OmniJev/OneJev1.7g-31B
- Perfil del autor: https://huggingface.co/OmniJev
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Herramienta Flide: https://github.com/OmniJev/Flide
- Sitio web: https://omnijev.github.io/OneJev/
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
- Modelo base: https://huggingface.co/google/gemma-4-31B-it

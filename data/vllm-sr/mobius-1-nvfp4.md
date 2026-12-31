# vllm-sr/mobius-1-NVFP4

## Resumen

mobius-1-NVFP4 es la cuantización NVFP4 de MOBIUS-1 (30B), el primer modelo de la familia MOBIUS 1.0 de modelos de decisión ("foundation decision models") desarrollados por vllm-sr. A diferencia de los LLM generativos, MOBIUS no genera texto: hace una única lectura de la entrada y devuelve respuestas y probabilidades para hasta 4.096 preguntas formuladas de golpe, sin decodificación autoregresiva.

El modelo es multimodal: acepta texto o JSON, imágenes (hasta 1,6 megapíxeles, hasta 64 por petición), vídeo (hasta 10 minutos) y PDF (hasta 50 páginas, leyendo las páginas como imagen junto con su capa de texto). La arquitectura se describe como «muse_glimmer» con un núcleo congelado y módulos de extensión enchufables (Extract, Span, Verify, Relation, Box, Track) que añaden cabezales de predicción especializados.

La relevancia de esta versión concreta es doble: por un lado, permite obtener decisiones estructuradas (clasificación, extracción, verificación de afirmaciones, detección de relations, detección de objetos, seguimiento en vídeo) con confianza calibrada en una sola pasada; por otro, su formato W4A4 NVFP4 está pensado para GPUs NVIDIA Blackwell, donde el modelo de 28,4B parámetros con visión ocupa 16,9 GB en pesos del modelo de lenguaje (20,7 GB totales con el módulo de visión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer con núcleo congelado y cabezales/adaptadores de extensión (multimodal: texto, imagen, vídeo, PDF) |
| Parametros totales | ~28,4B con torre de visión (lenguaje 26,51B; torre de visión y adaptador; readout de 1,7M en lugar de LM head); nombrado «30B» por su base |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 65.536 posiciones para la entrada y la pregunta más larga |
| Tipos de cuantizacion | NVFP4 W4A4: pesos y activaciones FP4 en grupos de 16 con escalas de bloque FP8 (pesos GPTQ, esquema nvfp4-pack-quantized). Disponibles también BF16, FP8 e INT4 en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con cuantización compressed-tensors (nvfp4-pack-quantized); requiere custom_code |

## Arquitectura y entrenamiento

MOBIUS-1 se presenta como un modelo de decisión, no de generación: sustituye el LM head de la base por un readout de 1,7M parámetros y emite distribuciones de probabilidad sobre preguntas cerradas y tareas estructuradas. Las 416 proyecciones del decodificador se cuantizan en este build, mientras que los embeddings de tokens, todas las normalizaciones, el readout en FP32 y los módulos de visión se mantienen sin cuantizar. Las extensiones (Extract, Span, Verify, Relation, Box, Track) se añaden al núcleo congelado mediante adaptador y cabezales propios; cada una suma del orden de 0,1B parámetros, salvo Relation, que ronda los 0,3B.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni el detalle del esquema de atención. La arquitectura se etiqueta como «muse_glimmer», con soporte multimodal nativo (texto, vídeo, PDF renderizado a imagen con su capa de texto) y capacidad de responder hasta 4.096 preguntas en una sola pasada de lectura. La runtime de vLLM-SR es la que habilita ese procesamiento por lotes de preguntas.

## Capacidades

- Clasificación por opción (Choice): hasta 255 opciones por pregunta, devuelve la opción elegida, su confianza y la probabilidad de todas las opciones.
- Respuesta Sí/No con probabilidad.
- Puntuación ordinal (Score): hasta 10 niveles, devuelve el nivel, el nivel esperado y la probabilidad de cada nivel.
- Extracción de campos (Extract): normaliza valores de texto, número o fecha, con posición y probabilidad.
- Etiquetado de spans (Span): localiza todas las menciones de las etiquetas indicadas con posición y probabilidad.
- Verificación (Verify): comprueba si una respuesta está respaldada por su fuente y señala las palabras no soportadas (detección de alucinaciones).
- Extracción de relaciones (Relation): clasifica el tipo de relación entre dos entidades entre 96 posibles.
- Detección de objetos (Box) y seguimiento en vídeo (Track).
- Entradas multimodales: texto/JSON, imágenes (hasta 1,6 MP, hasta 64 por petición), vídeo hasta 10 minutos y PDF hasta 50 páginas.
- No genera texto libre: no hay soporte declarado de tool calling generativo ni de modo conversacional multi-turno; el flujo es «una lectura, muchas decisiones».
- Hasta 4.096 preguntas simultáneas por petición con la runtime vLLM-SR.

## Casos de uso

- Guardrails y seguridad de contenido: puntuar con Yes/No o Score si una salida o una entrada cumple una política (toxicidad, PII, contenido inseguro) en una sola lectura, con probabilidad calibrada para fijar umbrales de intervención.
- Enrutado de modelos: usar Choice entre los modelos disponibles por calidad, coste o latencia esperada, con las probabilidades de cada opción como señal de decisión en un router de inferencia.
- Evaluación automática y recompensas (RLHF/LLM-as-judge): Score para puntuar respuestas de 1 a 10 niveles o Verify para comprobar si una respuesta está respaldada por el contexto, devolviendo las palabras no soportadas.
- Grounding para RAG: Verify contrasta una afirmación generada con el pasaje fuente; Span marca entidades y campos relevantes dentro del documento recuperado.
- Inteligencia documental: sobre PDFs de hasta 50 páginas, Extract normaliza campos de facturas, contratos o formularios y Span etiqueta menciones (nombres, fechas, importes) con su posición.
- Cumplimiento y detección de PII: Span con etiquetas de datos personales y clasificación binaria para decidir si un documento puede procesarse o debe redactarse.
- Grafos de conocimiento: Relation clasifica entre 96 tipos la relación entre dos entidades extraídas de texto o PDF.
- Visión y vídeo: Box localiza objetos descritos en lenguaje natural en imágenes de hasta 1,6 MP; Track los sigue a lo largo de secuencias de vídeo de hasta 10 minutos.
- Curación de datos: puntuar calidad o riesgo de ejemplos a gran escala (Score/Choice) con varias preguntas por lectura, sin coste de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la sección de resultados de la ficha completa del modelo base (`vllm-sr/mobius-1`), pero en los datos proporcionados no se incluyen cifras de MMLU, HumanEval, GSM8K ni de tareas específicas de decisión.

## Requisitos de hardware

- Requiere una GPU NVIDIA Blackwell (compute capability 10.0 o superior); las medidas del autor se tomaron en GB200. No es ejecutable en GPUs Hopper o anteriores en formato NVFP4 nativo.
- Memoria en pico con los módulos de visión y las seis extensiones cargadas, una petición a la vez: 24,5 GiB en peticiones de texto típicas.
- Pesos: 16,9 GB para el modelo de lenguaje; 20,7 GB de descarga incluyendo los módulos de visión. El repositorio completo ocupa 24,2 GB.
- No cabe en GPUs de consumo habituales (RTX 4090/5090) por la restricción de compute capability 10.0 del formato NVFP4; para estos casos existen los builds BF16, FP8 e INT4 del modelo base.
- Despliegue: pensado para la runtime vLLM-SR (necesaria para el procesamiento de hasta 4.096 preguntas por petición) sobre vLLM; requiere `custom_code` para cargar la arquitectura. No se indica soporte de llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. El flujo de una sola lectura con hasta 4.096 preguntas simultáneas implica que el coste marginal por pregunta adicional es bajo, pero no se publican cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (modelos de decisión multiespecialidad sin generación) con datos verificables. Como referencia interna de la familia, se dispone de los otros builds de MOBIUS-1:

| Modelo | Formato | Peso aprox. | Hardware objetivo | Licencia |
|---|---|---|---|---|
| mobius-1-NVFP4 | NVFP4 W4A4 | 16,9 GB (LM) / 20,7 GB totales | NVIDIA Blackwell (sm_100+) | Apache-2.0 |
| mobius-1 | BF16 | no disponible | GPU de datacenter general | Apache-2.0 |
| mobius-1-FP8 | FP8 | no disponible | GPU Hopper/Blackwell | Apache-2.0 |
| mobius-1-INT4 | INT4 | no disponible | GPU con soporte INT4 | Apache-2.0 |

Alternativas de modelos de clasificación/extracción multimodales o de modelos pequeños especializados (p. ej. familias de detectores de PII o de verificadores de alucinación): no disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo responde preguntas cerradas, extrae, etiqueta spans, clasifica relaciones o detecta objetos; no produce texto libre ni mantiene conversaciones abiertas.
- Dependencia hardware fuerte: NVFP4 exige Blackwell (compute capability 10.0+); para otras GPUs hay que usar los repos BF16, FP8 o INT4.
- Requiere código personalizado (`custom_code`) y la runtime vLLM-SR para las funcionalidades completas de lotes de preguntas; no se documenta en la información disponible el uso con runtimes estándar de vLLM o con herramientas como llama.cpp.
- Sesgos lingüísticos y multilingües: no se declaran los idiomas soportados, por lo que hay que validar el comportamiento en español antes de producción.
- Riesgo de calibración: aunque el modelo devuelve probabilidades, no hay datos publicados de calibración (ECE u otras métricas) en la información disponible; conviene calibrar los umbrales con datos propios.
- Límites de entrada: imágenes de hasta 1,6 MP y 64 por petición, vídeo de hasta 10 minutos, PDF de hasta 50 páginas; entradas fuera de rango requieren preprocesado.
- Licencia Apache-2.0, permisiva para uso comercial, pero con las obligaciones estándar de atribución y aviso de cambios; el modelo base se publica bajo la misma licencia.
- Al ser una cuantización W4A4, puede sufrir degradación frente al BF16 en tareas de baja probabilidad o en campos de extracción sensibles; no se incluyen en la información disponible métricas de pérdida de precisión por cuantización.
- El recuento de parámetros del repositorio está marcado como no verificado: no inferir tamaño de pesos ni VRAM a partir de las etiquetas del repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vllm-sr/mobius-1-NVFP4
- Modelo base (ficha completa): https://huggingface.co/vllm-sr/mobius-1
- Versión FP8: https://huggingface.co/vllm-sr/mobius-1-FP8
- Versión INT4: https://huggingface.co/vllm-sr/mobius-1-INT4
- Space de demostración: https://huggingface.co/spaces/vllm-sr/mobius-1
- API gratuita: https://app.vllm-sr.ai
- Colección MOBIUS 1.0: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- Página del proyecto: https://vllm-sr.ai

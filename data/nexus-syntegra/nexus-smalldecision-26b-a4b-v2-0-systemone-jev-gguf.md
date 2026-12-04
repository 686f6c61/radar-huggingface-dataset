# nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev-GGUF

## Resumen

Nexus SmallDecision 26B A4B v2.0 SystemOne Jev es un modelo de clasificación zero-shot desarrollado por nexus-syntegra. No genera texto: recibe un estado escrito en lenguaje natural junto con preguntas tipadas (sí/no, elección entre hasta 255 opciones o una puntuación ordenada de hasta 10 niveles) y devuelve una probabilidad para cada respuesta en un único forward pass. Está pensado para decisiones de software acotadas: clasificación de intención, análisis de sentimiento, selección de herramienta o enrutamiento de peticiones.

Técnicamente es un Gemma 4 26B-A4B (NVFP4) con un adaptador LoRA fusionado a fuerza 0.75. El adaptador es un "uniform soup" de cuatro ejecuciones de fine-tuning que solo entrenan en las posiciones de respuesta, de modo que el texto del estado nunca se entrena como lenguaje. La arquitectura es un transformer MoE con 25.233.910.814 parámetros totales y aproximadamente 4.000 millones activos, empaquetado en formato GGUF para llama.cpp.

La versión publicada en este repositorio es la cuantización GGUF del modelo base, con licencia Apache-2.0. Su relevancia radica en dos factores: la calibración reportada (ECE de 0.0687 en MMLU-Pro frente a 0.3680 de Gemma estándar) y la latencia (55,6 ms de mediana por respuesta, 24,7 req/s con 16 clientes en una RTX 5090). Requiere un runtime externo específico, alojado en el repositorio Decision Index, para interpretar peticiones y respuestas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4 26B-A4B, NVFP4) con adaptador LoRA fusionado |
| Parámetros totales | 25.233.910.814 |
| Parámetros activos | ~4.000 millones (A4B) |
| Longitud de contexto | no disponible (la model card menciona tratamiento especial para peticiones de hasta 3.000 tokens) |
| Tipos de cuantización | GGUF: IQ4_XS-dyn (15,0 GB), Q6_K (22,6 GB); builds -dyn mantienen atención, MLP denso y embeddings a 8 bits |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 26B-A4B en NVFP4, un transformer de mezcla de expertos con 25.233 millones de parámetros totales y unos 4.000 millones activos por token. Sobre esa base se fusiona un adaptador LoRA a fuerza 0.75, construido como "uniform soup" de cuatro ejecuciones de fine-tuning independientes. El entrenamiento se restringe a las posiciones de respuesta (answer slots), de modo que el modelo aprende a asignar probabilidad a las opciones sin modelar el texto del estado como lenguaje generativo.

El conjunto de entrenamiento suma 165.747 ítems contados una vez por ejecución. De ellos, 165.717 no tienen vínculo con ningún benchmark puntuado en la model card; los 30 restantes son descripciones de funciones del paquete BFCL, sin casos de prueba ni respuestas. Las fuentes incluyen MASSIVE y MultiDoGO (intenciones), ABCD (diálogos de atención al cliente), DynaSent (sentimiento), xLAM y Hermes (function calling), documentación de funciones BFCL y synth-intents-v1, generado por el modelo profesor. La innovación destacable es el layout "read twice": el estado y la pregunta se escriben dos veces y la respuesta se lee en un token `<ans>` tras la segunda copia, aplicable a peticiones de hasta 3.000 tokens; las más largas se escriben una sola vez, con el estado primero. Los kernels por defecto no son reproducibles entre lotes; los kernels batch-invariant devuelven la misma respuesta independientemente del resto del lote.

## Capacidades

- Clasificación zero-shot de texto mediante preguntas tipadas: sí/no, elección entre hasta 255 opciones y puntuación ordenada de hasta 10 niveles.
- Devuelve una distribución de probabilidad por respuesta en un único forward pass, sin generar texto.
- Clasificación de intención y enrutamiento de peticiones.
- Análisis de sentimiento (entrenado con DynaSent; evaluado en SST-5 e IMDB).
- Function calling y selección de herramienta (entrenado con xLAM y Hermes; evaluado en BFCL).
- Calibración de confianza: ECE de 0.0687 en MMLU-Pro y 0.0093 en el conjunto de validación propio.
- Capacidad de conocimiento tipo examen (MMLU-Pro 60,15%).
- Solo inglés; no soporta otros idiomas.
- No soporta generación de texto, razonamiento multi-paso ni agentes autónomos.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el modelo recibe el mensaje del usuario como estado y devuelve la probabilidad de cada intención entre hasta 255 opciones, en una sola pasada y con latencia de decenas de milisegundos, lo que permite decidir el flujo antes de invocar un LLM generativo.
- Selección de herramienta en pipelines de function calling: dado el texto de la petición y las descripciones de las funciones disponibles, devuelve la probabilidad de cada herramienta y permite aplicar un umbral de confianza calibrado para derivar a un humano cuando la certeza es baja.
- Análisis de sentimiento en producción: clasificación de reseñas o tickets en cinco niveles (SST-5) o polaridad (IMDB) con probabilidades por clase, útil para priorización de colas de soporte sin coste de generación.
- Moderación y triaje de contenido: preguntas binarias tipadas sobre textos entrantes, con la ventaja de que la confianza calibrada permite fijar umbrales operativos reproducibles mediante kernels batch-invariant.
- Clasificación de tickets de atención al cliente: entrenado con ABCD (diálogos de servicio), puede asignar categoría o departamento a cada ticket en un único paso, con 24,7 req/s por RTX 5090 y 16 clientes concurrentes.
- Evaluación de conocimiento en pipelines de QA: uso como clasificador de opción múltiple (MMLU-Pro) para filtrar respuestas candidatas antes de una verificación más costosa.
- Despliegue en hardware de gama alta para servicios de decisión: IQ4_XS-dyn ocupa 15,0 GB y mantiene el nivel de Q6_K (22,6 GB) en coincidencia con las respuestas de vLLM, lo que permite servir el modelo en una sola GPU con memoria limitada.

## Benchmarks y rendimiento

| Benchmark | Nexus SmallDecision | Gemma estándar | Diferencia |
|---|---|---|---|
| MMLU-Pro (exactitud) | 60,15% | 52,51% | +7,64 pts |
| MMLU-Pro (ECE, menor es mejor) | 0.0687 | 0.3680 | -0.2993 |
| Banking77 (nibzard) | no disponible (ganancia +1,95 pts) | no disponible | +1,95 pts |
| SST-5 completo | no disponible (ganancia +1,94 pts) | no disponible | +1,94 pts |
| CLINC150 (nibzard) | no disponible (ganancia +1,51 pts) | no disponible | +1,51 pts |
| IMDB polaridad | no disponible (ganancia +0,55 pts) | no disponible | +0,55 pts |
| IMDB polaridad (variante) | no disponible (caída -0,25 pts) | no disponible | -0,25 pts |
| ECE en conjunto propio | 0.0093 | 0.1166 | -0.1073 |

Rendimiento medido en una RTX 5090 sin servidor web intermedio: 55,6 ms de mediana con un cliente y 24,7 req/s con 16 clientes usando kernels batch-invariant; con kernels por defecto, 42,5 ms y 32,0 req/s, no reproducibles entre lotes. La ganancia en MMLU-Pro mezcla el adaptador con el layout read twice; con un offset por posición eliminado, la diferencia se reduce a 5,81 puntos.

## Requisitos de hardware

- VRAM estimada: 15,0 GB para IQ4_XS-dyn y 22,6 GB para Q6_K.
- GPU recomendadas: RTX 5090 (mediciones oficiales), A100 y H100 por memoria y ancho de banda; cualquier GPU con al menos 24 GB para Q6_K.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con ambas cuantizaciones y en GPUs de 24 GB con IQ4_XS-dyn.
- Despliegue: llama.cpp para los GGUF; el runtime de interpretación de peticiones y respuestas está en el pull request #542 del repositorio Decision Index (apolinario/decision-index) y no se incluye en este repositorio.
- Latencia y throughput: 55,6 ms y 24,7 req/s (kernels batch-invariant, 16 clientes, RTX 5090); 42,5 ms y 32,0 req/s con kernels por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus SmallDecision 26B A4B | 25,2B totales / ~4B activos | no disponible | Clasificación zero-shot con probabilidades | Apache-2.0 | GGUF público |
| Jev (System One original) | no disponible | no disponible | Clasificación zero-shot con probabilidades | no disponible | no disponible |
| Gemma 4 26B-A4B estándar | 25,2B totales / ~4B activos | no disponible | Generación de texto | no disponible | safetensors |

La model card compara explícitamente con Jev, el modelo System One original, y con Gemma estándar como línea base en MMLU-Pro y calibración. No se dispone de datos de benchmarks de Jev en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta castellano ni otros idiomas.
- No genera texto: requiere un runtime externo (pull request #542 de Decision Index) para renderizar peticiones y leer respuestas; sin él no responde como se pretende.
- El layout read twice solo se aplica a peticiones de hasta 3.000 tokens; las más largas se procesan en modo de una sola escritura, con comportamiento potencialmente distinto.
- Los kernels por defecto no son reproducibles entre lotes; para producción con resultados deterministas hay que usar los kernels batch-invariant, más lentos.
- El benchmark Decision Index no es estrictamente zero-shot para este modelo por las 30 descripciones de funciones BFCL incluidas en entrenamiento.
- La ganancia en MMLU-Pro mezcla el adaptador con el layout read twice y no se aisló en Gemma estándar; con el offset por posición eliminado, la ventaja cae a 5,81 puntos.
- Riesgo de alucinación no aplica en el sentido generativo, pero la calibración puede degradarse fuera de la distribución de entrenamiento (ECE 0.0687 en MMLU-Pro frente a 0.0093 en el conjunto propio).
- Licencia Apache-2.0: permite uso comercial y modificación, con las obligaciones habituales de atribución y aviso de cambios.
- Sin datos publicados sobre sesgos demográficos o lingüísticos.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev-GGUF
- Modelo base: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev
- Runtime (pull request): https://github.com/apolinario/decision-index/pull/542
- Paper de referencia (arXiv:2204.08582): https://arxiv.org/abs/2204.08582
- Paper de referencia (arXiv:2012.15349): https://arxiv.org/abs/2012.15349
- Paper de referencia (arXiv:2406.18518): https://arxiv.org/abs/2406.18518

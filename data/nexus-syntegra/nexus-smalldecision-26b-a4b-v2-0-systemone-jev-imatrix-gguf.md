# nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev-IMatrix-GGUF

## Resumen

Nexus SmallDecision 26B A4B v2.0 SystemOne Jev (IMatrix GGUF) es un modelo de clasificación y toma de decisiones zero-shot desarrollado por nexus-syntegra. Se trata de una cuantización GGUF con matrices de importancia (IMatrix) del modelo base nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev, que a su vez parte de Gemma 4 26B-A4B (NVFP4) con un adaptador LoRA fusionado a fuerza 0,75. El modelo se enmarca en la categoría de modelos "System One": recibe un estado descrito en texto junto con preguntas tipadas y devuelve una probabilidad por cada respuesta en un único forward pass, sin generar texto.

La propuesta resulta relevante porque aborda decisiones de software que son, en esencia, preguntas tipadas sobre texto: qué intención tiene un mensaje, si una reseña es positiva o qué herramienta requiere una petición. En lugar de producir una única conjetura textual, el modelo emite una distribución de probabilidad calibrada sobre las respuestas posibles (sí/no, hasta 255 opciones o una puntuación ordenada de hasta 10 niveles), lo que facilita su integración en pipelines deterministas.

Con 25.233.910.814 parámetros totales y una arquitectura MoE (A4B, aproximadamente 4 mil millones de parámetros activos), el modelo se distribuye en formato GGUF para llama.cpp, con licencia Apache-2.0 y soporte exclusivo del idioma inglés. El repositorio ocupa 72,6 GB e incluye varias cuantizaciones, entre ellas IQ4_XS-dyn (15,0 GB) y Q6_K (22,6 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4 26B-A4B, NVFP4) con adaptador LoRA fusionado (fuerza 0,75) |
| Parámetros totales | 25.233.910.814 |
| Parámetros activos | A4B (aproximadamente 4 mil millones, según denominación del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con IMatrix; incluye IQ4_XS-dyn (15,0 GB) y Q6_K (22,6 GB); las variantes `-dyn` mantienen atención, MLP densa y embeddings a 8 bits y reducen solo los pesos de expertos |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B en NVFP4, una arquitectura Mixture-of-Experts con aproximadamente 4 mil millones de parámetros activos sobre 25,2 mil millones totales. Sobre él se fusionó un adaptador LoRA a fuerza 0,75, construido como un "uniform soup" de cuatro ejecuciones de fine-tuning que entrenan únicamente en las posiciones de respuesta, de modo que el texto de estado nunca se entrena como lenguaje. La inferencia se sirve en el layout "read twice": el estado y la pregunta se escriben dos veces y la respuesta se lee en un token `<ans>` tras la segunda copia; esto aplica a peticiones de hasta 3.000 tokens, mientras que las más largas se escriben una sola vez, con el estado primero.

El entrenamiento utilizó 165.747 ítems (contados una vez por ejecución), de los cuales 165.717 no tienen vínculo con ningún benchmark puntuado en la model card. Las 30 excepciones son descripciones de funciones del paquete BFCL, sin casos de prueba ni respuestas. Entre las fuentes de datos figuran MASSIVE y MultiDoGO (intenciones), ABCD (diálogos de atención al cliente), DynaSent (sentimiento), xLAM y Hermes function calling (llamadas a herramientas), documentación de funciones BFCL y synth-intents-v1, generado por el modelo profesor para este proyecto. La innovación principal es la respuesta en un solo pase con probabilidades calibradas por respuesta, sin decodificación autoregresiva de texto.

## Capacidades

- Clasificación zero-shot de texto mediante preguntas tipadas: sí/no, elección entre hasta 255 opciones o puntuación ordenada de hasta 10 niveles.
- Clasificación de intenciones (intent classification) e identificación de la herramienta requerida por una petición.
- Análisis de sentimiento y clasificación de polaridad.
- Detección de llamadas a funciones (function calling) a partir de descripciones de herramientas.
- Respuesta en un único forward pass con distribución de probabilidad por respuesta, sin generación de texto.
- Calibración de confianza: la probabilidad emitida aproxima la frecuencia real de acierto (ECE de 0,0687 en MMLU-Pro frente a 0,3680 de Gemma base).
- Soporte de lotes con kernels batch-invariant, que devuelven la misma respuesta independientemente del contenido del lote.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el modelo recibe el mensaje del usuario y devuelve la probabilidad de cada intención posible en un solo pase, lo que permite umbrales de confianza y derivación a humano cuando la probabilidad máxima es baja.
- Clasificación de sentimiento en reseñas y tickets: con preguntas de polaridad o escala de hasta 10 niveles, se obtiene una distribución calibrada que puede alimentar paneles de calidad sin postprocesar texto generado.
- Selección de herramientas en agentes: dada una petición y las descripciones de las funciones disponibles, el modelo puntúa qué herramienta corresponde, integrándose en pipelines de function calling.
- Moderación y triaje de contenido: preguntas sí/no tipadas sobre mensajes permiten filtrar o priorizar casos con una latencia de decenas de milisegundos.
- Clasificación de documentos en lote: con 24,7 req/s en una RTX 5090 con 16 clientes (kernels batch-invariant), es adecuado para procesar grandes volúmenes de textos cortos en una sola GPU.
- Etiquetado automático para curación de datasets: la salida probabilística permite seleccionar muestras de alta confianza y marcar las ambiguas para revisión humana.
- Enrutamiento en atención al cliente: a partir de diálogos multi-turno (entrenado con ABCD), puede decidir la siguiente acción o departamento con una confianza cuantificable.

## Benchmarks y rendimiento

| Benchmark | Nexus SmallDecision 26B A4B | Gemma base (stock) |
|---|---|---|
| MMLU-Pro (exactitud) | 60,15 % | 52,51 % |
| MMLU-Pro (ECE, menor es mejor) | 0,0687 | 0,3680 |
| Conjunto held-out propio (ECE) | 0,0093 | 0,1166 |
| nibzard banking77 (ganancia) | +1,95 puntos | referencia |
| SST-5 completo (ganancia) | +1,94 puntos | referencia |
| nibzard clinc150 (ganancia) | +1,51 puntos | referencia |
| IMDB polarity-choice (ganancia) | +0,55 puntos | referencia |
| IMDB polarity (pérdida) | -0,25 puntos | referencia |

Nota: la diferencia en MMLU-Pro mezcla el adaptador con el layout "read twice"; con un desplazamiento por posición eliminado, la ventaja es de 5,81 puntos. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: IQ4_XS-dyn ocupa 15,0 GB y Q6_K 22,6 GB en disco; la VRAM necesaria para inferencia es algo superior al tamaño del archivo según el contexto y el lote.
- GPU recomendadas: RTX 5090 para las cifras publicadas (24,7 req/s con 16 clientes y kernels batch-invariant; 32,0 req/s con kernels por defecto). Para cuantizaciones mayores se recomiendan GPU con 24 GB o más (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, la variante IQ4_XS-dyn (15,0 GB) entra en GPU de 16-24 GB; Q6_K requiere 24 GB o más.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); el runtime que renderiza peticiones y lee las respuestas está en el pull request #542 del repositorio Decision Index y es necesario para el funcionamiento previsto.
- Latencia y throughput: mediana de 55,6 ms con un cliente y 24,7 req/s con 16 clientes usando kernels batch-invariant; con kernels por defecto, 42,5 ms y 32,0 req/s (no reproducibles).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus SmallDecision 26B A4B v2.0 (este) | 25,2 B totales / ~4 B activos | no disponible | Clasificación zero-shot con probabilidades en un pase | Apache-2.0 | GGUF en Hugging Face |
| Jev (System One original) | no disponible | no disponible | Clasificación tipada System One | no disponible | no disponible |
| Gemma 4 26B-A4B (stock) | 26 B / ~4 B activos | no disponible | Generación de texto y conocimiento general | no disponible en la información | no disponible |

Los datos de rendimiento frente a Gemma base se recogen en la sección de benchmarks (MMLU-Pro 60,15 % frente a 52,51 %). No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en otros idiomas.
- No genera texto: requiere un runtime específico (pull request #542 del repositorio Decision Index) para renderizar peticiones y leer respuestas; sin él no responde según lo previsto.
- El layout "read twice" solo se aplica a peticiones de hasta 3.000 tokens; las más largas se procesan de forma distinta, lo que puede afectar a la consistencia.
- La calibración en dominios distintos del entrenamiento es peor (ECE de 0,0687 en MMLU-Pro frente a 0,0093 en el conjunto propio), por lo que los umbrales de confianza deben validarse en producción.
- Un benchmark de Decision Index no es estrictamente zero-shot para este modelo por las 30 descripciones de funciones BFCL usadas en entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de asignar alta probabilidad a respuestas incorrectas en entradas fuera de distribución.
- Los kernels por defecto son más rápidos pero no reproducibles; para resultados deterministas hay que usar los batch-invariant, con menor throughput.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base Gemma 4 subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev-IMatrix-GGUF
- Modelo base: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev
- Runtime (pull request #542): https://github.com/apolinario/decision-index/pull/542
- Paper de referencia (arXiv:2204.08582): https://arxiv.org/abs/2204.08582
- Paper de referencia (arXiv:2012.15349): https://arxiv.org/abs/2012.15349
- Paper de referencia (arXiv:2406.18518): https://arxiv.org/abs/2406.18518

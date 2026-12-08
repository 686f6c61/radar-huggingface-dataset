# nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev-IMatrix-GGUF

## Resumen

Nexus SmallDecision 26B A4B es un modelo de clasificación y toma de decisiones zero-shot desarrollado por nexus-syntegra. A diferencia de los modelos generativos convencionales, no produce texto: recibe un estado descrito en lenguaje natural junto con preguntas tipadas y devuelve, en un único forward pass, una distribución de probabilidad sobre las respuestas posibles (sí/no, elección entre hasta 255 opciones, o puntuación ordenada de hasta 10 niveles). Está construido sobre Gemma 4 26B-A4B en formato NVFP4, con un adaptador LoRA fusionado a fuerza 0,75.

La versión publicada en este repositorio es una cuantización GGUF con calibración IMatrix, orientada a su despliegue mediante llama.cpp. El modelo base declara 25.233.910.814 parámetros totales y una arquitectura Mixture-of-Experts (MoE) con aproximadamente 4B parámetros activos por token, según indica el sufijo A4B. El repositorio ocupa 72,6 GB e incluye varios niveles de cuantización, destacando IQ4_XS-dyn con 15,0 GB.

Su relevancia radica en dos factores: la eficiencia (respuestas con mediana de 55,6 ms y 24,7 req/s con 16 clientes en una RTX 5090, según la model card) y la calibración de la confianza (ECE de 0,0687 en MMLU-Pro frente a 0,3680 del Gemma original). Está pensado para decisiones de software tipadas —clasificación de intención, análisis de sentimiento, selección de herramienta— donde se necesita una probabilidad por respuesta en lugar de una única conjetura generada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre Gemma 4 26B-A4B, con adaptador LoRA fusionado (fuerza 0,75) |
| Parametros totales | 25.233.910.814 |
| Parametros activos | Aproximadamente 4B (según sufijo A4B; no se detalla cifra exacta) |
| Longitud de contexto | No disponible (la model card menciona peticiones de hasta 3.000 tokens para el diseño "read twice"; no se declara ventana máxima) |
| Tipos de cuantizacion | GGUF: IQ4_XS-dyn (15,0 GB), Q6_K (22,6 GB), entre otras variantes `-dyn` con atención, MLP densa y embeddings a 8 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con IMatrix, para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 26B-A4B en precisión NVFP4, una arquitectura Mixture-of-Experts con unos 25.230 millones de parámetros totales y aproximadamente 4.000 millones activos por token. Sobre esa base se fusiona un adaptador LoRA a fuerza 0,75, resultado de un "uniform soup" de cuatro ejecuciones de fine-tuning. El entrenamiento se aplica exclusivamente en las posiciones de respuesta, de modo que el texto de estado nunca se entrena como lenguaje: el modelo aprende a leer estados y emitir probabilidades, no a generarlos.

La variante publicada emplea el diseño "read twice": el estado y la pregunta se escriben dos veces y la respuesta se lee en un token `<ans>` tras la segunda copia, para peticiones de hasta 3.000 tokens; las más largas se escriben una sola vez, con el estado primero. El conjunto de entrenamiento suma 165.747 ítems (contados una vez por ejecución), de los cuales 165.717 no tienen vínculo con benchmarks evaluados. Las fuentes incluyen MASSIVE y MultiDoGO (intenciones), ABCD (diálogos de atención al cliente), DynaSent (sentimiento), xLAM y Hermes (function calling), documentación de funciones BFCL y synth-intents-v1, generado por el modelo profesor. La cuantización GGUF usa calibración IMatrix y kernels batch-invariant para garantizar reproducibilidad.

## Capacidades

- Clasificación zero-shot de texto en una sola pasada, sin generación de tokens.
- Preguntas booleanas (sí/no) con probabilidad asociada.
- Elección entre hasta 255 opciones discretas.
- Puntuación ordenada con hasta 10 niveles.
- Clasificación de intención y análisis de sentimiento.
- Selección de herramienta (tool calling) a partir de descripciones de funciones.
- Salida calibrada: la confianza declarada se aproxima a la frecuencia real de acierto (ECE de 0,0687 en MMLU-Pro).
- Soporte de lotes con kernels batch-invariant que devuelven la misma respuesta independientemente del contenido del lote.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: dado un mensaje de usuario, el modelo devuelve la distribución de probabilidad sobre las intenciones candidatas, lo que permite umbrales de confianza y derivación a un humano cuando la probabilidad es baja.
- Análisis de sentimiento en reseñas y tickets: clasificación polarizada (por ejemplo, SST-5 o IMDB) con una probabilidad por clase en un solo paso, adecuada para pipelines de alto volumen que no pueden permitirse generación token a token.
- Selección de herramienta en agentes: a partir del estado de la conversación y de las descripciones de funciones disponibles, el modelo elige la herramienta más probable sin necesidad de que un LLM genere una llamada estructurada.
- Moderación y triaje de contenido: preguntas booleanas tipadas ("¿es spam?", "¿contiene datos personales?") resueltas con una probabilidad calibrada que facilita fijar umbrales operativos.
- Clasificación de tickets de soporte: con ABCD como fuente de entrenamiento, el modelo puede asignar categorías de atención al cliente en una sola pasada, reduciendo latencia frente a enfoques generativos.
- Despliegue en GPU de consumo: la cuantización IQ4_XS-dyn (15,0 GB) permite ejecutar el modelo en una única GPU consumer de gama alta mediante llama.cpp, con latencia de decenas de milisegundos.
- Sistemas de decisión con requisitos de reproducibilidad: los kernels batch-invariant garantizan que la misma petición devuelva siempre la misma probabilidad, requisito habitual en entornos auditables.

## Benchmarks y rendimiento

| Benchmark | Nexus SmallDecision | Gemma original | Diferencia |
|---|---|---|---|
| MMLU-Pro (exactitud) | 60,15% | 52,51% | +7,64 pts |
| MMLU-Pro (ECE, menor es mejor) | 0,0687 | 0,3680 | — |
| MMLU-Pro (con offset por posición eliminado) | — | — | +5,81 pts |
| nibzard banking77 | — | — | +1,95 pts |
| SST-5 completo | — | — | +1,94 pts |
| nibzard clinc150 | — | — | +1,51 pts |
| IMDB polarity-choice | — | — | +0,55 pts |
| IMDB polarity | — | — | -0,25 pts |
| Conjunto propio held-out (ECE) | 0,0093 | 0,1166 | — |

Rendimiento medido en una RTX 5090, sin servidor web en la ruta: mediana de 55,6 ms por respuesta y 24,7 req/s con 16 clientes usando kernels batch-invariant; con los kernels por defecto, 42,5 ms y 32,0 req/s (no reproducibles). No se publican resultados de HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,0 GB para IQ4_XS-dyn; 22,6 GB para Q6_K.
- GPU recomendadas: RTX 5090 (mediciones oficiales de latencia y throughput); cualquier GPU con al menos 16 GB de VRAM para la cuantización IQ4_XS-dyn.
- Cabe en GPU consumer de gama alta (RTX 4090, RTX 5090) con la cuantización IQ4_XS-dyn; Q6_K requiere 24 GB o más.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); el repositorio incluye un runtime en `nexus_systemone/` necesario para renderizar peticiones y leer las respuestas según el diseño previsto.
- Latencia y throughput: 55,6 ms de mediana y 24,7 req/s con 16 clientes en RTX 5090 (kernels batch-invariant); 42,5 ms y 32,0 req/s con kernels por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Nexus SmallDecision 26B A4B | 25,2B totales / ~4B activos | No disponible | Clasificación zero-shot en una pasada | Apache 2.0 |
| Gemma 4 26B-A4B (base) | 25,2B totales / ~4B activos | No disponible | Generación de texto | Gemma license (no confirmada en la información) |
| Jev (System One original) | No disponible | No disponible | Clasificación con probabilidades | No disponible |

La model card identifica a Jev como el modelo System One original y compara sus resultados con él, pero no se detallan en la información disponible las cifras concretas de esa comparación ni las especificaciones de Jev. Tampoco se dispone de datos de otros modelos de clasificación zero-shot comparables.

## Limitaciones y advertencias

- El modelo no genera texto: requiere un runtime específico (`nexus_systemone/`) para interpretar peticiones y leer las respuestas; sin él no funciona según lo previsto.
- Solo soporta inglés; no se declaran capacidades multilingües.
- El diseño "read twice" solo se aplica a peticiones de hasta 3.000 tokens; las más largas usan una disposición distinta que puede afectar al rendimiento.
- La ventana de contexto máxima no se declara; no debe asumirse un límite concreto.
- El benchmark BFCL no es estrictamente zero-shot para este modelo, ya que 30 descripciones de funciones de ese paquete se usaron en entrenamiento (sin casos de prueba ni respuestas).
- La mejora en MMLU-Pro (+7,64) mezcla el adaptador con el diseño "read twice"; con el offset por posición eliminado, la mejora real es de +5,81 puntos.
- El modelo baja 0,25 puntos en IMDB polarity respecto a Gemma original.
- Riesgo de alucinación no aplica en el sentido generativo (no produce texto), pero la calibración puede degradarse en dominios alejados de los datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede imponer condiciones adicionales que no se detallan en la información disponible.
- Los kernels por defecto son más rápidos pero no reproducibles; en entornos que exijan determinismo debe usarse la variante batch-invariant, con menor throughput.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev-IMatrix-GGUF
- Modelo base: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev
- Referencias citadas en los tags: arxiv:2204.08582, arxiv:2012.15349, arxiv:2406.18518

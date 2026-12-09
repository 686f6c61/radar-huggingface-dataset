# nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev

## Resumen

Nexus SmallDecision 26B A4B v2.0 SystemOne Jev es un modelo de clasificación y decisión zero-shot desarrollado por nexus-syntegra. Se construye sobre Gemma 4 26B-A4B en formato NVFP4 de NVIDIA, al que se le ha fusionado un adaptador LoRA (a fuerza 0.75) resultado de una mezcla uniforme de cuatro ejecuciones de fine-tuning. El modelo no genera texto: lee un estado descrito en lenguaje natural junto con preguntas tipadas y devuelve, en una sola pasada forward, una probabilidad por cada respuesta posible (sí/no, elección entre hasta 255 opciones o puntuación ordenada de hasta 10 niveles).

La propuesta es un modelo "System One" orientado a decisiones rápidas y calibradas: clasificación de intención, análisis de sentimiento, selección de herramientas y otras tareas donde la salida es una etiqueta probabilística y no una secuencia de tokens. Según la model card, la mediana de latencia es de 55,6 ms con un cliente y alcanza 24,7 req/s con 16 clientes concurrentes en una RTX 5090, usando kernels batch-invariant. Se distribuye bajo licencia Apache-2.0 junto con un runtime propio (`nexus_systemone/`) necesario para renderizar peticiones y leer las respuestas.

Los pesos reales en safetensors suman 14.386.941.232 parámetros (unos 14,4 mil millones), pese a que el nombre comercial haga referencia a "26B-A4B" (la nomenclatura del modelo base Gemma 4). El repositorio ocupa 18,8 GB e incluye cuantizaciones GGUF públicas. La model card declara cero entrenamiento sobre conjuntos de test de los benchmarks evaluados, con una excepción acotada de 30 descripciones de funciones de BFCL sin casos de prueba ni respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4 26B-A4B) con adaptador LoRA fusionado a fuerza 0.75; layout "read twice" para peticiones de hasta 3.000 tokens |
| Parametros totales | 14.386.941.232 (14,4 B, segun safetensors) |
| Parametros activos | no disponible (el nombre indica A4B, ~4 B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible (la model card menciona peticiones de hasta 3.000 tokens para el layout "read twice"; el contexto maximo no se especifica) |
| Tipos de cuantizacion | NVFP4 (base), 8-bit, IQ4_XS-dyn (15,0 GB), Q6_K (22,6 GB); variantes "-dyn" mantienen atencion, MLP densa y embeddings a 8 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/Gemma-4-26B-A4B-NVFP4`, un transformer de mezcla de expertos (MoE) cuantizado en NVFP4 con ModelOpt. Sobre esa base se fusiona un adaptador LoRA que es una "sopa uniforme" de cuatro ejecuciones de fine-tuning. El entrenamiento se realiza exclusivamente en las posiciones de respuesta (answer slots), de modo que el texto del estado nunca se entrena como lenguaje: el modelo aprende a asignar probabilidad a etiquetas, no a generar texto libre. La release se sirve en el layout "read twice": el estado y la pregunta se escriben dos veces y la respuesta se lee en un token `<ans>` tras la segunda copia; para peticiones de más de 3.000 tokens se escribe una sola vez, con el estado primero.

El conjunto de entrenamiento consta de 165.747 elementos (contados una vez por ejecución), de los cuales 165.717 no tienen vínculo con ningún benchmark evaluado en la model card. Las 30 restantes son descripciones de funciones del paquete BFCL, sin casos de prueba ni respuestas. Entre las fuentes declaradas figuran MASSIVE y MultiDoGO (intenciones), ABCD (diálogos de atención al cliente), DynaSent (sentimiento), xLAM y Hermes function calling (llamadas a herramientas), documentación de funciones BFCL y synth-intents-v1, generado por el modelo profesor para este proyecto. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO; la calibración parece obtenerse por el propio diseño de entrenamiento en los slots de respuesta.

## Capacidades

- Clasificación zero-shot: responde preguntas tipadas sobre un estado textual devolviendo una probabilidad por respuesta.
- Preguntas de sí/no con probabilidad calibrada.
- Elección entre hasta 255 opciones en una sola pasada.
- Puntuación ordenada con hasta 10 niveles.
- Clasificación de intención (intent classification) e identificación de sentimiento.
- Selección de herramientas y function calling a partir de descripciones de funciones.
- Respuesta en una sola pasada forward, sin generación de texto ni decodificación token a token.
- Calibración de confianza: la probabilidad devuelta se aproxima a la frecuencia real de acierto (ECE de 0,0687 en MMLU-Pro frente a 0,3680 del Gemma base).
- Soporte multilingüe: no disponible (solo inglés declarado).
- Capacidades de agente multi-paso: no disponibles de forma nativa; el modelo resuelve una decisión por pasada.

## Casos de uso

- Clasificación de intención en asistentes conversacionales: el modelo recibe el mensaje del usuario como estado y una lista de intenciones como opciones, y devuelve la distribución de probabilidad; la latencia de 55,6 ms permite integrarlo en el bucle de enrutamiento de un chatbot sin penalizar la experiencia.
- Análisis de sentimiento en reseñas y tickets: con preguntas de elección (positivo/negativo/neutro) o escala ordenada de hasta 10 niveles, encaja en pipelines de moderación y priorización de soporte; la calibración permite fijar umbrales de derivación a revisión humana.
- Enrutamiento de peticiones a herramientas (tool selection): dada la descripción de las funciones disponibles y la solicitud del usuario, devuelve la probabilidad de cada herramienta; útil en agentes que deben decidir qué API invocar antes de ejecutar.
- Triaje de correos y formularios: clasificación zero-shot de categorías definidas en tiempo de inferencia, sin reentrenamiento, adecuada para bandejas de entrada con taxonomías cambiantes.
- Filtrado y etiquetado de datos a gran escala: al responder en una pasada y soportar 24,7 req/s por RTX 5090 con 16 clientes, puede etiquetar corpus masivos con categorías ad hoc definidas por el operador.
- Detección de intención en atención al cliente multi-turno: el estado puede incluir el historial reciente (hasta 3.000 tokens en layout "read twice"), lo que permite clasificar la intención considerando el contexto de la conversación.
- Verificación de cumplimiento y políticas: preguntas de sí/no calibradas sobre textos normativos o contractuales para marcar casos que requieren revisión.

## Benchmarks y rendimiento

| Benchmark | Nexus SmallDecision | Gemma base (stock) | Diferencia |
|---|---|---|---|
| MMLU-Pro (accuracy) | 60,15 % | 52,51 % | +7,64 pts |
| MMLU-Pro (ECE, menor es mejor) | 0,0687 | 0,3680 | mejora de calibracion |
| MMLU-Pro con offset por posicion eliminado | no disponible | no disponible | +5,81 pts |
| nibzard banking77 | no disponible | no disponible | +1,95 pts |
| SST-5 (completo) | no disponible | no disponible | +1,94 pts |
| nibzard clinc150 | no disponible | no disponible | +1,51 pts |
| IMDB polarity-choice | no disponible | no disponible | +0,55 pts |
| IMDB polarity | no disponible | no disponible | -0,25 pts |
| Conjunto held-out propio (ECE) | 0,0093 | 0,1166 | mejora de calibracion |

Rendimiento de servicio declarado en la model card: mediana de 55,6 ms por respuesta con un cliente y 24,7 req/s con 16 clientes en una RTX 5090 usando kernels batch-invariant; con los kernels por defecto, 42,5 ms y 32,0 req/s (no reproducibles). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 15,0 GB para la cuantización IQ4_XS-dyn y 22,6 GB para Q6_K; el repo completo en safetensors ocupa 18,8 GB.
- GPU recomendadas: RTX 5090 para las cifras de latencia y throughput declaradas; A100 y H100 son opciones válidas por VRAM, aunque no se aportan mediciones en ellas.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16 GB para IQ4_XS-dyn (RTX 4080/4090/5090, entre otras); Q6_K requiere 24 GB o más.
- Opciones de despliegue: vLLM (soporte NVFP4 y etiquetas del modelo), llama.cpp para los GGUF y el runtime propio `nexus_systemone/` incluido en el repositorio, necesario para renderizar peticiones y leer las respuestas.
- Latencia y throughput: 55,6 ms de mediana y 24,7 req/s con 16 clientes en RTX 5090 con kernels batch-invariant; 42,5 ms y 32,0 req/s con kernels por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus SmallDecision 26B A4B v2.0 | 14,4 B (MoE) | no disponible | Clasificacion zero-shot en una pasada | Apache-2.0 | Hugging Face, GGUF publicos |
| Gemma 4 26B-A4B (stock) | no disponible | no disponible | Generacion de texto general | no disponible | Hugging Face |
| Jev (System One original) | no disponible | no disponible | Clasificacion probabilistica en una pasada | no disponible | no disponible |

La model card cita a Jev como el modelo System One original y compara sus resultados con él, pero no se detallan sus cifras en la informacion proporcionada. No se dispone de comparativas con otros modelos de clasificación zero-shot.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- El modelo no genera texto: requiere el runtime `nexus_systemone/` para renderizar peticiones y leer las respuestas; sin él no funciona como se espera.
- El layout "read twice" solo se aplica a peticiones de hasta 3.000 tokens; las más largas se procesan una sola vez y pueden comportarse de forma distinta.
- La ganancia en MMLU-Pro mezcla el adaptador con el layout "read twice", que no se ejecutó sobre el Gemma base; con el offset por posición eliminado, la mejora real es de 5,81 puntos.
- El benchmark Decision Index no es estrictamente zero-shot porque 30 descripciones de funciones de BFCL se usaron en entrenamiento.
- Riesgo de alucinación: al devolver siempre una distribución de probabilidad sobre las opciones dadas, puede asignar confianza alta a etiquetas incorrectas si la pregunta está mal formulada; la calibración declarada mitiga pero no elimina este riesgo.
- La calibración medida en MMLU-Pro (ECE 0,0687) es peor que la del conjunto held-out propio (0,0093), por lo que las garantías de calibración dependen del dominio.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener condiciones adicionales que deben verificarse antes de producción.
- No se han publicado datos sobre sesgos; el entrenamiento con datos de MASSIVE, MultiDoGO, ABCD y DynaSent puede heredar sesgos de esos corpus.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-SmallDecision-26B-A4B-v2.0-SystemOne-Jev
- Modelo base: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Paper de calibracion (arXiv:2204.08582): https://arxiv.org/abs/2204.08582
- Paper de calibracion (arXiv:2012.15349): https://arxiv.org/abs/2012.15349
- Paper de referencia (arXiv:2406.18518): https://arxiv.org/abs/2406.18518

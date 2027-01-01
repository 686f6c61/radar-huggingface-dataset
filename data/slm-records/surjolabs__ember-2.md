# SLM-Records/SurjoLabs__Ember-2

## Resumen
Ember-2 es un modelo de lenguaje causal de apenas 2,96 millones de parámetros desarrollado por SurjoLabs, orientado a experimentar con arquitecturas recurrentes con compartición de pesos en un régimen de escala extrema. Se presenta como una variante de Llama con atención XSA (XSA Attention, proyección por sustracción de valores) y capas recurrentes con pesos ligados, de modo que los estados ocultos atraviesan dos veces el bloque recurrente, alcanzando una profundidad efectiva de 14 capas con solo 10 capas físicas de pesos.

El proyecto busca demostrar que una arquitectura recurrente especializada puede superar a transformers estándar en el rango por debajo de 3 millones de parámetros. Según la model card, el modelo se ha entrenado con 20.000 millones de tokens y emplea un tokenizador inglés propio de 4.096 entradas, de forma que alrededor del 80 % de los parámetros se dedican a atención y MLP en lugar de a tablas de embeddings.

La relevancia actual es doble: por un lado, abre una vía de eficiencia de pesos poco explorada en modelos minúsculos; por otro, su tamaño permite ejecutarlo en CPU o en cualquier GPU de gama baja. Debe considerarse, no obstante, un prototipo de investigación de disponibilidad reciente, con 0 descargas y 0 likes en el Hub en el momento de redactar esta ficha, y requiere cargar código personalizado del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal variante de Llama con atención XSA (value-subtraction) y capas recurrentes con pesos ligados; profundidad efectiva de 14 capas (1 preludio + 4 capas recurrentes x 2 pasadas + 5 capas coda) sobre 10 capas físicas |
| Parametros totales | 2.963.360 (retorno completo de pesos en los metadatos del Hub); el tamaño del repo (1,1 GB) es mayor por los ficheros de checkpoint |
| Parametros activos | No aplica: no es un modelo MoE, todos los parámetros participan en cada token |
| Longitud de contexto | No disponible (la model card no indica ventana de contexto) |
| Tipos de cuantizacion | No disponible de forma explícita; la model card muestra carga en bfloat16. Al ser un modelo de ~3M parámetros, caben FP32, FP16, BF16 y cuantizaciones 8/4 bits sin restricción práctica |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors, con modelado personalizado (`custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento
Ember-2 parte de un esquema Llama-like pero sustituye partes del bloque de atención por una proyección XSA, que calcula valores por sustracción, y reorganiza las capas en tres tramos: un preludio, cuatro capas recurrentes cuyos pesos se comparten entre dos pasadas consecutivas de los estados ocultos y cinco capas de coda. El resultado es una profundidad efectiva de 14 capas con 10 conjuntos físicos de pesos. La model card atribuye el origen de la atención XSA a trabajos previos de AxiomicLabs sobre eficiencia de tokens.

En cuanto al entrenamiento, la card declara 20.000 millones de tokens, lo que arroja una ratio de aproximadamente 6.750 tokens por parámetro, muy por encima de los umbrales compute-optimal convencionales. La mezcla de datos es 60 % FinePhrase (FineWeb-Edu sintético reescrito, filtrado a más de 24 tokens), 20 % DCLM, 10 % FineMath y 10 % CornStack Python. Como optimizador se usa un esquema híbrido con Muon para matrices de pesos 2D y AdamW para embeddings y capas de normalización. La card no menciona fases de RLHF, DPO ni aprendizaje por refuerzo, y tampoco detalla longitudes de secuencia, hardware de entrenamiento ni duración.

## Capacidades
- Generación de texto causal en inglés con estilo conversacional básico y razonamiento general y aritmético limitado al tamaño del modelo.
- Resolución de problemas aritméticos simples y tareas de razonamiento de sentido común (evaluado en ArithMark-3 y PIQA).
- Conocimientos básicos de sintaxis Python, procedentes del 10 % de CornStack Python en la mezcla de datos.
- Evaluación mediante `lm-evaluation-harness` en modo 0-shot, lo que facilita su uso como sujeto experimental en pipelines de benchmarks.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso; dado el tamaño y la ausencia de instrucciones de plantilla, no debe asumirse.
- No hay capacidades multimodales ni de modo de pensamiento (etiquetas think u otras); la model card no las menciona.
- No dispone de tokenizador multilingüe: el vocabulario es inglés de 4.096 entradas.

## Casos de uso
- Investigación de arquitecturas recurrentes: el modelo sirve como referencia reproducible para medir si la compartición de pesos entre capas y la atención XSA aportan ganancia de razonamiento a igualdad de presupuesto de parámetros en escalas por debajo de 3M.
- Benchmarking de extremo a extremo en `lm-evaluation-harness`: al ser un checkpoint de 3M con implementación personalizada, permite probar la integración de modelos `custom_code` en un pipeline de evaluación sin coste de GPU relevante, por ejemplo en integración continua.
- Estudio de tokenizadores de baja cardinalidad: su vocabulario de 4.096 entradas y la regla de dedicar aproximadamente el 80 % de los parámetros a bloques de cómputo proporcionan un caso de ablatión sobre el compromiso entre tamaño de vocabulario y capacidad del cuerpo del modelo.
- Clasificación y scoring de continuaciones: con 0-shot y `acc_norm`, el modelo puede usarse como cabecera generativa para puntuar pares pregunta-respuesta de forma local, por ejemplo en prototipos de filtrado de datos de instrucciones en inglés.
- Enseñanza y divulgación: por su tamaño (2,96M de parámetros, checkpoint reducido), es adecuado para demostrar en aula cómo se comporta un LM causal, qué significa la profundidad efectiva en una arquitectura recurrente y cómo se aplica `acc_norm` en evaluación 0-shot.
- Generación experimental en entornos sin GPU: al caber en FP32 en unos pocos megabytes de pesos, puede ejecutarse en CPU o en portátiles para pruebas de generación de continuaciones muy cortas, siempre que se acepte una fluidez baja.
- Generación de variantes de código Python de una línea: el 10 % de datos de código permite continuaciones sintácticamente plausibles en fragmentos cortos, útil para ablaciones sobre mezcla de datos más que para producción.

## Benchmarks y rendimiento
Resultados declarados en la model card, evaluados en 0-shot con precisión normalizada (`acc_norm`): HellaSwag, ARC-Easy, ARC-Challenge y PIQA con `lm-evaluation-harness`; ArithMark-3 con su script oficial.

| Benchmark | Ember (v1) | Ember-2 |
|---|---|---|
| HellaSwag | 27,35 % | 27,28 % |
| ARC-Easy | 33,25 % | 33,42 % |
| ARC-Challenge | 21,08 % | 22,01 % |
| PIQA | 54,41 % | 55,11 % |
| ArithMark-3 | 32,90 % | 35,90 % |
| Intelligence Index (Open SLM Leaderboard) | 5,94 | 7,21 (#1 en la categoría <3M) |

La única comparativa disponible es frente a Ember-1 (la generación anterior del mismo autor); no hay números frente a otros modelos de la categoría en la información proporcionada. Los valores absolutos son los esperables en el rango de 3M de parámetros: PIQA por encima del azar pero lejos de modelos grandes, y HellaSwag muy por debajo del azar para una pregunta de 4 opciones.

## Requisitos de hardware
- VRAM estimada: en FP32 (2,96M parámetros x 4 bytes) los pesos ocupan aproximadamente 12 MB; en BF16/FP16, unos 6 MB; en 4 bits, alrededor de 1,5-2 MB. La memoria dominante será la del búfer de generación (KV o recálculo) por la secuencia, no los pesos.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB libres sirve, incluidas RTX 3060/4060, GTX 1650, T4 o incluso Apple Silicon por MPS. No tiene sentido usar A100 ni H100 salvo como parte de una evaluación masiva en serie.
- Cabe en GPU de consumo y también en CPU: el cuello de botella será la sobrecarga de Python y del código personalizado por token, no el cómputo.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True` es la vía documentada. Al emplear una arquitectura propia (`custom-architecture`) y requerir código personalizado, no hay integración estándar documentada en vLLM, TGI, llama.cpp ni Ollama. Tampoco se proporcionan pesos GGUF en la información disponible; habría que convertir el checkpoint propio antes de usar cualquiera de esos runtimes.
- Latencia y throughput: no disponible. La model card no publica latencia ni tokens por segundo. Dado el tamaño, la latencia vendrá casi íntegramente del overhead de ejecución por token en código personalizado.
- Longitud de contexto: al no estar publicada, no es posible dimensionar la memoria de la ventana; hay que tratarla como limitada en la práctica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|---|
| Ember-2 (SurjoLabs) | 2,96M | No disponible | MIT | Inglés | Intelligence Index 7,21; PIQA 55,11 %; ArithMark-3 35,90 % | Hub, requiere `trust_remote_code` |
| Ember (SurjoLabs, v1) | No disponible (misma familia sub-3M) | No disponible | MIT | Inglés | Intelligence Index 5,94; PIQA 54,41 %; ArithMark-3 32,90 % | Hub |
| Transformers estándar sub-3M | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar con la generación anterior del propio autor. No se aportan datos de rivals externos en la misma categoría (por ejemplo, modelos de 1-10M de parámetros con arquitecturas estándar), por lo que cualquier comparación fuera de la familia Ember se consideraría no disponible. La ventaja de Ember-2 frente a Ember-1 en la tabla se concentra en ARC-Challenge (+0,93 puntos), ArithMark-3 (+3,00 puntos) y el índice compuesto (+1,27), con un leve retroceso en HellaSwag (-0,07 puntos).

## Limitaciones y advertencias
- Fluidez limitada: la propia model card reconoce que la calidad de la salida está constreñida por capacidad de parámetros. Con 4.096 entradas de vocabulario, la generación libre es propensa a texto repetitivo e incoherente.
- Riesgo de alucinación alto: un modelo de 2,96M de parámetros con 20.000 millones de tokens de entrenamiento no almacena conocimiento factual fiable; cualquier uso como fuente de datos es desaconsejado.
- Evaluación solo en inglés y solo con métricas de opción múltiple: no hay evidencia de uso conversacional real, instruction following ni seguridad. La etiqueta `conversational` del Hub no está respaldada por evaluaciones de diálogo en la card.
- Longitud de contexto no publicada: no se puede garantizar el comportamiento en secuencias largas, ni siquiera parágrafos.
- Implementación personalizada: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el fichero de modelado antes de integrarlo.
- Licencia MIT, permisiva para uso comercial con atribución, pero el autor declara el modelo como experimental y orientado a investigación y evaluación de benchmarks, no a producción.
- Riesgos de origen de datos: la mezcla incluye DCLM y datos sintéticos; la card no informa de filtrado de toxicidad, PII ni sesgos, y no hay evaluación de sesgos publicada.
- Estado de adopción mínimo: 0 descargas y 0 likes en el Hub en el momento de esta ficha; sin comunidad, issues ni fine-tunes, lo que reducesupport esperable.
- Sin pesos cuantizados oficiales ni soporte documentado en runtimes de alto rendimiento; un despliegue en producción exigiría trabajo propio de portabilidad.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/SurjoLabs__Ember-2
- Autor en Hugging Face (referencia de la model card): https://huggingface.co/SurjoLabs
- AxiomicLabs (agradecimiento por el trabajo previo en atención XSA): https://huggingface.co/AxiomicLabs
- `lm-evaluation-harness` (herramienta usada para HellaSwag, ARC y PIQA): https://github.com/EleutherAI/lm-evaluation-harness
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.

# netprojects/NVIDIA-Nemotron-3.5-Decision-8B-GGUF

## Resumen

NVIDIA Nemotron 3.5 Decision 8B es un modelo de decisión de 8.489.553.920 parámetros desarrollado por NVIDIA, distribuido en este repositorio como exportaciones GGUF cuantizadas por el usuario netprojects. A diferencia de un modelo de chat generativo, está diseñado para responder preguntas estructuradas sobre un estado proporcionado (por ejemplo, decidir si una incidencia requiere atención inmediata o asignar una puntuación de severidad acotada), devolviendo decisiones, probabilidades sí/no y puntuaciones en lugar de texto libre.

El modelo se ofrece en formato GGUF para su uso con llama.cpp mediante un endpoint específico `/v1/systemone`, con variantes que van desde BF16 de referencia hasta Q2_K. La versión Q4_K_M mantiene la cabeza de salida en BF16 byte a byte idéntica a la del GGUF BF16, lo que reduce el impacto de la cuantización en la calidad de las decisiones.

Su relevancia actual radica en que cubre un nicho poco habitual: modelos de clasificación y decisión de tamaño medio (8B) con licencia permisiva (OpenMDW-1.1), orientados a enrutamiento, evaluación de estados y sistemas de decisión en producción, en lugar de generación de texto o razonamiento abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Nemotron; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva del checkpoint BF16 de NVIDIA `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` y que se exporta a GGUF para su ejecución con llama.cpp. Se trata de un modelo de decisión ("decision-model") con pipeline de clasificación de texto (`text-classification`), no de un modelo de generación conversacional: recibe un estado estructurado y un conjunto de preguntas tipadas, y devuelve respuestas estructuradas (elecciones de enrutamiento, probabilidades sí/no y puntuaciones de severidad acotadas).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF/DPO ni sobre innovaciones técnicas concretas de la arquitectura. La model card solo documenta el proceso de cuantización y verificación: las exportaciones GGUF preservan la cabeza de salida en BF16 y se validaron frente al GGUF BF16 de referencia mediante una prueba de humo de cuatro casos en CPU sobre `/v1/systemone`, con una desviación máxima observada de 0,0002 en la probabilidad de "sí" y de 0,0002 en la escala de severidad 0–2.

## Capacidades

- Decisión estructurada sobre un estado proporcionado: enrutamiento entre opciones, respuestas sí/no con probabilidad y puntuaciones de severidad acotadas.
- Clasificación de texto orientada a preguntas tipadas (por ejemplo, tipo `noul` para preguntas booleanas).
- Soporte de múltiples preguntas sobre un mismo estado en una sola llamada (`state` + `questions`).
- Ejecución nativa en llama.cpp mediante el endpoint `/v1/systemone`.
- Compatible con endpoints (tag `endpoints_compatible`).
- No es un modelo de chat: no genera texto conversacional ni mantiene diálogo multi-turno.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de incidencias en producción: el modelo recibe el estado de un ticket o alerta y responde si requiere atención inmediata y con qué severidad (escala 0–2), integrándose en pipelines de on-call o sistemas de alertas.
- Enrutamiento de tickets y solicitudes: dada una descripción de estado, decide entre opciones de enrutamiento discretas, útil en mesas de ayuda o sistemas de gestión de incidencias.
- Puertas de decisión en pipelines de CI/CD: evaluar estados de build o despliegue y devolver una decisión booleana con probabilidad para bloquear o aprobar automáticamente.
- Moderación y clasificación binaria de contenido: usar las probabilidades sí/no como señal calibrada en flujos de revisión, con umbral configurable (la model card valida decisiones con corte en 0,50).
- Sistemas de scoring acotado: asignar puntuaciones de severidad o riesgo en un rango fijo (0–2) para priorización de colas de trabajo.
- Evaluación de estado de agentes o flujos automatizados: comprobar condiciones estructuradas sobre el estado actual de un sistema antes de continuar una ejecución.
- Despliegue en entornos con recursos limitados: las variantes Q4_K_M (tamaño del repo completo 55,5 GB, con ficheros individuales desde 3,99 GB en Q2_K) permiten ejecución en CPU o GPU de consumo con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única validación documentada es una prueba de humo de cuatro casos en CPU sobre `/v1/systemone`, que cubre elecciones de enrutamiento, probabilidades sí/no y puntuaciones de severidad acotadas. Las desviaciones máximas frente al GGUF BF16 de referencia son:

| Cuantizacion | Tamano | Desviacion maxima prob. "si" vs BF16 |
|---|---|---|
| Q8_0 | 9,53 GB | 0,00001 |
| Q6_K | 7,61 GB | 0,00005 |
| Q5_K_M | 6,69 GB | 0,00013 |
| Q4_K_M | No disponible | 0,0002 (prueba de humo general) |
| Q3_K_M | 4,88 GB | 0,00058 |
| Q2_K | 3,99 GB | 0,00141 |

La propia model card advierte que este conjunto de fixtures es pequeño y claro, y no establece precisión en casos límite ni calibración general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más overhead. En Q4_K_M cabe en torno a 5–6 GB; Q8_0 requiere unos 10 GB; Q2_K unos 4 GB.
- GPU recomendadas: no hay datos específicos del autor; por tamaño, el modelo es ejecutable en GPU de consumo como RTX 4090 (24 GB) en cualquier cuantización, y en GPUs de 8–12 GB en cuantizaciones Q4_K_M o inferiores.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones desde Q2_K hasta Q8_0 en tarjetas de 8 GB o más; BF16 requiere aproximadamente 17 GB.
- Opciones de despliegue: llama.cpp (build `441c2309d1ba6f28b2d493b23e308e68211c081c` o posterior compatible con soporte nativo Nemotron Decision), mediante `llama-server` y el endpoint `/v1/systemone`. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles. La verificación se realizó en CPU con cuatro casos, sin métricas de rendimiento publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el propio modelo base BF16 de NVIDIA (`nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`) es la alternativa directa, pero no se han encontrado comparativas publicadas con otros modelos de decisión de tamaño similar.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Decision 8B (este repo, GGUF) | 8,49B | No disponible | openmdw-1.1 | GGUF |
| NVIDIA Nemotron 3.5 Decision 8B BF16 (upstream) | 8,49B | No disponible | openmdw-1.1 | BF16 (safetensors presumiblemente) |
| Otros modelos de decisión comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de chat: no debe usarse para generación de texto libre ni conversaciones multi-turno.
- La validación publicada se limita a cuatro casos de prueba; no hay evidencia de precisión en casos límite ni de calibración general de probabilidades.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las decisiones y probabilidades pueden ser incorrectas en estados ambiguos; la model card recomienda consultar la tarjeta upstream de NVIDIA para usos previstos y limitaciones.
- Limitaciones de contexto e idioma: no disponibles; los idiomas soportados no están documentados.
- Restricciones de licencia: OpenMDW-1.1; deben revisarse los términos completos y las divulgaciones del modelo upstream de NVIDIA incluidas en el repositorio antes de uso comercial.
- Requiere una build de llama.cpp con soporte nativo de Nemotron Decision (se cita el commit `441c2309d1ba6f28b2d493b23e308e68211c081c` o posterior compatible); builds antiguas no funcionarán con `/v1/systemone`.
- Las cuantizaciones agresivas (Q2_K, Q3_K_M) incrementan la desviación en las probabilidades (hasta 0,00141 en Q2_K), lo que puede afectar a decisiones cerca del umbral.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/NVIDIA-Nemotron-3.5-Decision-8B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Checkpoint BF16 (árbol de ficheros): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16/tree/23d5cfcfa6df559b92b1d4be81c7d980055f829e

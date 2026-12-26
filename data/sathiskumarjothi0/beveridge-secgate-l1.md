# sathiskumarjothi0/Beveridge-SecGate-L1

## Resumen

Beveridge-SecGate-L1 es un modelo de clasificación de texto de 398 millones de parámetros desarrollado por Sathiskumar Jothi (Big Data Science & Technology Limited, Reino Unido) que actúa como compuerta de decisión calibrada para el triaje de hallazgos de vulnerabilidades generados por escáneres de seguridad. Para cada hallazgo responde cinco preguntas tipadas (si es real, si es alcanzable o explotable, prioridad en contexto, acción recomendada y si debe decidir un humano), cada una con una probabilidad calibrada que permite enrutar la decisión: aceptar la respuesta automáticamente o escalarla.

El modelo deriva de Beveridge-Large-C, construido sobre el backbone ModernBERT-large, y se ha afinado sobre hallazgos etiquetados de laboratorio con repetición de datos de entrenamiento general. Su relevancia radica en que combina predicción selectiva y calibración explícita (error de calibración esperado de 0,0289 en el conjunto sellado completo) con un tamaño reducido que permite ejecutarlo en CPU de portátil, algo poco común en modelos de enrutamiento de seguridad.

Se distribuye con licencia Apache 2.0 para uso comercial, en formato safetensors, a través de la librería `bev-decisions`, y está orientado exclusivamente a texto en inglés. El repositorio ocupa 1,6 GB y el modelo registra 31 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large como backbone) |
| Parametros totales | 398.229.261 (0,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Beveridge-SecGate-L1 es un modelo de clasificación encoder-only basado en ModernBERT-large, heredado de Beveridge-Large-C (arXiv:2611.18655). El modelo no genera texto libre: emite decisiones tipadas mediante tres tipos de pregunta estándar de Beveridge: `noul` (sí/no, devuelve la probabilidad de "sí"), `choice` (selección entre opciones definidas por el usuario) y `score` (niveles ordenados). Cada respuesta incluye una probabilidad calibrada que se compara con un umbral de confianza para decidir si la respuesta se acepta o se escala.

El ajuste se realizó continuando el entrenamiento de Beveridge-Large-C sobre hallazgos de laboratorio etiquetados, con repetición de los datos de entrenamiento generales del modelo base, y se exploraron cinco ramas (arms). La rama seleccionada se eligió mediante una regla fijada antes del entrenamiento: ninguna categoría de habilidad general podía caer más de 2 puntos, y entre las que cumplían se escogía la de mayor automatización al 95 % de corrección en validación. Tras esa selección, la rama se evaluó una única vez sobre un conjunto de test sellado. No consta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de hallazgos de vulnerabilidades en cinco preguntas tipadas simultáneas: veracidad (real frente a falso positivo), alcanzabilidad o explotabilidad, prioridad en cuatro niveles, acción recomendada (cinco opciones) y bandera de escalado a humano.
- Salida de probabilidades calibradas por opción, con error de calibración esperado medido (0,0289 en el conjunto completo).
- Predicción selectiva mediante umbral de confianza configurable para enrutamiento automático frente a escalado.
- Soporte de tres tipos de decisión: `noul`, `choice` y `score`.
- Ingesta de texto estructurado con esquema de hallazgo documentado (herramienta, regla, CVE, versión, severidad, CVSS, EPSS, KEV, activo afectado).
- Ejecución local en CPU, GPU NVIDIA (CUDA) o GPU Apple Silicon (MPS) mediante `bev.load()`.
- No soporta generación de texto, tool calling, agentes ni visión; es exclusivamente un clasificador de decisión.

## Casos de uso

- Triaje automatizado de resultados de escáneres de vulnerabilidades en CI/CD: el modelo procesa cada hallazgo de herramientas como Trivy y devuelve acción recomendada y prioridad en una sola pasada, permitiendo bloquear, diferir o marcar como falso positivo sin intervención humana en los casos de alta confianza.
- Enrutamiento con umbral de confianza en pipelines de seguridad: con el umbral calibrado al 95 % de corrección sobre el estado de activos propio, el 65 % de los hallazgos (en el conjunto completo sellado) se resuelven automáticamente y el resto se envía a una segunda revisión o a escalado humano.
- Reducción de carga de analistas SOC: la bandera "human" separa explícitamente los hallazgos que requieren decisión humana, y las reglas duras (secretos, código de autenticación, cambios de red) se escalan siempre independientemente de la confianza.
- Priorización contextual de parches: la pregunta de prioridad en cuatro niveles y la de alcanzabilidad permiten ordenar el backlog de remediación según exposición real del activo (por ejemplo, dependencias de desarrollo no expuestas a Internet frente a servicios en producción).
- Despliegue en entornos con recursos limitados: con 398 millones de parámetros y ejecución en CPU, el modelo puede correr en portátiles, cajas perimetrales o equipos sin GPU donde no es viable desplegar un LLM grande.
- Demostración y reproducción de investigación: los scripts de triaje por lotes y reproducción del repositorio de demostración permiten replicar las métricas del paper sobre el conjunto sellado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false` en el model-index):

| Conjunto de evaluacion | Accuracy | Automatizacion al 95 % de correccion | Error de calibracion esperado (ECE) |
|---|---|---|---|
| Beveridge-SecGate sealed test (all subsets) | 0,8405 | 0,650 | 0,0289 |
| Beveridge-SecGate sealed test (primary; new targets and groups) | 0,6715 | 0,323 | 0,0714 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de clasificador.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 398 millones de parámetros y ocupa 1,6 GB en el repositorio; en precisión completa rondaría 1,6 GB de pesos, y con cuantización a 8 o 4 bits bajaría aproximadamente a 0,8 GB y 0,4 GB respectivamente (estimación; el autor no publica cifras de cuantización).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA o GPU Apple Silicon con MPS; el propio autor indica que funciona en CPU de portátil, cajas perimetrales y cualquier GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con más de 2-4 GB de memoria, aunque el autor no detalla modelos concretos.
- Opciones de despliegue: librería propia `bev-decisions` (`pip install bev-decisions`), con selección automática de dispositivo CUDA, MPS o CPU mediante `bev.load()`. No consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beveridge-SecGate-L1 | 398 M | No disponible | Clasificacion de triaje de vulnerabilidades con probabilidades calibradas | Apache-2.0 | Hugging Face, libreria `bev-decisions` |
| Beveridge-Large-C (modelo base) | No disponible | No disponible | Modelo general base sobre ModernBERT-large | Apache-2.0 | Hugging Face |
| ModernBERT-large (backbone) | No disponible | No disponible | Encoder de proposito general | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible comparar rendimiento numérico. Alternativas específicas de triaje de vulnerabilidades con calibración integrada no están disponibles en los datos consultados.

## Limitaciones y advertencias

- Riesgo de alucinación y error de clasificación: la accuracy cae del 84,05 % en todos los subconjuntos al 67,15 % en el subconjunto primario con objetivos y grupos nuevos, y la automatización al 95 % de corrección baja del 65 % al 32,3 %; el rendimiento se degrada notablemente fuera de la distribución de entrenamiento.
- El umbral de confianza debe recalibrarse sobre datos de validación del estado de activos propio y volver a comprobarse cuando cambien los objetivos.
- El modelo fue entrenado con una redacción concreta de preguntas y claves de opciones; variar el texto de las instrucciones o los nombres de las opciones puede degradar los resultados.
- Solo soporta inglés; no hay información sobre otros idiomas.
- La longitud de contexto no está publicada, lo que dificulta planificar entradas con hallazgos muy extensos.
- El modelo emite decisiones pero no ejecuta ataques ni interactúa con sistemas; es una compuerta de decisión, no un escáner ni un analista.
- Las métricas del model-index están marcadas como no verificadas (`verified: false`); conviene reproducirlas con los scripts del repositorio de demostración antes de usarlas en producción.
- Aunque la licencia es Apache 2.0 (uso comercial permitido), el autor recomienda escalar siempre las reglas duras (secretos, código de autenticación, cambios de red) independientemente de la confianza, como salvaguarda de producción.
- Con solo 31 descargas y 0 likes, el modelo tiene una validación comunitaria muy limitada; el propio paper todavía tiene el enlace de preprint pendiente de añadir según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sathiskumarjothi0/Beveridge-SecGate-L1
- Modelo base Beveridge-Large-C: https://huggingface.co/sathiskumarjothi0/Beveridge-Large-C
- Repositorio de demostración (scripts de triaje y reproducción): https://huggingface.co/sathiskumarjothi0/Beveridge-SecGate
- Dataset card de hallazgos: https://huggingface.co/datasets/sathiskumarjothi0/Beveridge-SecGate-Findings
- Paper: arXiv:2611.18655 — https://arxiv.org/abs/2611.18655 (según la model card, el enlace del preprint del paper "Calibrated Decision Gates for Agentic Vulnerability Triage" está pendiente de añadir)

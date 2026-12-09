# ya9919/qwen3.5-4b-base-finance-head-200k

## Resumen

YN-4b-head-200k es un checkpoint de adaptación de bajo presupuesto perteneciente al proyecto S²-MAS, un marco de simulación multiagente a escala social para estudiar decisiones financieras de hogares. Lo desarrolla el autor ya9919 sobre el backbone oficial Qwen/Qwen3.5-4B-Base, que permanece congelado, mientras que una cabeza escalar compartida aprende a puntuar candidatos codificados de forma independiente. El modelo no genera texto libre: su función es seleccionar entre menús de opciones financieras (por ejemplo, si un hogar posee una cuenta de depósito a la vista).

El checkpoint se enmarca en una comparativa de seis rutas de decisión y siete métodos de adaptación bajo presupuesto fijo. Este repositorio concreto representa la ruta "modelo de lenguaje más cabeza de decisión aprendida" y sirve como referencia de backbone congelado frente a la variante LoRA equivalente entrenada con los mismos 200.000 ejemplos únicos. El modelo base es un transformer de 4.000 millones de parámetros, aunque la información disponible no detalla la longitud de contexto ni la composición exacta del backbone.

La relevancia del checkpoint es metodológica más que de producto: permite aislar cuánto rendimiento aporta una cabeza de decisión sobre un backbone congelado frente a un ajuste completo con LoRA. El modelo se distribuye bajo una licencia de investigación controlada, restringida a uso científico no comercial y sin redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-4B-Base congelado con cabeza escalar de decisión compartida (puntuación de candidatos) |
| Parametros totales | 4B (backbone) más cabeza escalar; número exacto de parámetros de la cabeza no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; inferencia reportada en BF16 para el backbone y FP32 para la puntuación de candidatos |
| Idiomas soportados | Inglés (en) |
| Licencia | S²-MAS Controlled Model Research License v1.2 (uso científico no comercial, sin redistribución) |
| Formato de pesos | `head.pt` (PyTorch); el backbone oficial se obtiene por separado |

## Arquitectura y entrenamiento

El modelo combina un backbone Qwen3.5-4B-Base congelado con una cabeza escalar compartida que puntúa cada candidato codificado de forma independiente. La inferencia puntúa el estado completo del hogar, la pregunta y el menú completo de candidatos, y selecciona la opción con mayor puntuación. El método de entrenamiento es `head_only`: solo se actualiza la cabeza, sin tocar los pesos del backbone. Se entrenó con 200.000 filas distintas de la partición de entrenamiento de decisión-QA, con 800.000 exposiciones terminales en la etapa y 200.000 exposiciones acumuladas de filas en el checkpoint seleccionado. La selección del checkpoint se hizo con un conjunto de desarrollo fijo de 20.000 ejemplos, y la partición de desarrollo completa (412.873 ejemplos) se empleó para comparar los dos métodos de adaptación de Qwen4B a 200k.

El aprendizaje de decisiones se basa en datos de encuestas reales sobre elecciones financieras de consumidores. La innovación técnica no reside en el backbone sino en el esquema de evaluación: un test común retenido de 240.458 registros QA, 119 versiones de pregunta y 8.275 grupos de encuestado/hogar, con métricas de accuracy y F1 macro por pregunta. El checkpoint aísla así el aprendizaje en la cabeza de decisión frente a la variante LoRA, que actualiza backbone y cabeza con los mismos ejemplos únicos.

## Capacidades

- Clasificación de decisiones financieras de hogar: selecciona una opción entre un menú de candidatos (por ejemplo, sí/no sobre tenencia de cuentas, tarjetas o depósitos).
- Puntuación de candidatos: interfaz expuesta en `qwen_decision.py` que puntúa estado, pregunta y menú completo de opciones.
- Razonamiento de opción múltiple restringido al dominio financiero y de consumo.
- Condicionamiento por estado del hogar: requiere proporcionar un estado de hogar en la inferencia para producir la respuesta.
- Idiomas: únicamente inglés.
- No soporta generación de texto libre, tool calling, function calling, agentes multi-paso, visión ni audio según la información disponible.

## Casos de uso

- Simulación de decisiones de consumo a escala: integrar el checkpoint en el motor de transición de estados de S²-MAS para puntuar opciones financieras de millones de agentes sintéticos de hogar, aprovechando que la cabeza puntúa candidatos de forma eficiente sobre un backbone congelado.
- Investigación comparativa de métodos de adaptación: usar este checkpoint como referencia de backbone congelado frente a variantes LoRA con los mismos datos, para medir la contribución de la cabeza de decisión en experimentos controlados.
- Encuestas sintéticas de tenencia financiera: generar respuestas plausibles a preguntas tipo "¿su hogar tiene una cuenta de depósito a la vista?" condicionadas por el estado del hogar, para aumentar datos de encuesta en estudios de inclusión financiera.
- Evaluación de modelos de decisión en dominios tabulares de opción múltiple: servir como baseline de la ruta "LM más cabeza aprendida" en comparativas frente a clasificación dinámica de esquemas o interfaces de proveedor.
- Prototipado de motores de recomendación financiera basados en estado del hogar: puntuar productos o condiciones candidatas para un perfil de hogar dado en entornos de investigación no comerciales.
- Estudio de calibración y sesgo en decisiones sintéticas: analizar la distribución de respuestas del modelo frente a las respuestas de referencia de encuestas reales, usando la métrica F1 macro por pregunta para detectar clases problemáticas.

## Benchmarks y rendimiento

| Checkpoint / referencia | Accuracy (%) | F1 macro por pregunta (%) | Decisiones inválidas |
|---|---:|---:|---:|
| Este checkpoint (head_only, 200k) | 67,2841 | 30,8995 | 0 |
| Qwen4B LoRA + head, mismos 200k QA únicos | 74,1435 | 36,7343 | 0 |

El test común retenido contiene 240.458 registros QA, 119 versiones de pregunta y 8.275 grupos de encuestado/hogar; la selección del checkpoint se realizó con datos de desarrollo antes de este test. La accuracy pondera cada registro por igual y las decisiones inválidas cuentan como incorrectas; el F1 macro por pregunta promedia sobre todas las clases candidatas definidas en cada versión y luego pondera las 119 versiones por igual.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, un backbone de 4B en BF16 requiere aproximadamente 8 GB solo para los pesos, más memoria para activaciones y la puntuación de candidatos en FP32.
- GPU recomendadas: no disponible. Por tamaño, el backbone de 4B en BF16 cabe en GPUs de consumo con 12-16 GB o más; no se especifican modelos concretos en la información.
- Cabe en GPU de consumo: previsiblemente sí para el backbone en BF16 o cuantizado, aunque la información no lo confirma.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la inferencia se realiza mediante el script `qwen_decision.py` con el backbone y tokenizador oficiales indicados en `decision_config.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en test común | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (head_only 200k) | 4B + cabeza | No disponible | 67,28 % accuracy; 30,90 % F1 macro | S²-MAS v1.2 (solo investigación) | Hugging Face, requiere backbone aparte |
| Qwen4B LoRA + head (200k) | 4B + cabeza (LoRA) | No disponible | 74,14 % accuracy; 36,73 % F1 macro | No disponible | Variante del mismo proyecto |
| Qwen/Qwen3.5-4B-Base | 4B | No disponible | No aplica (modelo base sin cabeza de decisión) | No disponible en la información | Hugging Face |

No se dispone de comparaciones con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: S²-MAS Controlled Model Research License v1.2, solo para uso científico no comercial, sin redistribución y sin ingeniería inversa, extracción o destilación no autorizadas. No apto para producción comercial.
- El repositorio no incluye el backbone: es necesario descargar por separado Qwen/Qwen3.5-4B-Base y el tokenizador, lo que complica el despliegue.
- Solo inglés y solo dominio financiero de consumo; no es un modelo de propósito general.
- Rendimiento limitado: la accuracy del 67,28 % y el F1 macro del 30,90 % quedan por debajo de la variante LoRA con los mismos datos, lo que indica que la cabeza congelada no captura toda la señal disponible.
- Riesgo de respuestas sesgadas hacia las distribuciones de las encuestas reales empleadas en el entrenamiento, con posible infrarrepresentación de hogares atípicos.
- Riesgo de alucinación no evaluado explícitamente; el modelo selecciona entre candidatos cerrados, lo que reduce pero no elimina decisiones incorrectas.
- Requiere proporcionar un estado de hogar en la inferencia; sin él, las respuestas no son válidas.
- El motor GENESE/MAS permanece privado, lo que limita la reproducibilidad completa del entorno de simulación.
- No se documentan longitudes de contexto, cuantizaciones soportadas ni latencias, lo que dificulta planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ya9919/qwen3.5-4b-base-finance-head-200k
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio del proyecto S²-MAS: https://github.com/KataDavidXD/s2-mas
- Paper S²-MAS: https://github.com/KataDavidXD/s2-mas/blob/main/paper/S2_MAS_Paper.pdf
- Licencia: https://huggingface.co/ya9919/YN-4b-head-200k/blob/main/LICENSE
- Ejemplos QA en JSON: https://huggingface.co/ya9919/qwen3.5-4b-base-finance-head-200k/blob/main/qa_examples.json

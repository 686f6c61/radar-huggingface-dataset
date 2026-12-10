# ya9919/laya-finance-matched-sft-rlcd-50k

## Resumen

Laya-finance-matched-sft-rlcd-50k (denominación interna del repositorio `ya9919/laya-finance-matched-sft-rlcd-50k`, anteriormente `sharp-421m-rlcd-50k`) es un checkpoint de investigación de 421 millones de parámetros desarrollado por el autor `ya9919` en el marco del proyecto S²-MAS, un simulador multiagente a escala social orientado al estudio de decisiones financieras de hogares. No es un modelo generativo de texto al uso: se trata de un encoder con una cabeza de decisión que puntúa opciones de respuesta a preguntas financieras de encuesta, seleccionando la alternativa más probable de un menú de candidatos.

El modelo parte de `ya9919/YN-421m-sft-50k` (un ajuste supervisado sobre 50 000 ejemplos) y aplica una continuación RLCD (Reinforcement Learning from Contrastive Distillation) durante una pasada adicional sobre los mismos 50 000 registros, combinando entropía cruzada con un término de gradiente de política basado en proper scoring sobre logits ruidosos de opciones. Su propósito es servir como referencia de comparación en un benchmark de doce sistemas agrupados en seis rutas de modelado de decisión.

Es relevante ahora porque documenta una adaptación de presupuesto fijo dentro de una infraestructura de simulación de 500 millones de personas-hogar sintéticas y 12 millones de agentes evaluados en condiciones emparejadas. La licencia es estrictamente de investigación no comercial, sin redistribución, lo que limita su uso a entornos académicos autorizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base `answerdotai/ModernBERT-large`) con cabeza de decisión Laya de dos capas |
| Parametros totales | 421.293.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia reportada solo en BF16 nativo) |
| Idiomas soportados | Ingles (en) |
| Licencia | S²-MAS Controlled Model Research License v1.2 (uso cientifico no comercial, sin redistribucion) |
| Formato de pesos | safetensors |
| Libreria | laya |
| Tamano del repo | 0,8 GB |
| Precision de inferencia | PyTorch BF16 nativo |
| Modelo base | ya9919/YN-421m-sft-50k |

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder `answerdotai/ModernBERT-large` al que se le conserva la cabeza de decisión Laya original de dos capas. El modelo no genera texto libre: recibe el estado completo del hogar, la pregunta y el menú completo de opciones candidatas, y produce una puntuación por opción. La inferencia evalúa conjuntamente estado, pregunta y todas las alternativas.

El entrenamiento parte del checkpoint SFT50 (`ya9919/YN-421m-sft-50k`) y aplica una continuación RLCD de una sola pasada sobre 50 000 filas distintas de la partición de entrenamiento de decisión-QA. La etapa terminal expone 50 000 filas, con 100 000 exposiciones acumuladas de fila y 50 000 filas distintas acumuladas. La selección de checkpoint se realiza con un conjunto de desarrollo fijo de 20 000 ejemplos. El método RLCD combina entropía cruzada con un término de gradiente de política basado en proper scoring sobre logits ruidosos de opciones. El aprendizaje de decisión emplea datos de encuesta reales; el motor GENESE/MAS permanece privado y los registros de entrenamiento y evaluación no se distribuyen.

## Capacidades

- Clasificación de opciones en preguntas financieras de encuesta con menú de candidatos cerrado (por ejemplo, tenencia de tarjetas de crédito, cuentas de depósito a la vista en renminbi, cuentas de valores, depósitos a plazo no vencidos).
- Puntuación de opciones mediante cabeza de decisión dedicada, no mediante generación autoregresiva.
- Integración en pipelines de simulación multiagente para modelar decisiones de consumo, reservas de efectivo y pagos de hogares sintéticos.
- Manejo de estados de hogar como entrada junto con la pregunta y el menú de candidatos.
- Cero decisiones inválidas reportadas en el test común (todas las salidas caen dentro del conjunto de opciones definido).
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Simulación de decisiones de hogar a escala: el modelo puntúa opciones financieras para agentes sintéticos dentro del motor S²-MAS, permitiendo evaluar cómo políticas de decisión afectan consumo y reservas en 12 millones de agentes emparejados.
- Investigación comparativa de métodos de decisión: sirve como checkpoint de referencia de la ruta de encoder option-scoring frente a otras cinco rutas (modelos de lenguaje con cabezas de decisión, SFT de siguiente token, clasificación de esquema dinámico, encoders multimodales e interfaces de proveedor).
- Encuestas financieras sintéticas: genera respuestas plausibles a preguntas de tenencia de productos financieros para aumentar o validar conjuntos de datos de encuesta cuando no se dispone de microdatos completos.
- Análisis de sensibilidad de políticas: al variar el estado del hogar y mantener la pregunta y el menú, permite estudiar cómo cambia la probabilidad de cada opción ante cambios en el estado.
- Evaluación de robustez de clasificadores financieros: su métrica de F1 macro por pregunta (que pondera las 119 versiones de pregunta por igual) lo hace útil como baseline para detectar sesgos por clase en tareas de opción múltiple.
- Reproducción académica del benchmark S²-MAS: permite replicar la comparación de doce sistemas y verificar las ganancias reportadas frente al padre SFT50 y a la referencia Laya nativa.

## Benchmarks y rendimiento

Test común retenido: 240 458 registros QA, 119 versiones de pregunta y 8 275 grupos de encuestado/hogar. La precisión pondera cada registro por igual; las decisiones inválidas cuentan como incorrectas. El F1 macro por pregunta promedia sobre cada clase candidata definida dentro de cada versión y luego pondera las 119 versiones por igual.

| Checkpoint / referencia | Accuracy (%) | F1 macro por pregunta (%) | Decisiones invalidas |
|---|---:|---:|---:|
| Este checkpoint | 72,9258 | 34,7841 | 0 |
| Padre SFT50 | 72,6942 | 34,8511 | 0 |
| Laya nativa original, referencia BF16 emparejada | 60,1972 | 29,5995 | 0 |

Frente a su padre SFT50, el paper reporta +0,2316 puntos de accuracy (IC 95 %: 0,1771–0,2854) y −0,0671 puntos de F1 macro por pregunta (IC 95 %: −0,1516–0,0197).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,85 GB solo para pesos (421 M de parámetros a 2 bytes); con activaciones y buffers de la cabeza de decisión, el consumo realista se sitúa en el rango de 2–4 GB para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente; una RTX 4090, A100 o H100 aportan margen para lotes grandes y mayor throughput.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: la model card indica el uso de la interfaz de inferencia nativa Laya con la configuración de encoder, tokenizer y cabeza de decisión suministradas. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al no ser un modelo generativo, estos motores no son aplicables directamente.
- Latencia y throughput: no disponibles. La inferencia reportada es en BF16 nativo sobre PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en test común (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (RLCD continuation) | 421 M | no disponible | 72,9258 | S²-MAS v1.2 (no comercial) | Hugging Face, 18 descargas |
| YN-421m-sft-50k (padre SFT50) | 421 M | no disponible | 72,6942 | no disponible | Hugging Face |
| Laya nativa original (referencia BF16 emparejada) | no disponible | no disponible | 60,1972 | no disponible | Referencia interna del benchmark |

No se dispone de datos públicos de otros modelos comparables fuera del benchmark S²-MAS; las tres entradas anteriores son las únicas con métricas reportadas en la información disponible.

## Limitaciones y advertencias

- Licencia estrictamente no comercial: la S²-MAS Controlled Model Research License v1.2 permite uso científico no comercial, prohíbe la redistribución y veta la ingeniería inversa, extracción o destilación no autorizadas. Cualquier uso en producción requiere autorización expresa (yli9919@hku.hk).
- Los registros de entrenamiento y evaluación no se distribuyen; el acceso a los datos de origen requiere autorización del proveedor.
- El modelo solo procesa inglés y solo responde a preguntas de opción cerrada con menú de candidatos definido; no es un asistente conversacional ni un generador de texto libre.
- Requiere proporcionar el estado del hogar en inferencia; sin él, las respuestas no son interpretables.
- El F1 macro por pregunta es bajo (34,78 %) pese a la accuracy del 72,9 %, lo que indica un rendimiento desigual entre clases y versiones de pregunta; la accuracy alta puede reflejar el desbalance de clases del test.
- La mejora frente al padre SFT50 es marginal en accuracy (+0,23 puntos) y ligeramente negativa en F1 macro (−0,07 puntos), con intervalos de confianza que incluyen el cero en el caso del F1.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de calibración deficiente en la puntuación de opciones ante estados de hogar fuera de la distribución de entrenamiento.
- El motor GENESE/MAS es privado, lo que dificulta la reproducción completa del pipeline de simulación.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos de encuesta reales, es probable que herede sesgos demográficos y geográficos de la muestra original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ya9919/laya-finance-matched-sft-rlcd-50k
- Modelo base SFT50: https://huggingface.co/ya9919/YN-421m-sft-50k
- Licencia: https://huggingface.co/ya9919/YN-421m-rlcd-50k/blob/main/LICENSE
- Repositorio del proyecto S²-MAS: https://github.com/KataDavidXD/s2-mas
- Paper S²-MAS: https://github.com/KataDavidXD/s2-mas/blob/main/paper/S2_MAS_Paper.pdf
- Ejemplos QA en JSON: qa_examples.json (referenciado en la model card del repositorio)
- Encoder base: `answerdotai/ModernBERT-large`

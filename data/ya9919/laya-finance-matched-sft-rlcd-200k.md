# ya9919/laya-finance-matched-sft-rlcd-200k

## Resumen

Laya-finance-matched-sft-rlcd-200k es un checkpoint de investigación desarrollado por el autor ya9919 en el marco del proyecto S²-MAS, un entorno de simulación multiagente a escala social para estudiar decisiones financieras de hogares. El modelo parte del checkpoint base ya9919/YN-421m-sft-200k y aplica una continuación de entrenamiento mediante RLCD (Refinement Learning from Contrastive Decisions) sobre 200.000 filas de un conjunto de datos de preguntas y respuestas financieras. No es un modelo generativo de texto libre, sino un codificador con una cabeza de decisión que puntúa opciones candidatas.

Con 421.293.830 parámetros, el modelo emplea ModernBERT-large como codificador subyacente y conserva la cabeza de decisión de dos capas original de Laya. Su tarea es responder preguntas de elección múltiple sobre estados financieros de hogares (uso de tarjetas de crédito, cuentas de depósito, cuentas de valores, depósitos a plazo), puntuando el estado del hogar, la pregunta y el menú completo de candidatos. Es relevante como pieza de un benchmark comparativo de rutas de decisión dentro del paper S²-MAS, no como herramienta de producción.

El modelo está entrenado únicamente en inglés y se distribuye bajo una licencia de investigación controlada que prohíbe el uso comercial y la redistribución. Su rendimiento en el test común es de 73,9268 % de accuracy y 36,0503 % de F1 macro por pregunta, con una mejora marginal pero estadísticamente significativa frente a su padre SFT200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer (ModernBERT-large) con cabeza de decisión de dos capas |
| Parametros totales | 421.293.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia reportada en BF16 nativo; safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | S²-MAS Controlled Model Research License v1.2 (other) |
| Formato de pesos | safetensors |
| Libreria | laya |
| Tamano del repo | 0,8 GB |
| Modelo base | ya9919/YN-421m-sft-200k |
| Precision de inferencia | PyTorch BF16 nativo |

## Arquitectura y entrenamiento

El modelo es un codificador ModernBERT-large (`answerdotai/ModernBERT-large`) al que se le añade la cabeza de decisión original de Laya de dos capas. La inferencia puntúa conjuntamente el estado del hogar, la pregunta y el menú completo de candidatos, produciendo logits de opción sobre los que se calcula la decisión. No genera texto: es un modelo de scoring de opciones dentro de la ruta "encoder option scoring" del benchmark S²-MAS.

El entrenamiento parte del checkpoint SFT200 (ya9919/YN-421m-sft-200k) y aplica una continuación RLCD: una pasada adicional sobre las mismas 200.000 filas de la partición de entrenamiento de decision-QA. La RLCD nativa combina entropía cruzada con un término de policy-gradient de proper-score sobre logits de opción ruidosos. El checkpoint se selecciona con un conjunto de desarrollo fijo de 20.000 ejemplos. Las exposiciones acumuladas son 400.000 filas (200.000 distintas), y el checkpoint seleccionado corresponde a 200.000 exposiciones en esta etapa. El aprendizaje de decisiones del proyecto usa datos de encuestas reales; la implementación del motor GENESE/MAS permanece privada.

## Capacidades

- Puntuación de opciones en preguntas de elección múltiple sobre finanzas de hogares (respuestas tipo sí/no y menús de candidatos).
- Decisión sobre estado financiero del hogar: uso de tarjetas de crédito, cuentas de depósito a la vista en renminbi, cuentas de valores, depósitos a plazo no vencidos.
- Procesamiento conjunto de estado del hogar, pregunta y menú completo de candidatos en una sola pasada.
- Cero decisiones inválidas reportadas en el test común (0 invalid decisions).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es un scorer de una sola decisión).
- Capacidades multilingües: solo inglés.
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Evaluación comparativa de métodos de decisión: usar el checkpoint como referencia de la ruta "encoder option scoring" en el benchmark S²-MAS, comparando su accuracy y F1 macro por pregunta frente a las otras cinco rutas (SFT next-token, clasificación dinámica, encoders multimodales, interfaces de proveedor).
- Investigación sobre RLCD: servir como punto de comparación frente al control de continuación CE, dado que comparte padre y presupuesto de pasada adicional, para aislar el efecto del término policy-gradient.
- Replicación de experimentos de simulación de hogares: integrar el modelo en el motor GENESE/MAS (privado) para puntuar decisiones de consumo y financiación en los 12 millones de agentes sintéticos del paper.
- Estudio de robustez de encoders financieros: analizar el comportamiento del modelo sobre las 119 versiones de pregunta y 8.275 grupos de hogar del test común para detectar sesgos por formulación.
- Docencia e investigación académica: usar el checkpoint como ejemplo reproducible de adaptación de bajo presupuesto (una pasada sobre 200k filas) sobre un encoder de 421M parámetros.
- Auditoría de licencias y linaje de modelos: examinar la cadena SFT200 → RLCD como caso de estudio de checkpoints derivados bajo licencias de investigación controlada.

## Benchmarks y rendimiento

Test común: 240.458 registros QA, 119 versiones de pregunta, 8.275 grupos de hogar. La accuracy pondera cada registro por igual; las decisiones inválidas cuentan como incorrectas. El F1 macro por pregunta promedia sobre cada clase candidata definida y pondera las 119 versiones por igual.

| Checkpoint / referencia | Accuracy (%) | F1 macro por pregunta (%) | Decisiones invalidas |
|---|---:|---:|---:|
| Este checkpoint | 73,9268 | 36,0503 | 0 |
| Padre SFT200 | 73,8753 | 35,9949 | 0 |
| Laya nativo original, referencia BF16 emparejada | 60,1972 | 29,5995 | 0 |

Frente a su padre SFT200, el paper reporta +0,0516 puntos de accuracy (IC 95 %: 0,0029–0,1020) y +0,0554 puntos de F1 macro por pregunta (−0,0380–0,1654). Las diferencias emparejadas se calculan sobre las predicciones subyacentes antes del redondeo mostrado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,85 GB en BF16 (421M parámetros × 2 bytes), más memoria para activaciones y la cabeza de decisión; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna; una RTX 4090, A100 o H100 es sobredimensionada para este tamaño. Una RTX 3060 de 12 GB o incluso una GPU integrada con suficiente memoria compartida puede ejecutarlo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con 2 GB o más de VRAM.
- Opciones de despliegue: interfaz de inferencia nativa de Laya con la configuración de encoder, tokenizer y cabeza de decisión suministradas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser un encoder con cabeza de scoring, estos servidores de generación no aplican directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy en test común | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (RLCD) | 421M | No disponible | 73,9268 % | S²-MAS v1.2 (solo investigación) | Hugging Face, 22 descargas |
| YN-421m-sft-200k (padre) | 421M | No disponible | 73,8753 % | S²-MAS v1.2 (solo investigación) | Hugging Face |
| Laya nativo original | No disponible | No disponible | 60,1972 % | S²-MAS v1.2 (solo investigación) | Referencia del paper |

Las otras rutas del benchmark (SFT next-token, clasificación dinámica, encoders multimodales, interfaces de proveedor) no tienen métricas individuales publicadas en la información disponible. No se dispone de comparación con modelos de propósito general como ModernBERT-large sin cabeza de decisión, ya que la tarea es específica del benchmark.

## Limitaciones y advertencias

- El modelo no es generativo: solo puntúa opciones candidatas de un menú predefinido; no puede responder preguntas abiertas ni mantener conversaciones.
- Entrenado exclusivamente en inglés; no soporta castellano ni otros idiomas.
- Licencia S²-MAS Controlled Model Research License v1.2: uso científico no comercial únicamente, prohibida la redistribución y la ingeniería inversa, extracción o destilación no autorizadas. No apto para producción comercial.
- La mejora frente al padre es marginal (+0,05 puntos de accuracy) y el intervalo de confianza del F1 macro incluye el cero; el beneficio práctico es discutible.
- El F1 macro por pregunta es bajo (36,05 %), lo que indica dificultad para clasificar correctamente todas las clases candidatas, especialmente las minoritarias.
- Depende de un estado de hogar y un menú de candidatos correctamente formateados; el autor advierte que se debe proporcionar un estado de hogar al ejecutar la inferencia.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de decisiones incorrectas o mal calibradas sobre estados de hogar fuera de la distribución de las encuestas reales de entrenamiento.
- El motor GENESE/MAS y los datos de encuestas subyacentes no son públicos, lo que limita la reproducibilidad completa.
- Sesgos conocidos: no documentados en la información proporcionada; al entrenar con encuestas reales, puede heredar sesgos demográficos y financieros de la muestra.
- Solo 22 descargas y 0 likes en Hugging Face: ecosistema mínimo, sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ya9919/laya-finance-matched-sft-rlcd-200k
- Modelo base: https://huggingface.co/ya9919/YN-421m-sft-200k
- Repositorio GitHub del proyecto S²-MAS: https://github.com/KataDavidXD/s2-mas
- Paper S²-MAS (PDF): https://github.com/KataDavidXD/s2-mas/blob/main/paper/S2_MAS_Paper.pdf
- Licencia: https://huggingface.co/ya9919/YN-421m-rlcd-200k/blob/main/LICENSE
- Ejemplos de QA en JSON: qa_examples.json (referenciado en la model card)

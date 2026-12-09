# ya9919/qwen3.5-4b-base-finance-head-50k

## Resumen

YN-4b-head-50k es un checkpoint de investigación publicado por el usuario ya9919 dentro del proyecto S²-MAS (society-scale multi-agent simulation), un marco de simulación multiagente a escala social para estudiar cómo las decisiones de los hogares afectan al consumo, las reservas de efectivo y los pagos. El modelo no es un modelo de lenguaje conversacional al uso: se trata de una cabeza de decisión escalar compartida (decision head) entrenada sobre el backbone oficial congelado Qwen/Qwen3.5-4B-Base, que puntúa candidatos codificados de forma independiente para responder preguntas de elección financiera de opción múltiple.

El checkpoint se enmarca en la ruta de comparación "modelo de lenguaje más cabeza de decisión aprendida" del benchmark del proyecto, y sirve como referencia de backbone congelado en la comparación de presupuestos anidados. Se entrenó con 50.000 filas distintas del conjunto de entrenamiento de decisión-QA, con 100.000 exposiciones acumuladas seleccionadas de una ejecución terminal de 250.000, y se seleccionó mediante un conjunto de desarrollo fijo de 20.000 ejemplos.

Su relevancia es acotada y experimental: aporta un punto de comparación controlado frente a una variante LoRA del mismo backbone que actualiza tanto el modelo como la cabeza, y demuestra que congelar el backbone limita el rendimiento en esta tarea. El repositorio es de tamaño mínimo (0,0 GB) y contiene únicamente el archivo de la cabeza, no los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3.5-4B-Base congelado) más cabeza de decisión escalar compartida que puntúa candidatos codificados independientemente |
| Parametros totales | Aproximadamente 4B en el backbone (no se especifica el número exacto de parámetros de la cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la inferencia reportada usa backbone en BF16 y puntuación de candidatos en FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | S²-MAS Controlled Model Research License v1.2 (uso científico no comercial, sin redistribución) |
| Formato de pesos | head.pt (PyTorch); el backbone oficial debe obtenerse por separado |

## Arquitectura y entrenamiento

El modelo combina el backbone preentrenado Qwen3.5-4B-Base, que permanece completamente congelado, con una cabeza escalar compartida que aprende a puntuar menús de candidatos codificados de forma independiente. El método de entrenamiento se etiqueta como `head_only`: solo se actualizan los parámetros de la cabeza, mientras que el backbone aporta las representaciones del estado del hogar, la pregunta y el menú completo de candidatos. La inferencia puntúa conjuntamente el estado, la pregunta y el menú completo de opciones.

El entrenamiento utilizó 50.000 filas distintas del conjunto de entrenamiento de decisión-QA, con 250.000 exposiciones terminales en la etapa y 100.000 exposiciones acumuladas en el checkpoint seleccionado. La selección del checkpoint se hizo con un conjunto de desarrollo fijo de 20.000 ejemplos; la partición de desarrollo completa (412.873 ejemplos) se reserva para comparar los dos métodos de adaptación Qwen4B de 200k. El aprendizaje de decisiones se basa en datos de encuestas reales. No se documentan detalles sobre volumen total de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Puntuación de candidatos para preguntas de elección múltiple sobre finanzas de hogares (uso de tarjetas de crédito, cuentas de depósito a la vista, cuentas de valores, depósitos a plazo no vencidos).
- Clasificación de decisiones financieras binarias y de menú cerrado a partir de un estado de hogar más una pregunta.
- Evaluación de opciones con candidatos codificados de forma independiente mediante una cabeza escalar compartida.
- No es un modelo generativo de texto libre: no produce respuestas abiertas, sino puntuaciones sobre un menú de candidatos predefinido.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Investigación en simulación multiagente: el checkpoint sirve como política de decisión para agentes sintéticos de hogares dentro del motor GENESE/MAS, puntuando opciones financieras a partir del estado del hogar.
- Benchmark de métodos de adaptación: se usa como referencia de backbone congelado frente a variantes LoRA en la comparación de presupuestos anidados del proyecto S²-MAS.
- Estudio de transferencia de encuestas a simulación: permite evaluar cuánto del conocimiento financiero del backbone preentrenado se aprovecha solo con una cabeza entrenada sobre datos de encuesta reales.
- Análisis de ablation de congelación: al aislar el aprendizaje en la cabeza, facilita medir la contribución del ajuste del backbone frente al ajuste de la cabeza.
- Reproducción de resultados del paper: proporciona el punto de comparación de 50k filas únicas para replicar las tablas del artículo S²-MAS.
- Evaluación de robustez de decisiones financieras: permite analizar la tasa de decisiones inválidas (0 en el test común) y el comportamiento por versión de pregunta en un conjunto de 240.458 registros.

## Benchmarks y rendimiento

Conjunto de test común: 240.458 registros de QA, 119 versiones de pregunta y 8.275 grupos de encuestado/hogar. La precisión pondera cada registro por igual y las decisiones inválidas cuentan como incorrectas; el F1 macro por pregunta promedia sobre cada clase candidata definida y luego pondera las 119 versiones por igual.

| Checkpoint / referencia | Precision (%) | F1 macro por pregunta (%) | Decisiones invalidas |
|---|---:|---:|---:|
| Este checkpoint (head-only, 50k) | 67,3369 | 31,0166 | 0 |
| Qwen4B LoRA + head, mismas 50k QA únicas | 73,7289 | 36,6225 | 0 |

El checkpoint LoRA comparable actualiza el backbone y la cabeza compartida con los mismos ejemplos únicos; este checkpoint congela el backbone y aísla el aprendizaje en la cabeza de decisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un backbone de aproximadamente 4B en BF16 se requiere del orden de 8-9 GB solo para los pesos, más memoria para activaciones y puntuación de candidatos en FP32.
- GPU recomendadas: no se especifican; por tamaño del backbone, una GPU con 16-24 GB de VRAM (RTX 4090, A10, L4) sería suficiente para el backbone en BF16, y A100/H100 para lotes grandes.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 16 GB o más, aunque el autor no lo confirma.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el paquete incluye `qwen_decision.py` como interfaz de puntuación de candidatos, que requiere el paquete local, el backbone oficial y el tokenizador indicados en `decision_config.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el test común | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YN-4b-head-50k (este) | ~4B (backbone congelado) + cabeza | No disponible | 67,34% precisión; 31,02% F1 macro | S²-MAS Controlled Research v1.2 | Hugging Face (solo head.pt) |
| Qwen4B LoRA + head (50k) | ~4B (backbone ajustado) + cabeza | No disponible | 73,73% precisión; 36,62% F1 macro | No disponible | Referencia interna del proyecto |
| Otras rutas del benchmark S²-MAS (encoder, SFT next-token, clasificación dinámica, encoder multimodal, interfaces de proveedor) | No disponible | No disponible | No disponible en la información proporcionada | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene los pesos del backbone: es imprescindible obtener Qwen/Qwen3.5-4B-Base por separado, lo que añade una dependencia externa y posibles incompatibilidades de versión.
- El modelo no genera texto libre; solo puntúa menús de candidatos cerrados, por lo que no sirve para QA abierta ni para conversación.
- Rendimiento inferior al de la variante LoRA con los mismos datos (67,34% frente a 73,73% de precisión), lo que refleja la limitación de congelar el backbone.
- El F1 macro por pregunta es bajo (31,02%), lo que indica un comportamiento desigual entre versiones de pregunta y posibles sesgos hacia clases mayoritarias.
- Entrenado únicamente en inglés y sobre datos de encuestas de hogares con preguntas sobre cuentas en renminbi, lo que puede introducir sesgos geográficos y de dominio.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de puntuaciones erróneas o mal calibradas en estados de hogar fuera de la distribución de entrenamiento.
- Licencia restrictiva: uso científico no comercial, sin redistribución; no apta para producción comercial sin autorización expresa.
- El motor GENESE/MAS es privado, lo que limita la reproducibilidad completa del entorno de simulación.
- El tamaño del repositorio es de 0,0 GB y las descargas son muy bajas (32), lo que sugiere poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ya9919/qwen3.5-4b-base-finance-head-50k
- Repositorio GitHub del proyecto S²-MAS: https://github.com/KataDavidXD/s2-mas
- Paper S²-MAS: https://github.com/KataDavidXD/s2-mas/blob/main/paper/S2_MAS_Paper.pdf
- Licencia: https://huggingface.co/ya9919/YN-4b-head-50k/blob/main/LICENSE
- Ejemplos de QA en JSON: qa_examples.json (referenciado en la model card)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base

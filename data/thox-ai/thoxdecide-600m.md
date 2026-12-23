# Thox-ai/ThoxDecide-600M

## Resumen

ThoxDecide-600M es un modelo de decisión y enrutamiento (routing) de 587M de parámetros desarrollado por Thox-ai, ajustado a partir del modelo base `LiquidAI/d1-omni-600M`. No es un modelo conversacional: responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado dado en una sola pasada y con cero tokens generados, lo que lo convierte en una pieza de infraestructura para clasificar, puntuar y enrutar peticiones antes de delegar en un modelo mayor.

Su relevancia radica en el tamaño: el GGUF en Q8_0 ocupa 407 MB (246 MB en Q4_K_M), frente a los 2,87 GB más 0,86 GB de proyector de su hermano mayor ThoxDecide-3B, lo que permite co-desplegarlo junto a un modelo de chat en dispositivos con memoria limitada. La superficie verificada hoy es un host Linux con CPU; las superficies móviles están pendientes o bloqueadas.

La arquitectura subyacente es un tronco bidireccional LFM2.5 de 381M parámetros con cabeza de decisión, más torres de visión y audio congeladas. El modelo está entrenado sobre 5.892 filas de decisión del dataset `Thox-ai/thoxmind-decision-sft` y se distribuye bajo licencia LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tronco bidireccional LFM2.5 (381M) con cabeza de decisión; torres de visión y audio congeladas |
| Parametros totales | 587M (380.732.161 parámetros en pesos completos según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de servicio usa `-b 4096 -ub 4096` en llama.cpp) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); pesos PyTorch en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (PyTorch) y GGUF (llama.cpp) |
| Pipeline | text-classification |
| Modelo base | LiquidAI/d1-omni-600M |
| Tamano del repo | 3,8 GB |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/d1-omni-600M`, un modelo de 587M parámetros compuesto por un tronco bidireccional LFM2.5 de 381M con cabeza de decisión, más torres de visión y audio. Las torres de visión y audio se congelaron durante el ajuste, por lo que los ficheros `mmproj-d1-omni-600M` de Liquid AI contienen los mismos pesos de torre. El modelo expone en PyTorch la función `system_one(state, questions)` mediante `AutoModel.from_pretrained(path, trust_remote_code=True)`.

El entrenamiento utilizó `Thox-ai/thoxmind-decision-sft` `data/train-v2.jsonl`: 5.892 filas de decisión, de las cuales se excluyeron 660 filas de chat por no tratarse de un modelo conversacional. Se entrenaron 5.560 filas y se reservaron 332 para calibración como grupos de estado completos (con dígitos y referencias de ticket normalizados), de modo que ningún estado de calibración es una copia cercana de un estado de entrenamiento. El solapamiento de estados con los conjuntos de evaluación es cero. Cada fila se renderizó con la plantilla del modelo base. No se dispone de información sobre número total de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

La innovación técnica principal es el mecanismo de decisión de una sola pasada con cero tokens generados: en lugar de generar texto, el modelo responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. El modelo GGUF se sirve con llama.cpp (`llama-server`, commit `2cbca389f515`) mediante el endpoint `POST /v1/systemone`, una pregunta por llamada.

## Capacidades

- Decisión y enrutamiento tipado: responde preguntas de tipo `noul` (sí/no), `choice` (selección entre criterios) y `score` (puntuación) sobre un estado textual.
- Clasificación de privacidad y sensibilidad: el ejemplo de la model card evalúa si un mensaje es `public`, `personal` o `sensitive`.
- Enrutamiento de peticiones: precisión de etiqueta de ruta de 0,900 en el conjunto held-out (frente a 0,700 del modelo base).
- Escalado (escalation): señal para derivar decisiones ambiguas a un modelo mayor; precisión de escalado de 1,000 y recall de 0,667.
- Calibración de confianza: ECE de 0,179 en Q8_0 GGUF (0,224 en PyTorch con temperaturas ajustadas), frente a 0,137 del base.
- Entropía como señal de ambigüedad: gap de entropía (ambiguo menos claro) de 0,162 en Q8_0 GGUF.
- Extracción de características: el pipeline declarado es text-classification y el tag incluye `feature-extraction`.
- No soporta generación de texto ni conversación: es exclusivamente un modelo de decisión.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés.
- Capacidades de visión y audio: las torres están presentes y congeladas, pero los estados de imagen y audio con este GGUF no han sido probados.

## Casos de uso

- Enrutamiento de peticiones en producción: antes de invocar un modelo grande, ThoxDecide-600M clasifica la petición con una pregunta `choice` sobre la ruta adecuada. Con 0,900 de precisión de etiqueta de ruta y 105 ms de latencia mediana en CPU, añade un coste despreciable frente al coste de un modelo de chat grande.
- Filtrado de privacidad en pasarelas de mensajes: el ejemplo de la model card evalúa si un mensaje es público, personal o sensible antes de reenviarlo a un servicio externo. La pregunta `choice` con criterios explícitos permite política de datos configurable sin reentrenar.
- Escalado selectivo a modelos mayores: la señal de escalado (precisión 1,000, recall 0,667) permite derivar solo los casos ambiguos a ThoxDecide-3B o a un LLM grande, reduciendo el coste medio por decisión.
- Co-despliegue en dispositivos con memoria limitada: el GGUF Q4_K_M ocupa 246 MB y el Q8_0 407 MB, frente a los 2,87 GB más 0,86 GB de proyector de ThoxDecide-3B. Cabe junto a un modelo de chat en un PC pequeño o en un host Linux con CPU; en móviles y tabletas está bloqueado por falta de soporte nativo de `/v1/systemone` en los runtimes de llama de ThoxChat.
- Puntuación de calidad o riesgo en pipelines de datos: la pregunta `score` con exactitud de 0,540 y acierto dentro de uno de 0,860 permite asignar puntuaciones ordinales a estados en procesos de curación o moderación.
- Detección de ambigüedad para revisión humana: el gap de entropía de 0,162 en Q8_0 GGUF separa estados ambiguos de claros, lo que sirve para encolar revisión manual solo en los casos de mayor incertidumbre.
- Enrutamiento de bajo nivel en gateways HTTP: el endpoint `POST /v1/systemone` de llama-server acepta una pregunta por llamada con un JSON de estado y preguntas, lo que facilita integrarlo como microservicio en un gateway existente.

## Benchmarks y rendimiento

Conjunto held-out: 433 decisiones de `Thox-ai/thoxmind-decision-sft` `data/holdout.jsonl`, más un conjunto ambiguo de 24 estados para entropía. Ninguno se usó en entrenamiento ni calibración.

| Metrica | Barra | Base d1-omni-600M | ThoxDecide-600M PyTorch (T ajustada) | ThoxDecide-600M Q8_0 GGUF (T enviada) | ThoxDecide-3B v3 |
|---|---|---|---|---|---|
| Exactitud noul held-out | >= 0,90 | 0,680 | 0,781 | 0,775 | 0,837 |
| Exactitud choice held-out | >= 0,85 | 0,548 | 0,768 | 0,768 | 0,858 |
| Score exacto held-out | >= 0,70 | 0,330 | 0,540 | 0,540 | 0,630 |
| Score dentro de uno | >= 0,95 | 0,800 | 0,860 | 0,860 | 0,960 |
| ECE de calibración (noul+choice) | <= 0,10 | 0,137 | 0,224 | 0,179 | 0,129 |
| Gap de entropía (ambiguo - claro) | >= 0,25 | -0,068 | 0,009 | 0,162 | 0,094 |
| Precisión de escalado | >= 0,80 | 0,333 | 1,000 | 1,000 (cumple) | 1,000 |
| Recall de escalado | >= 0,80 | 0,222 | 0,667 | 0,667 | 1,000 |
| Exactitud de etiqueta de ruta | - | 0,700 | 0,900 | 0,900 | 1,000 |
| Exactitud global held-out | superar al base | 0,552 | 0,721 | 0,718 | 0,797 |

Barras cumplidas: solo la precisión de escalado. No cumplidas: exactitud noul, exactitud choice, score exacto, score dentro de uno, ECE de calibración, gap de entropía y recall de escalado. La columna GGUF corresponde al fichero Q8_0 servido con llama-server en un host CPU de HF Jobs, una pregunta por llamada. La columna de ThoxDecide-3B está citada de `Thox-ai/ThoxDecide-3B` `results/eval-v3-metrics.json`.

No se ejecutaron la batería golden-36 de thoxrouter (sus estados no están en el repositorio del corpus) ni la métrica de ruta mínima suficiente.

Rendimiento por fichero:

| Fichero | Bytes | Exactitud global en /v1/systemone | Latencia mediana (CPU) |
|---|---|---|---|
| ThoxDecide-600M-Q8_0.gguf | 407.204.672 | 0,718 | 105 ms |
| ThoxDecide-600M-Q4_K_M.gguf | 246.760.256 | 0,734 | 94 ms |
| ThoxDecide-600M-F16.gguf | 764.048.224 | 0,721 | 88 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB en Q4_K_M, 0,41 GB en Q8_0 y 0,76 GB en F16, según el tamaño de los ficheros GGUF.
- GPU recomendadas: no se especifican; el despliegue verificado es en CPU (host Linux y host CPU de HF Jobs).
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU con más de 1 GB de VRAM puede alojar el Q8_0 o el F16, aunque el autor no reporta pruebas en GPU.
- Opciones de despliegue: llama.cpp `llama-server` con endpoint `POST /v1/systemone` (verificado, commit `2cbca389f515`); PyTorch con `AutoModel.from_pretrained(path, trust_remote_code=True)` y la función `system_one(state, questions)`.
- Latencia y throughput: latencia mediana en CPU de 105 ms (Q8_0), 94 ms (Q4_K_M) y 88 ms (F16), una pregunta por llamada. No se reporta throughput.
- Dispositivos móviles: bloqueados. ThoxAir está bloqueado (256 MB de RAM no lo contienen) y los móviles y tabletas requieren soporte nativo de `/v1/systemone` en su runtime de llama, que las builds de ThoxChat para iOS y Android no tienen todavía.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud global held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxDecide-600M | 587M (381M tronco + cabeza) | No disponible | 0,718 (Q8_0 GGUF) | LFM Open License v1.0 | Público en Hugging Face |
| ThoxDecide-3B | No disponible | No disponible | 0,797 | No disponible | Público en Hugging Face |
| LiquidAI/d1-omni-600M (base) | 587M | No disponible | 0,552 | LFM Open License v1.0 | Público en Hugging Face |

ThoxDecide-3B supera al modelo de 600M en todas las métricas de exactitud (0,797 frente a 0,718 global; 0,837 frente a 0,775 en noul; 0,858 frente a 0,768 en choice) y cumple además la barra de recall de escalado (1,000 frente a 0,667), pero su Q8_0 ocupa 2,87 GB más 0,86 GB de proyector. El modelo base d1-omni-600M queda por debajo en todas las métricas de decisión, con 0,552 de exactitud global.

## Limitaciones y advertencias

- No es un modelo conversacional: no genera texto ni mantiene diálogo; solo responde preguntas tipadas sobre un estado.
- Solo inglés: no hay soporte multilingüe declarado.
- Exactitud insuficiente para varias barras: no alcanza las barras de exactitud noul (0,775 frente a 0,90), choice (0,768 frente a 0,85), score exacto (0,540 frente a 0,70) ni score dentro de uno (0,860 frente a 0,95).
- Calibración deficiente: ECE de 0,179 en Q8_0 GGUF (0,224 en PyTorch con temperaturas ajustadas), por encima de la barra de 0,10 y peor que el modelo base (0,137). Las probabilidades no deben usarse sin recalibración.
- Gap de entropía por debajo de la barra: 0,162 frente a 0,25, lo que limita la fiabilidad de la señal de ambigüedad.
- Recall de escalado de 0,667: uno de cada tres casos que deberían escalarse no se escalan.
- Torres de visión y audio congeladas y no probadas con este GGUF: no asumir capacidades multimodales en producción.
- Dispositivos móviles bloqueados: sin soporte nativo de `/v1/systemone` en los runtimes de llama de ThoxChat para iOS y Android; ThoxAir bloqueado por RAM.
- Licencia LFM Open License v1.0: es una licencia "other" con términos propios; revisar el texto enlazado antes de uso comercial.
- La model card contiene notas de visibilidad que describen el repositorio como privado o interno en el momento de su redacción; el repositorio es público desde el 2026-12-23, pero los límites de uso y la licencia siguen aplicando.
- Riesgo de alucinación en el sentido de clasificaciones erróneas: al ser un modelo de decisión, los errores se traducen en rutas equivocadas o puntuaciones sesgadas, no en texto inventado.
- No se ejecutaron la batería golden-36 de thoxrouter ni la métrica de ruta mínima suficiente, por lo que faltan datos de evaluación en esos escenarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-600M
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Licencia: https://huggingface.co/LiquidAI/d1-omni-600M/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Thox-ai/thoxmind-decision-sft
- Modelo hermano mayor: https://huggingface.co/Thox-ai/ThoxDecide-3B

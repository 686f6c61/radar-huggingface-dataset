# ShaliniSrivastava/toolcall-verifier-modernbert-v3b

## Resumen

Tool-call verifier: ModernBERT v3b es un clasificador de aproximadamente 150 millones de parámetros desarrollado por Shalini Srivastava que evalúa, antes de su ejecución, si una llamada a herramienta propuesta por un agente LLM en un flujo de atención al cliente es incorrecta. El modelo recibe la conversación entre usuario y agente junto con una única tool call candidata, y devuelve la probabilidad de que esa llamada sea errónea, lo que permite enrutar los casos de riesgo a revisión humana, a un segundo modelo o a un reintento antes de que se produzca cualquier efecto real.

Se trata de un fine-tuning de `answerdotai/ModernBERT-base` (22 capas, hidden size 768, pooling `[CLS]`, dos etiquetas) sobre datos de τ²-bench en los dominios de retail, aerolíneas y telecomunicaciones, complementados con datos de function calling de BFCL. Su relevancia práctica radica en que ofrece una verificación local, sin coste por llamada de API y con inferencia en CPU de portátil en torno a 0,7 segundos, superando según el autor a GPT-5-mini (AUROC 0,771 frente a 0,719) en la detección de errores reales de agentes.

El modelo está pensado como una capa de control de calidad en pipelines agénticos de producción, no como un sustituto del juicio humano ni como un clasificador de seguridad. Detecta siete categorías de error: valor de argumento incorrecto, estado obsoleto, herramienta equivocada, llamada repetida, fallo al propagar el resultado de una herramienta, error de herramienta ignorado y violación de política.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ModernBertForSequenceClassification` (transformer encoder), 22 capas, hidden size 768, pooling `[CLS]` |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens soportados por el modelo base; 4.096 tokens usados en entrenamiento y evaluación |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors fp32/fp16; el autor entrenó en fp16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 (pesos); etiquetas humanas del test set publicado bajo CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`, 598.439.784 bytes, SHA-256 `617accea7753c55ff139c71abc14b283b7bd96ff3a9ba9042159f2e10d004c24`) |
| Modelo base | `answerdotai/ModernBERT-base` (Apache-2.0) |
| Pipeline | `text-classification` (2 etiquetas: 0 correcto, 1 incorrecto) |
| Tamaño del repositorio | 0,6 GB |
| Entrenamiento | Kaggle, una GPU T4, fp16, 3 épocas, lr 2e-5, batch efectivo 16 (micro-batch 2, 8 pasos de acumulación), semilla 42, 1,9 horas (6.780 s) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT afinado para clasificación de secuencias. La entrada se construye con la función `format_input_v2`, que concatena un bloque de política (texto de las 18 herramientas de escritura), el esquema de herramientas del dominio correspondiente, la conversación y la llamada candidata; el clasificador aplica pooling sobre el token `[CLS]` y produce dos logits (correcto / incorrecto). El checkpoint publicado corresponde a la mejor época según F1 de validación.

Los datos de entrenamiento combinan conversaciones de atención al cliente en inglés de τ²-bench (retail, aerolíneas y telecomunicaciones) con datos de function calling de BFCL. Las etiquetas se asignaron siguiendo una guía de anotación documentada (D-024) con siete clases de error. El conjunto de test consta de 363 filas revisadas humanamente. No se documenta en la información disponible el uso de RLHF ni DPO; se trata de un fine-tuning supervisado convencional. La innovación principal no es arquitectónica sino de planteamiento: verificar la llamada antes de ejecutarla, con un modelo pequeño que corre en local y sin coste de API.

## Capacidades

- Clasificación binaria de llamadas a herramienta: devuelve P(incorrecta) para una tool call dada una conversación y un esquema de herramientas.
- Detección de siete tipos de error: argumento incorrecto, estado obsoleto, herramienta equivocada, llamada repetida, resultado no propagado, error de herramienta ignorado y violación de política.
- Soporte de umbrales de operación configurables (`fa10`, `fa5`, etc.) para ajustar el punto de trabajo según la tasa de falsas alarmas tolerada.
- Inferencia local en CPU de portátil (~0,7 s por llamada según el autor), sin envío de conversaciones a APIs externas.
- Integración como paso previo en pipelines agénticos: enrutado a revisión humana, a un segundo modelo o a reintento.
- Capacidades multilingües: no disponibles; solo inglés.
- No soporta tool calling como emisor, ni agentes multi-paso, ni visión, ni audio, ni modo de razonamiento extendido. Es exclusivamente un verificador.

## Casos de uso

- Verificación previa en agentes de atención al cliente: antes de ejecutar una cancelación de pedido, un cambio de reserva o una modificación de línea telefónica, el verificador puntúa la llamada y las de riesgo alto se derivan a un humano o a un reintento. Es adecuado porque fue entrenado exactamente sobre los dominios de τ²-bench retail, aerolíneas y telecom.
- Enrutado selectivo a revisión humana: con el umbral `fa10` se captura aproximadamente el 33 % de las llamadas incorrectas derivando solo el 10 % de las correctas, lo que reduce la carga de revisión frente a revisar todo.
- Segunda opinión barata frente a un LLM juez: sustituye o complementa llamadas a GPT-5-mini para la comprobación de tool calls, con coste cero por inferencia y sin salida de datos del entorno local.
- Detección de estado obsoleto en flujos multi-turno: cuando el usuario ha cambiado un dato (dirección, fecha, importe) y el agente propone una llamada con el valor antiguo, el verificador puede marcarla antes de que se ejecute.
- Control de calidad en pipelines de CI/CD de agentes: ejecutar el verificador sobre conjuntos de conversaciones grabadas para medir la tasa de tool calls defectuosas tras cambios de prompt o de modelo.
- Filtrado previo en sistemas de reintento automático: usar la puntuación para decidir si se reintenta la generación de la llamada con contexto adicional (por ejemplo, el error de la herramienta anterior) antes de escalar.
- Auditoría offline de trazas: procesar logs de conversaciones y priorizar las llamadas con mayor probabilidad de error para revisión posterior.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Verificación pre-ejecución de tool call (incorrecta vs correcta) | Test real revisado por humanos, 363 filas, τ²-bench retail, airline y telecom | AUROC (IC bootstrap 95 %) | 0,771 (0,720-0,818) |

Comparaciones reportadas por el autor en la model card:

| Modelo | AUROC |
|---|---|
| toolcall-verifier-modernbert-v3b | 0,771 |
| GPT-5-mini | 0,719 |
| Atajo por longitud (baseline) | 0,675 |
| GPT-5-nano | 0,619 |

Puntos de operación declarados: recall 0,49 con el umbral por defecto (20 % de llamadas correctas marcadas), 0,33 con 10 % de falsas alarmas y 0,23 con 5 %.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (pesos de ~300 MB) y alrededor de 600 MB en fp32; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; una T4 basta para entrenamiento (fue entrenado en una sola T4) y para inferencia.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.), aunque la inferencia en CPU es viable.
- Despliegue: `transformers` con `predict.py` incluido en el repositorio; compatible con Text Embeddings Inference y con endpoints de Hugging Face (`endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia: aproximadamente 0,7 s por llamada en CPU de portátil según el autor, frente a 3,9 s con GPT-5-mini. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| toolcall-verifier-modernbert-v3b | ~150 M | 4.096 usados (8.192 soportados) | Clasificador de verificación de tool calls | Apache-2.0 | Hugging Face |
| GPT-5-mini (como juez) | no disponible | no disponible | LLM generalista usado como verificador | propietaria | API |
| GPT-5-nano (como juez) | no disponible | no disponible | LLM generalista usado como verificador | propietaria | API |

No se dispone de información sobre otros clasificadores dedicados a la verificación de tool calls con los que comparar directamente.

## Limitaciones y advertencias

- Solo inglés y solo dominios de atención al cliente similares a τ²-bench; el comportamiento en otros dominios, herramientas o idiomas no está probado.
- No debe usarse para bloquear o aprobar automáticamente llamadas con consecuencias reales sin intervención humana.
- No explica por qué una llamada es incorrecta: devuelve una puntuación, no una razón.
- No está entrenado ni probado para seguridad (detección de llamadas maliciosas o inyectadas).
- Las puntuaciones no están calibradas como probabilidades; los umbrales son ajustes basados en ranking.
- Recall moderado: 0,49 en el umbral por defecto con un 20 % de falsas alarmas; a 5 % de falsas alarmas el recall cae a 0,23. Es una herramienta de priorización, no de cobertura completa.
- El AUROC de 0,771 procede de un test de 363 filas y está declarado por el autor, no verificado de forma independiente.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos negativos y falsos positivos en la clasificación.
- La licencia Apache-2.0 permite uso comercial de los pesos; las etiquetas del test set publicado están bajo CC BY 4.0 y requieren atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShaliniSrivastava/toolcall-verifier-modernbert-v3b
- Código y resultados en GitHub: https://github.com/Shalini-Srivastavaaa/toolcall-verifier
- Test set etiquetado por humanos: https://huggingface.co/datasets/ShaliniSrivastava/toolcall-verifier-test-set
- Registro de decisiones: https://github.com/Shalini-Srivastavaaa/toolcall-verifier/blob/main/docs/decision_log.md
- Writeup del proyecto: https://github.com/Shalini-Srivastavaaa/toolcall-verifier/blob/main/docs/writeup.md
- Guía de etiquetado: https://github.com/Shalini-Srivastavaaa/toolcall-verifier/blob/main/docs/labeling_guide.md
- Avisos de terceros: https://github.com/Shalini-Srivastavaaa/toolcall-verifier/blob/main/THIRD_PARTY_NOTICES.md
- Licencia de datos: https://github.com/Shalini-Srivastavaaa/toolcall-verifier/blob/main/DATA_LICENSE.md
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base

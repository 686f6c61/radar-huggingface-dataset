# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3

## Resumen

szl-receiptagent-qwen35-0.8b-v3 es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-0.8B, desarrollado por SZLHOLDINGS y orientado a tareas de agente sobre recibos (extraccion, validacion y conversacion estructurada sobre documentos de compra). El repositorio contiene tanto el adaptador PEFT como un checkpoint completo fusionado en precision nativa, generado a partir de la fusion del adaptador con su base declarada y acompanado de un recibo de fusion (`merge_receipt.json`).

El modelo es de escala reducida: 752.393.024 parametros en el checkpoint fusionado, lo que lo situa en la franja de 0,8B que indica su nombre. Al derivar de Qwen3.5-0.8B hereda la arquitectura y la ventana de contexto del modelo base, aunque la model card no explicita estos valores. La licencia es Apache 2.0 tanto para el modelo base como para el adaptador, lo que facilita su uso comercial sin obligaciones adicionales de atribucion mas alla de las habituales.

Su relevancia practica radica en el nicho: un agente especializado en recibos que puede ejecutarse en hardware modesto (portatil con GPU Blackwell, segun el recibo de entrenamiento incluido). No obstante, la propia model card declara que los benchmarks estandar no se han ejecutado (`NOT RUN`) y que la firma criptografica de los recibos es un hueco conocido, por lo que las cifras de rendimiento deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B), ajuste mediante LoRA |
| Parametros totales | 752.393.024 (checkpoint fusionado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos safetensors en precision completa; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT + checkpoint completo fusionado con `config.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y se especializa mediante un adaptador LoRA entrenado por SZLHOLDINGS. El repositorio conserva el adaptador como artefacto de referencia y anade un checkpoint fusionado en precision completa (`model.safetensors` + `config.json`, cargable con `transformers`) producido por una fusion en CPU documentada en `merge_receipt.json`. La model card indica que el adaptador sigue siendo el artefacto de registro para todas las cifras y que los bytes fusionados no anaden ninguna afirmacion nueva.

El entrenamiento esta respaldado por un recibo (`training_receipt.laptop-blackwell.json`), lo que sugiere que el ajuste se ejecuto en un portatil con GPU Blackwell. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras) mas alla de las propias del modelo base.

## Capacidades

- Generacion de texto conversacional orientada a tareas de agente sobre recibos.
- Extraccion y estructuracion de datos de documentos de compra (segun el nombre y proposito declarado del modelo).
- Conversacion multi-turno (pipeline `text-generation` con tag `conversational`).
- Capacidad de razonamiento y codigo: heredada del modelo base Qwen3.5-0.8B, aunque no verificada con benchmarks en este ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: el modelo se presenta como "receiptagent", pero no se documentan formalmente las capacidades de planificacion.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Extraccion de datos de recibos: el modelo puede procesar el texto de un ticket o factura y devolver campos estructurados (comercio, fecha, importes, impuestos) en formato JSON, aprovechando su ajuste especifico sobre documentos de compra.
- Validacion y conciliacion de gastos: integrado en un pipeline de contabilidad, puede comparar los importes extraidos de un recibo con los registrados en un sistema de gestion y senalar discrepancias.
- Asistente conversacional para empleados: un chatbot interno que responde preguntas sobre la politica de gastos de la empresa y ayuda a completar una nota de gastos a partir de un recibo.
- Clasificacion de documentos: al ser un modelo de 0,8B, puede desplegarse en local para clasificar y enrutar recibos hacia distintos flujos (reembolso, auditoria, archivo) sin enviar datos financieros a la nube.
- Procesamiento en el borde: su tamano reducido permite ejecutarlo en un portatil o en un dispositivo con GPU de consumo, lo que resulta adecuado para aplicaciones de digitalizacion de recibos en movilidad o en entornos con restricciones de privacidad.
- Generacion de resumenes de gastos: a partir de varios recibos, el modelo puede redactar un resumen narrativo de los gastos de un viaje o de un periodo, facilitando la revision por parte de un responsable.
- Prototipado rapido de agentes documentales: al estar bajo Apache 2.0 y disponible como adaptador PEFT, sirve como base para experimentar con ajustes adicionales en dominios similares (facturas, albaranes) sin coste de licencia.

## Benchmarks y rendimiento

La model card declara explicitamente que los benchmarks estandar no se han ejecutado. La tabla de la propia card marca `NOT RUN` para MMLU-Pro, GPQA-Diamond, GSM8K, MATH-500, IFEval, BBH y ARC-C.

| Benchmark | Resultado |
|---|---|
| MMLU-Pro | NOT RUN |
| GPQA-Diamond | NOT RUN |
| GSM8K | NOT RUN |
| MATH-500 | NOT RUN |
| IFEval | NOT RUN |
| BBH | NOT RUN |
| ARC-C | NOT RUN |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 752 millones de parametros, en FP16 el checkpoint completo requiere aproximadamente 1,5 GB de VRAM; en cuantizacion de 8 bits, en torno a 0,8 GB; en 4 bits, alrededor de 0,4 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el recibo de entrenamiento menciona una GPU Blackwell de portatil, lo que indica que el ajuste cupo en hardware de consumo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en iGPU con suficiente memoria compartida para cuantizaciones agresivas.
- Opciones de despliegue: `transformers` (checkpoint fusionado), PEFT (adaptador sobre Qwen3.5-0.8B), y previsiblemente llama.cpp/Ollama si se generan cuantizaciones GGUF a partir del checkpoint fusionado (no se proporcionan en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| szl-receiptagent-qwen35-0.8b-v3 | 752 M | no disponible | NOT RUN | Apache 2.0 | Hugging Face (adaptador + fusionado) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas especializadas en extraccion de documentos de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos especializados equivalentes no esta disponible en la informacion proporcionada. El unico punto de referencia solido es el modelo base Qwen3.5-0.8B, del que este ajuste hereda arquitectura y licencia.

## Limitaciones y advertencias

- Ausencia total de benchmarks estandar: no hay evidencia publica de rendimiento en MMLU, GSM8K, IFEval ni en tareas de extraccion de recibos medida con un conjunto held-out verificado (`HELD-OUT: UNKNOWN`).
- Los recibos de evaluacion incluidos (`eval_dev_named_n.json`, `eval_dev_named_n.bound.json`) no estan firmados (`SIGNED: GAP`), por lo que su integridad no es verificable criptograficamente.
- Riesgo de alucinacion en la extraccion de campos: al ser un modelo de 0,8B, puede inventar importes o fechas cuando el texto del recibo es ambiguo o de baja calidad; se recomienda validacion posterior.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el modelo base, podria arrastrar los sesgos de sus datos de entrenamiento.
- Limitaciones de contexto e idioma: no se especifican la ventana de contexto ni los idiomas soportados, lo que impide garantizar su comportamiento en documentos en castellano o en recibos con formato no visto durante el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se ha encontrado un archivo NOTICE que aclare obligaciones adicionales de atribucion.
- Estado de publicacion incierto: la card indica `draft_state: HUB_PR_UNMERGED` y `publication_eligible: UNKNOWN`, lo que sugiere que la ficha puede estar en borrador y no consolidada.
- El checkpoint fusionado no dispone de un recibo held-out propio; sus cifras no deben citarse como evidencia independiente del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Recibo de fusion: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/73115c1d2fcb12750b2b45762e74bb42572aadfc/merge_receipt.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/73115c1d2fcb12750b2b45762e74bb42572aadfc/training_receipt.laptop-blackwell.json
- Evaluacion dev (named): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/73115c1d2fcb12750b2b45762e74bb42572aadfc/eval_dev_named_n.json
- Evaluacion dev (bound): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/73115c1d2fcb12750b2b45762e74bb42572aadfc/eval_dev_named_n.bound.json
- Repositorio GitHub: no disponible

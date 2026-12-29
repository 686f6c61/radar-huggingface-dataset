# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3

## Resumen

`szl-receiptagent-qwen35-0.8b-v3` es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base `Qwen/Qwen3.5-0.8B`, orientado a tareas de agente para recibos (ReceiptAgent) y a generación de texto conversacional. El repositorio se distribuye con la librería PEFT y contiene, además del adaptador, un checkpoint fusionado en precisión completa en la raíz (`model.safetensors` + `config.json`) generado por una fusión en CPU del adaptador sobre su base declarada, según indica la propia model card.

El modelo resuelve el problema de ejecutar un agente de dominio acotado (procesamiento de recibos) en un entorno de muy bajo coste computacional, ya que se apoya en una base de 0,8B de parámetros. Es relevante ahora por su enfoque de trazabilidad: la model card incluye un esquema de "recibos" de entrenamiento, evaluación y fusión con hashes SHA-256, aunque la propia card reconoce que las firmas están ausentes (SIGNED: GAP) y que no se han ejecutado benchmarks estándar.

La licencia declarada es Apache 2.0, tanto en la card como en el modelo base, lo que facilita su uso comercial. Los idiomas soportados no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `Qwen/Qwen3.5-0.8B`) con adaptador LoRA (familia `qwen3_5_text`) |
| Parametros totales | 0,8B en el modelo base (según nombre del repo); número exacto del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (el repositorio incluye safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT y checkpoint fusionado en precisión completa) |
| Libreria | peft |
| Tarea / pipeline | text-generation / conversational |
| Tamano del repo | 6,1 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El artefacto principal es un adaptador LoRA (PEFT) construido sobre `Qwen/Qwen3.5-0.8B`, un transformer de 0,8B parámetros de la familia Qwen 3.5. El repositorio también aloja un checkpoint fusionado en precisión completa en la raíz del repo, obtenido mediante una fusión en CPU del adaptador sobre su base, documentada en `merge_receipt.json`. La propia model card aclara que el adaptador es el artefacto de referencia para cualquier cifra y que los bytes fusionados no añaden claims independientes.

El entrenamiento se documenta mediante un recibo (`training_receipt.laptop-blackwell.json`), lo que sugiere que el ajuste se realizó en hardware tipo laptop con GPU Blackwell. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describe ninguna innovación arquitectónica adicional más allá del ajuste LoRA. La evaluación se registra en ficheros `eval_dev_named_n.json` y `eval_dev_named_n.bound.json`, pero no se ha encontrado evidencia de held-out verificado ni de benchmarks estándar ejecutados.

## Capacidades

- Generación de texto conversacional en tarea de agente ("conversational", "text-generation").
- Procesamiento de recibos (ReceiptAgent) como dominio de especialización según el nombre del repositorio.
- Capacidad de agente multi-turno inferida del pipeline `conversational`, aunque no se documenta explícitamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas declarados como no disponibles).
- Capacidades de visión, audio o thinking mode: no disponibles.

## Casos de uso

- Extracción estructurada de campos de recibos: el adaptador está especializado en recibos, por lo que puede usarse para convertir texto de tickets en JSON con campos como fecha, importe, comercio e impuestos, aprovechando su bajo coste computacional.
- Procesamiento por lotes en backend de contabilidad: al estar construido sobre una base de 0,8B puede ejecutarse en CPU o en GPUs de gama baja, haciéndolo viable para pipelines masivos de digitalización de gastos.
- Asistente conversacional de validación de gastos: el pipeline conversacional permite mantener intercambios para aclarar datos faltantes en un recibo antes de registrarlo.
- Integración en ERPs o apps de gasto: al ser un adaptador LoRA de 0,8B y licencia Apache 2.0, puede incrustarse en servicios ligeros sin restricciones comerciales conocidas.
- Prototipado agéntico con presupuesto mínimo: útil como baseline para experimentar con pipelines de agentes sobre recibos antes de migrar a modelos mayores.
- Evaluación de metodologías de trazabilidad de modelos: los recibos SHA-256 y el esquema de evidencia de la card pueden usarse como caso de estudio sobre auditoría de adaptadores.

## Benchmarks y rendimiento

La model card declara explícitamente que los benchmarks estándar no se han ejecutado (`NOT_RUN`). En la información disponible no figuran resultados de MMLU, MMLU-Pro, GPQA-Diamond, GSM8K, HumanEval ni otros. Los ficheros `eval_dev_named_n.json` y `eval_dev_named_n.bound.json` existen en el repositorio, pero sus cifras no están reproducidas en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base 0,8B en FP16: aproximadamente 1,6-2,0 GB; el tamaño exacto del adaptador no se documenta.
- Cabe en GPUs de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares con holgura; también en GPUs integradas y CPU con cuantización (aunque no se documentan cuantizaciones específicas para este repo).
- Despliegue posible con vLLM, llama.cpp, Ollama o TGI usando el checkpoint fusionado; el adaptador PEFT es cargable con `transformers` + PEFT.
- Los receipts de entrenamiento mencionan una "laptop Blackwell", sugiriendo que el ajuste se realizó en un portátil con GPU Blackwell.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `szl-receiptagent-qwen35-0.8b-v3` | 0,8B base + LoRA | No disponible | Apache 2.0 | Hugging Face (public) | Especializado en recibos, agente conversacional |
| `Qwen/Qwen3.5-0.8B` (base) | 0,8B | No disponible | Apache 2.0 | Hugging Face | Modelo generalista del que deriva |
| Otros adaptadores ReceiptAgent de SZLHOLDINGS (iteraciones hermanas) | 0,8B | No disponible | Apache 2.0 | Hugging Face | La card menciona "sibling / older iteration" |
| Modelos de la familia Qwen 2.5/3 de 0,5B-1,5B | 0,5B-1,5B | Hasta 32K en algunos casos | Apache 2.0 / otras | Hugging Face | Alternativas generalistas; benchmarks no están disponibles para esta comparativa |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo base generalista, hereda los sesgos de este.
- Riesgo de alucinación: no cuantificado; no hay benchmarks ni evaluación held-out verificada.
- Firma y trazabilidad: la card marca `SIGNED: GAP` y `HELD-OUT: UNKNOWN`, por lo que las cifras de la card no están firmadas criptográficamente.
- Benchmarks estándar: la propia card indica `NOT_RUN` para MMLU-Pro, GPQA-Diamond y GSM8K.
- Idiomas: no disponibles; puede no cubrir adecuadamente idiomas distintos del inglés o chino del modelo base.
- Licencia: Apache 2.0 tanto en el adaptador como en el base, sin NOTICE obligatorio detectado; no obstante, conviene verificar la licencia del modelo base original.
- Fusión: el checkpoint fusionado no tiene recibo propio de held-out, por lo que las evaluaciones sobre el fusionado no equivalen a las del adaptador.
- Producción: la falta de benchmarks estándar y de evaluación held-out recomienda validación propia antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/main/merge_receipt.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/main/training_receipt.laptop-blackwell.json
- Evaluaciones: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/main/eval_dev_named_n.json
- Evaluaciones enlazadas: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/main/eval_dev_named_n.bound.json
- GitHub: no disponible (la card marca `UNKNOWN`)

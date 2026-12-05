# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate

## Resumen

Chimpu qwen35-0.8b-v3-candidate (identificador de repositorio `SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate`) es un adaptador PEFT entrenado por SZL Holdings sobre el modelo base `unsloth/Qwen3.5-0.8B`. El nombre interno "Chimpu" proviene del quechua (marca o signo de hilo de lana coloreado) y se usa únicamente como nombre de presentación; el identificador del repositorio no ha cambiado. Se trata de un adaptador, no de un modelo completo: los pesos publicados en el repositorio son deltas LoRA que requieren cargar el modelo base para su uso.

El propósito declarado es servir como "ReceiptAgent v3 candidate", es decir, un agente especializado en el procesamiento de recibos y documentos financieros dentro de la línea B de la familia Chimpu. El modelo base Qwen3.5-0.8B es un transformer decoder-only de 0,8 mil millones de parámetros, lo que sitúa al adaptador en la gama de modelos pequeños orientados a despliegue en hardware modesto y a tareas de extracción de información estructurada.

La relevancia de esta ficha es limitada pero informativa: el autor publica de forma explícita un marcador "smoke bar NOT-QUALIFIED" en el informe de entrenamiento y no reclama que el adaptador haya superado la prueba de humo. Los resultados medidos disponibles (3/6 en la batería de evaluación) indican un rendimiento parcial en las pruebas internas. El repositorio ocupa 22 GB, un tamaño desproporcionado para un adaptador LoRA típico, lo que sugiere la inclusión de artefactos adicionales (checkpoints, logs o pesos intermedios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen3.5-0.8B |
| Parametros totales | 0,8 mil millones (modelo base); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer decoder-only de Qwen3.5-0.8B, sobre el que se aplica un adaptador LoRA (Low-Rank Adaptation) mediante la librería PEFT. El adaptador modifica un subconjunto de las matrices de pesos del modelo base con matrices de bajo rango, lo que permite un ajuste eficiente en memoria y un almacenamiento reducido en comparación con el fine-tuning completo. No se dispone de información sobre el rango del adaptador, las capas objetivo ni los hiperparámetros de entrenamiento.

En cuanto a los datos de entrenamiento, la model card menciona un "curriculum" asociado a los conjuntos `SZLHOLDINGS/szl-1-doctrine-sft` y `SZLHOLDINGS/verticals-sft-v1`, pero no se detalla la composición, el número de tokens ni si se emplearon técnicas de RLHF o DPO. El informe de entrenamiento (`training_report.json`) está marcado como `MEASURED_SMOKE_COMPLETED_NOT_QUALIFIED`, lo que indica que el entrenamiento se completó a nivel de prueba de humo pero no alcanzó el umbral de calidad declarado por el autor. No se documentan innovaciones técnicas destacables (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.5-0.8B.
- Procesamiento de recibos y documentos financieros: el rol declarado es "ReceiptAgent", orientado a la extracción y el razonamiento sobre documentos de gastos.
- Soporte de tool calling / function calling: no confirmado en la información disponible; depende de las capacidades del modelo base.
- Razonamiento multi-paso y uso como agente: el nombre "ReceiptAgent" sugiere un uso agéntico, pero no se documentan capacidades específicas de planificación.
- Capacidades multilingües: no disponibles; la model card no declara idiomas soportados.
- Modo de razonamiento (thinking): no disponible.
- Visión o audio: no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Extracción de datos de recibos: el adaptador se usaría para convertir texto OCR de recibos en campos estructurados (fecha, comercio, importe, impuestos). Es adecuado por su especialización declarada, aunque el rendimiento medido (3/6) aconseja validación previa.
- Clasificación de gastos: asignar categorías contables a partir de la descripción de un recibo, aprovechando el ajuste sobre datos de "verticales" financieras.
- Asistente de conciliación contable: generar borradores de asientos o resúmenes de gastos a partir de lotes de recibos, con revisión humana obligatoria.
- Preprocesamiento en pipelines de OCR: como etapa intermedia que normaliza y estructura texto extraído antes de enviarlo a un sistema mayor.
- Prototipado rápido en local: al ser un adaptador sobre un modelo de 0,8B, permite experimentar en una GPU de consumo con cuantización del modelo base.
- Investigación sobre fine-tuning eficiente: útil como ejemplo de adaptador LoRA con informes de evaluación publicados, para estudiar prácticas de documentación de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Resultado | Estado | Notas |
|---|---|---|---|
| eval_battery.json | 3/6 | MEASURED | Batería interna del autor |
| eval_battery_lane5_final.json | 3/6 | MEASURED | Curriculum `szl-1-doctrine-sft` |
| eval_battery_steward_root.json | 3/6 | MEASURED | Curriculum `verticals-sft-v1` |
| estate-battery | 3/6 | MEASURED | Dataset `frontier-54-runs` |
| mass-battery (lane5_final) | 3/6 | MEASURED | Dataset `frontier-54-runs` |
| training_report | - | MEASURED_SMOKE_COMPLETED_NOT_QUALIFIED | Prueba de humo no superada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las puntuaciones de 3/6 corresponden a baterías internas del autor y no son comparables con métricas públicas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8B en fp16 requiere aproximadamente 1,6 GB de pesos; en cuantización de 4 bits, alrededor de 0,5 GB. El adaptador añade una sobrecarga mínima (parámetros del adaptador no disponibles).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer modernas (GTX 1660 en adelante, con cuantización).
- Opciones de despliegue: llama.cpp, Ollama y vLLM pueden servir el modelo base; el adaptador PEFT requiere cargarlo junto al base mediante la librería `peft` (por ejemplo, con `PeftModel.from_pretrained`). TGI no está confirmado para adaptadores PEFT en esta configuración.
- Latencia y throughput: no disponibles. Para un modelo de 0,8B se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL ReceiptAgent qwen35-0.8b-v3 (este) | 0,8B (base) | No disponible | Apache 2.0 | Hugging Face | Adaptador PEFT; 3/6 en batería interna |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible | Hugging Face (unsloth) | Modelo base sin ajuste |
| Otros adaptadores ReceiptAgent de SZL | No disponible | No disponible | Apache 2.0 | Hugging Face (org SZLHOLDINGS) | Variantes de la misma familia |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (modelos especializados en extracción de recibos) en términos de rendimiento o contexto.

## Limitaciones y advertencias

- El informe de entrenamiento está marcado explícitamente como `MEASURED_SMOKE_COMPLETED_NOT_QUALIFIED`: el autor no reclama que el adaptador haya superado la prueba de humo.
- Rendimiento medido de 3/6 en las baterías internas, lo que indica una calidad parcial; no se recomienda su uso en producción sin una evaluación propia.
- No se documentan sesgos conocidos, pero al derivar de un modelo base pequeño es probable que herede sesgos de sus datos de preentrenamiento.
- Riesgo de alucinación: inherente a los modelos generativos de 0,8B, especialmente en tareas de extracción numérica donde la precisión es crítica.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingüe.
- Longitud de contexto no disponible; no se puede planificar su uso con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías de calidad hace necesario un proceso de validación.
- El tamaño del repositorio (22 GB) es anómalo para un adaptador LoRA; conviene revisar los artefactos incluidos antes de descargarlo.
- El nombre "Chimpu" es solo de presentación y no implica un cambio en el identificador del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Organización SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- GitHub de SZL Holdings: https://github.com/szl-holdings
- Dataset de benchmarks `frontier-54-runs`: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs
- Informe de evaluación `eval_battery.json`: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate/blob/main/receipts/eval_battery.json
- Informe de entrenamiento `training_report.json`: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate/blob/main/training_report.json
- Informe `training_report.salad-smoke-NOT-QUALIFIED.json`: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3-candidate/blob/main/training_report.salad-smoke-NOT-QUALIFIED.json

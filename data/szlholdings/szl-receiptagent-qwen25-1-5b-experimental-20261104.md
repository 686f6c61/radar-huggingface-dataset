# SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104

## Resumen

Chimpu qwen25-1.5b-experimental-20261104 (repo `SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104`) es un adaptador PEFT experimental desarrollado por SZL Holdings sobre el modelo base `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`. Está etiquetado como "ReceiptAgent" y orientado a la generación de texto con "recibos firmados" (receipts) como mecanismo de trazabilidad de entrenamiento y evaluación, dentro de la línea B de la familia Chimpu de la organización.

El modelo no es un modelo completo, sino un adaptador LoRA/PEFT de aproximadamente 0,1 GB de tamaño de repositorio que debe aplicarse sobre Qwen2.5-1.5B-Instruct cuantizado en 4 bits. Su relevancia es limitada y de carácter experimental: la propia model card lo marca como estado "STRICT-DONE" y "experimental", con resultados medidos escasos (4/6 en una batería de evaluación interna) y sin benchmarks públicos estándar.

Por su tamaño (1,5B parámetros en el base) y su enfoque en agentes de recibos, está pensado para tareas ligeras de extracción y validación de documentos, no para razonamiento complejo ni despliegues de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-1.5B-Instruct) con adaptador PEFT/LoRA |
| Parametros totales | 1,5B (modelo base); adaptador PEFT de tamaño no detallado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); adaptador en safetensors/PEFT |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); base en formato bnb-4bit |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen2.5-1.5B-Instruct cuantizado en 4 bits mediante bitsandbytes (`unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`). La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención estándar y tokenizador Qwen. El adaptador modifica los pesos del base para especializarlo en la tarea de "ReceiptAgent", es decir, generación y validación de recibos firmados.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO, hiperparámetros LoRA) no están disponibles en la información proporcionada. La model card menciona un "curriculum" `SZLHOLDINGS/szl-1-doctrine-sft` y recibos firmados de entrenamiento (`training_receipt.signed.json`) y evaluación (`eval_receipt.signed.json`), pero no se detallan los datos concretos. El modelo base `SZLHOLDINGS/receiptagent-1.5b-v2-trained` fue eliminado del Hub el 2026-11-25, aunque los recibos enlazados siguen disponibles.

## Capacidades

- Generación de texto en inglés, heredada de Qwen2.5-1.5B-Instruct.
- Especialización experimental en tareas de "ReceiptAgent": generación y validación de recibos firmados con trazabilidad.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada (el base Qwen2.5-Instruct lo soporta, pero el adaptador no lo documenta).
- Soporte de agentes y razonamiento multi-paso: no documentado; el enfoque es de tarea específica.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: etiquetas think no mencionadas en la información proporcionada; no se documenta modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Extracción y validación de recibos: el adaptador puede aplicarse sobre Qwen2.5-1.5B-Instruct para generar o verificar recibos estructurados con campos firmados, aprovechando el formato de "signed receipts" de la organización.
- Automatización de auditoría ligera: en pipelines internos donde se requiere trazabilidad de cada salida del modelo mediante recibos firmados, el adaptador permite generar esas salidas con metadatos verificables.
- Prototipado de agentes de documentos: para experimentar con agentes que procesan recibos o comprobantes en inglés, con un coste de cómputo bajo gracias al base de 1,5B en 4 bits.
- Evaluación de técnicas PEFT: como caso de estudio de adaptadores LoRA sobre modelos cuantizados en 4 bits, útil para investigadores que comparan métodos de ajuste eficiente.
- Clasificación y etiquetado de recibos: el modelo puede etiquetar o categorizar recibos en flujos de preprocesamiento documental, siempre que se valide su precisión con datos propios.
- Integración en entornos con recursos limitados: al ser un adaptador pequeño (0,1 GB) sobre un base de 1,5B, es adecuado para pruebas en GPU consumer o CPU con cuantización adicional.

## Benchmarks y rendimiento

La model card incluye una tabla de "Measured Results" con un único resultado medido: `mass-battery-receiptagent_1_5b_v2_trained.json` con puntuación 4/6 en estado MEASURED, correspondiente al modelo `SZLHOLDINGS/receiptagent-1.5b-v2-trained` (eliminado del Hub). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Benchmark | Resultado | Estado | Notas |
|---|---|---|---|
| mass-battery-receiptagent_1_5b_v2_trained | 4/6 | MEASURED | Modelo referenciado eliminado del Hub el 2026-11-25 |
| MMLU / HumanEval / GSM8K | no disponible | no disponible | Sin datos publicados |

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 1,5B en 4 bits requiere aproximadamente 1-2 GB de VRAM; el adaptador añade un overhead mínimo (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4); para mayor throughput, A10G, L4 o A100.
- Cabe en GPU consumer: sí, en GPUs con 4 GB o más (RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: PEFT con transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF, TGI con adaptadores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chimpu qwen25-1.5b-experimental (este) | 1,5B + adaptador PEFT | no disponible | 4/6 en batería interna | apache-2.0 | Hugging Face (262 descargas) |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32K (según documentación de Qwen) | benchmarks públicos de Qwen2.5 | apache-2.0 | Hugging Face |
| Adaptadores PEFT similares de 1,5B | ~1,5B | variable | no disponible | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre este adaptador y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como "experimental" y "STRICT-DONE", sin garantías de calidad para producción.
- Ausencia de benchmarks públicos: solo hay un resultado interno (4/6) y no hay métricas estándar que permitan comparar con otros modelos.
- Idiomas: solo inglés según la model card; no se documenta soporte multilingüe.
- Riesgo de alucinación: inherente a modelos de 1,5B; en tareas de recibos y datos estructurados puede generar campos o valores incorrectos.
- Dependencia del base: requiere cargar `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit` y aplicar el adaptador; no es un modelo autocontenido.
- Licencia: apache-2.0 permite uso comercial, pero el modelo base y el adaptador deben cumplir sus respectivas condiciones; verificar la licencia del base.
- Trazabilidad: los recibos firmados y el modelo referenciado (`receiptagent-1.5b-v2-trained`) fueron eliminados del Hub, lo que limita la reproducibilidad de los resultados medidos.
- Sin documentación de tool calling ni agentes: no se garantiza soporte de function calling en el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104
- Organización SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- GitHub de SZL Holdings: https://github.com/szl-holdings
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104/blob/main/receipts/eval_receipt.signed.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104/blob/main/receipts/training_receipt.signed.json
- Clave pública del propietario: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104/blob/main/receipts/owner_pubkey.json
- Batería de evaluación: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/mass-battery-receiptagent_1_5b_v2_trained.json
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit

# SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104

## Resumen

Chimpu qwen25-1.5b-experimental-20261104 (cuyo identificador de repositorio es `SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104`) es un adaptador PEFT de tipo LoRA entrenado sobre el modelo base `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`. Lo desarrolla SZLHOLDINGS y está orientado, segun su nombre y la descripcion de la model card, a tareas de "ReceiptAgent", es decir, procesamiento y gestion de recibos o justificantes con un enfoque de "recibos firmados" (signed receipts) que la organizacion usa como mecanismo de trazabilidad de sus resultados.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con aproximadamente 1.540 millones de parametros en el modelo base, y anade un conjunto de pesos LoRA de pequeno tamano (el repositorio completo ocupa unos 0,1 GB). Se distribuye bajo licencia Apache 2.0 y la model card lo etiqueta explicitamente como experimental, con estado interno "STRICT-DONE" y publicacion marcada como "UNKNOWN".

Es relevante ahora como ejemplo de adaptador especializado de bajo coste sobre un modelo pequeno cuantizado a 4 bits, pensado para despliegues ligeros en entornos con recursos limitados. No obstante, la informacion publica es escasa: la model card esta dominada por elementos de presentacion (banners, badges, graficos "holo") y no detalla el dataset de entrenamiento, la composicion de los datos ni resultados de evaluacion completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador PEFT/LoRA |
| Parametros totales | ~1.540 millones (modelo base Qwen2.5-1.5B-Instruct); adaptador LoRA de tamano no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este adaptador) |
| Tipos de cuantizacion | modelo base en 4 bits (bnb-4bit, segun el identificador del base model); cuantizaciones adicionales del adaptador no disponibles |
| Idiomas soportados | en (ingles, segun la etiqueta de idiomas del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo base se distribuye cuantizado a 4 bits mediante bitsandbytes (bnb-4bit), lo que reduce el espacio necesario para el entrenamiento y la inferencia. Sobre esa base, SZLHOLDINGS entrena un adaptador LoRA (PEFT) cuyo objetivo declarado es actuar como "ReceiptAgent" para el procesamiento de recibos, con un sistema de "recibos firmados" criptograficamente (los archivos `eval_receipt.signed.json`, `training_receipt.signed.json` y `owner_pubkey.json` del repositorio).

La informacion sobre el entrenamiento es muy limitada. La model card menciona un curriculum denominado `SZLHOLDINGS/szl-1-doctrine-sft` y una bateria de evaluacion ("mass-battery") sobre la variante `receiptagent-1.5b-v2-trained`, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El repositorio incluye artefactos de trazabilidad (receipts auditables con hashes sha256) que sugieren un enfasis en la reproducibilidad y la verificabilidad de los resultados, aunque los valores concretos de las metricas no estan reflejados en la informacion disponible. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Procesamiento y gestion de recibos o justificantes (ReceiptAgent), segun el rol declarado por el autor.
- Generacion de "recibos firmados" como mecanismo de trazabilidad de resultados.
- Razonamiento basico y respuesta a instrucciones (capacidad del modelo Instruct subyacente).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idiomas del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion de datos de recibos y justificantes: el adaptador puede emplearse para identificar campos clave (importe, fecha, comercio, conceptos) en documentos de gasto, aprovechando su especializacion declarada como ReceiptAgent.
- Automatizacion de la contabilidad de gastos: integrado en un pipeline que reciba imagenes o texto de recibos y genere registros estructurados listos para su contabilizacion.
- Verificacion de integridad documental: el esquema de "recibos firmados" del autor permite asociar cada procesamiento a un artefacto verificable, util en auditorias internas.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1.5B cuantizado a 4 bits, puede ejecutarse en una unica GPU de consumo, lo que facilita pruebas de concepto de asistentes documentales.
- Clasificacion y enrutado de documentos financieros: el modelo puede etiquetar tipos de recibo o detectar anomalias en lotes de documentos antes de derivarlos a un sistema mayor.
- Educacion y demostraciones tecnicas: sirve como ejemplo de adaptacion LoRA sobre Qwen2.5 para quienes quieran replicar el flujo de entrenamiento con PEFT y trazabilidad por receipts.

## Benchmarks y rendimiento

La model card incluye una tabla de "Measured Results" con una unica entrada evaluada: la bateria `mass-battery-receiptagent_1_5b_v2_trained.json` sobre el modelo `SZLHOLDINGS/receiptagent-1.5b-v2-trained`, con una puntuacion de 4/6 y estado "MEASURED". No se especifica que mide esa bateria ni como se desglosan los 6 items. No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

| Benchmark | Resultado | Modelo evaluado | Notas |
|---|---|---|---|
| mass-battery (receiptagent) | 4/6 | SZLHOLDINGS/receiptagent-1.5b-v2-trained | Metrica no detallada; estado MEASURED |
| MMLU, HumanEval, GSM8K y otros | no disponible | - | No publicados en la informacion proporcionada |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base cuantizado a 4 bits ocupa aproximadamente 1 GB de pesos; con el adaptador LoRA y overhead de activaciones, se estima un consumo de entre 1,5 y 3 GB de VRAM, aunque no hay mediciones oficiales en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo base en 4 bits; para mayor comodidad, una RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) ofrecen margen sobrado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con la libreria `peft` y `transformers`; tambien puede fusionarse con el modelo base y exportarse a GGUF para usarse con llama.cpp u Ollama, aunque este ultimo paso no esta documentado por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Chimpu qwen25-1.5b-experimental-20261104 | ~1,5B (base) + LoRA | no disponible | Apache 2.0 | Hugging Face | Adaptador experimental para recibos; evaluacion limitada |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Modelo base generalista; referencia de partida |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa generalista de tamano similar |
| Llama 3.2 1B Instruct | ~1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa generalista con contexto muy largo |

La comparativa es orientativa: no hay datos publicos de rendimiento del adaptador frente a estas alternativas, por lo que la eleccion deberia basarse en pruebas propias sobre la tarea de recibos.

## Limitaciones y advertencias

- Modelo marcado explicitamente como experimental por el autor; no se recomienda su uso directo en produccion sin validacion adicional.
- Idiomas soportados limitados al ingles segun la etiqueta del repositorio; el rendimiento en castellano no esta documentado.
- La model card no detalla el dataset de entrenamiento, por lo que se desconocen los sesgos potenciales introducidos por los datos de ajuste.
- Riesgo de alucinacion inherente a los modelos de 1,5B de parametros, especialmente en tareas de extraccion de datos financieros donde la precision es critica.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar su calidad con alternativas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; conviene verificar los terminos del modelo base de Unsloth.
- El repositorio contiene artefactos de presentacion (banners, graficos "holo", badges) que no aportan informacion tecnica verificable; la evaluacion real se reduce a una unica bateria de 6 items.
- La fecha de creacion del repositorio (2026-11-04) y las referencias internas a fechas futuras sugieren un contexto de publicacion poco convencional; conviene tratar los metadatos con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub de la organizacion: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Dataset de la bateria de evaluacion: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/mass-battery-receiptagent_1_5b_v2_trained.json
- Receipt de evaluacion: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104/blob/main/receipts/eval_receipt.signed.json
- Receipt de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104/blob/main/receipts/training_receipt.signed.json
- Clave publica del propietario: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104/blob/main/receipts/owner_pubkey.json

# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3

## Resumen

szl-receiptagent-qwen35-0.8b-v3 es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, publicado por SZLHOLDINGS y orientado a tareas de agente sobre recibos y documentos financieros. El repositorio contiene tanto el adaptador PEFT como un checkpoint completo fusionado en precision original, generado por un merge en CPU documentado en `merge_receipt.json`. El modelo suma 752.393.024 parametros en safetensors y se distribuye bajo licencia Apache 2.0.

El modelo se presenta como una iteracion "hermano o anterior" dentro de la familia interna Chimpu (linea B), con un nombre quechua de exhibicion (Chimpu) que no altera el identificador del repositorio. Su proposito declarado es actuar como agente de extraccion y tratamiento de recibos, aunque la model card no documenta el dataset de entrenamiento ni los hiperparametros concretos del ajuste.

La relevancia practica es limitada pero concreta: es un modelo pequeno (menos de 1000 millones de parametros) que puede ejecutarse en hardware de consumo, lo que lo hace util para prototipos de automatizacion documental en local. Sin embargo, la ausencia de benchmarks estandar ejecutados (MMLU-Pro, GPQA-Diamond, GSM8K y MATH-500 figuran como NOT RUN) y de evaluacion held-out verificable obliga a tratar cualquier afirmacion de rendimiento con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B), ajuste mediante LoRA/PEFT |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT y checkpoint completo fusionado) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen 3.5. Sobre esa base se aplica un ajuste fino con LoRA (library_name: peft), cuyo resultado se publica como adaptador. Adicionalmente, el repositorio incluye un checkpoint completo obtenido al fusionar el adaptador con su base declarada mediante un proceso de merge en CPU, con recibo en `merge_receipt.json`. El tag `qwen3_5_text` sugiere que el modelo opera exclusivamente sobre la torre de texto del base.

La model card indica presencia de evidencia de entrenamiento (TRAIN: PRESENT) y de evaluacion (EVAL: PRESENT), con ficheros `training_receipt.laptop-blackwell.json` y `eval_dev_named_n.json`, pero no detalla el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica la innovacion tecnica del ajuste mas alla del propio LoRA. El estado del borrador de la card es HUB_PR_UNMERGED y la firma criptografica figura como GAP, por lo que la trazabilidad de los recibos es parcial.

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation`.
- Extraccion y tratamiento de informacion de recibos y documentos financieros (proposito declarado por el nombre del modelo).
- Razonamiento de multiples pasos orientado a tareas de agente, segun la denominacion "receiptagent".
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan documentados.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada (el tag `qwen3_5_text` apunta solo a texto).

## Casos de uso

- Extraccion de campos de recibos: el modelo puede recibir el texto OCR de un ticket y devolver estructura JSON con fecha, comercio, importe e impuestos; su tamano reducido permite ejecutarlo en local sin enviar documentos a la nube.
- Clasificacion de gastos: dado un recibo transcrito, asignar categoria contable (restauracion, transporte, suministros) para alimentar un flujo de conciliacion.
- Procesamiento por lotes en CPU/GPU de consumo: al tener 752 millones de parametros, puede desplegarse en portatiles o estaciones con una sola GPU para procesar volumenes moderados de documentos.
- Prototipado de agentes documentales: servir como componente de extraccion dentro de un pipeline multi-agente antes de escalar a un modelo mayor, gracias a su licencia Apache 2.0 sin restricciones comerciales.
- Validacion de datos extraidos: comparar la salida estructurada con reglas de negocio y marcar discrepancias en un sistema de auditoria de gastos.
- Asistente interno de contabilidad: responder consultas sobre recibos ya procesados en un almacen local, manteniendo los datos dentro de la organizacion.
- Fine-tuning posterior: al ser un adaptador LoRA sobre una base pequena, sirve como punto de partida para ajustes especificos de dominio con coste de computo bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card marca explicitamente MMLU-Pro, GPQA-Diamond, GSM8K y MATH-500 como NOT RUN, y el campo `standard_benchmarks` figura como NOT_RUN. Los ficheros de evaluacion `eval_dev_named_n.json` existen, pero no se han expuesto sus cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precision FP16/BF16: aproximadamente 1,5 GB solo para pesos (752 millones de parametros), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,8-1 GB; en 4 bits, en torno a 0,4-0,6 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos profesionales, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, con margen amplio; tambien podria ejecutarse en CPU para inferencia por lotes con latencia mayor.
- Opciones de despliegue: transformers (checkpoint completo fusionado), PEFT (adaptador), y previsiblemente llama.cpp/Ollama o vLLM tras conversion a los formatos correspondientes, aunque el autor no documenta dichas conversiones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| szl-receiptagent-qwen35-0.8b-v3 | 752.393.024 | no disponible | NOT RUN | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas especializadas en extraccion documental de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de la misma categoria no puede completarse con rigor porque la informacion proporcionada no incluye cifras de rendimiento del modelo ni de sus alternativas. El unico contraste solido es con su propio modelo base, del que hereda arquitectura y licencia y al que anade el ajuste especifico para tareas de recibos.

## Limitaciones y advertencias

- Ausencia total de benchmarks estandar ejecutados: no hay evidencia publica de calidad en MMLU-Pro, GPQA-Diamond, GSM8K ni MATH-500.
- Evaluacion held-out marcada como UNKNOWN y firma criptografica como GAP; los recibos de entrenamiento y evaluacion no estan firmados, lo que limita la verificabilidad.
- La model card no documenta idiomas soportados, longitud de contexto ni composicion del dataset de entrenamiento.
- Riesgo de alucinacion inherente a un modelo de 0,8B en tareas de extraccion estructurada; conviene validar la salida con reglas deterministas antes de usarla en produccion contable.
- Sesgos conocidos: no documentados por el autor; al no especificarse el corpus de ajuste, no puede evaluarse su cobertura geografica o linguistica.
- El repositorio incluye un checkpoint fusionado sin recibo held-out propio, segun advierte la propia card; el artefacto de referencia es el adaptador.
- Estado del borrador de la card como HUB_PR_UNMERGED y origen GitHub desconocido: la trazabilidad del proyecto es incompleta.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero la falta de documentacion sobre el dataset de entrenamiento impide descartar obligaciones derivadas de los datos originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3
- Revision concreta citada: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/tree/73115c1d2fcb12750b2b45762e74bb42572aadfc
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/73115c1d2fcb12750b2b45762e74bb42572aadfc/eval_dev_named_n.json
- Recibo de evaluacion vinculado: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/73115c1d2fcb12750b2b45762e74bb42572aadfc/eval_dev_named_n.bound.json
- Recibo de merge: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/73115c1d2fcb12750b2b45762e74bb42572aadfc/merge_receipt.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v3/blob/73115c1d2fcb12750b2b45762e74bb42572aadfc/training_receipt.laptop-blackwell.json
- Repositorio GitHub del proyecto: no disponible

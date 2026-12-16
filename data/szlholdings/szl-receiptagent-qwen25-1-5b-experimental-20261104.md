# SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104

## Resumen

Chimpu qwen25-1.5b-experimental-20261104 (repo `SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104`) es un adaptador PEFT experimental desarrollado por SZL Holdings sobre el modelo base `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`. Su proposito declarado es actuar como "ReceiptAgent", un agente orientado a la generacion de recibos firmados y tareas de trazabilidad documental, segun la propia model card.

El artefacto publicado no es un modelo completo, sino un adaptador LoRA/PEFT de aproximadamente 0,1 GB que debe cargarse junto al modelo base cuantizado en 4 bits. La model card incluye un sistema de "receipts" firmados criptograficamente (`eval_receipt.signed.json`, `training_receipt.signed.json`, `owner_pubkey.json`) que documentan el entrenamiento y la evaluacion, aunque los campos de puntuacion aparecen vacios o no disponibles en la informacion proporcionada.

Su relevancia es limitada y de nicho: se trata de un experimento interno de una organizacion pequena, con 269 descargas y 0 likes en el momento de la consulta, sin resultados de benchmarks publicados en la informacion disponible y con un unico resultado medido (4/6 en una "mass-battery" interna) cuyo modelo de referencia fue retirado del Hub. Es util como ejemplo de adaptador PEFT ligero sobre Qwen2.5-1.5B, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador PEFT/LoRA |
| Parametros totales | 1,5B en el modelo base; tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct, no confirmada en la card) |
| Tipos de cuantizacion | modelo base en 4 bits (bnb-4bit); cuantizaciones adicionales del adaptador no disponibles |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA) montado sobre `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, es decir, sobre una version cuantizada en 4 bits del Qwen2.5-1.5B-Instruct de Alibaba. La arquitectura subyacente es un transformer decoder-only con atencion completa y RoPE, tipico de la familia Qwen2.5. El adaptador anade matrices de bajo rango a las capas de atencion y MLP del modelo base, lo que permite un ajuste fino con huella de memoria reducida.

La model card menciona un "curriculum" denominado `SZLHOLDINGS/szl-1-doctrine-sft` y un resultado medido de 4/6 en una bateria interna (`mass-battery-receiptagent_1_5b_v2_trained.json`) sobre el modelo `SZLHOLDINGS/receiptagent-1.5b-v2-trained`, que fue retirado del Hub el 2026-11-25. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas destacables. El entrenamiento se documenta mediante recibos firmados con sha256, pero los campos de metricas aparecen vacios en la informacion disponible.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 1,5B parametros.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas para el adaptador).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el nombre "ReceiptAgent" sugiere un uso orientado a agentes de recibos, pero no se documentan capacidades concretas de agente.
- Capacidades multilingues: solo ingles segun los metadatos del Hub.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Generacion de "recibos firmados" y trazabilidad documental: proposito declarado en la card, sin especificacion tecnica de como se implementa.

## Casos de uso

- Experimentacion con adaptadores PEFT sobre Qwen2.5-1.5B: el modelo sirve como plantilla para probar flujos de fine-tuning ligero con Unsloth y cuantizacion 4-bit en entornos con recursos limitados.
- Prototipado de agentes documentales: el nombre "ReceiptAgent" y los recibos firmados sugieren un uso en pipelines de verificacion de documentos, aunque la card no detalla el mecanismo.
- Evaluacion de trazabilidad de entrenamiento: los archivos `eval_receipt.signed.json`, `training_receipt.signed.json` y `owner_pubkey.json` permiten auditar el proceso de entrenamiento y evaluacion, util en entornos que exigen procedencia verificable.
- Generacion de texto en ingles en tareas ligeras: al estar basado en Qwen2.5-1.5B-Instruct, puede usarse para resumen, clasificacion o respuesta a preguntas simples en ingles.
- Integracion en pipelines de CI/CD para pruebas de adaptadores: el reducido tamano del repo (0,1 GB) facilita su carga en entornos de integracion continua.
- Base para fine-tuning adicional: al ser un adaptador PEFT, puede combinarse con otros adaptadores o continuar su entrenamiento sobre el mismo modelo base cuantizado.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion proporcionada es un resultado de 4/6 en una bateria interna (`mass-battery-receiptagent_1_5b_v2_trained.json`) sobre el modelo `SZLHOLDINGS/receiptagent-1.5b-v2-trained`, retirado del Hub. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Benchmark | Resultado | Modelo evaluado | Estado |
|---|---|---|---|
| Mass-battery interna | 4/6 | SZLHOLDINGS/receiptagent-1.5b-v2-trained (retirado) | Medido |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-1.5B-Instruct en 4 bits ocupa aproximadamente 1-1,5 GB de VRAM; el adaptador PEFT anade una cantidad marginal (repo de 0,1 GB). La VRAM total estimada es de 2-3 GB en inferencia.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: al ser un adaptador PEFT sobre un modelo cuantizado en 4 bits, el despliegue requiere cargar primero el modelo base con `bitsandbytes` y luego el adaptador. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI en la informacion disponible; llama.cpp y Ollama no soportan adaptadores PEFT directamente sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chimpu qwen25-1.5b-experimental-20261104 | 1,5B (base) + adaptador PEFT | no disponible | 4/6 en bateria interna | apache-2.0 | Hub de Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32K tokens (segun documentacion de Qwen, no confirmado en la card) | Benchmarks publicos de Qwen2.5 | apache-2.0 | Hub de Hugging Face |
| unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit | 1,5B en 4 bits | 32K tokens (heredado) | Benchmarks publicos de Qwen2.5 | apache-2.0 | Hub de Hugging Face |
| Otros adaptadores PEFT sobre Qwen2.5-1.5B | variable | heredado | no disponible | variable | Hub de Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base Qwen2.5-1.5B-Instruct, arrastra los sesgos de su dataset de entrenamiento.
- Riesgo de alucinacion: elevado, como en cualquier modelo de 1,5B parametros; el adaptador no documenta mitigaciones.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta confirmada en la card.
- Restricciones de licencia para uso comercial: licencia apache-2.0, permisiva para uso comercial, pero el modelo base cuantizado de Unsloth puede tener condiciones adicionales que deben verificarse.
- Caveats para produccion: el modelo es experimental ("experimental" en el nombre), con 0 likes y 269 descargas; el modelo de referencia de la unica metrica publicada fue retirado del Hub; los recibos de evaluacion y entrenamiento tienen campos vacios; no hay benchmarks estandar; el despliegue requiere cargar el modelo base cuantizado en 4 bits, lo que anade complejidad frente a un modelo completo.
- La model card contiene elementos visuales (banners SVG, graficos) y referencias a un sistema interno de "receipts" que no aportan informacion tecnica verificable sobre el rendimiento del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104
- Organizacion SZLHOLDINGS en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub de SZL Holdings: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104/blob/main/receipts/eval_receipt.signed.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104/blob/main/receipts/training_receipt.signed.json
- Clave publica del propietario: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104/blob/main/receipts/owner_pubkey.json
- Bateria de benchmark interna: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/mass-battery-receiptagent_1_5b_v2_trained.json

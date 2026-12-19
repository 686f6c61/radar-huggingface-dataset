# SHIRMTRY/datamate-agent-zalo2026

## Resumen

DataMate Agent Zalo2026 es un adaptador QLoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario SHIRMTRY para el Zalo AI Challenge 2026. No es un modelo de pesos completos: el repositorio contiene únicamente los pesos del adaptador (unos 161 MB en safetensors) que se aplican sobre el modelo base de 7.000 millones de parámetros. Su propósito es actuar como agente text-to-SQL y de razonamiento multi-paso sobre esquemas de bases de datos, con capacidad de responder preguntas de negocio en vietnamita e inglés.

El adaptador se entrenó con SFT estricto sobre un split solo de entrenamiento (1.022 registros de train y 118 de desarrollo), usando cuantización 4-bit NF4, LoRA con r=16, alpha=32 y dropout=0.05 sobre todas las proyecciones lineales, durante 1 época y 127 pasos con batch efectivo de 8 y longitud máxima de secuencia de 7.168 tokens. El entrenamiento se realizó en 2x Tesla T4 con una duración de 33.761 segundos (unas 9,4 horas) y una pérdida de evaluación de 0,03835.

Es relevante ahora porque ilustra un patrón habitual en competiciones y despliegues reales: adaptar un modelo de código de 7B con un presupuesto de cómputo muy reducido (2x T4) para una tarea vertical concreta (generación de consultas SQL y respuestas sobre datos de negocio), con un pipeline completo de evaluación, guardas anti-fuga de datos y despliegue offline en Docker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA/QLoRA acoplado |
| Parametros totales | 7B en el modelo base; adaptador LoRA de ~161,5 MB en safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 7.168 tokens durante el entrenamiento (max sequence length); contexto nativo del base Qwen2.5-Coder-7B-Instruct |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con double quant para entrenamiento e inferencia en T4; el base admite fp16/bf16 y cuantizaciones estándar de PEFT/bitsandbytes |
| Idiomas soportados | Vietnamita (vi) e inglés (en) |
| Licencia | other (licencia personalizada del autor; no especificada en detalle) |
| Formato de pesos | safetensors (adapter_model.safetensors), PEFT adapter_config.json, adapter.zip, tokenizer files |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout 0,05, aplicado sobre todas las proyecciones lineales del transformer Qwen2.5-Coder-7B-Instruct (revisión `c03e6d358207e414f1eca0bb1891e29f1db0e242`). El entrenamiento se hizo en modalidad QLoRA con cuantización 4-bit NF4 y double quantization, lo que permite ajustar un modelo de 7B en 2x Tesla T4. Se entrenó durante 1 época (127 pasos, batch efectivo 8, learning rate 1,5e-4 con scheduler coseno, semilla 42) sobre 1.022 registros de entrenamiento y 118 de desarrollo, descartando las filas que superaban los 7.168 tokens de longitud.

El dataset de entrenamiento es el split estricto solo-train `tnhuyinh/datamate-train-only-strict-20261212`, orientado a tareas de agente text-to-SQL y preguntas de negocio. El autor reporta una guarda anti-fuga de datos superada (0 marcadores de test, self-test pasado), lo que indica que el conjunto de entrenamiento no contiene ejemplos de los splits de evaluación. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas de agente.
- Generación de consultas SQL (text-to-SQL) a partir de preguntas en lenguaje natural sobre esquemas de bases de datos.
- Respuesta a preguntas de negocio con salida estructurada: números, porcentajes, tablas y respuestas del tipo "unanswerable" cuando la pregunta no es respondible con los datos disponibles.
- Capacidad de reintento: los programas fallidos se reintentan una vez y, si vuelven a fallar, se devuelve "unanswerable".
- Soporte multilingüe limitado a vietnamita e inglés.
- Integración con pipelines de evaluación y despliegue offline (Docker con `HF_HUB_OFFLINE=1` y `TRANSFORMERS_OFFLINE=1`).
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente de análisis de negocio sobre bases de datos: el modelo recibe una pregunta en vietnamita o inglés y un esquema de base de datos, genera la consulta SQL correspondiente y devuelve la respuesta agregada (número, porcentaje o tabla). Es adecuado porque el adaptador se entrenó específicamente sobre el formato de preguntas y respuestas de negocio del challenge.
- Generación automática de informes de KPIs: a partir de preguntas como "¿cuál fue el porcentaje de conversión del último trimestre?", el modelo produce la consulta y el resultado numérico, integrándose en un pipeline que alimenta dashboards.
- Atención al cliente con consultas a datos internos: el agente puede responder preguntas de usuarios finales traduciéndolas a SQL sobre el esquema de negocio, con la ventaja de que el modelo base de código de 7B mantiene buen rendimiento en generación de código.
- Evaluación y benchmarking de agentes text-to-SQL: el repositorio incluye kernels de evaluación en Kaggle (`smoke`, `tests`) y scripts de evaluación estratificada por negocio, útiles para reproducir resultados en `local_test`, `public_test`, `private_test` y `private_test_v2`.
- Despliegue offline en entornos sin red: la imagen Docker `ghcr.io/shirmtry/datamate-agent-zalo2026/api:latest` permite ejecutar el agente con `--network none`, leyendo de `/data` y escribiendo en `/result/submission.jsonl`, lo que encaja en entornos con requisitos de aislamiento.
- Prototipado rápido de agentes sobre esquemas nuevos: al ser un adaptador LoRA de 161 MB sobre un base de 7B, se puede reentrenar o ajustar con presupuesto de 2x T4 para adaptarlo a otros dominios de datos con coste muy bajo.
- Integración en pipelines CI/CD de competiciones o validación de submissions: el repositorio incluye `predict.sh`, `Dockerfile`, `requirements.txt` y scripts de validación, lo que facilita automatizar la generación de `submission.jsonl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente resultados de evaluación propia sobre muestras estratificadas por negocio:

| Split | Resultado | Detalle |
|---|---|---|
| local_test | 6/6 exact match | 5 respuestas gold + 1 sintética no respondible; esquema limpio |
| public_test (muestra) | 15/15 ok | 14 negocios + 1 sintética no respondible; 8 número, 1 porcentaje, 6 no respondible |
| private_test (muestra) | 12/12 ok | 4 número, 1 tabla, 7 no respondible |
| private_test_v2 (muestra) | 12/12 ok | 7 número, 1 porcentaje, 4 no respondible |
| Leakage guard | PASSED | 0 marcadores de test, self-test pasado |

Nota: el `public_test` completo tiene 1.000 preguntas y los splits privados 500 cada uno (~40-80 GPU-hours en total), por lo que el autor evaluó muestras estratificadas por negocio en lugar del conjunto completo.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade ~161 MB en safetensors; el modelo base Qwen2.5-Coder-7B-Instruct en fp16 requiere ~14-15 GB de VRAM, y en 4-bit NF4 (bitsandbytes) aproximadamente 4-5 GB.
- GPU recomendadas: el autor validó el entrenamiento y la inferencia en 2x Tesla T4 (16 GB cada una). Para inferencia en fp16 se recomienda A100, H100 o RTX 4090; para 4-bit cabe en T4, RTX 3090/4090 y GPUs consumer con 8 GB o más.
- Cabe en GPU consumer: sí, en cuantización 4-bit NF4 en GPUs con 8 GB o más de VRAM (por ejemplo RTX 3060 12 GB, RTX 3070, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: PEFT + transformers (uso documentado), bitsandbytes para 4-bit, Docker offline con `HF_HUB_OFFLINE=1`/`TRANSFORMERS_OFFLINE=1`, y en principio vLLM, llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF (no documentado explícitamente en la información disponible).
- Latencia y throughput estimados: no disponible. El autor reporta `train_runtime` de 33.761 s y wall time de 35.555 s para 127 pasos en 2x T4, pero no hay cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataMate Agent Zalo2026 (este) | 7B base + LoRA r=16 | 7.168 tokens de entrenamiento | Agente text-to-SQL sobre Qwen2.5-Coder-7B | other | Hugging Face (adaptador PEFT) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | Contexto nativo del base | Generación de código general | Apache 2.0 (según el base) | Hugging Face |
| Adaptadores LoRA text-to-SQL sobre bases 7B (genéricos) | 7B + LoRA | Variable | Text-to-SQL genérico | Variable | Hugging Face |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base Qwen2.5-Coder-7B-Instruct, sobre el que este adaptador añade especialización en text-to-SQL y respuestas de negocio en vietnamita e inglés.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado sobre un dataset de negocio vietnamita, puede heredar sesgos del dominio y del modelo base.
- Riesgo de alucinación: presente, como en cualquier LLM; el autor mitiga con una política de reintento único y fallback a "unanswerable" cuando el programa falla, pero no hay garantía de que las respuestas numéricas sean correctas sin validación.
- Limitaciones de contexto e idioma: el entrenamiento se truncó a 7.168 tokens (las filas más largas se descartaron), y el soporte multilingüe se limita a vietnamita e inglés; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: la licencia es "other" y no se detallan sus términos en la información disponible; antes de uso comercial es necesario revisar el archivo de licencia del repositorio y la licencia del modelo base Qwen2.5-Coder-7B-Instruct.
- Caveat para producción: el adaptador depende del modelo base en una revisión concreta (`c03e6d358207e414f1eca0bb1891e29f1db0e242`); usar otra revisión puede degradar el rendimiento. La evaluación se hizo sobre muestras estratificadas, no sobre los conjuntos completos, por lo que las cifras reportadas no equivalen a una evaluación exhaustiva.
- El repositorio tiene 44 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.
- El pipeline Docker está construido para un formato de entrada/salida concreto (`/data` y `/result/submission.jsonl`); adaptarlo a otros esquemas requiere modificar el código fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SHIRMTRY/datamate-agent-zalo2026
- Descarga del adaptador (zip): https://huggingface.co/SHIRMTRY/datamate-agent-zalo2026/resolve/main/adapter.zip
- Configuración del adaptador: https://huggingface.co/SHIRMTRY/datamate-agent-zalo2026/resolve/main/adapter_config.json
- Pesos del adaptador (safetensors): https://huggingface.co/SHIRMTRY/datamate-agent-zalo2026/resolve/main/adapter_model.safetensors
- Space de documentación estática: https://huggingface.co/spaces/SHIRMTRY/DataMate-Agent-Zalo2026
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio de código fuente: https://github.com/shirmtry/DataMate-Agent-Zalo2026.git
- Imagen Docker: ghcr.io/shirmtry/datamate-agent-zalo2026/api:latest
- Dataset de entrenamiento: https://huggingface.co/datasets/tnhuyinh/datamate-train-only-strict-20261212

# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti`. Forma parte de un estudio de ajuste fino con preferencias nativas (denominado `s01c_language_medium`) orientado a mejorar el razonamiento matematico en javanes (`jv`), un idioma de bajos recursos dentro de las lenguas de Indonesia. El entrenamiento combina SFT con RFT (rejection fine-tuning) sobre el dataset `sanggusti/gsm8k-jv-rft`.

El modelo hereda la arquitectura Transformer decoder-only de Llama 3.2 3B Instruct, con aproximadamente 3.200 millones de parametros y una ventana de contexto de 128.000 tokens segun la especificacion del modelo base. Su relevancia es acotada: se trata de un artefacto de investigacion con fines academicos y reproducibles, no de un modelo de proposito general listo para produccion. La licencia declarada en el repositorio es MIT, aunque el modelo base de Meta impone sus propias condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptador LoRA sobre el modelo base |
| Parametros totales | ~3.200 millones (modelo base Llama-3.2-3B-Instruct; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no se indica en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanes (`jv`) como idioma de entrenamiento; capacidades multilingues heredadas del modelo base |
| Licencia | MIT (repositorio); sujeto ademas a la licencia del modelo base Llama 3.2 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `meta-llama/Llama-3.2-3B-Instruct`, un Transformer decoder-only con 3.200 millones de parametros. El ajuste se realiza mediante LoRA con rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (todos los lineales). El entrenamiento emplea 3 epocas, `batch_size=4`, tasa de aprendizaje 2e-4 con scheduler coseno, `warmup_ratio=0.03`, `max_grad_norm=1.0` y `train_on_inputs=True`, con semilla 55.

El dataset de entrenamiento es `sanggusti/gsm8k-jv-rft` (revision `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y una cobertura de 0,395. El metodo se etiqueta como RFT-SFT (rejection fine-tuning seguido de supervisado). No se detallan en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno (heredadas de Llama 3.2 3B Instruct).
- Razonamiento matematico en javanes, objetivo principal del ajuste, evaluado sobre `sanggusti/gsm8k-jv`.
- Soporte de tool calling / function calling, heredado del modelo base Instruct.
- Capacidades multilingues parciales, limitadas al idioma de entrenamiento (`jv`) y a los idiomas cubiertos por el modelo base.
- Modo de razonamiento: no se indica en la model card; no se mencionan etiquetas think.
- Vision y audio: no disponibles en este checkpoint.

## Casos de uso

- Evaluacion academica de tecnicas de ajuste fino en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 55, configuracion `s01c_language_medium`) frente a otros metodos de preferencia.
- Investigacion sobre RFT-SFT con LoRA en javanes: permite medir el efecto de la combinacion rejection fine-tuning + SFT sobre un modelo base de 3B.
- Generacion de respuestas matematicas en javanes para datasets GSM8K traducidos: util para construir o validar corpus de razonamiento en `jv`.
- Prototipado de asistentes conversacionales en javanes con presupuesto de computo reducido, aprovechando el tamano de 3B para despliegue en una sola GPU.
- Experimentos de destilacion o evaluacion de transferencia linguistica: comparar el rendimiento en `jv` frente al modelo base en ingles.
- Linea base para estudios de sesgo y cobertura en lenguas indonesias, dada la escasez de modelos ajustados especificamente en javanes.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0,3359 [0,311; 0,362] (Wilson 95 %) | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |

Scorer `numeric_match_locale`, temperatura de decodificacion 0,0, max tokens 2048. No hay referencia del modelo base disponible en la matriz de evaluacion (`Base: ?`, `Delta: ?`). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia general, un modelo de 3B en fp16 requiere del orden de 6-7 GB de VRAM, y en cuantizacion 4 bits aproximadamente 2-3 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en GPUs consumer como RTX 3090, RTX 4090 o RTX 4060 Ti 16 GB en cuantizacion; en A100/H100 para despliegue en servidor.
- Cabe en GPU consumer: probablemente si en cuantizacion, aunque no hay datos oficiales.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3.2-3B + LoRA jv) | ~3,2 B | 128k (heredado) | 0,3359 en GSM8K-jv (n=1319) | MIT (repo) + licencia Llama 3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | ~3,2 B | 128k | No disponible en la informacion | Licencia Llama 3.2 | Hugging Face |
| Otros ajustes en javanes de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de otros modelos ajustados en javanes en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope"; no esta pensado para produccion.
- Precision modesta en la tarea objetivo: 0,3359 en GSM8K-jv, con intervalo de confianza amplio (0,311-0,362) y sin delta frente al modelo base publicado.
- Cobertura de datos limitada: el dataset de entrenamiento tiene solo 395 filas con cobertura 0,395.
- Sesgos: no se documentan sesgos especificos, pero hereda los del modelo base Llama 3.2 3B Instruct.
- Riesgo de alucinacion: presente como en cualquier modelo de 3B; no se han publicado evaluaciones de fidelidad.
- Restricciones de licencia: aunque el repositorio declara MIT, el uso comercial esta sujeto a la licencia del modelo base Llama 3.2 de Meta, que impone condiciones adicionales.
- Idiomas: el ajuste se limita a javanes; el rendimiento en otros idiomas no esta evaluado.
- Recuento de parametros no verificado por la plataforma; tamano del repo de 6,5 GB.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r5
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct

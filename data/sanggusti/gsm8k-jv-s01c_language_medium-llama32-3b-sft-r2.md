# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r2

## Resumen

Checkpoint de ajuste fino supervisado con LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario `sanggusti` en el marco de un estudio de preference tuning nativo (`s01c_language_medium`). El modelo está especializado en razonamiento matemático de primaria en javanés (`jv`), un idioma de bajos recursos, y se ha entrenado con el dataset `sanggusti/gsm8k-jv-rft` (395 filas, revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`).

Se trata de un artefacto de investigación más que de un modelo de producción: la propia model card lo etiqueta como "research artifact". Su interés radica en evaluar si el ajuste fino con datos de preferencia en un idioma de bajos recursos mejora el rendimiento aritmético respecto al modelo base, con una precisión reportada de 0,3245 (intervalo de Wilson al 95 %: 0,300–0,350) sobre 1319 ejemplos del benchmark `sanggusti/gsm8k-jv@2b92d78b`.

El modelo hereda la arquitectura y el contexto de Llama 3.2 3B Instruct, con pesos en formato safetensors y licencia MIT declarada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct como base) |
| Parametros totales | 3B (heredados del modelo base; no verificado en la información) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B Instruct, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos safetensors; el autor no publica variantes GGUF) |
| Idiomas soportados | javanés (`jv`), según el campo `language` de la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 6,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y aplica un ajuste fino supervisado con LoRA (`RFT-SFT (LoRA)`, semilla 22). La configuración LoRA es: rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo `['v_proj', 'gate_proj', 'k_proj', 'q_proj', 'o_proj', 'up_proj', 'down_proj']` (todas las capas lineales). El entrenamiento se realizó durante 3 épocas con `batch_size=4`, `learning_rate=2e-4`, scheduler coseno (`scheduler_num_cycles=0.5`), `warmup_ratio=0.03`, `max_grad_norm=1.0`, `min_lr_ratio=0.0`, `weight_decay=0.0` y `train_on_inputs=True`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-jv-rft` (395 filas, cobertura 0,395). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó RLHF o DPO adicional. El nombre del estudio sugiere un pipeline de preference tuning (RFT, rejection fine-tuning) combinado con SFT, pero los detalles del proceso de generación de preferencias no están documentados en la ficha.

## Capacidades

- Generación de texto en javanés y, por herencia del modelo base, en otros idiomas, aunque el ajuste se centra en `jv`.
- Razonamiento matemático de primaria (problemas tipo GSM8K) en javanés.
- Conversación multi-turno (heredada de Llama 3.2 3B Instruct).
- Soporte de tool calling / function calling heredado del modelo base, no verificado tras el ajuste.
- Capacidades de agentes y razonamiento multi-paso no documentadas específicamente para este checkpoint.
- Capacidades multilingües limitadas al idioma objetivo del ajuste (javanés) según la model card.

## Casos de uso

- Evaluación de investigación en razonamiento matemático de bajos recursos: el modelo sirve como punto de comparación frente al modelo base en el benchmark `gsm8k-jv` para medir el efecto del ajuste RFT-SFT en javanés.
- Educación en matemáticas de primaria en javanés: puede generar explicaciones paso a paso de problemas aritméticos en ese idioma, aprovechando la ventana de contexto heredada de Llama 3.2 3B.
- Generación de datos sintéticos para idiomas de bajos recursos: el checkpoint puede producir soluciones en javanés que luego se filtren y se usen para ampliar datasets de entrenamiento.
- Análisis de sesgos lingüísticos: permite estudiar cómo un modelo ajustado en un idioma de bajos recursos mantiene o degrada sus capacidades en otros idiomas y en tareas generales.
- Prototipado de asistentes conversacionales en javanés: el formato conversacional heredado del modelo base permite integrarlo en demos de chat con `transformers` o `text-generation-inference`.
- Estudio de metodologías de preference tuning: el checkpoint forma parte de una matriz de experimentos (`s01c_language_medium`) que permite reproducir y comparar configuraciones de LoRA y datos.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0,3245 [0,300; 0,350] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-jv@2b92d78b` |

El scorer empleado es `numeric_match_locale` (primario), con temperatura de decodificación 0,0 y `max_tokens=2048`. Los intervalos son de Wilson al 95 %. No hay referencia del modelo base disponible en la matriz de evaluación ("No base reference available (dev evals outside the matrix)"). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K en inglés u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato explícito; para un modelo de 3B en fp16 se requieren aproximadamente 6–7 GB de VRAM, y en cuantización de 4 bits alrededor de 2–3 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090 en fp16, y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8 GB o más en cuantización de 4 bits, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`). No se declaran variantes GGUF ni soporte explícito para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en gsm8k-jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r2` | 3B (base) | no disponible | 0,3245 (n=1319) | MIT | Hugging Face (103 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | no disponible | no disponible | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | 3B (base) | no disponible | no disponible en la información | MIT (previsiblemente) | no disponible en la información |

No se dispone de datos de rendimiento del modelo base ni de otros checkpoints comparables en la información proporcionada, por lo que la comparativa cuantitativa no puede completarse.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como "research artifact"; no está validado para uso en producción.
- Riesgo de alucinación: como todo modelo de 3B ajustado con 395 filas, puede generar razonamientos matemáticos plausibles pero incorrectos, especialmente fuera del dominio de GSM8K.
- Cobertura de datos limitada: el dataset de entrenamiento tiene solo 395 filas (cobertura 0,395), lo que limita la generalización.
- Sesgos conocidos: no documentados en la información disponible; al ser un ajuste en javanés, puede degradar capacidades en otros idiomas respecto al modelo base.
- Restricciones de licencia: la model card declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, cuyos términos pueden imponer restricciones adicionales al uso comercial del derivado.
- Idiomas: el campo `language` solo declara `jv`; el soporte multilingüe no está verificado tras el ajuste.
- Sin referencia del modelo base en la evaluación, por lo que no se puede confirmar si el ajuste mejora o empeora el rendimiento respecto al original.
- No se publican pesos cuantizados ni instrucciones de despliegue detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`)
- Dataset de evaluación: `sanggusti/gsm8k-jv` (revisión `2b92d78b`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct

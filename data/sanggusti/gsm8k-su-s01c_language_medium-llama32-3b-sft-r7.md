# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r7

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r7` es un checkpoint de ajuste fino (SFT con LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativas sobre lenguas de bajos recursos. El modelo se entrena específicamente para resolver problemas aritméticos del conjunto GSM8K traducidos al idioma `su` (sundanés), con el objetivo de mejorar el razonamiento matemático en una lengua escasamente representada en los corpus de preentrenamiento.

Técnicamente no es un modelo nuevo: es un adaptador LoRA fusionado o aplicado sobre la base Llama 3.2 3B Instruct, con rango 16 sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa únicamente 390 filas del dataset `sanggusti/gsm8k-su-rft` durante 3 épocas, con una tasa de aprendizaje de 2e-4 y decaimiento coseno. Su relevancia es metodológica: documenta una configuración reproducible (seed 77) dentro de una serie experimental controlada sobre lenguas de bajos recursos, más que un salto de capacidad general.

El checkpoint se distribuye en formato `safetensors` con un tamaño de repositorio de 6,5 GB y tiene un uso muy limitado (146 descargas, 0 likes en el momento de la consulta). La model card lo declara explícitamente como artefacto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA sobre todos los módulos lineales |
| Parametros totales | No disponible (etiqueta `3b` en el nombre del checkpoint; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Llama 3.2 3B Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos `safetensors`; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | `su` (sundanés), según el campo `language` de la model card |
| Licencia | MIT (según el frontmatter de la model card; el metadato de Hugging Face figura como no disponible) |
| Formato de pesos | `safetensors` (librería `transformers`) |

## Arquitectura y entrenamiento

La base es `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con atención causal estándar. Sobre ella se aplica un ajuste fino supervisado (SFT) mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo `k_proj`, `gate_proj`, `o_proj`, `v_proj`, `down_proj`, `q_proj` y `up_proj`. El nombre del checkpoint indica `sft-r7`, lo que sugiere que el adaptador se ha integrado en los pesos publicados, aunque la model card no detalla si los pesos son la fusión completa o el adaptador aislado; el tamaño del repositorio (6,5 GB) es consistente con pesos en precisión completa o bf16 del modelo de 3B.

El entrenamiento se realizó sobre `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y cobertura declarada de 0,390. Hiperparámetros: `batch_size=4`, `learning_rate=2e-4`, 3 épocas, `lr_scheduler_type=cosine` con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`. La semilla es 77. No se documenta RLHF, DPO ni decodificación especulativa; el método se etiqueta como "RFT-SFT" y "preference-tuning" en las etiquetas de la model card, pero no se describen detalles del proceso de preferencias.

## Capacidades

- Generación de texto en sundanés (`su`), con foco en tareas de razonamiento aritmético tipo GSM8K.
- Resolución de problemas matemáticos de varios pasos en el dominio de GSM8K (nivel escolar), evaluada con el scorer `numeric_match_locale`.
- Capacidad de instrucción heredada de Llama 3.2 3B Instruct (seguimiento de instrucciones, conversación), aunque el ajuste es específico de un dominio.
- Soporte de tool calling / function calling: no documentado en la model card; se asume no verificado tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al idioma `su` según la model card; el multilingüismo residual de la base no está evaluado.
- Modo de razonamiento explícito (etiquetas think): no mencionado.
- Visión, audio u otras modalidades: no soportadas (modelo de texto).

## Casos de uso

- Evaluación de métodos de ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (seed 77, configuración `s01c_language_medium`) para medir el efecto de LoRA con rango 16 sobre GSM8K en sundanés frente a la base sin ajustar.
- Investigación en razonamiento matemático multilingüe: permite estudiar si el ajuste con 390 ejemplos mejora la precisión numérica en un idioma con poca cobertura en preentrenamiento, usando el scorer `numeric_match_locale` con temperatura 0,0 y `max_tokens=2048`.
- Reproducción de experimentos: al estar fijadas las revisiones del dataset (`aea949aa550a4a515552406caf98c40807848b02`) y de la evaluación (`sanggusti/gsm8k-su@f1708e79`), es adecuado para replicar resultados y auditar la variabilidad entre semillas.
- Punto de partida para ajustes posteriores en `su`: un desarrollador que necesite un modelo de matemáticas básicas en sundanés puede continuar el ajuste desde este checkpoint en lugar de partir de la base, ahorrando cómputo.
- Estudio de degradación de capacidades generales: útil para medir cuánto pierde Llama 3.2 3B Instruct en instrucciones generales tras un SFT estrecho de 390 filas.
- Docencia y formación: ejemplo de pipeline completo de SFT con LoRA (PEFT/TRL) sobre un modelo pequeño, con hiperparámetros y semilla documentados, apto para talleres de ajuste fino.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0,3374 [0,312; 0,363] (Wilson 95 %) | 1319 | no disponible | no disponible | `sanggusti/gsm8k-su@f1708e79` |

El scorer empleado es `numeric_match_locale` con decodificación a temperatura 0,0 y `max_tokens=2048`. La model card muestra el valor de la base y el delta como `?`, por lo que no es posible calcular la mejora atribuible al ajuste. No se publican resultados de MMLU, HumanEval, GSM8K en inglés ni de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 6,5 GB, lo que sugiere pesos en bf16/fp16 del modelo de 3B (≈6 GB) y, por tanto, alrededor de 6-8 GB de VRAM en bf16 con overhead de activaciones y KV cache.
- GPU recomendadas: no documentadas por el autor. Por tamaño de la base (3B), cabría esperar ejecución en GPU de consumo con ≥8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) en bf16 o cuantizado; en GPU de datacenter (A100, H100) sería trivial pero innecesario.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con 8 GB o más, aunque no está verificado en la información proporcionada.
- Opciones de despliegue: `transformers` (librería declarada). No se publican variantes GGUF, por lo que `llama.cpp`/Ollama requerirían conversión propia. vLLM y TGI no están documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en GSM8K `su` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r7` | ≈3B (etiqueta, sin verificar) | no disponible | 0,3374 (n=1319) | MIT (según model card) | Hugging Face, 146 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | 128k (según ficha oficial de Llama 3.2, no verificada aquí) | no disponible en la model card (delta marcado como `?`) | Llama 3.2 Community License | Hugging Face (gated) |
| Otros checkpoints de la serie `s01c_language_medium` (semillas distintas) | ≈3B | no disponible | no disponible | MIT (según model card) | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa de rendimiento queda limitada al único punto de evaluación publicado.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal ("Research artifact; see the study reports for scope"), sin garantías de robustez en producción.
- Entrenamiento muy estrecho: 390 filas y 3 épocas sobre un único dataset (GSM8K traducido a `su`), lo que implica riesgo alto de sobreajuste y de degradación de capacidades generales de instrucción.
- Riesgo de alucinación: no evaluado; en tareas matemáticas fuera de la distribución de GSM8K no hay evidencia de fiabilidad.
- Cobertura de idioma: solo `su` está declarado; el comportamiento en castellano, inglés u otros idiomas no está documentado tras el ajuste.
- Licencia: la model card declara MIT, pero el metadato de Hugging Face figura como "no disponible" y la base `meta-llama/Llama-3.2-3B-Instruct` está sujeta a la Llama 3.2 Community License; conviene verificar la compatibilidad antes de uso comercial.
- Longitud de contexto: no confirmada en la model card; no asumir la ventana de la base sin verificación.
- Recuento de parámetros sin verificar: la plataforma advierte explícitamente de que no se infiera tamaño de pesos ni VRAM a partir de él.
- Sin resultados de la línea base: el delta frente a la base aparece como `?`, por lo que no se puede afirmar que el ajuste mejore el rendimiento.
- Disponibilidad de formatos: solo `safetensors`; no hay GGUF ni cuantizaciones publicadas, lo que complica el despliegue en entornos de consumo sin conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r7
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft (revisión `aea949aa550a4a515552406caf98c40807848b02`)
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su (revisión `f1708e79`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del estudio (configuraciones `configs/series/s01c_language_medium.yaml`, `docs/experiments.md`): no disponible como URL en la información proporcionada.

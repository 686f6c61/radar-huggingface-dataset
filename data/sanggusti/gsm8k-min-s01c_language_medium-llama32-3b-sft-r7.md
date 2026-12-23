# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r7

## Resumen

`gsm8k-min-s01c_language_medium-llama32-3b-sft-r7` es un checkpoint de ajuste fino mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo (serie `s01c_language_medium`). El método empleado es RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) y el objetivo declarado es mejorar el rendimiento en aritmética escolar en lengua minangkabau (`min`), un idioma de bajos recursos de Indonesia.

El modelo se entrenó con 427 filas del dataset `sanggusti/gsm8k-min-rft` durante 3 épocas, con LoRA de rango 16 aplicado a todos los módulos lineales. Es un artefacto de investigación, no un modelo de producción: la model card lo etiqueta explícitamente como "research artifact" y no incluye comparación con el modelo base en la evaluación publicada.

Su relevancia es acotada pero concreta: demuestra una receta reproducible de adaptación de un modelo pequeño (3B) a un idioma de bajos recursos con recursos de entrenamiento mínimos, y publica el pipeline completo (datasets, hiperparámetros, revisiones fijadas, ledger de experimentos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptado con LoRA |
| Parametros totales | No disponible (modelo base Llama-3.2-3B-Instruct; el recuento de parámetros del adaptador no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF) |
| Idiomas soportados | `min` (minangkabau) como idioma de entrenamiento; el modelo base soporta multilingüe, pero no se detalla en la ficha |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros con RoPE y GQA. Sobre él se aplica un adaptador LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (todos los lineales). El entrenamiento usa `batch_size=4`, `learning_rate=0.0002`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, 3 épocas y `train_on_inputs=True`. La semilla es 77.

Los datos provienen de `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con 427 filas y cobertura 0.427. El método RFT-SFT implica generar candidatos de respuesta, filtrarlos por corrección numérica y ajustar sobre los aceptados. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del preference tuning implícito en RFT.

## Capacidades

- Generación de texto conversacional en minangkabau (`min`) y, heredadas del modelo base, en otros idiomas.
- Resolución de problemas aritméticos de tipo GSM8K (razonamiento numérico de varios pasos).
- Formato conversacional (chat) heredado de Llama-3.2-3B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no validado específicamente tras el ajuste).
- Capacidad de seguimiento de instrucciones en contexto multi-turno, limitada por la ventana de contexto del modelo base (no especificada en la ficha).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Evaluación de recetas de adaptación a idiomas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar RFT-SFT con LoRA frente a otros métodos (SFT puro, DPO) en minangkabau, gracias a los hiperparámetros y revisiones de dataset fijadas.
- Investigación en aritmética multilingüe: permite medir cuánto mejora un modelo de 3B en GSM8K traducido a `min` con solo 427 ejemplos, usando el scorer `numeric_match_locale`.
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA sobre Llama-3.2-3B-Instruct, se puede continuar el entrenamiento con más datos o fusionar el adaptador para despliegue.
- Docencia y experimentación en preference tuning: el pipeline completo (datasets, configs de serie, ledger) es un caso práctico de estudio para cursos de fine-tuning.
- Generación de respuestas matemáticas en minangkabau para herramientas educativas locales, con la advertencia de que la precisión medida es del 38,89 % y requiere validación humana.
- Benchmarking de infraestructura de inferencia: al ser un modelo de 3B en safetensors, es útil para probar despliegues con TGI o `transformers` en GPU de gama media.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| min (GSM8K-min) | native, contrast base | 0.3889 [0.363, 0.416] (Wilson 95 %) | 1319 | no disponible | no disponible |

El scorer empleado es `numeric_match_locale`, con temperatura de decodificación 0.0 y `max_tokens=2048`. La model card indica explícitamente que no hay referencia del modelo base disponible ("No base reference available (dev evals outside the matrix)"), por lo que no se puede cuantificar la mejora atribuible al ajuste.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada (el recuento de parámetros no está verificado y no se publican cuantizaciones). Como referencia del modelo base Llama-3.2-3B-Instruct, el despliegue en fp16 suele requerir del orden de 6-8 GB de VRAM, pero este dato no procede de la ficha.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la ficha; el tamaño del repo (6,5 GB) sugiere pesos en precisión alta, pero no se detalla.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`). No se publican versiones GGUF ni instrucciones para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r7` | Base 3B + LoRA (total no verificado) | No disponible | 0.3889 (n=1319) | MIT | Hugging Face, 191 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | No disponible en esta ficha | No disponible | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 3B + LoRA | No disponible | No disponible | MIT (según este checkpoint) | No verificados en la información disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa de rendimiento queda incompleta.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara "Research artifact; see the study reports for scope". No está pensado para producción sin validación adicional.
- Precisión limitada: 38,89 % en GSM8K-min (n=1319), con intervalo de confianza Wilson del 95 % [0,363; 0,416]. Es un rendimiento bajo para uso educativo o de atención al usuario sin supervisión.
- Sin referencia del modelo base: no se puede saber si el ajuste mejora o degrada el rendimiento respecto a Llama-3.2-3B-Instruct.
- Sesgos: no documentados en la información disponible; al heredar el modelo base, arrastra los sesgos de Llama 3.2 y los del corpus de entrenamiento en minangkabau.
- Riesgo de alucinación: no evaluado; en tareas aritméticas multilingües con datos escasos el riesgo es alto.
- Cobertura de idioma: solo se entrena en `min` (minangkabau); el tag `indonesian-languages` sugiere el ámbito, pero no se garantiza generalización a otras lenguas de Indonesia.
- Restricciones de licencia: la ficha declara MIT, pero al derivar de `meta-llama/Llama-3.2-3B-Instruct` conviene verificar la compatibilidad con la Llama 3.2 Community License para uso comercial.
- Contexto: no se especifica la longitud de contexto efectiva tras el ajuste; conviene asumir la del modelo base.
- Datos de entrenamiento pequeños (427 filas, cobertura 0.427): riesgo de sobreajuste y de baja generalización fuera de la distribución de GSM8K-min.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r7
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct

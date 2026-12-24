# sanggusti/dev-gsm8k-min-grpo-500-r1

## Resumen

`sanggusti/dev-gsm8k-min-grpo-500-r1` es un checkpoint experimental de ajuste fino con GRPO (Group Relative Policy Optimization) y adaptadores LoRA sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio sobre ajuste de preferencias nativo, concretamente una ejecución de desarrollo no registrada para la variante lingüística `min` y el benchmark GSM8K.

El modelo aborda un caso de baja disponibilidad de recursos: mejorar el razonamiento aritmético de un modelo pequeño (familia 2B) en una lengua con pocos datos, en un contexto de investigación. No es un modelo de producción: la propia model card lo describe como un checkpoint piloto de desarrollo («dev checkpoint, pilot/smoke run»).

Su relevancia para el momento actual es metodológica más que de rendimiento: documenta una receta de LoRA + GRPO con hiperparámetros concretos (rango 16, alpha 32, dropout 0.05) e intervalos de confianza de Wilson para las métricas de evaluación. La repo ocupa 3.9 GB y registra 82 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en `qwen3_5_text` (modelo de texto de la serie Qwen3.5) |
| Parametros totales | No disponible (no verificado; la model card no declara el conteo del checkpoint) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponibles en la informacion proporcionada (pesos en safetensors) |
| Idiomas soportados | `min`, segun el campo `language` de la model card; etiqueta `indonesian-languages` |
| Licencia | MIT |
| Formato de pesos | safetensors, libreria `transformers` |

Hiperparametros del adaptador LoRA declarados por el autor:

| Parametro | Valor |
|---|---|
| `lora_r` | 16 |
| `lora_alpha` | 32 |
| `lora_dropout` | 0,05 |
| `target_modules` | `gate_proj`, `k_proj`, `out_proj`, `down_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_b`, `up_proj`, `in_proj_z`, `in_proj_a`, `q_proj` |

## Arquitectura y entrenamiento

El checkpoint es un ajuste LoRA sobre `Qwen/Qwen3.5-2B`, un modelo base de texto de la familia Qwen3.5 identificada en los tags como `qwen3_5_text`. El método de ajuste es GRPO, una variante de optimizacion de politica por grupo relativa, tipicamente empleada en tareas de razonamiento con recompensa verificable (como problemas matematicos). El conjunto de modulos objetivo del adaptador incluye proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y de las capas MLP (`gate_proj`, `up_proj`, `down_proj`), asi como proyecciones especificas de la arquitectura (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`).

Los datos de entrenamiento no estan registrados en el repositorio para esta ejecucion: la model card lo indica explicitamente («Training data not recorded in the repo for this run»). No se declara el numero de tokens, la composicion del dataset, ni si hubo etapas adicionales de RLHF o DPO. Los hiperparametros distintos de la configuracion del adaptador tampoco estan documentados. La evaluacion usa el scorer `numeric_match_locale` como metrica primaria e intervalos de Wilson al 95 %.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` y el pipeline `text-generation`.
- Razonamiento aritmetico y resolucion de problemas de tipo GSM8K, objeto declarado del ajuste.
- Ajuste de preferencias orientado a un idioma de bajos recursos (`min`), con la etiqueta `indonesian-languages`.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso explicitas: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.
- Modo «thinking» explicito: no disponible en la informacion proporcionada; la model card no menciona etiquetas think.

## Casos de uso

- Evaluacion de metodos de ajuste de preferencias en investigacion: el checkpoint sirve como punto de comparacion para medir el efecto de GRPO + LoRA sobre un modelo base de 2B en tareas de razonamiento, dado que el autor publica intervalos de Wilson al 95 % y la configuracion exacta del adaptador.
- Reproduccion de experimentos: con `lora_r=16`, `lora_alpha=32` y la lista de `target_modules` documentada, un equipo puede replicar la receta sobre el mismo modelo base para validar resultados en otros idiomas de bajos recursos.
- Analisis de transferencia de idioma: los resultados publicados comparan la misma evaluacion en `min` (0,2866 de exactitud) y en `en` (0,7892), lo que permite estudiar la brecha de rendimiento entre lengua objetivo y lengua mayoritaria tras el ajuste.
- Pruebas de humo en tuberias de ajuste: por su caracter de ejecucion piloto, es util como caso de prueba para validar infraestructura de entrenamiento GRPO, gestion de adaptadores LoRA y exportacion de checkpoints en pipelines de research engineering.
- Experimentacion con modelos pequeños auto-desplegables: al derivar de un base de 2B con licencia MIT, es candidato para pruebas de concepto en entornos con recursos limitados, siempre que se acepte su estado de desarrollo.
- Referencia para construccion de benchmarks locales: los datos de evaluacion referenciados (`sanggusti/gsm8k-min@d468efb6` y `sanggusti/gsm8k-en@7b1298ef`) y el scorer `numeric_match_locale` pueden reutilizarse para disenar evaluaciones comparables en otros idiomas.

## Benchmarks y rendimiento

Resultados publicados en la model card (scorer `numeric_match_locale`, intervalos de Wilson al 95 %):

| Evaluacion | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| `min` | dev eval (fuera de la matriz) | 0,2866 [0,263; 0,312] | 1319 | no disponible | no disponible |
| `en` | dev eval (fuera de la matriz) | 0,7892 [0,766; 0,810] | 1319 | no disponible | no disponible |

No se dispone de referencia del modelo base para calcular deltas, ni de otros benchmarks (MMLU, HumanEval, GSM8K estandar u otros) en la informacion proporcionada. La decodificacion empleada en la evaluacion no esta registrada.

## Requisitos de hardware

- VRAM estimada: no disponible. La informacion recibida advierte de que el recuento de parametros no esta verificado y que no se debe inferir el tamano de los pesos ni la VRAM a partir de el. El repositorio ocupa 3,9 GB, dato que incluye pesos y artefactos del adaptador, pero no permite calcular un requisito de VRAM definitivo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no determinable con los datos disponibles; el modelo base es de la familia 2B, lo que en general facilita el despliegue en GPU de gama alta de consumo, pero no hay confirmacion en la informacion suministrada.
- Opciones de despliegue: la model card declara la libreria `transformers` y compatibilidad con endpoints (`endpoints_compatible`). No se documentan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-`min` | Rendimiento GSM8K-`en` | Licencia |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-grpo-500-r1` | No disponible | No disponible | 0,2866 (n=1319) | 0,7892 (n=1319) | MIT |
| `Qwen/Qwen3.5-2B` (base) | Familia 2B | No disponible | No disponible | No disponible | No disponible en la informacion recibida |
| Otras ejecuciones del estudio GRPO sobre el mismo base | No disponibles | No disponibles | No disponibles | No disponibles | No disponible |

No hay datos suficientes en la informacion proporcionada para comparar frente a alternativas de terceros de la misma categoria.

## Limitaciones y advertencias

- Checkpoint de desarrollo: la model card lo califica como ejecucion piloto o de humo, sin registro en el estudio principal; no debe tratarse como modelo de produccion.
- Los datos de entrenamiento no estan registrados en el repositorio, lo que impide auditar composicion, volumen y posibles sesgos del corpus.
- Los hiperparametros distintos de la configuracion del adaptador no se documentan.
- Exactitud baja en el idioma objetivo: 0,2866 en `min` y 1319 muestras, frente a 0,7892 en `en`; la brecha sugiere transferencia limitada al idioma de bajos recursos.
- Sin referencia del modelo base publicada, no se puede confirmar si el ajuste mejora o degrada el rendimiento respecto al punto de partida.
- Riesgo de alucinacion no evaluado: el scorer es `numeric_match_locale` (coincidencia numerica localizada) y no mide fidelidad factual ni coherencia del razonamiento intermedio.
- Riesgo de sobreajuste al dominio GSM8K: el ajuste esta orientado a problemas aritmeticos de ese benchmark, sin evidencia de generalizacion a otras tareas.
- La licencia MIT permite uso comercial, pero el estado experimental del checkpoint desaconseja su despliegue en entornos productivos.
- No se documenta la longitud de contexto ni el soporte multilingue fuera de `min`, por lo que no debe asumirse capacidad en otras lenguas a partir del resultado en `en`.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-grpo-500-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min (revision `d468efb6`)
- Dataset de evaluacion `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `7b1298ef`)
- Papers, blogs, repositorios o demos adicionales: no disponibles en la informacion proporcionada.

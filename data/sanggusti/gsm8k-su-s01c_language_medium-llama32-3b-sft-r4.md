# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r4` es un checkpoint de ajuste fino (LoRA, SFT con preferencias) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como artefacto de investigación del estudio de ajuste con preferencias nativas denominado `s01c_language_medium`. El entrenamiento se realizó sobre el conjunto `sanggusti/gsm8k-su-rft` (390 filas, revisión fijada) con el idioma objetivo `su` (sundanés), semilla 44 y una configuración LoRA de rango 16 sobre todos los módulos lineales.

Su relevancia es acotada y de carácter experimental: se trata de un modelo pequeño (3B) orientado a razonamiento aritmético de tipo GSM8K en un idioma de bajos recursos, con una exactitud reportada de 0,3108 (IC 95% de Wilson [0,286; 0,336], n=1319) en la condición nativa de evaluación. No es un modelo de propósito general ni un lanzamiento de producto, sino una pieza reproducible de un estudio comparativo de métodos de preferencia.

La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer decoder-only denso), y el repositorio ocupa 6,5 GB, lo que incluye los pesos del adaptador y artefactos del entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base: Llama 3.2 3B Instruct) |
| Parámetros totales | 3B en el modelo base; parámetros del adaptador LoRA no disponibles |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | `su` (sundanés) como idioma de entrenamiento; el modelo base soporta multilingüe según Llama 3.2, pero no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y aplica un ajuste fino LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (todos los lineales). El entrenamiento usó `batch_size=4`, `learning_rate=0.0002`, programador coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `n_epochs=3`, `scheduler_num_cycles=0.5` y `train_on_inputs=True`.

El conjunto de datos es `sanggusti/gsm8k-su-rft` en la revisión `aea949aa550a4a515552406caf98c40807848b02`, con 390 filas y cobertura 0,390. El método se etiqueta como RFT-SFT (LoRA) dentro de un estudio de ajuste con preferencias nativas; no se detalla en la información disponible si hubo una fase explícita de RLHF o DPO más allá de la denominación "preference-tuning". La evaluación se realizó con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens.

## Capacidades

- Generación de texto conversacional heredada del modelo base Instruct.
- Razonamiento aritmético de tipo GSM8K en sundanés (`su`), con exactitud reportada de 0,3108 en la evaluación nativa.
- Ajuste específico a un idioma de bajos recursos mediante LoRA sobre todos los módulos lineales.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el base Llama 3.2 Instruct lo soporta, pero no se documenta para este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: solo se declara `su` como idioma de entrenamiento.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación reproducible en ajuste con preferencias: el checkpoint sirve como punto de comparación en estudios de métodos RFT-SFT frente a otras variantes del mismo estudio (`s01c_language_medium`), con semilla y configuración documentadas.
- Evaluación de modelos en idiomas de bajos recursos: permite medir el efecto del ajuste LoRA sobre GSM8K en sundanés con el scorer `numeric_match_locale` y protocolo de decodificación fijo (temperatura 0,0, 2048 tokens).
- Experimentos de ablación de hiperparámetros LoRA: la configuración completa (rango, alpha, dropout, módulos objetivo, ciclos del scheduler) está publicada y es replicable.
- Prototipado de asistentes aritméticos en sundanés: con la exactitud observada (~31%), es adecuado para pruebas de concepto y análisis de errores, no para producción.
- Generación de datos sintéticos de razonamiento en `su`: el modelo puede usarse para producir cadenas de razonamiento que luego se filtren o validen numéricamente.
- Benchmarking de pipelines de inferencia: al ser un modelo de 3B con adaptador LoRA, sirve para validar despliegues con `transformers` y text-generation-inference en entornos de investigación.

## Benchmarks y rendimiento

| Eval | Condición | Exactitud | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| su | nativa, contraste con base | 0,3108 [0,286; 0,336] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-su@f1708e79` |

Los intervalos son de Wilson al 95%. El propio autor indica que no hay referencia del modelo base disponible ("dev evals outside the matrix"). No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: `transformers` (librería declarada) y text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo se apoya en `meta-llama/Llama-3.2-3B-Instruct` (3B, licencia Llama 3.2 Community License, multilingüe), pero no se han facilitado métricas de ese base ni de otros checkpoints del estudio para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo declara como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Exactitud baja en la tarea objetivo: 0,3108 en GSM8K en sundanés, con intervalo de confianza que va de 0,286 a 0,336.
- Sin referencia del modelo base: no es posible cuantificar la mejora o el deterioro respecto a `meta-llama/Llama-3.2-3B-Instruct`.
- Idioma limitado: solo se declara `su` como idioma de entrenamiento; el comportamiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas aritméticas de bajos recursos el riesgo es relevante y no se han publicado métricas de calibración.
- Sesgos conocidos: no documentados.
- Licencia MIT para el adaptador, pero el uso del modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a su propia licencia (Llama 3.2 Community License), que debe verificarse antes de cualquier uso comercial.
- Longitud de contexto no especificada en la ficha; no asumir el contexto del modelo base sin comprobarlo.
- Repositorio de 6,5 GB: el tamaño incluye artefactos de entrenamiento, no solo pesos del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r4
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct

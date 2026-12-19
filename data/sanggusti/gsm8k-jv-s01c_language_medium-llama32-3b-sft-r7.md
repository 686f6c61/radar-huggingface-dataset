# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7

## Resumen

`gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7` es un checkpoint de ajuste fino LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario `sanggusti` dentro de un estudio de preference tuning nativo (serie `s01c_language_medium`). El modelo está especializado en razonamiento matemático en javanés (`jv`), un idioma de bajos recursos, y se entrenó con el método RFT-SFT (Rejection Fine-Tuning combinado con Supervised Fine-Tuning) sobre el conjunto de datos `sanggusti/gsm8k-jv-rft`.

La relevancia del modelo radica en su enfoque: adaptar un modelo base de 3B parámetros a un idioma de bajos recursos mediante LoRA sobre todas las capas lineales, con un presupuesto de entrenamiento reducido (395 filas de datos, 3 épocas). Es un artefacto de investigación orientado a estudiar cómo el ajuste fino con preferencias afecta al rendimiento en tareas matemáticas en idiomas distintos del inglés.

El modelo se distribuye con licencia MIT, en formato safetensors, y está pensado para su uso con la librería `transformers`. El repositorio ocupa 6,5 GB, lo que incluye los pesos del adaptador y posiblemente los del modelo base o artefactos intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado con LoRA |
| Parametros totales | No disponible (modelo base: Llama-3.2-3B-Instruct, 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; el modelo base soporta multilingüe (no detallado) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA) |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Dataset de entrenamiento | sanggusti/gsm8k-jv-rft (395 filas, revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`) |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0.05, all-linear) |
| Semilla | 77 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parámetros. Sobre él se aplicó un ajuste fino con LoRA (Low-Rank Adaptation) configurado con rango 16, alpha 32, dropout 0,05 y módulos objetivo `gate_proj`, `o_proj`, `down_proj`, `v_proj`, `k_proj`, `up_proj` y `q_proj` (todas las capas lineales). El entrenamiento se realizó durante 3 épocas con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0 y max_grad_norm 1,0. Se entrenó sobre las entradas (`train_on_inputs: True`).

El método RFT-SFT combina Rejection Fine-Tuning (selección de respuestas correctas generadas por el modelo para crear datos de alta calidad) con Supervised Fine-Tuning supervisado. El dataset utilizado, `sanggusti/gsm8k-jv-rft`, contiene 395 filas con cobertura 0,395, derivadas de la traducción al javanés del benchmark GSM8K (problemas matemáticos de nivel escolar). La evaluación se realizó con el scorer `numeric_match_locale` (coincidencia numérica con configuración regional), temperatura de decodificación 0,0 y máximo de 2048 tokens.

## Capacidades

- Generación de texto conversacional en javanés y en los idiomas soportados por el modelo base.
- Razonamiento matemático de nivel escolar (GSM8K) en javanés, con capacidad de resolver problemas aritméticos paso a paso.
- Ajuste fino con preferencias (RFT-SFT) orientado a mejorar la precisión en respuestas numéricas.
- Capacidad multilingüe heredada de Llama-3.2-3B-Instruct (no detallada en la información disponible).
- Soporte de conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con `text-generation-inference` y endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- **Investigación en ajuste fino de idiomas de bajos recursos**: el modelo sirve como punto de partida para estudiar cómo el RFT-SFT con LoRA afecta al rendimiento matemático en javanés, comparando con el modelo base y otras configuraciones de la serie `s01c_language_medium`.
- **Evaluación de benchmarks matemáticos en javanés**: permite reproducir la evaluación sobre `sanggusti/gsm8k-jv` con el scorer `numeric_match_locale` y comparar resultados entre semillas y configuraciones.
- **Generación de respuestas matemáticas en javanés**: útil para prototipos de asistentes educativos que resuelvan problemas aritméticos escolares en ese idioma, aunque con precisión limitada (33,74 %).
- **Estudio de degradación multilingüe**: al ser un ajuste LoRA sobre un modelo base multilingüe, permite analizar el olvido catastrófico y la transferencia entre idiomas en modelos de 3B.
- **Base para ajustes posteriores**: el adaptador LoRA puede combinarse o servir de inicialización para experimentos adicionales de preference tuning en javanés.
- **Validación de pipelines de entrenamiento**: los hiperparámetros documentados (LoRA r=16, alpha=32, scheduler coseno) sirven como referencia reproducible para configurar entrenamientos similares en entornos con recursos limitados.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| jv | native, contrast base | 0,3374 [0,312; 0,363] (Wilson 95 %) | 1319 | ? | ? |

El modelo obtiene una precisión de 0,3374 (33,74 %) en el benchmark `sanggusti/gsm8k-jv@2b92d78b` con el scorer `numeric_match_locale`, temperatura 0,0 y máximo 2048 tokens. No hay referencia del modelo base disponible en la matriz de evaluación ("No base reference available (dev evals outside the matrix)"), por lo que no se puede calcular el delta respecto al base.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. El modelo base es de 3B parámetros; el adaptador LoRA añade una fracción pequeña. Como referencia general, un modelo de 3B en fp16 requiere aproximadamente 6-7 GB de VRAM, pero este dato no está confirmado en la ficha del autor.
- **GPU recomendadas**: no disponible.
- **Compatibilidad con GPU de consumo**: no disponible (el tamaño de 3B sugiere que podría caber en GPUs de consumo con cuantización, pero no se confirma).
- **Opciones de despliegue**: `transformers`, `text-generation-inference` y endpoints compatibles (según los tags del repositorio).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GSM8K jv) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7 | 3B (base) + LoRA | No disponible | 33,74 % (n=1319) | MIT | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3B | No disponible en la ficha | No disponible (sin referencia en la matriz) | Llama 3.2 Community License | Hugging Face |
| Otras configuraciones de la serie s01c_language_medium | 3B (base) + LoRA | No disponible | No disponible | MIT | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Artefacto de investigación**: la model card indica explícitamente "Research artifact; see the study reports for scope". No está pensado para producción sin validación adicional.
- **Precisión limitada**: 33,74 % en GSM8K en javanés, lo que implica una tasa de error elevada para aplicaciones reales.
- **Sin referencia del modelo base**: no se puede determinar si el ajuste mejora o degrada el rendimiento respecto al base en esta tarea.
- **Idioma restringido**: el entrenamiento se centró en javanés (`jv`); el comportamiento en otros idiomas no está documentado.
- **Riesgo de alucinación**: como todo modelo de 3B ajustado con datos limitados (395 filas), puede generar respuestas plausibles pero incorrectas, especialmente en problemas matemáticos complejos.
- **Licencia MIT**: permite uso comercial, pero al derivar de `meta-llama/Llama-3.2-3B-Instruct` conviene verificar las obligaciones de la licencia del modelo base (Llama 3.2 Community License).
- **Sin datos de cuantización ni hardware**: no se documentan requisitos de VRAM ni opciones de cuantización, lo que dificulta planificar el despliegue.
- **Dataset pequeño**: 395 filas con cobertura 0,395; el ajuste puede no generalizar bien fuera de la distribución de GSM8K en javanés.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

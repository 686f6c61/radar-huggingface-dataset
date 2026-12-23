# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r8` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (configuración de serie `s01c_language_medium`, semilla 88). El objetivo concreto es mejorar el rendimiento en razonamiento aritmético de nivel escolar (tarea GSM8K) en banjar (`bjn`), una lengua regional de Indonesia considerada de bajos recursos, sin degradar el rendimiento en inglés.

El modelo se entrena con el método RFT-SFT (rejection fine-tuning seguido de supervisión fina con LoRA) sobre un conjunto de 529 filas del dataset `sanggusti/gsm8k-bjn-rft`. Es un artefacto de investigación, no un modelo de producción generalista: su relevancia radica en documentar de forma reproducible cómo el ajuste fino ligero sobre un modelo de 2B puede aportar mejoras medibles (+6,44 puntos de exactitud en banjar nativo) manteniendo intacto el rendimiento en inglés (+0,00).

El checkpoint se distribuye en formato `safetensors` con adaptadores LoRA y licencia MIT, y está pensado para ser evaluado y reproducido por la comunidad investigadora interesada en adaptación multilingüe de modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, módulo `qwen3_5_text`); ajuste fino LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; inglés (`en`) evaluado como control de olvido |
| Licencia | MIT |
| Formato de pesos | `safetensors` (adaptadores LoRA sobre `Qwen/Qwen3.5-2B`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (r=16, alpha=32, dropout=0,05) aplicado sobre todas las capas lineales del modelo base `Qwen/Qwen3.5-2B`, incluyendo los módulos de proyección de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj`), las proyecciones de las capas recurrentes/lineales (`in_proj_qkv`, `in_proj_b`, `in_proj_a`, `in_proj_z`) y las proyecciones MLP (`up_proj`, `gate_proj`, `down_proj`). El entrenamiento se realizó con `train_on_inputs=True`, 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup del 3 %, weight decay 0,0 y `max_grad_norm` de 1,0.

El método declarado es RFT-SFT: primero se generan trayectorias de razonamiento mediante rejection fine-tuning sobre el dataset `sanggusti/gsm8k-bjn-rft` (revisión `790e4430`, 529 filas, cobertura 0,529) y después se aplica supervisión fina con LoRA. La evaluación se realiza con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y un máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %. El checkpoint corresponde a la semilla 88 de la serie `s01c_language_medium`.

## Capacidades

- Generación de texto y razonamiento aritmético de nivel escolar (GSM8K) en banjar (`bjn`) e inglés (`en`).
- Razonamiento numérico paso a paso, evaluado con coincidencia numérica exacta (`numeric_match_locale`).
- Conversación multi-turno (etiqueta `conversational` en el repo).
- Capacidad multilingüe limitada: entrenado en banjar y evaluado en inglés; no se declaran otros idiomas.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en adaptación multilingüe de modelos pequeños: el checkpoint sirve como referencia reproducible para medir cuánto mejora un modelo de 2B en una lengua de bajos recursos tras RFT-SFT con LoRA, comparando contra el modelo base fijado en la misma partición de evaluación.
- Evaluación de olvido catastrófico: el estudio incluye una comprobación explícita de regresión en inglés (`gsm8k-en`), por lo que el checkpoint es útil como caso de estudio de cómo el ajuste fino en una lengua minoritaria puede preservar el rendimiento en la lengua dominante.
- Educación matemática en banjar: generación de soluciones paso a paso a problemas aritméticos de primaria en banjar, aprovechando la mejora de +6,44 puntos sobre el modelo base.
- Reproducción de experimentos de preferencias nativas: el checkpoint forma parte de una serie con hiperparámetros y semillas documentados, útil para replicar estudios de RFT-SFT y comparar configuraciones (`s01c_language_medium`, semilla 88).
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA sobre `Qwen/Qwen3.5-2B`, puede combinarse o continuarse con nuevos adaptadores para otras tareas o lenguas.
- Análisis de robustez de evaluadores: los intervalos de Wilson y las tres condiciones de evaluación (banjar nativo, banjar pro1, inglés) permiten estudiar la sensibilidad de las métricas de exactitud numérica a la re-instanciación de los datos.

## Benchmarks y rendimiento

Datos publicados en la model card (scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens; intervalos de Wilson al 95 %):

| Evaluacion | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | nativo (idioma de entrenamiento y evaluación coinciden) | 0,4094 [0,383; 0,436] | 1319 | 0,3450 | +6,44 |
| bjn (pro1) | nativo sobre la re-instanciación pro1 | 0,3935 [0,367; 0,420] | 1319 | 0,3161 | +7,73 |
| en | regresión en inglés (control de olvido) | 0,7908 [0,768; 0,812] | 1319 | 0,7908 | +0,00 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parámetros del repo no está confirmado y no se infiere del tamaño de pesos (3,9 GB en el repo, que incluye adaptadores y artefactos).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repo declara compatibilidad con `transformers` y `endpoints_compatible`; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K bjn | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | No disponible | No disponible | 0,4094 (nativo, n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base fijado) | No disponible | No disponible | 0,3450 (nativo, n=1319) | No disponible en la información | Hugging Face |
| Alternativas de ajuste LoRA en lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que la identificación de idioma (LID) queda por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad del etiquetado lingüístico de los datos de entrenamiento no está garantizada.
- Riesgo de alucinación en razonamiento aritmético: la exactitud en banjar nativo es del 40,94 %, lo que implica que aproximadamente seis de cada diez problemas evaluados no se resuelven correctamente.
- Sesgo de dominio: el ajuste se limita a problemas GSM8K en banjar; no hay evidencia de generalización a otras tareas matemáticas, de código o de conocimiento general.
- Restricciones de licencia: la licencia MIT del checkpoint permite uso comercial, pero las condiciones del modelo base `Qwen/Qwen3.5-2B` no se detallan en la información proporcionada y deben verificarse antes de desplegar.
- Artefacto de investigación: el autor lo etiqueta como `research`; no hay garantías de estabilidad ni soporte para producción.
- Contexto e idiomas: no se documentan la longitud de contexto ni el soporte de idiomas distintos de banjar e inglés.
- Evaluación con decodificación determinista (temperatura 0,0): los resultados podrían variar con muestreo estocástico.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Dataset de evaluación (banjar): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación (banjar pro1): https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en

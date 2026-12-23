# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r7` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimisation) publicado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste por preferencias nativo (`s01c_language_medium`) orientado a lenguas de bajos recursos de Indonesia, en concreto el banjar (`bjn`), y se ha entrenado con el conjunto de pares `sanggusti/gsm8k-bjn-rft-pairs` (422 filas).

El modelo no es un modelo fundacional nuevo, sino un adaptador LoRA fusionado o empaquetado como checkpoint de transformers con pesos en safetensors, pensado para investigación en alineamiento multilingüe de bajos recursos y para tareas aritméticas del estilo GSM8K en banjar. Su relevancia radica en que documenta una mejora medible de +7,73 puntos de exactitud en banjar respecto al base (0,4223 frente a 0,3450) sin degradar el inglés (+0,23 puntos), lo que lo convierte en un caso de estudio reproducible sobre cómo el ajuste por preferencias puede transferir capacidad aritmética a idiomas con pocos datos.

El repositorio ocupa 3,9 GB y la model card no detalla la arquitectura interna ni la longitud de contexto del modelo base; los datos disponibles se limitan a hiperparámetros de entrenamiento y resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B; el tag `qwen3_5_text` sugiere un transformer de texto de la familia Qwen 3.5, sin detalle en la model card) |
| Parametros totales | no disponible (el nombre del base indica 2B, pero el recuento de parámetros del checkpoint no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | banjar (`bjn`) como idioma de entrenamiento; inglés evaluado como referencia de regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante ajuste fino con LoRA (r=16, alpha=32, dropout=0,05, módulos `all-linear` sobre `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` e `in_proj_*`) aplicado sobre `Qwen/Qwen3.5-2B`. El método de alineamiento es KTO (`loss_type: kto`, beta=0,1), una variante de optimización por preferencias que no requiere pares emparejados, entrenada durante 3 épocas con batch efectivo de 4 (batch 2 por dispositivo, acumulación de gradiente 2), learning rate 5e-06, scheduler coseno con warmup del 3 %, `max_length` de 3072 tokens, `train_on_inputs=True` y weight decay 0. La semilla es 77.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-bjn-rft-pairs` en la revisión `ef600368cdfda4fadea303c982d21a5baa44e185`, con 422 filas y una cobertura de 0,422. La evaluación se realizó con el scorer `numeric_match_locale` a temperatura 0,0 y un máximo de 2048 tokens generados, con intervalos de confianza de Wilson al 95 %. La innovación metodológica destacable es el uso de pares de preferencia generados por RFT (rejection fine-tuning) en un idioma de bajos recursos para mejorar la precisión aritmética sin pérdida apreciable en inglés.

## Capacidades

- Generación de texto conversacional en formato de chat (tag `conversational`).
- Resolución de problemas aritméticos de tipo GSM8K en banjar, con una exactitud medida de 0,4223.
- Razonamiento numérico en inglés, con exactitud de 0,7930 en el conjunto de evaluación en inglés.
- Ajuste por preferencias orientado a reducir respuestas no deseadas mediante KTO.
- Capacidad multilingüe limitada a banjar e inglés según los datos de evaluación disponibles.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en alineamiento de bajos recursos: el checkpoint sirve como punto de comparación reproducible para estudiar el efecto de KTO frente a otros métodos (DPO, ORPO) en idiomas con pocos datos, gracias a la evaluación con intervalos de Wilson y a la línea base fijada.
- Evaluación de regresión multilingüe: al incluir una métrica en inglés (0,7930 frente a 0,7908 del base), permite medir si el ajuste en banjar degrada la capacidad general del modelo en un pipeline de validación automatizado.
- Generación de respuestas aritméticas en banjar para herramientas educativas: el modelo puede resolver problemas de matemáticas de primaria planteados en banjar, aunque con una tasa de acierto del 42 %, adecuada solo para escenarios con revisión humana.
- Estudio de técnicas LoRA sobre modelos de 2B: los hiperparámetros publicados (r=16, alpha=32, módulos all-linear) permiten replicar el ajuste en otros idiomas de la misma familia con presupuesto de cómputo reducido.
- Benchmarking de modelos pequeños en lenguas indonesias: sirve como referencia para comparar el rendimiento de Qwen3.5-2B ajustado frente a modelos mayores en tareas numéricas en banjar.
- Prototipado de asistentes conversacionales en banjar: el formato conversacional y la licencia MIT facilitan integrar el checkpoint en demos de investigación mediante la librería transformers y endpoints compatibles.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | checkpoint KTO nativo | 0,4223 [0,396, 0,449] | 1319 | 0,3450 | +7,73 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | regresion en ingles, checkpoint KTO | 0,7930 [0,770, 0,814] | 1319 | 0,7908 | +0,23 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 3,9 GB en safetensors, por lo que la inferencia en precisión completa requiere al menos ese orden de memoria más overhead de activaciones (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles; por el tamaño del repositorio, una GPU consumer con 8-16 GB de VRAM sería suficiente en teoría, pero no hay datos publicados.
- Cabe en GPU consumer: presumiblemente sí (modelo base de 2B), sin confirmación del autor.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (tag `endpoints_compatible`); no se publican pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento bjn (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r7 | no disponible (base 2B) | no disponible (entrenamiento 3072) | 0,4223 | MIT | Hugging Face, safetensors |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | no disponible | 0,3450 | no disponible en esta ficha | Hugging Face |
| Otros checkpoints del estudio s01c_language_medium | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que el LID (language identification) está por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad del etiquetado lingüístico no está garantizada.
- La exactitud en banjar es del 42,23 %, insuficiente para uso en producción sin supervisión humana.
- Riesgo de alucinación en razonamiento numérico multilingüe, agravado por el tamaño reducido del modelo base.
- No hay datos sobre sesgos, toxicidad ni comportamiento fuera de los conjuntos GSM8K evaluados.
- La licencia MIT permite uso comercial, pero el modelo se publica con fines de investigación y no se documentan garantías de calidad.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con poca memoria.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluación en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en

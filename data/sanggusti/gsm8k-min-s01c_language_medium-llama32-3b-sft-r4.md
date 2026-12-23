# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`gsm8k-min-s01c_language_medium-llama32-3b-sft-r4` es un adaptador LoRA de ajuste fino supervisado (SFT) entrenado sobre `meta-llama/Llama-3.2-3B-Instruct` por el usuario `sanggusti`. Forma parte de un estudio de "native preference tuning" (serie `s01c_language_medium`) orientado a lenguas de bajos recursos, en este caso el idioma `min` (minangkabau, según la etiqueta `indonesian-languages`). El entrenamiento se realizó con RFT-SFT sobre el dataset `sanggusti/gsm8k-min-rft` (427 filas, revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con semilla 44 y 3 épocas.

El modelo resuelve una tarea concreta: evaluar el rendimiento de un ajuste fino ligero (LoRA de rango 16 sobre todos los módulos lineales) en razonamiento aritmético de tipo GSM8K en un idioma de bajos recursos, partiendo de un modelo base de 3 000 millones de parámetros. Su relevancia es metodológica y de investigación: publica una métrica de precisión (`numeric_match_locale`) con intervalos de confianza Wilson al 95 %, lo que permite comparar condiciones dentro del estudio.

No es un modelo de propósito general ni un checkpoint listo para producción: es un artefacto de investigación con 154 descargas y 1 like en el momento de la consulta, publicado bajo licencia MIT y con el aviso explícito de que se trata de un "research artifact".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el modelo base es `meta-llama/Llama-3.2-3B-Instruct`; el recuento de parámetros del adaptador no se ha verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | `min` (minangkabau); etiquetas `low-resource`, `indonesian-languages`; el campo `language` de la model card solo declara `min` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

Datos adicionales del repositorio: tamaño del repo 6,5 GB, pipeline `text-generation`, compatible con `text-generation-inference` y `endpoints_compatible`. Creado el 2026-12-10 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El modelo base es `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3 000 millones de parámetros con atención causal estándar. Sobre él se aplicó un ajuste fino mediante LoRA con los siguientes hiperparámetros documentados: `lora_r` 16, `lora_alpha` 32, `lora_dropout` 0,05, módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (todos los lineales), `batch_size` 4, `learning_rate` 0,0002, `lr_scheduler_type` cosine con `scheduler_num_cycles` 0,5, `warmup_ratio` 0,03, `max_grad_norm` 1,0, `weight_decay` 0,0 y 3 épocas. Se entrenó con `train_on_inputs=True`.

El conjunto de entrenamiento es `sanggusti/gsm8k-min-rft` en la revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`, con 427 filas y una cobertura de 0,427. El método se etiqueta como RFT-SFT (rejection fine-tuning seguido de SFT, según la nomenclatura del estudio) y la semilla es 44. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO más allá de la etiqueta `preference-tuning` del estudio. Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, heredada del modelo base instruct (`Llama-3.2-3B-Instruct`).
- Razonamiento aritmético de tipo GSM8K en el idioma `min`, que es el objetivo declarado del ajuste.
- Capacidad multilingüe limitada: la model card solo declara `min`; no se documenta cobertura de otros idiomas en el adaptador.
- No se documenta soporte de tool calling o function calling en la información proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de lo que aporta el modelo base.
- No se documenta modo de razonamiento explícito (etiquetas think), visión ni audio.
- El pipeline declarado es `text-generation` y la librería `transformers`.

## Casos de uso

- Evaluación de investigación en lenguas de bajos recursos: usar el adaptador como punto de comparación en estudios de ajuste fino ligero sobre `min`, reproduciendo la condición `native, contrast base` con el scorer `numeric_match_locale` y temperatura 0,0.
- Replicación de experimentos de RFT-SFT: el repositorio documenta hiperparámetros, semilla y revisión del dataset, lo que permite reproducir el entrenamiento y comparar variantes de la serie `s01c_language_medium`.
- Análisis de la brecha de rendimiento en aritmética: con una precisión medida de 0,3965 sobre 1319 ejemplos, el checkpoint sirve para cuantificar cuánto de GSM8K se transfiere a `min` con solo 427 filas de ajuste.
- Estudio de adaptadores LoRA de bajo coste: al entrenarse sobre todos los módulos lineales con rango 16, es un caso práctico para medir el impacto del rango y de los módulos objetivo en tareas numéricas.
- Benchmarking de pipelines de evaluación locales: el scorer `numeric_match_locale` y la decodificación determinista (temperatura 0,0, máximo 2048 tokens) permiten montar una línea base reproducible con `transformers` o TGI.
- Docencia y formación en ajuste fino: como ejemplo documentado de ficha de entrenamiento (dataset, revisión, hiperparámetros, intervalos de confianza) para enseñar metodología experimental con modelos de 3B.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0,3965 [0,370; 0,423] (Wilson 95 %) | 1319 | No disponible | No disponible | `sanggusti/gsm8k-min@d468efb6` |

El scorer utilizado es `numeric_match_locale` (primario), con temperatura de decodificación 0,0 y máximo de 2048 tokens. La model card indica explícitamente que no hay referencia del modelo base disponible ("No base reference available (dev evals outside the matrix)"), por lo que no se puede calcular la mejora respecto al base con los datos proporcionados. No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es de 6,5 GB, pero el recuento de parámetros no está verificado y no se deben inferir pesos ni VRAM a partir de él.
- GPU recomendadas: no disponible. Al partir de un modelo base de 3B, cabría esperar despliegue en GPU de gama media, pero no hay datos confirmados en la ficha.
- ¿Cabe en GPU de consumo? No disponible; no se documenta.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (etiqueta `text-generation-inference`) y endpoints compatibles (`endpoints_compatible`). No se documenta compatibilidad con llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r4` | Base 3B + LoRA (r=16) | No disponible | 0,3965 en `min` (n=1319) | MIT | Hugging Face, 154 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | No disponible en esta ficha | No disponible (sin referencia en el estudio) | Licencia Llama 3.2 | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 3B + LoRA | No disponible | No disponible | MIT (según la ficha) | No disponible en la información proporcionada |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, más allá del propio modelo base, cuyo rendimiento en `min` no se ha publicado en esta ficha.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara ("Research artifact; see the study reports for scope"). No está pensado para uso en producción.
- Riesgo de alucinación: no se documenta una evaluación específica; al ser un ajuste sobre un modelo de 3B con solo 427 filas de entrenamiento, el riesgo en dominios fuera de GSM8K no está caracterizado.
- Cobertura lingüística muy limitada: solo se declara `min`; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Precisión moderada: 0,3965 en la evaluación principal, es decir, menos de la mitad de los ejemplos correctos en el conjunto de 1319.
- Restricciones de licencia: el adaptador se publica bajo MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de Llama, que debe respetarse para uso comercial.
- Datos incompletos: no se documentan longitud de contexto, cuantizaciones, número de tokens de entrenamiento ni latencia; cualquier decisión de despliegue requiere verificar estos datos.
- Tamaño del repositorio de 6,5 GB sin recuento de parámetros verificado: no se debe asumir el tamaño de los pesos a partir de ese dato.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-min
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.

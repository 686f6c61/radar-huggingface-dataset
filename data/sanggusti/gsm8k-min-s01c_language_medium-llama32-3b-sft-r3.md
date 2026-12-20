# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r3

## Resumen

El modelo `sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r3` es un checkpoint de ajuste fino (LoRA, método RFT-SFT) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de "native preference tuning" (configuración de serie `s01c_language_medium`, semilla 33). Su objetivo es mejorar el rendimiento en tareas de razonamiento matemático en el idioma `min` (minangkabau, una lengua de Indonesia con recursos limitados), utilizando un conjunto de datos específico denominado `sanggusti/gsm8k-min-rft`.

El modelo resuelve el problema de adaptar un LLM generalista (Llama 3.2 3B Instruct) a un idioma de bajos recursos mediante ajuste supervisado con LoRA sobre un dataset de 427 filas. Es relevante como artefacto de investigación reproducible: documenta hiperparámetros, revisión exacta del dataset y resultados de evaluación con intervalos de confianza de Wilson, lo que permite auditar el efecto del ajuste sobre el rendimiento en dicho idioma.

La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer decoder-only), con adaptadores LoRA fusionados o aplicados sobre los módulos lineales `q_proj`, `k_proj`, `v_proj`, `gate_proj`, `o_proj`, `up_proj` y `down_proj`. El repositorio ocupa 6,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptadores LoRA |
| Parametros totales | No disponible (el modelo base es Llama 3.2 3B Instruct; el conteo de parámetros del checkpoint no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau) según la model card; el resto de idiomas del modelo base no se detallan |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se ajusta mediante LoRA con rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo todos los lineales (`q_proj`, `k_proj`, `v_proj`, `gate_proj`, `o_proj`, `up_proj`, `down_proj`). El entrenamiento se realizó con `batch_size=4`, `learning_rate=0.0002`, programador coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, 3 épocas y `train_on_inputs=True`. El método se denomina RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning) dentro del estudio de "native preference tuning".

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con 427 filas y una cobertura de 0,427. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de estas cifras. No se menciona uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento matemático básico orientado al idioma `min`, evaluado con el scorer `numeric_match_locale` sobre `sanggusti/gsm8k-min@d468efb6`.
- Ajuste específico para un idioma de bajos recursos (minangkabau), con datos de GSM8K traducidos o adaptados a dicho idioma.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo base Llama 3.2 3B Instruct tiene capacidades conversacionales, pero no se documentan aquí.
- Capacidades multilingües: limitadas al idioma `min` según la model card; no se detalla cobertura de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre ajuste fino en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible para estudiar el efecto de RFT-SFT con LoRA sobre un modelo base de 3B en minangkabau, gracias a la documentación de hiperparámetros, revisión del dataset y métricas con intervalos de Wilson.
- Evaluación de razonamiento matemático en minangkabau: se puede utilizar para medir la precisión en problemas aritméticos de GSM8K adaptados al idioma `min` con el scorer `numeric_match_locale`, comparando contra el modelo base.
- Generación de respuestas conversacionales en minangkabau: el modelo puede emplearse en prototipos de asistentes que respondan en dicho idioma, aunque con las limitaciones propias de un ajuste sobre solo 427 filas.
- Reproducción de experimentos de preference tuning: al estar etiquetado como `research` y con linaje documentado (configuración de serie, pines de datos, exportaciones de evaluación), es adecuado para replicar el estudio o extenderlo con otras semillas.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Llama 3.2 3B Instruct, puede servir como punto de partida para continuar el ajuste con más datos del mismo idioma o con técnicas de preferencia adicionales.
- Análisis de sesgos y cobertura lingüística: útil para estudiar cómo un modelo de 3B generalista se comporta tras un ajuste mínimo en un idioma de bajos recursos, y para identificar dónde falla la adaptación.

## Benchmarks y rendimiento

| Eval | Condición | Accuracy | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| min | native, contrast base | 0.3897 [0.364, 0.416] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |

El scorer empleado es `numeric_match_locale` (primario), con temperatura de decodificación 0,0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. No hay referencia del modelo base disponible en la matriz de evaluación ("No base reference available (dev evals outside the matrix)"), por lo que los valores de Base y Delta figuran como `?`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 6,5 GB, pero no se especifica el tamaño exacto de los pesos ni las cuantizaciones disponibles.
- GPU recomendadas: no disponible. Al tratarse de un modelo derivado de Llama 3.2 3B Instruct, cabría esperar despliegue en GPU consumer de gama media-alta, pero no hay datos confirmados en la información proporcionada.
- ¿Cabe en GPU consumer?: no disponible de forma explícita.
- Opciones de despliegue: la model card incluye los tags `text-generation-inference` y `endpoints_compatible`, lo que indica compatibilidad con TGI y endpoints de Hugging Face. No se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r3` | No disponible (base 3B) | No disponible | Accuracy 0,3897 en eval `min` (n=1319) | MIT | Hugging Face (119 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B (según nombre del modelo base) | No disponible en la información | No disponible (sin referencia base en la matriz) | Licencia de Llama 3.2 (no MIT) | Hugging Face |
| Otros checkpoints del mismo estudio (`s01c_language_medium`, distintas semillas) | No disponible | No disponible | No disponible | MIT (según este checkpoint) | No disponibles en la información |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (ajustes en minangkabau o modelos de 3B para idiomas de bajos recursos) más allá del modelo base.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope", por lo que no está pensado para producción sin validación adicional.
- Dataset de entrenamiento muy pequeño: 427 filas con cobertura 0,427, lo que limita la generalización y aumenta el riesgo de sobreajuste.
- Sin referencia del modelo base en la evaluación: los valores de Base y Delta no están disponibles, por lo que no se puede cuantificar la mejora real frente a Llama 3.2 3B Instruct.
- Riesgo de alucinación: inherente a modelos de 3B y acentuado por el ajuste en un dominio estrecho (GSM8K en minangkabau).
- Cobertura lingüística limitada: la model card solo declara el idioma `min`; no se documenta el comportamiento en otros idiomas.
- Licencia: el checkpoint se publica con licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de Llama 3.2, cuyos términos deben respetarse al usar el derivado.
- Sin datos de cuantización ni de contexto máximo: no se puede planificar el despliegue sin verificar estos extremos en el repositorio.
- Sin soporte documentado de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r3
- Dataset de entrenamiento: `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`)
- Dataset de evaluación: `sanggusti/gsm8k-min@d468efb6`
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct

No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.

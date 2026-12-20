# sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

El modelo `sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de investigación sobre ajuste por preferencias nativo (RFT-SFT) en entornos de bajos recursos lingüísticos. El objetivo principal es mejorar el rendimiento en tareas de razonamiento matemático (GSM8K) en el idioma `min` (lengua de bajos recursos, probablemente minangkabau), manteniendo el modelo base congelado y entrenando únicamente adaptadores LoRA.

El modelo se presenta como un artefacto de investigación (research artifact) y no como un modelo de producción. Su relevancia radica en que documenta de forma transparente el proceso de ajuste fino con datos limitados (427 filas del dataset `sanggusti/gsm8k-min-rft`) y proporciona métricas de evaluación con intervalos de confianza Wilson, incluyendo una comprobación de olvido (forgetting check) en inglés. La arquitectura subyacente es la del modelo base Qwen3.5-2B, un transformer de 2.000 millones de parámetros con capacidades de generación de texto y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B) |
| Parametros totales | 2B (modelo base); adaptadores LoRA con r=16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (lengua de bajos recursos, probablemente minangkabau); evaluación también en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino supervisado con LoRA (RFT-SFT) sobre un conjunto de datos de 427 filas del dataset `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con una cobertura del 0,427. Los hiperparámetros documentados incluyen: `batch_size=4`, `learning_rate=0.0002`, `lora_alpha=32`, `lora_dropout=0.05`, `lora_r=16`, `lr_scheduler_type=cosine`, `n_epochs=3`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`. Los módulos objetivo del adaptador LoRA son `gate_proj`, `q_proj`, `in_proj_z`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `down_proj`, `v_proj`, `k_proj`, `up_proj` y `o_proj`, es decir, todas las capas lineales del transformer.

El entrenamiento se enmarca en un estudio de ajuste por preferencias nativo (native-preference-tuning) con configuración de serie `s01b_language_medium` y semilla 22. No se documenta el uso de RLHF ni DPO explícitamente, aunque la nomenclatura RFT-SFT sugiere un ajuste supervisado sobre datos generados o filtrados mediante rechazo (rejection fine-tuning). No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición completa del dataset más allá de las 427 filas citadas.

## Capacidades

- Generación de texto y razonamiento matemático en el idioma `min`, con mejora documentada de +10,92 puntos de precisión respecto al modelo base en la evaluación nativa.
- Evaluación de regresión en inglés: el modelo mantiene una precisión de 0,7453 en GSM8K en inglés, aunque con una caída de -4,55 puntos respecto al base (0,7908), lo que indica cierto olvido catastrófico.
- Soporte de conversación multi-turno (etiqueta `conversational` en los tags).
- Capacidad de ajuste mediante LoRA, lo que permite reentrenamiento eficiente en recursos limitados.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidades multilingües limitadas al idioma `min` y al inglés como referencia de regresión.

## Casos de uso

- Investigación en ajuste fino de bajos recursos: el modelo sirve como punto de partida reproducible para estudiar cómo el ajuste LoRA con pocos datos (427 filas) afecta al rendimiento en lenguas minoritarias, gracias a la documentación completa de hiperparámetros y métricas con intervalos de confianza.
- Evaluación de olvido catastrófico: la métrica de regresión en inglés (delta -4,55) permite analizar el equilibrio entre especialización lingüística y retención de capacidades generales en modelos de 2B.
- Generación de soluciones matemáticas en minangkabau: el modelo puede emplearse para resolver problemas aritméticos de GSM8K en el idioma `min`, con una precisión del 38,67% (intervalo Wilson 95%: 0,361-0,413) sobre 1319 ejemplos.
- Benchmarking de técnicas de alineación: al comparar RFT-SFT con otras variantes del estudio (pro1 re-instantiation), el checkpoint permite validar metodologías de ajuste por preferencias en entornos con datos escasos.
- Docencia y formación: el modelo y su model card pueden usarse como ejemplo didáctico de cómo documentar un ajuste LoRA con métricas de evaluación rigurosas y trazabilidad de linaje (series config, dataset pins, eval exports).
- Prototipado de asistentes conversacionales en lenguas minoritarias: aunque no es un modelo de producción, puede servir para explorar la viabilidad de asistentes en `min` antes de invertir en modelos mayores.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles (forgetting check) | 0.7453 [0.721, 0.768] | 1319 | 0.7908 | -4.55 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Nativa (idioma de entrenamiento y evaluacion coincide) | 0.3867 [0.361, 0.413] | 1319 | 0.2775 | +10.92 | `sanggusti/gsm8k-min@d468efb6` |
| min (pro1) | Nativa en la reinstanciacion pro1 | 0.3541 [0.329, 0.380] | 1319 | 0.2418 | +11.22 | `sanggusti/gsm8k-min-pro1@8734bdeb` |

El scorer utilizado es `numeric_match_locale` (primario), con temperatura de decodificación 0.0 y máximo de 2048 tokens. Los intervalos son Wilson al 95%. El delta se expresa en puntos de precisión respecto al modelo base evaluado en el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero no se especifica el tamaño real de los pesos ni el formato de cuantización.
- GPU recomendadas: no disponibles. Al tratarse de un modelo de 2B parámetros, es plausible que quepa en GPUs de consumo (por ejemplo, RTX 3060 12 GB o superiores) en precisión reducida, pero no se confirma en la documentación.
- Cabe en GPU de consumo: no confirmado explícitamente.
- Opciones de despliegue: la librería declarada es `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision GSM8K (min) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r2` | 2B (base) + LoRA r=16 | No disponible | 0.3867 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | 0.2775 | No disponible en la informacion | Hugging Face |
| Otras variantes del estudio (pro1) | 2B + LoRA | No disponible | 0.3541 | MIT (presumible) | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en el idioma `min` ni sobre alternativas de 2B parámetros con ajuste similar. La comparativa se limita al modelo base y a la reinstanciación pro1 del mismo estudio.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está pensado para uso en producción.
- Olvido catastrófico: la precisión en inglés cae 4,55 puntos respecto al base (de 0,7908 a 0,7453), lo que sugiere pérdida de capacidades generales tras el ajuste.
- Precisión limitada: incluso en el idioma objetivo, la precisión es del 38,67%, insuficiente para aplicaciones críticas.
- Sesgos conocidos: no documentados, pero el entrenamiento con 427 filas de un único dataset implica riesgo de sobreajuste y sesgos de dominio.
- Riesgo de alucinación: no evaluado explícitamente; el scorer `numeric_match_locale` solo mide coincidencia numérica, no fidelidad factual.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto; el soporte multilingüe se limita a `min` e inglés.
- Restricciones de licencia: MIT permite uso comercial, pero al ser un artefacto de investigación con datos de entrenamiento de procedencia limitada, se recomienda revisar la licencia del dataset `sanggusti/gsm8k-min-rft` y del modelo base `Qwen/Qwen3.5-2B` antes de cualquier despliegue.
- Caveat de producción: no se han publicado pruebas de robustez, seguridad ni latencia; el modelo no debe usarse en sistemas que requieran fiabilidad matemática.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación nativa: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación pro1: https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1

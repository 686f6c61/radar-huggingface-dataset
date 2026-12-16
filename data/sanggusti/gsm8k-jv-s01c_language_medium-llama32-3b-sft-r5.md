# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r5

## Resumen

El modelo `sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint de ajuste fino de `meta-llama/Llama-3.2-3B-Instruct` obtenido mediante RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning) usando LoRA. Lo publica el usuario `sanggusti` como artefacto de investigación dentro de un estudio sobre ajuste de preferencias nativo en lenguas de bajos recursos, en concreto para el idioma javanés (`jv`).

El modelo parte de la arquitectura Llama 3.2 de 3 mil millones de parámetros y se especializa en tareas de razonamiento aritmético del conjunto de datos GSM8K traducido al javanés. Su relevancia radica en que explora cómo técnicas de alineación (RFT-SFT con LoRA) pueden aplicarse a lenguas con pocos recursos, un área donde los modelos base multilingües suelen rendir de forma degradada.

El checkpoint se entrenó sobre 395 filas del dataset `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`) y se evaluó con el scorer `numeric_match_locale` sobre `sanggusti/gsm8k-jv`, obteniendo una precisión de 0,3359 (IC Wilson 95 %: 0,311-0,362) con n = 1319.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | ~3B (modelo base Llama 3.2 3B Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanes (`jv`) segun la model card; el modelo base soporta multilingue |
| Licencia | MIT (segun frontmatter de la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.2 3B Instruct, un transformer decoder-only con atención por grupos de consultas (GQA), activación SwiGLU y normalización RMSNorm. Sobre este base se aplicó un ajuste fino supervisado con LoRA (r = 16, alpha = 32, dropout = 0,05, módulos `all-linear`: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`).

Los hiperparámetros del entrenamiento fueron: batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, 3 épocas, weight decay 0,0, max grad norm 1,0 y `train_on_inputs=True`. La semilla utilizada fue 55. El dataset de entrenamiento es `sanggusti/gsm8k-jv-rft`, con 395 filas y cobertura 0,395. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto en javanés y en los idiomas del modelo base.
- Razonamiento aritmético orientado a problemas de tipo GSM8K.
- Resolución de problemas matemáticos de varios pasos (multi-step reasoning).
- Capacidad multilingüe heredada del base Llama 3.2 3B Instruct.
- Ajuste específico para el idioma javanés mediante SFT con LoRA.
- No se documenta soporte de tool calling ni function calling en la información proporcionada.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Investigación en alineación de modelos para lenguas de bajos recursos: el checkpoint sirve como punto de comparación en estudios sobre RFT-SFT en javanés, permitiendo reproducir o contrastar la precisión reportada (0,3359) frente al modelo base.
- Evaluación de razonamiento aritmético en javanés: puede usarse para medir la capacidad del modelo de resolver problemas GSM8K traducidos, como referencia en benchmarks de lenguas indonesias.
- Desarrollo de asistentes educativos en javanés: el modelo puede emplearse como base para prototipos de tutores matemáticos en contextos locales, aunque su precisión (~33 %) exige validación humana.
- Generación de datos sintéticos en javanés: el modelo puede producir trazas de solución para aumentar corpus de entrenamiento en lenguas de bajos recursos, filtrando por corrección numérica.
- Comparación de métodos de ajuste: el checkpoint (RFT-SFT con LoRA, seed 55) forma parte de una serie de configuraciones (`s01c_language_medium`) que permiten comparar variantes de alineación.
- Prototipado de pipelines de SFT con LoRA: los hiperparámetros documentados (r = 16, alpha = 32, scheduler coseno) sirven como receta reproducible para experimentos similares en otros idiomas.
- Base para ajustes posteriores: al ser un checkpoint de 3B con licencia MIT, puede reutilizarse como punto de partida para tareas adicionales en javanés o en otros idiomas regionales de Indonesia.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| jv | native, contrast base | 0,3359 [0,311, 0,362] | 1319 | ? | ? |

El scorer utilizado es `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. Los valores del modelo base y el delta no se proporcionan en la model card (aparecen como `?`). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia general para un modelo de 3B, en fp16 requiere aproximadamente 6-8 GB y en cuantización de 4 bits en torno a 2-3 GB, pero el autor no publica cifras.
- GPU recomendadas: no disponible. Por tamaño (3B) cabría en GPU de consumo como RTX 3090 o RTX 4090 en fp16, y en GPUs con 8 GB o más en cuantización, pero no se confirma en la documentación.
- Cabe en consumer GPU: no confirmado por el autor.
- Opciones de despliegue: el repo usa `transformers` (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r5 | ~3B | no disponible | MIT | Hugging Face (100 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | ~3B | 128K (segun documentacion del base) | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el base no se puede completar porque la model card deja los valores de base y delta como `?`. No se dispone de información sobre otros modelos comparables en la misma categoría dentro de la documentación proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card advierte que es un "research artifact" y remite a los informes del estudio para delimitar su alcance.
- Precisión limitada: 0,3359 en GSM8K-jv indica que aproximadamente dos tercios de las respuestas son incorrectas; no es apto para uso en producción sin supervisión humana.
- Riesgo de alucinación: como cualquier modelo de 3B ajustado con datos escasos (395 filas), puede generar razonamientos plausibles pero incorrectos.
- Cobertura de datos reducida: el dataset de entrenamiento tiene 395 filas y cobertura 0,395, lo que limita la generalización.
- Sesgos: no se documentan sesgos específicos, pero el modelo hereda los del base Llama 3.2 y los del dataset traducido.
- Licencia: la model card declara MIT en el frontmatter, pero el campo de licencia de Hugging Face aparece como "no disponible"; conviene verificar la compatibilidad con la licencia del modelo base (Llama 3.2 Community License) antes de uso comercial.
- Idiomas: el ajuste se centra en javanés; el rendimiento en otros idiomas no está evaluado.
- Sin documentación de cuantizaciones ni formatos alternativos: solo se ofrece safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

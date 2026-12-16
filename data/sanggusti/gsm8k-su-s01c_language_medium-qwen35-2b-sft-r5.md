# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5` es un checkpoint de ajuste fino mediante LoRA y RFT-SFT (Rejection Fine-Tuning sobre SFT) del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como artefacto de investigación dentro de un estudio de "native-preference-tuning" (configuración de serie `s01c_language_medium`). El objetivo concreto del checkpoint es mejorar el rendimiento en aritmética de nivel escolar en lengua sundanés (`su`), un idioma de bajos recursos, partiendo de un corpus de 390 filas del dataset `sanggusti/gsm8k-su-rft`.

El modelo se distribuye en formato safetensors con la librería `transformers` y la arquitectura etiquetada como `qwen3_5_text` (variante textual de la familia Qwen 3.5). Su relevancia radica en que documenta de forma reproducible un experimento de ajuste fino multilingüe con métricas de regresión en inglés y ganancias en sundanés, útil para investigadores que estudian olvido catastrófico y transferencia entre idiomas en modelos pequeños.

Se trata de un artefacto de investigación con 36 descargas y sin likes en el momento de la consulta; la model card lo declara explícitamente como "research artifact" y remite a los informes del estudio para conocer su alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (familia Qwen 3.5, variante de texto) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | `su` (sundanés) como idioma de entrenamiento declarado; el modelo base Qwen 3.5 es multilingüe, pero la model card solo declara `language: [su]` |
| Licencia | MIT (según el frontmatter de la model card; el campo de licencia de la ficha de HF aparece como no disponible) |
| Formato de pesos | safetensors |
| Tamano del repo | 3.9 GB |
| Metodo de ajuste | RFT-SFT (LoRA), semilla 55 |
| Dataset de entrenamiento | `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), 390 filas |
| Modelo base | `Qwen/Qwen3.5-2B` |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con módulos objetivo lineales amplios: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y, de forma destacable, los módulos de proyección de entrada (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`), lo que sugiere que el modelo base incorpora mecanismos de atención con proyecciones adicionales propias de arquitecturas híbridas o con atención lineal. La model card no detalla la arquitectura interna más allá de la etiqueta `qwen3_5_text`.

Hiperparámetros del ajuste: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `learning_rate=0.0002`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `n_epochs=3`, `batch_size=4`, `max_grad_norm=1.0`, `weight_decay=0.0`, `train_on_inputs=True`. El método se describe como RFT-SFT (Rejection Fine-Tuning sobre SFT) aplicado a 390 filas del dataset `sanggusti/gsm8k-su-rft`, con cobertura 0.390. No se documenta el número de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del RFT.

## Capacidades

- Generación de texto en sundanés (`su`) y, por herencia del modelo base, en otros idiomas del modelo Qwen 3.5.
- Resolución de problemas aritméticos de nivel escolar (GSM8K) en sundanés, con una precisión medida del 28,28 % en el split nativo.
- Razonamiento numérico evaluado con el scorer `numeric_match_locale` y decodificación determinista (temperatura 0,0, máximo 2048 tokens).
- Capacidad de regresión en inglés: el modelo mantiene un 75,06 % de precisión en GSM8K en inglés tras el ajuste, frente al 79,08 % del base.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Investigación sobre olvido catastrófico en ajuste fino multilingüe: el checkpoint incluye métricas de regresión en inglés y ganancias en sundanés, lo que permite medir de forma controlada el compromiso entre idiomas al ajustar un modelo de 2B con LoRA.
- Evaluación de métodos de preference tuning en idiomas de bajos recursos: sirve como punto de comparación frente a otros checkpoints de la misma serie (`s01c_language_medium`) para estudiar el efecto de la semilla, el idioma y el método RFT-SFT.
- Generación de soluciones aritméticas en sundanés para benchmarks educativos: el modelo puede emplearse para producir respuestas a problemas de GSM8K en `su` y medir la precisión con `numeric_match_locale`.
- Reproducción de experimentos: al estar documentados el dataset, la revisión, los hiperparámetros y la semilla, el checkpoint permite reproducir el ajuste y verificar los resultados publicados.
- Estudio de transferencia entre idiomas: comparando las métricas `su` (28,28 %) y `en` (75,06 %) se puede analizar cuánto conocimiento aritmético en inglés se transfiere al sundanés tras el ajuste.
- Base para ajustes posteriores en sundanés: el checkpoint puede servir como punto de partida para experimentos adicionales de SFT o DPO en el mismo idioma, aunque su licencia MIT y su naturaleza de artefacto de investigación deben tenerse en cuenta.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale` (primario), temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta es la diferencia en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7506 [0,727; 0,773] | 1319 | 0,7908 | -4,02 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,2828 [0,259; 0,308] | 1319 | 0,2441 | +3,87 | `sanggusti/gsm8k-su@f1708e79` |
| su (pro1) | Nativo sobre la reinstanciación pro1 | 0,2547 [0,232; 0,279] | 1319 | 0,2100 | +4,47 | `sanggusti/gsm8k-su-pro1@3dfc5940` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repo es de 3,9 GB en safetensors, lo que da una cota superior aproximada del espacio en disco de los pesos; no se infiere el número de parámetros ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el modelo base es de la familia Qwen 3.5 2B, pero la model card no documenta requisitos de hardware.
- Opciones de despliegue: la librería declarada es `transformers`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card solo ofrece la comparación interna frente al modelo base `Qwen/Qwen3.5-2B` en los tres splits de evaluación (inglés, sundanés nativo y sundanés pro1), recogida en la sección de benchmarks. No se han publicado comparativas con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como "Research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado como modelo de producción.
- Precisión baja en sundanés: la precisión nativa es del 28,28 % (IC 95 %: 25,9 %-30,8 %), insuficiente para aplicaciones reales de resolución aritmética sin supervisión.
- Olvido en inglés: el ajuste degrada la precisión en inglés en 4,02 puntos (de 79,08 % a 75,06 %), lo que indica un compromiso entre idiomas.
- Dataset de entrenamiento muy pequeño: solo 390 filas con cobertura 0,390, lo que limita la generalización y aumenta el riesgo de sobreajuste.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no documentado; en tareas aritméticas el riesgo de respuestas incorrectas es alto dado el nivel de precisión.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el único idioma declarado en el frontmatter es `su`.
- Licencia: MIT según el frontmatter de la model card, aunque el campo de licencia de la ficha de Hugging Face aparece como no disponible; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de cualquier uso comercial.
- Caveat para producción: no se documentan cuantizaciones, requisitos de hardware ni latencias, por lo que no hay datos suficientes para evaluar su viabilidad en despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación sundanés pro1: https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1

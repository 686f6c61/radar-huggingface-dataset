# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r4

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r4` es un checkpoint de investigación publicado por el usuario `sanggusti`, derivado del modelo base `Qwen/Qwen3.5-2B` mediante ajuste fino con LoRA y una variante de optimización por preferencias denominada DiscOpop (combinación de DPO con una pérdida SFT sobre la respuesta elegida). El objetivo del experimento es estudiar el ajuste fino por preferencias nativo en un idioma de bajos recursos: el minangkabau (`min`), una lengua regional de Indonesia.

El checkpoint pertenece a la serie `s01c_language_medium`, con semilla 44, y se entrenó sobre el conjunto `sanggusti/gsm8k-min-rft-pairs` (329 filas, revisión fijada en la model card). Se trata de un artefacto de investigación más que de un modelo listo para producción: los resultados publicados muestran que el ajuste no mejora la precisión respecto al modelo base ni en inglés ni en minangkabau.

Su relevancia actual es metodológica: documenta de forma reproducible (hiperparámetros, revisiones de datos, intervalos de confianza de Wilson) cómo se comporta el ajuste por preferencias cuando el volumen de datos es muy reducido y el idioma objetivo está poco representado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) con adaptadores LoRA |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el modelo base es Qwen/Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la configuración de entrenamiento usa `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Minangkabau (`min`) como idioma de entrenamiento; el modelo base es multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 de tipo texto (`qwen3_5_text`), y se ajusta con LoRA de rango 16, `lora_alpha` 32 y `lora_dropout` 0,05 sobre todos los módulos lineales. Los módulos objetivo listados incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones específicas de la arquitectura (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que indica que el modelo base incorpora mecanismos de atención lineal o híbridos además de la atención estándar.

El método de ajuste es DiscOpop, que combina una pérdida DPO (`beta` 0,1, `discopop_tau` 0,05) con una pérdida SFT sobre la respuesta elegida, ambas con peso 1,0. Se entrenó durante 3 épocas con `learning_rate` 5e-6, programador coseno con `warmup_ratio` 0,03, `batch_size` efectivo de 16 (batch 4 × acumulación 4 × 1 dispositivo), `max_grad_norm` 1,0, `weight_decay` 0,0 y truncado `keep_end` a 3072 tokens. El conjunto de datos tiene solo 329 filas, lo que sitúa el experimento en el régimen de muy pocos datos.

## Capacidades

- Generación de texto conversacional en minangkabau, heredada del ajuste sobre el modelo base.
- Razonamiento aritmético de tipo GSM8K, dado que el conjunto de entrenamiento y evaluación deriva de GSM8K traducido al minangkabau.
- Capacidades multilingües del modelo base Qwen3.5-2B (no verificadas específicamente en este checkpoint).
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Modo de razonamiento extendido (etiquetas think): no documentado para este checkpoint.
- Capacidades de visión o audio: no disponibles (modelo de texto).

## Casos de uso

- Investigación sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible para estudiar el efecto de DiscOpop frente a DPO puro o SFT cuando solo hay unas pocas centenas de pares de preferencia.
- Evaluación de regresión multilingüe: permite medir cuánto degrada el ajuste en minangkabau el rendimiento en inglés (en este caso, -0,45 puntos), un dato útil para diseñar estrategias de ajuste que no dañen el idioma mayoritario.
- Generación de respuestas matemáticas en minangkabau para prototipos educativos: el modelo puede producir soluciones paso a paso a problemas aritméticos escolares, aunque con precisión limitada (27,67 % en la evaluación nativa).
- Base para experimentos de destilación o ampliación de datos: al ser un adaptador LoRA pequeño sobre un modelo de 2B, se puede reutilizar como inicialización en estudios posteriores de la misma serie.
- Análisis de sensibilidad a hiperparámetros: la model card detalla `tau`, `beta`, rango LoRA y programador, lo que facilita reproducir y variar condiciones en un entorno académico.
- Referencia negativa en benchmarks: útil para documentar que, con 329 filas, el ajuste por preferencias no mejora la precisión base, como evidencia en informes metodológicos.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens e intervalos de confianza de Wilson al 95 %:

| Evaluación | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7862 [0,763; 0,807] | 1319 | 0,7908 | -0,45 |
| min | Checkpoint DiscOpop nativo | 0,2767 [0,253; 0,301] | 1319 | 0,2775 | -0,08 |

Los datos de evaluación son `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-min@d468efb6`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- El tamaño del repositorio es de 3,9 GB, lo que sugiere pesos en precisión de 16 bits del modelo de 2B junto con los adaptadores; no se debe inferir VRAM a partir del recuento de parámetros no verificado.
- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo de 2B en fp16 requiere del orden de 4-5 GB de VRAM, y en cuantización de 4 bits alrededor de 1,5-2 GB, pero estos valores no están confirmados en la model card.
- GPU recomendadas: no especificadas por el autor. Un modelo de este tamaño cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090 en cuantización reducida, y en A100/H100 sin problema, pero no hay datos oficiales.
- Opciones de despliegue: `transformers` (librería declarada). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DiscOpop sobre Qwen3.5-2B) | Base 2B + LoRA r16 | No disponible (entrenamiento a 3072) | 27,67 % | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 27,75 % | Según modelo base | Hugging Face |
| Alternativas de ajuste por preferencias en idiomas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros checkpoints de la misma serie ni con modelos equivalentes en minangkabau en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo etiqueta como tal y remite a los informes del estudio para conocer su alcance.
- Sin mejora medible: el delta frente al modelo base es negativo en ambas evaluaciones (-0,45 en inglés, -0,08 en minangkabau), dentro de los intervalos de confianza, por lo que no hay evidencia de ganancia.
- Precisión nativa baja: 27,67 % en GSM8K-min, insuficiente para uso en producción en tareas matemáticas.
- Volumen de datos muy reducido: 329 filas de entrenamiento, lo que limita la generalización y aumenta el riesgo de sobreajuste.
- Sesgos: no documentados explícitamente; al derivar de un modelo base multilingüe y ajustarse con datos traducidos, puede heredar sesgos del corpus original y de la traducción.
- Riesgo de alucinación: no evaluado en la model card; en un modelo de 2B con ajuste mínimo es esperable un riesgo apreciable.
- Idiomas: solo se declara `min` en la model card; el soporte multilingüe del modelo base no está verificado tras el ajuste.
- Licencia MIT: permite uso comercial, pero al ser un derivado de Qwen3.5-2B conviene revisar también la licencia del modelo base.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido; no deben asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min

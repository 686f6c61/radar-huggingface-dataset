# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r4

## Resumen
Checkpoint experimental de ajuste fino con LoRA sobre Qwen/Qwen3.5-2B, publicado por sanggusti dentro de un estudio de preference tuning nativo (configuración s01c_language_medium, semilla 44). El objetivo es mejorar el razonamiento aritmétrico en yacimiento de bajo recursos, concretamente en el idioma min (minangkabau), partiendo del conjunto GSM8K traducido.

Se trata de un adaptador LoRA combinado con el modelo base de 2 mil millones de parámetros de Qwen, entrenado durante 3 épocas sobre 427 filas del conjunto `sanggusti/gsm8k-min-rft` mediante la metodología RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning). El resultado es un artefacto de investigación que mejora la precisión nativa en min en hasta +8,49 puntos (0,2418 a 0,3268 en la re-instantación pro1) a costa de una pérdida mínima en inglés (-1,14 puntos).

Su relevancia radica en que documenta un flujo reproducible de preference tuning para lenguas de bajos recursos sobre un modelo de 2B ejecutable en hardware de consumo, con métricas cuantificadas mediante intervalles de Wilson y comparación contra el modelo base fijado en la misma partición.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer sobre Qwen3.5-2B (archivo `qwen3_5_text`) con adaptador LoRA |
| Parámetros totales | 2B (modelo base); LoRA r=16 sobre todos los módulos lineales |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | minang (min); evaluación adicional en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,9 GB, librería transformers) |

## Arquitectura y entrenamiento
Modelo Qwen/Qwen3.5-2B de 2.000 millones de parámetros con el adaptador LoRA entrenado en todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`). El rango LoRA es r=16 con alpha=32 y dropout=0,05. El entrenamiento se realizó durante 3 épocas con batch_size=4, tasa de aprendizaje 2e-4, planificador coseno con 0,5 ciclos, warmup del 3%, weight_decay=0 y `train_on_inputs=True`.

Los datos provienen de `sanggusti/gsm8k-min-rft` con revisión fija `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63` (427 filas, cobertura 0,427). La evaluación se hizo con el scorer `numeric_match_locale` (temperatura 0,0, 2048 tokens máximos) y referencias Wilson al 95%, comparando el checkpoint contra el modelo base fijado en la misma partición.

## Capacidades
- Generación de texto y razonamiento aritmético en min a través de cadenas de razonamiento (GSM8K).
- Resolución de problemas de matemáticas de primaria tipo GSM8K, con la condición de evaluación `numeric_match_locale` que exige coincidencia numérica exacta.
- Ajuste en un único idioma de bajos recursos (min), con capacidad multilingüe remanente del modelo base (inglés verificado).
- Conversación y formato instructivo derivado del SFT sobre datos de preferencias (RFT-SFT).
- No se declara soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito diferente del propio GSM8K.

## Casos de uso
- Investigación sobre preference tuning en lenguas de bajos recursos: el checkpoint sirve como réplica reproducible (semilla 44) de la configuración s01c_language_medium para medir estrategias de alineamiento en min.
- Estudio de olvido catastrófico: permite cuantificar cuánto retrocede el rendimiento en inglés (-1,14 puntos) al especializar en min, útil para diseñar mezclas de datos en modelos de 2B.
- Evaluación de benchmarks GSM8K multilingüe: usar el checkpoint como uno de los brazos comparativos frente al base (0,2775 en min) y a re-instantonaciones pro1 (0,2418).
- Prototipado de tutores de matemáticas para primaria en minangkabau: el modelo resuelve problemas aritméticos paso a paso con 35% de precisión nativa, suficiente para validar interfaz y pipeline de datos.
- Generación automatizada de soluciones supervisadas (RFT) a partir de las respuestas correctas del modelo en min, sirviendo como datos de entrenamiento para iteraciones posteriores.
- Experimentos de destilación y fusión de LoRA: al ser un adaptador sobre Qwen3.5-2B, se puede fusionar con otros adaptadores del estudio y medir el efecto combinado.
- Despliegue en hardware de consumo como base experimental: el tamaño del modelo (2B) permite servirlo en una sola GPU doméstica para tests de calidad en min.

## Benchmarks y rendimiento

| Benchmark | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| GSM8K en inglés (regresión) | Olvido controlado | 0,7794 [0,756; 0,801] | 1319 | 0,7908 | -1,14 |
| GSM8K min (nativo) | Entrenamiento y eval en min | 0,3525 [0,327; 0,379] | 1319 | 0,2775 | +7,51 |
| GSM8K min (pro1) | Re-instantonación pro1 | 0,3268 [0,302; 0,353] | 1319 | 0,2418 | +8,49 |

Los intervalos son Wilson al 95%. La métrica primaria es `numeric_match_locale` con temperatura 0,0 y 2048 tokens máximos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; el modelo base es de 2B parámetros y el repo pesa 3,9 GB en safetensors (lo que sugiere FP32/FP16 depende de la copia, dato no confirmado).
- GPU recomendadas: no disponibles de forma explícita; cualquier GPU con al menos 4-8 GB de VRAM podría cargar el modelo en cuantización de 16 bits o 8 bits, pero el dato no está confirmado por el autor.
- Cabe en GPU de consumo: probablemente sí (RTX 3060/4060 y superiores), pero no está verificado por el autor.
- Opciones de despliegue: no disponibles en la model card; la librería es transformers y la etiqueta `endpoints_compatible` aparece en los tags.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (min) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-qwen35-2b-sft-r4 | 2B (LoRA) | No disponible | 0,3525 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base fija) | 2B | No disponible | 0,2775 | No disponible | Hugging Face |
| Re-instantonación pro1 (base) | 2B | No disponible | 0,2418 | No disponible | Hugging Face |
| No disponible | — | — | — | — | — |

El presente checkpoint gana +7,51 puntos en min respecto a su base fijado, a cambio de -1,14 puntos en inglés. No se han localizado otros modelos comparables publicados para el idioma min en el conjunto GSM8K.

## Limitaciones y advertencias
- Artefacto de investigación; la propia model card indica que hay que consultar los informes del estudio para conocer el alcance.
- Precisión nativa en min del 35,25%, lejos del 77,94% en inglés: no recomendable para producción sin validación adicional.
- Existe un retroceso medible en inglés (-1,14 puntos), por lo que el uso únicamente en inglés degrada calidad.
- Requiere cargar el modelo base Qwen/Qwen3.5-2B junto con el adaptador LoRA, no es un modelo autónomo.
- El idioma `min` tiene cobertura limitada y la evaluación pro1 muestra caída frente a la condición nativa, señal de sensibilidad al conjunto de datos.
- Riesgo de alucinación en problemas aritméticos fuera de la distribución de GSM8K; el scorer exige coincidencia numérica exacta.
- Licencia MIT: permite uso comercial, pero el modelo base y su licencia no se detallan en la información disponible.
- Los intervalos de Wilson son amplios (por ejemplo, [0,327; 0,379] en min), lo que implica incertidumbre estadística notable.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r4
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjuntos de evaluación referenciados: `sanggusti/gsm8k-en@675872dd`, `sanggusti/gsm8k-min@d468efb6`, `sanggusti/gsm8k-min-pro1@8734bdeb` (rutas en Hugging Face).

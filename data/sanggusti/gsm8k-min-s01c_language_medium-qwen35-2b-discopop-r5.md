# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r5

## Resumen

El modelo `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r5` es un adaptador LoRA de ajuste fino por preferencias desarrollado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de investigación sobre ajuste fino con preferencias nativas (serie `s01c_language_medium`) orientado a mejorar el rendimiento en tareas aritméticas en el idioma min (minangkabau, una lengua regional de Indonesia), un escenario de bajos recursos.

El método empleado es DiscOpop, una variante que combina pérdida DPO (Direct Preference Optimization) con pérdida SFT sobre la respuesta elegida, aplicada mediante LoRA sobre los módulos lineales del transformer. El entrenamiento se realizó sobre el conjunto de datos `sanggusti/gsm8k-min-rft-pairs` (329 filas), con 3 épocas y una tasa de aprendizaje de 5e-06.

Su relevancia radica en que documenta una metodología reproducible de ajuste fino por preferencias para lenguas de bajos recursos, con evaluación explícita del efecto en el idioma objetivo (min) y de regresión en inglés. No obstante, las ganancias reportadas son marginales y el propio autor lo etiqueta como artefacto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, base `Qwen/Qwen3.5-2B`) con adaptador LoRA |
| Parametros totales | No disponible (el recuento sin verificar no permite inferir tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | min (minangkabau), con evaluación de regresión en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre el modelo base `Qwen/Qwen3.5-2B` mediante LoRA con rango 16, alpha 32 y dropout 0.05, aplicado a todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los módulos `in_proj_*`/`out_proj`). El método DiscOpop combina una pérdida DPO con una pérdida SFT sobre la respuesta elegida, con pesos iguales (1.0 y 1.0), beta 0.1 y tau 0.05. El entrenamiento usó 3 épocas, batch efectivo de 4 (batch 4 con acumulación de 4 pasos y batch por dispositivo de 1), scheduler coseno con warmup del 3 %, weight decay 0.0 y `max_grad_norm` 1.0. La truncación se realizó con `keep_end` y `train_on_inputs` activado.

El conjunto de datos de entrenamiento es `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y una cobertura de 0.329. No se especifican en la información disponible el número total de tokens, la composición detallada del dataset ni si hubo fases adicionales de RLHF o DPO posteriores.

## Capacidades

- Generación de texto conversacional en el idioma min (minangkabau).
- Resolución de problemas aritméticos de tipo GSM8K en min e inglés.
- Ajuste por preferencias orientado a respuestas de mayor calidad (DiscOpop: DPO + SFT sobre la respuesta elegida).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al idioma min y al inglés (evaluado como regresión).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en ajuste fino por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar cómo DiscOpop (DPO + SFT sobre elegida) afecta al rendimiento en minangkabau frente al modelo base, con métricas de evaluación documentadas.
- Evaluación comparativa de métodos de alineación: al incluir evaluación en inglés y en min con intervalos de Wilson, permite medir el compromiso entre mejora en el idioma objetivo y regresión en inglés.
- Generación de respuestas aritméticas en minangkabau: el modelo puede emplearse para resolver problemas de matemáticas elementales en este idioma, aunque con precisión limitada (0.2798 en el benchmark min).
- Base para experimentos de LoRA en entornos con recursos computacionales reducidos: al ser un adaptador sobre un modelo de 2B, puede cargarse y ajustarse en GPUs de consumo.
- Estudio de la transferencia entre idiomas: permite analizar cómo el ajuste en min afecta al rendimiento en inglés (delta +0.00 en el benchmark en, según la evaluación reportada).
- Reproducción de experimentos de la serie `s01c_language_medium`: el autor documenta configuración, pines de datos y exportaciones de evaluación, lo que facilita replicar o extender el estudio.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale` (primario), temperatura de decodificación 0.0, máximo 2048 tokens. Intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base evaluado en el mismo split; delta es la diferencia en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0.7908 [0.768, 0.812] | 1319 | 0.7908 | +0.00 | `sanggusti/gsm8k-en@675872dd` |
| min | Checkpoint DiscOpop nativo | 0.2798 [0.256, 0.305] | 1319 | 0.2775 | +0.23 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3.9 GB, pero el autor advierte que el recuento de parámetros sin verificar no permite inferir tamaño de pesos ni VRAM.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: biblioteca transformers (pipeline text-generation); compatible con endpoints. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r5 | No disponible (base Qwen3.5-2B + LoRA) | No disponible | min: 0.2798; en: 0.7908 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre del modelo) | No disponible | min: 0.2775; en: 0.7908 | No disponible en la información | Hugging Face |
| Alternativas de ajuste por preferencias para lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría (ajuste por preferencias para lenguas de bajos recursos) más allá del propio modelo base.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo etiqueta como "Research artifact" y remite a los informes del estudio para conocer su alcance.
- Rendimiento bajo en el idioma objetivo: 0.2798 de precisión en el benchmark min, con una mejora de solo +0.23 puntos respecto al base.
- Sin mejora en inglés: delta +0.00 en la evaluación de regresión en inglés.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado explícitamente; el modelo es de 2B y el ajuste es específico en un dominio aritmético.
- Limitaciones de idioma: el modelo está orientado al idioma min y al inglés; no se documenta soporte para otros idiomas.
- Licencia MIT: permite uso comercial, pero el modelo base (`Qwen/Qwen3.5-2B`) tiene su propia licencia que debe verificarse por separado.
- Caveat de producción: el recuento de parámetros no está verificado y no se documentan requisitos de hardware, latencia ni throughput; el modelo no está recomendado para despliegues en producción sin evaluación adicional.
- El dataset de entrenamiento tiene solo 329 filas, lo que limita la generalización.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min

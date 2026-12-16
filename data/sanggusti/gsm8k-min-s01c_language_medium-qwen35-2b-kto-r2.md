# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r2` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste fino con preferencias nativas en el que se entrena con datos en lengua min (minangkabau, una lengua regional de Indonesia) y se evalúa el rendimiento en aritmética de primaria (GSM8K) tanto en inglés como en min.

El objetivo del experimento es medir si un ajuste fino con preferencias sobre un modelo pequeño (2B) puede mejorar el rendimiento en una lengua de bajos recursos sin degradar demasiado el rendimiento en inglés. El checkpoint usa LoRA con rango 16 sobre todos los módulos lineales y se entrenó durante 3 épocas con un conjunto de 329 pares de preferencia derivados de GSM8K en min.

Es relevante para investigadores interesados en transferencia entre lenguas y en técnicas de alineamiento con preferencias aplicadas a modelos pequeños y lenguas de bajos recursos. No obstante, se trata de un artefacto de investigación con rendimiento modesto en la tarea objetivo (33,7 % de exactitud en min).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se debe inferir del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | min (minangkabau), según la model card; inglés evaluado como regresión |
| Licencia | MIT (según la model card; no disponible en los metadatos de Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 con arquitectura transformer y módulos de atención y proyección lineales (los `target_modules` del LoRA incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, lo que sugiere componentes de atención lineal o híbrida en el modelo base, aunque no se detalla). El ajuste se realizó con LoRA de rango 16 y alpha 32, dropout 0,05, sobre todos los módulos lineales, con `train_on_inputs=True`.

El entrenamiento utilizó KTO (Kahneman-Tversky Optimization) con `beta=0,1`, learning rate 5e-6, scheduler coseno con warmup del 3 %, 3 épocas, batch efectivo de 4 (batch 2 por dispositivo con acumulación de 2), `max_grad_norm=1,0` y `max_length=3072`. El conjunto de datos es `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188...`), con 329 filas y una cobertura de 0,329. La semilla fue 22. No se indica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de estas cifras.

## Capacidades

- Generación de texto en lengua min (minangkabau) y en inglés (evaluado como regresión).
- Resolución de problemas aritméticos de primaria (GSM8K) en min e inglés, con exactitud moderada.
- Ajuste por preferencias (KTO) orientado a mejorar la calidad de las respuestas en la tarea objetivo.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües limitadas a los idiomas evaluados (min e inglés); no hay evidencia de soporte para otros idiomas.

## Casos de uso

- Investigación en transferencia entre lenguas: el checkpoint permite estudiar cómo el ajuste con preferencias en una lengua de bajos recursos (min) afecta al rendimiento en inglés y en la propia lengua, comparando con el modelo base.
- Evaluación de técnicas de alineamiento en modelos pequeños: sirve como punto de comparación para experimentos con KTO, DPO o RLHF sobre modelos de 2B parámetros.
- Generación de respuestas aritméticas en min: puede usarse para prototipos de tutores o asistentes educativos en minangkabau, aunque con exactitud limitada (33,7 % en GSM8K-min).
- Reproducción de experimentos: la model card incluye hiperparámetros, revisiones de datasets y rutas de configuración, lo que facilita replicar el entrenamiento en un entorno de investigación.
- Análisis de regresión en inglés: el checkpoint permite medir la degradación en inglés (-1,74 puntos) frente al modelo base, útil para estudiar el equilibrio entre lenguas.
- Estudio de sesgos y robustez en lenguas de bajos recursos: al ser un artefacto de investigación con evaluación Wilson 95 %, puede emplearse para analizar la varianza de las métricas en conjuntos pequeños.

## Benchmarks y rendimiento

Los datos de evaluación publicados en la model card son los siguientes (scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %):

| Eval | Condición | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7733 [0,750, 0,795] | 1319 | 0,7908 | -1,74 |
| min | Checkpoint KTO nativo | 0,3374 [0,312, 0,363] | 1319 | 0,2775 | +5,99 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería indicada es `transformers`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-qwen35-2b-kto-r2 | No disponible (base Qwen/Qwen3.5-2B) | No disponible | 0,3374 | MIT (model card) | Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,2775 | No disponible | Hugging Face |
| Alternativas de ajuste KTO/DPO en lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría más allá del modelo base.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope".
- Exactitud baja en la tarea objetivo: 33,74 % en GSM8K-min, insuficiente para uso en producción sin supervisión.
- Regresión en inglés: -1,74 puntos frente al modelo base, lo que indica una pérdida de rendimiento en el idioma de origen.
- Conjunto de entrenamiento pequeño: 329 filas con cobertura 0,329, lo que limita la generalización.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no documentado, pero relevante en un modelo pequeño ajustado con preferencias sobre datos aritméticos.
- Restricciones de licencia: la model card declara MIT, pero los metadatos de Hugging Face no indican licencia; conviene verificar antes de uso comercial.
- Idiomas: solo se documenta min e inglés; no hay evidencia de soporte para otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

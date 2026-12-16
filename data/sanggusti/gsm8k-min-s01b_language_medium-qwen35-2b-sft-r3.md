# sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

`gsm8k-min-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino (LoRA, método RFT-SFT) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` en Hugging Face. Forma parte de un estudio de ajuste fino con preferencias nativas (denominado `s01b_language_medium`) orientado a lenguas de bajos recursos, en concreto el idioma `min` (minangkabau), con evaluación sobre el conjunto de datos GSM8K traducido a ese idioma.

El modelo resuelve un problema muy concreto: mejorar el razonamiento aritmético en un idioma de bajos recursos sin degradar en exceso el rendimiento en inglés. Según la model card, el ajuste incrementa la precisión nativa en `min` en +8,72 puntos porcentuales respecto al modelo base (de 0,2775 a 0,3647), a costa de una pérdida de -3,71 puntos en inglés (de 0,7908 a 0,7536).

Es relevante como artefacto de investigación reproducible: la model card documenta hiperparámetros, revisiones de datasets, semillas y métricas con intervalos de confianza de Wilson, lo que permite auditar el experimento. No obstante, se trata de un checkpoint de investigación, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); el ajuste fino se aplica mediante LoRA sobre módulos lineales |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se debe inferir el tamaño a partir del nombre del modelo base ni del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau) según la model card; evaluación también en inglés (`en`) como comprobación de olvido |
| Licencia | MIT (según el frontmatter de la model card); el campo de licencia de la ficha de Hugging Face figura como no disponible |
| Formato de pesos | safetensors (tamaño del repo: 3,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con rango `r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y proyecciones de entrada `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`). El método se denomina RFT-SFT (Rejection Fine-Tuning + Supervised Fine-Tuning) y se aplica sobre el dataset `sanggusti/gsm8k-min-rft` (427 filas, revisión pinneada).

Los hiperparámetros registrados son: `batch_size=4`, `learning_rate=0.0002`, `n_epochs=3`, planificador coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `train_on_inputs=True` y semilla 33. La evaluación se realiza con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas de tipo GSM8K en minangkabau (`min`).
- Razonamiento matemático de varios pasos (el conjunto de entrenamiento y evaluación es GSM8K, problemas de aritmética elemental).
- Capacidad multilingüe limitada: el ajuste se centra en `min`, con inglés presente en la evaluación como control de olvido.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso fuera del ámbito aritmético.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación sobre ajuste fino en lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar el equilibrio entre mejora en el idioma objetivo (`min`) y olvido catastrófico en inglés, con métricas y semillas documentadas.
- Evaluación comparativa de métodos de ajuste (RFT-SFT frente a SFT puro u otras variantes): al estar serializado con configuración de serie (`s01b_language_medium`) y semilla 33, permite comparaciones controladas dentro del estudio.
- Generación de problemas aritméticos resueltos en minangkabau: útil para construir o ampliar corpus educativos en ese idioma, partiendo de la precisión nativa del 36,47 %.
- Análisis de olvido lingüístico: el delta de -3,71 puntos en inglés permite cuantificar el coste del ajuste y calibrar estrategias de regularización o mezcla de datos.
- Prototipado de asistentes educativos en minangkabau: como base experimental para sistemas de tutoría aritmética, siempre con validación humana dado el nivel de precisión.
- Reproducción de experimentos: la model card incluye pins de datasets, rutas de logs y referencias al ledger del estudio (`docs/experiments.md`, sección 3), lo que facilita replicar el pipeline de entrenamiento y evaluación.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (comprobación de olvido) | 0,7536 [0,730; 0,776] | 1319 | 0,7908 | -3,71 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,3647 [0,339; 0,391] | 1319 | 0,2775 | +8,72 | `sanggusti/gsm8k-min@d468efb6` |
| min (pro1) | Nativo sobre la reinstanciación pro1 | 0,3298 [0,305; 0,356] | 1319 | 0,2418 | +8,79 | `sanggusti/gsm8k-min-pro1@8734bdeb` |

Los intervalos son de Wilson al 95 %. El scorer empleado es `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El recuento de parámetros no está verificado y la model card no publica requisitos; el tamaño del repo (3,9 GB) incluye pesos y artefactos de entrenamiento, por lo que no debe usarse como estimación directa de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r3` | No disponible | No disponible | 0,3647 en GSM8K-min; 0,7536 en GSM8K-en | MIT (según model card) | Hugging Face, 53 descargas |
| `Qwen/Qwen3.5-2B` (modelo base) | No disponible | No disponible | 0,2775 en GSM8K-min; 0,7908 en GSM8K-en | No disponible | Hugging Face |
| Otras variantes del estudio `s01b_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Precisión nativa baja en el idioma objetivo: 36,47 % en GSM8K-min, insuficiente para uso en producción sin supervisión humana.
- Olvido en inglés: el ajuste degrada la precisión en inglés en 3,71 puntos porcentuales respecto al modelo base.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no cuantificado; en tareas aritméticas el scorer `numeric_match_locale` solo evalúa coincidencia numérica, no la corrección del razonamiento intermedio.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Idiomas: el ajuste está orientado exclusivamente a `min`; no se documenta cobertura de otros idiomas más allá del control en inglés.
- Longitud de contexto y cuantizaciones: no documentadas, lo que dificulta planificar el despliegue.
- Recuento de parámetros sin verificar: no se debe inferir el tamaño del modelo a partir del nombre ni del tamaño del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (min pro1): https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en

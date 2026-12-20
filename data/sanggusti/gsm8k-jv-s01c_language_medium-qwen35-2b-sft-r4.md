# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4` es un adaptador LoRA de ajuste fino supervisado (SFT) entrenado sobre el modelo base `Qwen/Qwen3.5-2B` por el usuario `sanggusti`. Forma parte de un estudio de "native preference tuning" (configuración de serie `s01c_language_medium`, semilla 44) orientado a mejorar el razonamiento matemático en javanés (`jv`), un idioma de bajos recursos, utilizando el conjunto de datos `sanggusti/gsm8k-jv-rft` (395 filas).

El checkpoint se presenta como un artefacto de investigación con licencia MIT. Su relevancia radica en que documenta una mejora medible de precisión en GSM8K en javanés (+6,60 puntos sobre el base, hasta 0,3010 de precisión) sin degradación apreciable en inglés (+0,08 puntos), lo que lo convierte en un ejemplo reproducible de ajuste de idiomas de bajos recursos sobre un modelo de 2B parámetros.

El modelo está pensado para experimentación académica y evaluación de técnicas de ajuste fino multilingüe, no como un modelo listo para producción. El repositorio ocupa 3,9 GB e incluye los pesos en formato safetensors compatibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B, tipo `qwen3_5_text`) con adaptador LoRA |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el recuento del adaptador no está verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; compatible con cuantización posterior del base) |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; el base soporta multilingüe, pero no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout=0,05) aplicado sobre `Qwen/Qwen3.5-2B`, un transformer de 2B parámetros. El ajuste se realizó con SFT (RFT-SFT) sobre el dataset `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`, 395 filas, cobertura 0,395), con 3 épocas, batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0 y grad norm 1,0. Los módulos entrenables son todos los lineales (`all-linear`), incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` e `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` (módulos de atención lineal propios de la arquitectura Qwen3.5). Se entrenó con `train_on_inputs=True`.

La evaluación usa el scorer `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens, con intervalos de confianza Wilson al 95%. El experimento forma parte de una serie reproducible con configuración `configs/series/s01c_language_medium.yaml`, pines de datos en `data/dataset_revisions.json` y registro en `docs/experiments.md` (sección 3).

## Capacidades

- Generación de texto y razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos) en javanés.
- Razonamiento matemático en inglés (capacidad heredada del base, con regresión mínima).
- Conversación multi-turno (etiqueta `conversational` en el modelo).
- Ajuste específico para idiomas de bajos recursos (`low-resource`, `indonesian-languages`).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en ajuste fino de idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar cómo el SFT con LoRA sobre un modelo de 2B mejora el razonamiento matemático en javanés (+6,60 puntos de precisión sobre el base), con un protocolo de evaluación documentado.
- Evaluación de olvido catastrófico (catastrophic forgetting): permite medir el impacto del ajuste en el idioma original comparando la precisión en inglés (0,7915 frente a 0,7908 del base), útil para diseñar estrategias de mitigación.
- Benchmarking de técnicas de preference tuning: el checkpoint es una instantánea de la serie `s01c_language_medium` que puede compararse con otras configuraciones (idioma, método, semilla) para aislar el efecto de cada variable.
- Educación y tutoría matemática en javanés: el modelo puede resolver problemas aritméticos de varios pasos planteados en javanés, aunque su precisión (30,1%) limita su uso a entornos experimentales o de bajo riesgo.
- Generación de datos sintéticos en javanés: puede usarse para producir soluciones de problemas matemáticos en javanés que luego se filtren y se utilicen en ciclos de entrenamiento posteriores.
- Integración en pipelines de `transformers`: al ser compatible con la librería estándar y con endpoints, puede desplegarse en entornos de investigación para pruebas A/B de calidad multilingüe.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens. Intervalos Wilson al 95%. Delta = checkpoint menos base en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7915 [0,769; 0,813] | 1319 | 0,7908 | +0,08 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,3010 [0,277; 0,326] | 1319 | 0,2350 | +6,60 | `sanggusti/gsm8k-jv@2b92d78b` |
| jv (pro1) | Nativo sobre la reinstanciación pro1 | 0,2729 [0,250; 0,298] | 1319 | 0,2085 | +6,44 | `sanggusti/gsm8k-jv-pro1@7c93d442` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es Qwen/Qwen3.5-2B; en fp16 el base rondaría los 4-5 GB de VRAM, pero el recuento de parámetros del adaptador no está verificado y no se debe inferir el tamaño de pesos a partir del recuento.
- GPU recomendadas: no disponible. Por el tamaño del base (2B), cabría en GPUs de consumo como RTX 3090/4090 en cuantizaciones de 4-8 bits, pero esto no está confirmado en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; depende del base y de la cuantización elegida.
- Opciones de despliegue: `transformers` (librería declarada), endpoints de Hugging Face (`endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA SFT) | Base 2B + LoRA r=16 | No disponible | 0,3010 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,2350 | No disponible en la información | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la comparativa se limita al base frente al checkpoint ajustado.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está validado para producción.
- Precisión baja en javanés: 0,3010 de precisión en GSM8K-jv, insuficiente para aplicaciones de cara al usuario sin supervisión humana.
- Riesgo de alucinación: al ser un modelo de 2B ajustado con solo 395 filas de entrenamiento, es probable que genere soluciones plausibles pero incorrectas en problemas matemáticos fuera de la distribución de entrenamiento.
- Sesgos: no se documentan análisis de sesgos; el entrenamiento con un dataset pequeño y de un único idioma puede introducir sesgos específicos del corpus.
- Cobertura limitada de idiomas: el ajuste se centra en javanés (`jv`); el rendimiento en otros idiomas indonesios o no indonesios no está evaluado.
- Restricciones de licencia: MIT permite uso comercial, pero al ser un adaptador sobre Qwen/Qwen3.5-2B conviene verificar la licencia del modelo base antes de cualquier uso comercial.
- Dependencia del base: el adaptador requiere cargar el modelo base Qwen/Qwen3.5-2B; el repo ocupa 3,9 GB y no se especifica si incluye los pesos completos o solo el adaptador.
- Sin datos de contexto máximo, cuantización ni latencia: no es posible planificar despliegues de producción con la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (jv pro1): https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en

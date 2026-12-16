# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-sft-r7` es un checkpoint de ajuste fino (LoRA + SFT, en el marco de un estudio de "native preference tuning") publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. El objetivo declarado es mejorar el rendimiento en aritmetica de primaria del conjunto GSM8K en el idioma `min` (tag de idioma de la model card, asociado a lenguas indonesias de bajos recursos), partiendo de un modelo pequeno de 2B parametros.

El checkpoint se entrena con 427 filas del dataset `sanggusti/gsm8k-min-rft` durante 3 epocas con LoRA (`r=16`, `alpha=32`, modulos lineales completos). Segun la evaluacion del autor, mejora la precision nativa en `min` en +10,77 puntos (de 0,2775 a 0,3851, n=1319) a costa de una perdida de -2,43 puntos en ingles (de 0,7908 a 0,7665), lo que documenta un trade-off de "olvido" controlado.

Es relevante como artefacto de investigacion reproducible sobre adaptacion linguistica de bajo coste en modelos pequenos, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 2B (segun nombre del modelo base `Qwen/Qwen3.5-2B`); recuento no verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | `min` (tag de la model card); el modelo base es multilingue pero no se detalla cobertura |
| Licencia | MIT (segun frontmatter de la model card); el campo de licencia de Hugging Face figura como no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repositorio | 3.9 GB |
| Metodo de ajuste | LoRA + SFT (RFT-SFT), `r=16`, `alpha=32`, `dropout=0.05`, `all-linear` |
| Dataset de entrenamiento | `sanggusti/gsm8k-min-rft` (427 filas, revision `96d00c7c...`) |
| Semilla | 77 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5. No se documentan cambios estructurales: el ajuste se realiza mediante LoRA sobre los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`), lo que sugiere que el base incorpora proyecciones adicionales propias de su arquitectura interna.

El entrenamiento usa 3 epocas, `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`. El dataset tiene 427 filas (cobertura 0.427 sobre el total de GSM8K-min segun la tabla de la model card). No se menciona RLHF, DPO ni decodificacion especulativa; el metodo se etiqueta como "RFT-SFT" (rejection fine-tuning seguido de SFT) dentro de un estudio de "native preference tuning".

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de tipo GSM8K (razonamiento numerico multi-paso).
- Razonamiento en el idioma `min` (objetivo principal del ajuste) y en ingles (capacidad heredada del base).
- Evaluacion con scorer `numeric_match_locale`, decodificacion greedy (`temperature=0.0`) y `max_tokens=2048`.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y multi-step reasoning: no disponible (no documentado).
- Capacidades multilingues: limitadas al tag `min` declarado; no se detalla cobertura.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion en adaptacion linguistica de bajos recursos: usar el checkpoint como punto de partida reproducible para estudiar el trade-off entre mejora en `min` (+10,77 puntos) y olvido en ingles (-2,43 puntos) en modelos de 2B.
- Evaluacion comparativa de metodos de ajuste: servir de referencia en estudios de RFT-SFT frente a otros metodos (DPO, RLHF) sobre el mismo base y dataset.
- Prototipado de tutoria matematica en `min`: el modelo puede resolver problemas aritmeticos de primaria en ese idioma con una precision del 38,5 % (n=1319), adecuado solo para demos internas.
- Generacion de datos sinteticos de entrenamiento: usar sus salidas como candidatos para rejection sampling en iteraciones posteriores del estudio.
- Analisis de forgetting en modelos pequenos: comparar la caida en GSM8K-en (-2,43 puntos) para calibrar tecnicas de mitigacion (replay, regularizacion).
- Validacion de pipelines de evaluacion: el checkpoint y sus splits (`sanggusti/gsm8k-min`, `sanggusti/gsm8k-en`, `sanggusti/gsm8k-min-pro1`) permiten verificar la reproducibilidad de los scorers `numeric_match_locale` con intervalos de Wilson al 95 %.

## Benchmarks y rendimiento

Datos del autor (scorer `numeric_match_locale`, `temperature=0.0`, `max_tokens=2048`, intervalos de Wilson al 95 %):

| Evaluacion | Condicion | Precision | n | Base | Delta (pp) | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles (forgetting check) | 0,7665 [0,743; 0,789] | 1319 | 0,7908 | -2,43 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Nativo (train y eval en el mismo idioma) | 0,3851 [0,359; 0,412] | 1319 | 0,2775 | +10,77 | `sanggusti/gsm8k-min@d468efb6` |
| min (pro1) | Nativo sobre la reinstanciacion pro1 | 0,3525 [0,327; 0,379] | 1319 | 0,2418 | +11,07 | `sanggusti/gsm8k-min-pro1@8734bdeb` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de 2B en safetensors (fp16), se situa en torno a 4-5 GB de pesos mas overhead de activaciones; el tamano del repo es 3,9 GB. No se infiere VRAM a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponible. Un modelo de 2B en fp16 cabe en GPUs consumer con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 8 GB o mas en fp16; con cuantizacion a 4 bits cabria en 4-6 GB (no documentado).
- Opciones de despliegue: `transformers` (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gsm8k-min-s01c_language_medium-qwen35-2b-sft-r7` | 2B (base Qwen3.5-2B) | no disponible | 38,5 % en `min`; 76,7 % en `en` | MIT (model card) | Hugging Face, 48 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B | no disponible | 27,8 % en `min`; 79,1 % en `en` | no disponible | Hugging Face |
| Alternativas de 2B (p. ej. Qwen2.5-1.5B/3B, Llama-3.2-1B/3B) | 1-3B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con modelos de terceros no esta respaldada por datos de la informacion proporcionada; solo se dispone de la comparacion frente al base Qwen3.5-2B.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como "Research artifact"; no esta pensado para produccion.
- Precision absoluta baja en `min`: 38,5 % en GSM8K-min, insuficiente para uso fiable en tutoria o evaluacion automatica.
- Olvido en ingles: perdida de -2,43 puntos en GSM8K-en respecto al base.
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: no evaluado; en tareas aritmeticas de 2B el riesgo es alto por la propia precision limitada.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto; el ajuste se limita al tag `min` y no se detalla cobertura multilingue.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Caveat para produccion: el checkpoint es LoRA+SFT sobre un base de 2B con solo 427 filas de entrenamiento; la varianza de evaluacion (intervalos de Wilson de +-2-3 puntos) sugiere que las mejoras deben interpretarse con cautela.
- Datos de parametros sin verificar: el recuento de parametros no esta verificado por Hugging Face; no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluacion en `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion `min-pro1`: https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1

# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de ajuste fino por preferencias sobre idiomas de bajos recursos, centrado en indonesio (codigo `id`). El objetivo es mejorar el rendimiento aritmetico en indonesio sobre el dataset GSM8K traducido, sin degradar el rendimiento en ingles.

Se trata de un adaptador LoRA fusionado o checkpoint de investigacion de 3,9 GB en el repositorio, con licencia MIT y formato `safetensors`. La evaluacion publicada muestra una mejora de +3,71 puntos de exactitud en indonesio (0,6990 frente a 0,6619 del base) y +1,52 puntos en ingles (0,8059 frente a 0,7908), medidos con el scorer `numeric_match_locale` a temperatura 0,0 y 2048 tokens maximos. Es relevante como ejemplo reproducible de ajuste por preferencias en un idioma de bajos recursos con un modelo de ~2B parametros, aunque su alcance declarado es estrictamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`); el ajuste se aplica como LoRA sobre modulos lineales |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el recuento de parametros del checkpoint no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; se evalua tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `all-linear`, que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y proyecciones `in_proj_*` (lo que sugiere componentes de atencion lineal o hibrida en el base). El entrenamiento usa DPO con perdida sigmoid, `beta=0.1`, learning rate 5e-06, scheduler coseno con `warmup_ratio=0.03`, 3 epocas, `batch_size=4` con acumulacion de gradientes de 4 y `max_grad_norm=1.0`. Se entrena sobre las entradas (`train_on_inputs=True`) con truncado `keep_end`.

Los datos provienen de `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con 388 filas y cobertura 0,388. Es un dataset de pares de preferencia generados por RFT (rejection fine-tuning) sobre GSM8K en indonesio. La evaluacion usa el scorer `numeric_match_locale` con decodificacion greedy (temperatura 0,0), `max_tokens=2048` e intervalos de Wilson al 95 %.

## Capacidades

- Generacion de texto conversacional en indonesio, con etiquetas think heredadas del modelo base Qwen3.5.
- Razonamiento aritmetico de varios pasos orientado a problemas de tipo GSM8K.
- Capacidad de responder en ingles, con rendimiento evaluado en 0,8059 de exactitud.
- Ajuste por preferencias para alinear respuestas en el idioma objetivo (`id`).
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatible con endpoints (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de investigacion en ajuste por preferencias: el checkpoint sirve como referencia reproducible para comparar DPO sigmoid frente a otros metodos sobre el mismo dataset y base.
- Razonamiento aritmetico en indonesio: se puede usar para resolver problemas de matematicas de primaria en indonesio, donde el modelo mejora +3,71 puntos sobre el base.
- Linea base de ablaciones: al estar parametrizado por `s01c_language_medium`, seed 22 y metodo DPO sigmoid, permite comparar variaciones de idioma de entrenamiento y configuracion.
- Generacion de respuestas conversacionales en indonesio para prototipos de tutoria educativa, aprovechando el ajuste de preferencias para respuestas mas alineadas.
- Regresion multilingue: util para medir el impacto del ajuste en indonesio sobre el rendimiento en ingles (delta +1,52), como control de olvido catastrofico.
- Estudio de eficiencia de LoRA: el checkpoint documenta configuracion LoRA concreta (`r=16`, `alpha=32`, `all-linear`) reutilizable como plantilla para otros experimentos de bajo coste.
- Analisis de sesgos y calidad de datos de preferencia en idiomas de bajos recursos, usando los pares RFT como material de auditoria.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8059 [0,784, 0,826] | 1319 | 0,7908 | +1,52 |
| id | Checkpoint DPO-sigmoid nativo | 0,6990 [0,674, 0,723] | 1319 | 0,6619 | +3,71 |

Datos del dataset de evaluacion: `sanggusti/gsm8k-en@7b1298ef` y `sanggusti/gsm8k-id@4123fdb5`. Scorer `numeric_match_locale`, temperatura 0,0, `max_tokens=2048`, intervalos de Wilson al 95 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El recuento de parametros del checkpoint no esta verificado; el modelo base es Qwen/Qwen3.5-2B.
- GPU recomendadas: no disponible. Para un modelo base de ~2B en precision completa (fp16/bf16) se suele requerir del orden de 4-6 GB de VRAM, pero es una estimacion no confirmada por la model card.
- Cabe en GPU de consumo: no disponible de forma oficial; un modelo de ~2B en cuantizacion de 4 bits suele caber en GPUs de 8 GB, pero no hay datos publicados para este checkpoint.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gsm8k-id DPO, Qwen3.5-2B) | No disponible (base ~2B) | No disponible (entrenamiento 3072) | GSM8K id 0,6990; en 0,8059 | MIT | Hugging Face, 82 descargas |
| Qwen/Qwen3.5-2B (base) | ~2B (segun nombre) | No disponible | GSM8K id 0,6619; en 0,7908 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie s01c | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un artefacto de investigacion; la model card remite a los informes del estudio para conocer el alcance real.
- Riesgo de alucinacion no cuantificado; el modelo es pequeno (~2B) y el ajuste se centra en un dataset de 388 filas.
- El ajuste se realizo solo en indonesio; el rendimiento en otros idiomas distintos del ingles no esta evaluado.
- Contexto de entrenamiento limitado a 3072 tokens; no se documenta la ventana efectiva en inferencia.
- La cuantizacion y el despliegue en produccion no estan documentados; requiere validacion adicional antes de uso comercial.
- Licencia MIT permite uso comercial, pero el modelo base Qwen tiene sus propios terminos que deben revisarse.
- Los intervalos de confianza al 95 % son amplios (por ejemplo, 0,674-0,723 en indonesio), lo que limita conclusiones finas.
- El recuento de parametros del checkpoint no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion (id): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en

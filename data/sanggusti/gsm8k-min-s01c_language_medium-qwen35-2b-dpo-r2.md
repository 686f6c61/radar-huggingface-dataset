# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r2` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el autor `sanggusti` como artefacto de investigacion dentro de un estudio de ajuste fino por preferencias nativo (`s01c_language_medium`). El objetivo del checkpoint es mejorar el rendimiento en tareas de razonamiento aritmetico (estilo GSM8K) para el idioma minangkabau (`min`), un idioma indonesio de bajos recursos, partiendo de un conjunto de pares de preferencia generados por el propio autor.

El modelo se ha entrenado con LoRA sobre todas las capas lineales (`all-linear`) y se distribuye en formato `safetensors` bajo libreria `transformers` con pipeline de `text-generation`. Segun la model card, el checkpoint mejora la precision en minangkabau en +3,18 puntos sobre el modelo base (0,3093 frente a 0,2775) y mantiene e incluso mejora ligeramente la regresion en ingles (+1,52 puntos, 0,8059 frente a 0,7908), evaluado con el scorer `numeric_match_locale` a temperatura 0,0.

Su relevancia radica en que documenta de forma reproducible una receta de preferencia para un idioma de bajos recursos, con hiperparametros, revisiones del dataset y resultados con intervalos de confianza, aunque su caracter es estrictamente de investigacion y el rendimiento absoluto en minangkabau sigue siendo bajo (30,9 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`), con proyecciones de atencion lineal detectadas en los modulos objetivo (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`) |
| Parametros totales | No disponible de forma verificada; el recuento de parametros del repo no esta verificado. Modelo base: Qwen3.5-2B (aproximadamente 2 mil millones de parametros segun su nombre comercial) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card (`max_length` de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en `safetensors`, presumiblemente en precision de entrenamiento) |
| Idiomas soportados | Minangkabau (`min`) como idioma objetivo de entrenamiento; el modelo base Qwen3.5-2B soporta multilingue, pero no se detalla la lista completa |
| Licencia | MIT |
| Formato de pesos | `safetensors` (repo de 3,9 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 con soporte nativo de tool calling y modo `thinking`. El ajuste se realiza mediante LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) aplicado sobre todos los modulos lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b`. La presencia de modulos `in_proj_*` sugiere un hibrido entre atencion estandar y atencion lineal o SSM en el bloque de atencion.

El entrenamiento usa DPO con funcion de perdida `sigmoid`, `beta=0.1`, learning rate `5e-06`, programador coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, `batch_size` efectivo de 16 (per_device 1 × acumulacion 4 × 4), `max_length=3072`, truncado `keep_end`, `train_on_inputs=True` y 3 epocas. El dataset es `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188...`), con 329 filas y una cobertura de 0,329 respecto al conjunto original. No se indica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto autoregresiva conversacional (`conversational`), orientada a respuestas de razonamiento aritmetico.
- Resolucion de problemas matematicos de tipo GSM8K, con salida numerica evaluada mediante `numeric_match_locale`.
- Capacidades heredadas del modelo base Qwen3.5-2B: razonamiento multi-paso, generacion de codigo, soporte de tool calling / function calling (segun las capacidades de la familia Qwen3.5, no documentadas en la model card).
- Soporte de modo `thinking` heredado del modelo base (etiquetas think), aunque no verificable con los datos de la model card.
- Capacidad multilingue heredada del modelo base, con flujo reforzado hacia minangkabau.
- Entrenado como adaptador LoRA, por lo que puede combinarse con el modelo base para inferencia o seguir ajustandose.

## Casos de uso

- Evaluacion de tecnicas de DPO para idiomas de bajos recursos: el checkpoint sirve como referencia experimental para medir el efecto del ajuste por preferencias sigmoid sobre un modelo 2B en minangkabau, replicando la configuracion del estudio.
- Aplicaciones educativas en minangkabau: resolución asistida de problemas aritmeticos escolares, aprovechando que el modelo ha sido afinado para producir respuestas numericas en un formato evaluable (`numeric_match_locale`).
- Investigacion sobre regresion multilingue: al documentar el delta en ingles (+1,52 puntos), permite estudiar si el ajuste en un idioma de bajos recursos degrada o no las capacidades del idioma dominante.
- Sistemas de tutoria o QA en comunidades locales: como base para prototipos de asistente de matematicas en minangkabau, siempre que se acepte la precision actual (30,9 %) como punto de partida.
- Replicacion de pipelines LoRA + DPO: el repositorio documenta hiperparametros, revisiones de dataset y semilla, util para construir pipelines de ajuste reproducible en investigacion academica.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, puede servir como punto de partida para RLHF adicional u otros datasets de preferencia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Scorer `numeric_match_locale`, temperatura 0,0, `max_tokens=2048`, intervalos de Wilson al 95 %, n=1319 en ambos casos.

| Evaluacion | Condicion | Accuracy | Base | Delta |
|---|---|---|---|---|
| `en` | Regresion en ingles, checkpoint DPO | 0,8059 [0,784; 0,826] | 0,7908 | +1,52 |
| `min` | Checkpoint nativo DPO-sigmoid | 0,3093 [0,285; 0,335] | 0,2775 | +3,18 |

Los datasets de evaluacion son `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-min@d468efb6`. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa, un modelo de ~2B parametros en FP16/BF16 ocupa aproximadamente 4 GB de VRAM, y en cuantizacion de 4 bits (GGUF Q4_K_M) alrededor de 1,5-2 GB. El repo ocupa 3,9 GB, coherente con pesos en BF16/FP16.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16 (RTX 3060/4060 Ti, RTX 4070, RTX 4090, A100, H100). Para cuantizacion 4 bits, tarjetas con 4 GB o superiores.
- Cabe en GPU de consumo: si, en GPUs consumer con 4 GB o mas en cuantizacion de 4 bits, y 6 GB o mas en BF16.
- Opciones de despliegue: `transformers` con el checkpoint LoRA sobre `Qwen/Qwen3.5-2B`; vLLM, llama.cpp y Ollama si se exporta a GGUF (no se publica GGUF en el repo). TGI no documentado.
- Latencia y throughput: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c...qwen35-2b-dpo-r2` | Base ~2B | No disponible | 0,3093 (GSM8K-min) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | ~2B | No disponible en esta ficha | 0,2775 (GSM8K-min) | Segun el modelo base | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | MIT | Hugging Face |

No se dispone de comparativas con modelos alternativos de referencia en minangkabau en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente como "Research artifact; see the study reports for scope", por lo que no se recomienda su uso en produccion sin evaluacion adicional.
- Precision baja en el idioma objetivo: 30,93 % en GSM8K-min, insuficiente para sistemas que requieran fiabilidad aritmetica.
- Dataset de entrenamiento pequeno: 329 filas con cobertura del 32,9 % sobre el conjunto original, lo que limita la generalizacion.
- Sesgos: no se documentan sesgos especificos, pero al ser un ajuste sobre un modelo base multilingue y con un dataset reducido, pueden persistir sesgos del modelo base.
- Riesgo de alucinacion: inherente a modelos de 2B; el evaluador `numeric_match_locale` solo captura respuestas numericas correctas, no la correccion del razonamiento intermedio.
- Idioma: el ajuste se enfoca en minangkabau; el rendimiento en otras lenguas no esta documentado mas alla de la evaluacion en ingles.
- Licencia MIT: permite uso comercial con atribucion, pero al derivar de Qwen3.5-2B conviene revisar los terminos de la licencia del modelo base.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano exacto a partir de metadatos de la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en: https://huggingface.co/datasets/sanggusti/gsm8k-en

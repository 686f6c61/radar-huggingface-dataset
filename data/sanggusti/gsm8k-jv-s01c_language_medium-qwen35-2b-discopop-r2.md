# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r2

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r2` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Se trata de un adaptador LoRA entrenado con el metodo DiscOpop, una variante que combina perdida DPO con perdida SFT sobre la respuesta elegida, orientado a mejorar el razonamiento matematico en javanes (codigo de idioma `jv`), un idioma de bajos recursos.

El modelo forma parte de un estudio de ajuste fino por preferencias en lenguas nativas (serie `s01c_language_medium`, semilla 22) y se entrena sobre el dataset `sanggusti/gsm8k-jv-rft-pairs`, una coleccion de 325 pares de preferencia derivados de GSM8K traducidos al javanes. Su relevancia es fundamentalmente de investigacion: explora si tecnicas de preference tuning aplicadas a un modelo pequeno de 2B pueden mejorar el rendimiento en un idioma de bajos recursos sin degradar significativamente el rendimiento en ingles.

El checkpoint se distribuye en formato safetensors compatible con transformers y con licencia MIT. Los resultados publicados muestran una mejora marginal en javanes (+0,30 puntos de exactitud) y una ligera regresion en ingles (-1,14 puntos), lo que sugiere que el ajuste tiene un efecto muy limitado sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun modelo base Qwen/Qwen3.5-2B); adaptador LoRA sobre capas lineales |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (la longitud maxima de entrenamiento fue 3072 tokens, `max_length: 3072`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Javanes (`jv`); el modelo base Qwen3.5-2B soporta multilingue, pero la ficha solo declara `jv` |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) aplicado sobre las capas lineales del modelo base Qwen/Qwen3.5-2B. Los modulos objetivo incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`. El metodo de entrenamiento es DiscOpop, que combina perdida DPO (con `beta: 0.1` y `discopop_tau: 0.05`) con perdida SFT sobre la respuesta elegida, ambas con peso 1.0.

El entrenamiento se realizo durante 3 epocas sobre 325 filas del dataset `sanggusti/gsm8k-jv-rft-pairs` (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con `learning_rate: 5e-06`, `batch_size: 4`, acumulacion de gradientes de 4 pasos, scheduler coseno con `warmup_ratio: 0.03` y `max_length: 3072`. El truncado usa `keep_end` y se entrena sobre las entradas (`train_on_inputs: True`). No se documentan datos de RLHF adicionales ni innovaciones tecnicas mas alla de la combinacion de perdidas DPO y SFT.

## Capacidades

- Generacion de texto y razonamiento matematico basico orientado a problemas de tipo GSM8K en javanes.
- Razonamiento aritmetico de varios pasos (capacidad heredada del modelo base Qwen3.5-2B).
- Generacion de texto conversacional, segun los tags del modelo (`conversational`).
- Soporte multilingue limitado al modelo base; la ficha declara unicamente javanes como idioma de entrenamiento.
- Capacidad de ajuste por preferencias (preference tuning) documentada como parte del estudio.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de pensamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion en preference tuning para idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 22, hiperparametros documentados) para evaluar el impacto de DiscOpop frente a DPO puro o SFT en javanes.
- Evaluacion de regresion multilingue: permite medir cuanto degrada el ajuste en un idioma de bajos recursos el rendimiento del modelo base en ingles (en este caso, -1,14 puntos), util para disenar estrategias de ajuste que preserven capacidades previas.
- Generacion de respuestas matematicas en javanes para prototipos educativos: el modelo puede producir soluciones paso a paso a problemas aritmeticos de nivel escolar, aunque con exactitud limitada (23,81% en el split de evaluacion).
- Base para experimentos de destilacion o ampliacion de datasets: los 325 pares de preferencia de `gsm8k-jv-rft-pairs` y el checkpoint resultante pueden servir como semilla para generar mas datos sinteticos en javanes.
- Analisis de sesgo y calidad en modelos pequeños: al ser un modelo de 2B con licencia MIT, es adecuado para estudiar como el ajuste por preferencias afecta a la coherencia y correccion en idiomas de bajos recursos.
- Reproduccion de experimentos academicos: la linea de linaje documentada (configs, pins de datasets, exports de evaluacion y ledger de experimentos) facilita replicar el pipeline completo en entornos de investigacion.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale` (primario), temperatura de decodificacion 0.0 y maximo de 2048 tokens. Intervalos de confianza Wilson al 95%. La referencia base es el modelo base fijado evaluado en el mismo split; delta es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7794 [0,756; 0,801] | 1319 | 0,7908 | -1,14 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DiscOpop nativo | 0,2381 [0,216; 0,262] | 1319 | 0,2350 | +0,30 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es Qwen/Qwen3.5-2B y el repositorio ocupa 3,9 GB en safetensors; el recuento de parametros no esta verificado, por lo que no se infiere el tamano exacto de pesos ni la VRAM necesaria.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; depende del tamano real de pesos del modelo base y de la cuantizacion aplicada.
- Opciones de despliegue: compatible con transformers (`library_name: transformers`) y con endpoints compatibles (`endpoints_compatible` en los tags). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia cualitativa, el unico punto de comparacion documentado es el propio modelo base Qwen/Qwen3.5-2B, frente al cual el checkpoint mejora +0,30 puntos en javanes y empeora -1,14 puntos en ingles. No se conocen otros checkpoints de la misma serie (`s01c_language_medium`) con resultados publicados en esta ficha.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance completo.
- Exactitud baja en javanes: 23,81% en el split de evaluacion, insuficiente para uso en produccion sin supervision humana.
- Regresion en ingles: -1,14 puntos de exactitud respecto al modelo base, lo que indica un compromiso entre idiomas.
- Dataset de entrenamiento muy pequeno: 325 filas, lo que limita la generalizacion y aumenta el riesgo de sobreajuste.
- Riesgo de alucinacion: inherente a los modelos de 2B en tareas aritmeticas de varios pasos; no se documentan mitigaciones.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener condiciones propias que deben verificarse antes de su uso en produccion.
- Cobertura idiomatica limitada: solo se declara javanes (`jv`) como idioma de entrenamiento; el comportamiento en otros idiomas no esta evaluado.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv

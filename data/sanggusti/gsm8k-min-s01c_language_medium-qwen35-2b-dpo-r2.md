# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r2` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de ajuste por preferencias en lenguas de bajos recursos, en concreto para el idioma min (minangkabau), con el objetivo de mejorar el razonamiento aritmetico de tipo GSM8K en ese idioma sin degradar el rendimiento en ingles.

El modelo se entrena sobre un conjunto de 329 pares de preferencia del dataset `sanggusti/gsm8k-min-rft-pairs` mediante LoRA (r=16, alpha=32, todos los modulos lineales) durante 3 epocas con una longitud maxima de 3072 tokens. Es un artefacto de investigacion orientado a medir el efecto del DPO en tareas de matematicas escolares en un idioma de bajos recursos, y no un modelo generalista de produccion.

Su relevancia radica en que documenta de forma reproducible (pines de revision de datasets, hiperparametros completos y evaluacion con intervalos de Wilson) una mejora de +3,18 puntos de exactitud en min y +1,52 puntos en ingles frente al modelo base, lo que permite evaluar si el ajuste por preferencias introduce regresion en el idioma de alto recurso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (modelo base Qwen/Qwen3.5-2B) |
| Parametros totales | No disponible de forma verificada (el recuento no esta verificado; el nombre del base sugiere 2B, no confirmado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Min (minangkabau); evaluado tambien en ingles |
| Licencia | MIT (segun la model card; el campo de licencia de Hugging Face no estaba disponible) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen 3.5 con arquitectura transformer de tipo `qwen3_5_text`. Sobre el se aplica un ajuste LoRA con rango 16, alpha 32, dropout 0,05 y modulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El entrenamiento emplea DPO con perdida sigmoide (`beta=0.1`), 3 epocas, tasa de aprendizaje 5e-06 con scheduler coseno, warmup del 3 %, acumulacion de gradiente de 4 pasos, batch efectivo de 4 y `max_grad_norm` de 1,0. Se trunca por el final (`keep_end`) y se entrena sobre las entradas (`train_on_inputs=True`).

Los datos provienen de `sanggusti/gsm8k-min-rft-pairs` (revision fijada `1294e188...`), con 329 filas y una cobertura de 0,329. La evaluacion usa el scorer `numeric_match_locale` con temperatura 0,0 y un maximo de 2048 tokens generados, con intervalos de confianza de Wilson al 95 %. El estudio forma parte de una serie configurada como `s01c_language_medium` con semilla 22.

## Capacidades

- Generacion de texto y razonamiento aritmetico de tipo GSM8K (problemas matematicos escolares de varios pasos).
- Resolucion de problemas matematicos en min (minangkabau) y en ingles.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en el idioma de bajos recursos.
- Capacidad multilingue limitada a los idiomas evaluados (min e ingles); no se documentan otros.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta el uso de etiquetas think en la model card.

## Casos de uso

- Investigacion sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible frente al base Qwen/Qwen3.5-2B para medir el efecto del DPO sigmoide en min, con pines de revision y semilla documentados.
- Evaluacion de regresion multilingue: permite comprobar si el ajuste en min degrada el rendimiento en ingles, con una medicion concreta de +1,52 puntos en la particion de evaluacion en ingles.
- Generacion de soluciones a problemas aritmeticos escolares en min: el modelo puede producir cadenas de razonamiento y respuesta final para problemas tipo GSM8K, evaluables con `numeric_match_locale`.
- Base para experimentos de destilacion o RFT: al derivar de pares de preferencia generados por rejection fine-tuning, puede usarse como punto de partida para nuevas rondas de DPO o para estudiar el efecto de la cobertura del dataset (0,329).
- Analisis de hiperparametros de LoRA en modelos pequenos: la configuracion completa (r=16, alpha=32, todos los modulos lineales, 3 epocas) permite reproducir y variar el ajuste en un entorno de investigacion.
- Docencia y formacion en tecnicas de alineacion: el checkpoint ilustra un flujo completo de DPO con evaluacion estadistica (intervalos de Wilson) sobre un modelo de ~2B, adecuado para practicas de laboratorio.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8059 [0,784; 0,826] | 1319 | 0,7908 | +1,52 |
| min | Checkpoint DPO-sigmoide nativo | 0,3093 [0,285; 0,335] | 1319 | 0,2775 | +3,18 |

Los intervalos son de Wilson al 95 %. El scorer empleado es `numeric_match_locale` con temperatura 0,0 y 2048 tokens maximos. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros no esta confirmado y no se debe inferir tamano de pesos ni VRAM a partir de el. El repositorio ocupa 3,9 GB en safetensors.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; depende del tamano real del base Qwen/Qwen3.5-2B y de la cuantizacion elegida, datos no confirmados.
- Opciones de despliegue: el modelo declara `library_name: transformers`, por lo que la via documentada es transformers. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gsm8k-min DPO r2) | No verificado | No disponible (entrenamiento 3072) | en 0,8059; min 0,3093 | MIT | Hugging Face, 64 descargas |
| Qwen/Qwen3.5-2B (base) | No verificado | No disponible | en 0,7908; min 0,2775 | No disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos solidos es frente al modelo base, que es la referencia fijada en la evaluacion del propio autor. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no esta pensado para produccion.
- Exactitud baja en min: 0,3093 sobre 1319 ejemplos, con un intervalo de Wilson de [0,285; 0,335], lo que indica un rendimiento limitado en el idioma objetivo.
- Cobertura de datos reducida: el dataset de entrenamiento tiene 329 filas y una cobertura de 0,329, lo que restringe la generalizacion.
- Riesgo de alucinacion en razonamiento aritmetico: al tratarse de un modelo de ~2B ajustado con pocos datos, pueden aparecer cadenas de razonamiento incorrectas con respuesta final plausible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: la model card indica MIT, pero el campo de licencia de Hugging Face no estaba disponible; conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B antes de uso comercial.
- Idiomas: solo se documentan min e ingles; no hay garantia de comportamiento en otros idiomas.
- Parametros no verificados: el recuento de parametros no esta verificado y no debe usarse para estimar VRAM o requisitos de despliegue.
- Sin soporte documentado de tool calling, agentes ni modos de razonamiento explicito.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en min: https://huggingface.co/datasets/sanggusti/gsm8k-min

# yoshitomo-matsubara/t5_base_from_t5_xl-xsum-offpd

## Resumen

`t5_base_from_t5_xl-xsum-offpd` es un modelo T5-base (encoder-decoder, 247.577.856 parámetros) especializado en resumen abstractivo de noticias en inglés sobre el conjunto de datos XSum. Lo desarrolla Yoshitomo Matsubara como material de reproducción de los experimentos de *Generalized Knowledge Distillation* (GKD) de Agarwal et al. (ICLR 2024), usando la librería torchdistill. El modelo no se entrena desde cero: parte del estudiante ya ajustado `yoshitomo-matsubara/t5_base-xsum` y se destila a partir de un profesor T5-XL de aproximadamente 3.000 millones de parámetros, también ajustado en XSum y congelado en bf16.

La particularidad técnica es que la destilación es *off-policy* (el paper la denomina *Supervised KD*): el estudiante se puntúa sobre las **summaries de referencia** del corpus, no sobre sus propias generaciones. La pérdida es la divergencia KL directa KL(p_profesor ‖ p_estudiante) token a token, sin término de entropía cruzada supervisada. Esto lo convierte en la línea base contra la que se comparan las variantes *on-policy* del mismo autor (`...-onpd` con KL directa y `...-onpd_reverse_kl` con KL inversa).

Es relevante ahora porque permite evaluar de forma aislada el efecto de la política de destilación sobre un mismo profesor y un mismo conjunto de datos, con un coste de inferencia de un modelo de 250 millones de parámetros. La licencia Apache 2.0 y el formato safetensors en float32 lo hacen directamente desplegable en entornos de producción con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 v1.1 encoder-decoder (derivado de google/t5-base-lm-adapt) |
| Parametros totales | 247.577.856 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrada en entrenamiento; el tokenizer declara model_max_length = 512, por lo que hay que pasar max_length explícito |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; la model card recomienda bf16 o fp32 y advierte de desbordamiento en fp16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, float32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder T5 v1.1 de 250 millones de parámetros, inicializado desde el estudiante `yoshitomo-matsubara/t5_base-xsum`, que a su vez provenía de `google/t5-base-lm-adapt` tras un ajuste supervisado en XSum. El profesor es `yoshitomo-matsubara/t5_xl-xsum` (T5-XL, ~3B parámetros), congelado y en bf16 durante toda la destilación.

El entrenamiento usa los datos de `EdinburghNLP/xsum`: el 99% inicial del split `train` (204.045 ejemplos en total) para destilar, el 1% restante como split de monitorización (perplejidad sobre summaries de referencia, solo seguimiento) y los splits `validation` y `test` para reportar ROUGE. Las entradas se truncan a 1.024 tokens y las summaries a 64 tokens, con el prefijo `summarize: ` en la entrada. La pérdida es `OffPolicyKDLoss` con divergencia KL directa y temperatura del profesor 1, peso 1.0 y sin término de entropía cruzada. Se ejecutan 40.000 pasos de optimizador (7 épocas) y se conserva el último checkpoint (`ckpt_selection: 'last'`), ya que el paper no selecciona checkpoint. El dropout de destilación guardado en `config.json` es 0.0; para un reajuste posterior conviene restaurarlo a 0.1.

## Capacidades

- Generación de resumen abstractivo de noticias en inglés a partir de documentos largos (hasta 1.024 tokens de entrada).
- Generación de texto condicionada por tarea mediante prefijos tipo `summarize: `, herencia del preentrenamiento T5.
- Decodificación greedy o por beams configurable en `generate` (la evaluación oficial usa greedy con `num_beams=1` y `max_new_tokens=64`).
- Procesamiento por lotes con `padding=True`; al ser encoder-decoder no requiere left padding.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés: no se ha entrenado ni evaluado en otros idiomas.

## Casos de uso

- Resumen automático de noticias en inglés: el modelo recibe el cuerpo completo de un artículo (hasta 1.024 tokens) con el prefijo `summarize: ` y devuelve una summary de hasta 64 tokens, que es exactamente el régimen con el que se entrenó y evaluó en XSum.
- Generación de titulares y entradillas: al estar ajustado sobre summaries de referencia de la BBC, produce frases cortas y densas en información, adecuadas como base para titulares periodísticos.
- Preprocesado en pipelines de monitorización de medios: se puede aplicar por lotes (`padding=True`) sobre feeds de noticias para condensar cada artículo antes de indexarlo o clasificarlo, con un coste de cómputo bajo (250M parámetros).
- Destilación de un modelo mayor en producción: sirve como estudiante de referencia para reproducir o comparar técnicas de knowledge distillation con torchdistill, ya que el autor publica las variantes on-policy con el mismo profesor y datos.
- Evaluación académica de métodos de KD: al ser la línea base *Supervised KD* del paper GKD, permite medir la ganancia de las variantes on-policy sobre un mismo estudiante y profesor sin cambiar nada más.
- Servicio de resumen bajo demanda en CPU o GPU modesta: con 247M parámetros en bf16 o fp32 cabe en hardware de gama media y se puede servir con transformers o Text Generation Inference, dado que el repo declara compatibilidad con endpoints.
- Generación de resúmenes para datasets de evaluación: útil para construir referencias sintéticas o comparar contra summaries humanas en experimentos de summarization.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Split | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|
| XSum test | 42,22 | 18,98 | 34,32 |
| XSum validation | 42,31 | 19,06 | 34,36 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con las variantes on-policy del mismo autor.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, los 247,6M de parámetros ocupan aproximadamente 1 GB de pesos; en bf16, unos 0,5 GB. Con activaciones y overhead de runtime, un presupuesto de 2-4 GB de VRAM es suficiente para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 4090, A100 o H100 quedan sobredimensionadas para este modelo y solo se justifican para lotes grandes o alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (con `AutoModelForSeq2SeqLM`), Text Generation Inference (el repo declara `endpoints_compatible` y `text-generation-inference`), y servidores compatibles con la API de Hugging Face. No se documenta soporte GGUF ni llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponible. La model card solo especifica decodificación greedy de hasta 64 tokens nuevos y advierte de usar bf16 o fp32 porque T5 desborda en fp16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ROUGE en XSum | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t5_base_from_t5_xl-xsum-offpd | 247,6M | 1.024 tokens de entrada | R-1 42,22 / R-2 18,98 / R-L 34,32 (test) | Apache 2.0 | Hugging Face |
| t5_base_from_t5_xl-xsum-onpd | no disponible | no disponible | no disponible en la información | Apache 2.0 (según repo del autor) | Hugging Face |
| t5_base_from_t5_xl-xsum-onpd_reverse_kl | no disponible | no disponible | no disponible en la información | Apache 2.0 (según repo del autor) | Hugging Face |
| yoshitomo-matsubara/t5_base-xsum (estudiante base) | ~250M | no disponible | no disponible en la información | Apache 2.0 | Hugging Face |
| yoshitomo-matsubara/t5_xl-xsum (profesor) | ~3B | no disponible | no disponible en la información | Apache 2.0 | Hugging Face |

Las variantes on-policy comparten profesor, datos y arquitectura, por lo que son la comparación natural para aislar el efecto de la política de destilación. No se dispone de cifras de ROUGE de esas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: al entrenarse exclusivamente con noticias de la BBC (XSum), hereda los sesgos editoriales, geográficos y temáticos de esa fuente; no se documenta ninguna mitigación.
- Riesgo de alucinación: es un modelo abstractivo entrenado solo con pérdida de destilación sobre summaries de referencia, sin término de entropía cruzada supervisada; puede generar contenido no presente en el documento original.
- Limitación de idioma: solo inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Limitación de contexto: la entrada se trunca a 1.024 tokens en entrenamiento, pero el tokenizer declara `model_max_length = 512`, así que hay que pasar `max_length=1024` explícitamente o se truncará antes de lo previsto.
- Longitud de salida: el `generation_config.json` no fija longitud, por lo que `generate` se detiene en el valor por defecto de 20 tokens si no se pasa `max_new_tokens=64`.
- Precisión: T5 desborda en fp16; usar bf16 o fp32.
- Reajuste: el `config.json` guarda `dropout_rate` 0.0; si se reajusta el modelo conviene restaurarlo a 0.1.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y el profesor también deben cumplir sus propias licencias (ambos Apache 2.0 según la información disponible).
- Madurez: 0 descargas y 0 likes en el momento de la consulta, y benchmarks marcados como no verificados; tratarlo como artefacto de reproducción académica más que como modelo de producción validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-offpd
- Estudiante base: https://huggingface.co/yoshitomo-matsubara/t5_base-xsum
- Profesor T5-XL: https://huggingface.co/yoshitomo-matsubara/t5_xl-xsum
- Variante on-policy (KL directa): https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd
- Variante on-policy (KL inversa): https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd_reverse_kl
- Modelo original T5: https://huggingface.co/google/t5-base-lm-adapt
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Paper GKD (Agarwal et al., ICLR 2024): https://arxiv.org/abs/2306.13649
- Librería torchdistill: https://github.com/yoshitomo-matsubara/torchdistill

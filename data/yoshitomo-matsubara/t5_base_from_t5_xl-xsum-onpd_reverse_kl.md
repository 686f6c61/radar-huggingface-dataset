# yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd_reverse_kl

## Resumen

`t5_base_from_t5_xl-xsum-onpd_reverse_kl` es un modelo T5-base (encoder-decoder, 247,6 millones de parámetros) especializado en resumen abstractivo de noticias en inglés sobre el corpus XSum. Lo desarrolla yoshitomo-matsubara y forma parte de una familia de estudiantes destilados a partir de un profesor T5-XL (~3B parámetros) ya ajustado en XSum. El modelo no se entrena con supervisión directa sobre resúmenes de referencia, sino mediante destilación on-policy con divergencia KL inversa, siguiendo el método GKD (Generalized Knowledge Distillation) de Agarwal et al. (ICLR 2024).

Su relevancia es metodológica: reproduce de forma aislada una de las variantes del experimento de GKD sobre XSum, permitiendo comparar directamente destilación on-policy con KL inversa frente a las variantes off-policy (destilación supervisada clásica) y on-policy con KL directa, publicadas por el mismo autor como modelos hermanos. El estudiante parte del checkpoint `t5_base-xsum` ya ajustado y aprende a partir de sus propias secuencias generadas, lo que ataca el desajuste entre entrenamiento e inferencia (exposure bias).

El resultado es un modelo compacto, con licencia Apache 2.0, entrenado únicamente en inglés, con entradas de hasta 1.024 tokens y resúmenes de hasta 64 tokens, pensado para despliegues de resumen de noticias con requisitos de latencia y coste bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 v1.1 encoder-decoder (transformer), inicializado desde `google/t5-base-lm-adapt` |
| Parametros totales | 247.577.856 (~250M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrada de hasta 1.024 tokens en entrenamiento; `model_max_length` del tokenizador fijado en 512; salida de hasta 64 tokens nuevos |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; la model card recomienda bf16 o fp32 y advierte de desbordamiento en fp16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (float32), compatible con `transformers` |

## Arquitectura y entrenamiento

La arquitectura es un T5 v1.1 estándar encoder-decoder de 250M parámetros, heredado de `google/t5-base-lm-adapt`. El estudiante se inicializa desde `yoshitomo-matsubara/t5_base-xsum`, un T5-base ya ajustado de forma supervisada en XSum, y el profesor es `yoshitomo-matsubara/t5_xl-xsum` (T5-XL, ~3B parámetros, también ajustado en XSum), congelado y en bf16. La destilación emplea GKD on-policy con fracción de datos del estudiante λ = 1 y divergencia KL inversa, sin término de entropía cruzada (la pérdida de tarea). Antes de cada pasada hacia delante, el estudiante muestrea su propio resumen para cada documento de entrenamiento (temperatura 1, sin top-k ni top-p, hasta 64 tokens nuevos); después ambos modelos puntúan esa muestra y, en cada token muestreado, la pérdida es KL(p_estudiante ‖ p_profesor) entre las distribuciones del siguiente token, con temperatura 1 en el profesor.

Los datos provienen de `EdinburghNLP/xsum`: se usa `train[:99%]` (204.045 ejemplos en total en el split) para la destilación, únicamente los documentos, ya que el estudiante genera los resúmenes; `train[99%:]` actúa como split de monitorización de perplejidad sobre resúmenes de referencia; y `validation` y `test` se reservan para reportar ROUGE. Los splits coinciden con los del ajuste fino del estudiante y del profesor, de modo que no hay solapamiento entre entrenamiento y evaluación en ninguna etapa. El paper reporta sobre validación y no selecciona checkpoint, por lo que este run conserva el último (`ckpt_selection: 'last'`). El entrenamiento no fijó una `revision` del dataset. El `config.json` guarda el dropout de destilación a 0.0 (`dropout_rate`), irrelevante en inferencia pero que conviene restaurar a 0.1 si se reajusta el modelo.

## Capacidades

- Generación de resúmenes abstractivos de noticias en inglés a partir de documentos largos (hasta 1.024 tokens de entrada).
- Formato de entrada obligatorio con el prefijo `summarize: ` seguido del documento.
- Decodificación greedy recomendada (hasta 64 tokens nuevos); también admite beam search y muestreo, aunque la evaluación se hizo con greedy.
- Procesamiento por lotes con `padding=True`; al ser encoder-decoder no requiere left padding.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Sin capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).
- Multilingüismo limitado al inglés; no se declaran capacidades en otros idiomas.

## Casos de uso

- Resumen automático de noticias en redacciones digitales: el modelo condensa artículos completos (hasta 1.024 tokens) en titulares o entradillas de hasta 64 tokens, con un coste de inferencia muy bajo gracias a sus 250M de parámetros.
- Generación de resúmenes para agregadores de noticias: permite procesar lotes grandes de artículos por segundo en una sola GPU, produciendo sumarios de una o dos frases al estilo XSum.
- Preprocesado en pipelines de análisis documental: reducir documentos largos a resúmenes compactos antes de pasarlos a un modelo mayor de razonamiento o a un sistema de búsqueda semántica.
- Investigación en destilación de conocimiento: sirve como referencia reproducible de GKD on-policy con KL inversa para comparar con las variantes off-policy y forward KL del mismo autor.
- Evaluación comparativa de métodos de compresión: al compartir profesor, datos y splits con los modelos hermanos, permite aislar el efecto del criterio de destilación sobre ROUGE.
- Prototipado y docencia: modelo pequeño y con licencia permisiva que cabe en hardware modesto, útil para demostrar pipelines de resumen con `transformers` y `text-generation-inference`.
- Resumen de actas, informes o comunicados internos en inglés: cualquier texto informativo en inglés que requiera una síntesis breve y factual se puede procesar con el prefijo `summarize: `.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dataset | Split | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|---|
| XSum | test | 42.39 | 18.99 | 34.32 |
| XSum | validation | 42.33 | 18.93 | 34.24 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros); el modelo está especializado exclusivamente en resumen.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, aproximadamente 1 GB para los pesos (247,6M parámetros × 4 bytes) más el overhead de activaciones; en bf16, alrededor de 0,5 GB. El repositorio ocupa 1,0 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` (con `AutoModelForSeq2SeqLM`), `text-generation-inference` (el modelo declara `endpoints_compatible`), y servidores de inferencia compatibles con la librería. Para CPU o entornos sin GPU, es viable la conversión a GGUF y el uso con llama.cpp u Ollama, aunque el autor no publica pesos GGUF.
- Precisión: usar bf16 o fp32; T5 desborda en fp16.
- Latencia y throughput: no disponibles en la información proporcionada. Por tamaño, se espera un throughput alto en GPU modernas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ROUGE en XSum (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `t5_base_from_t5_xl-xsum-onpd_reverse_kl` (este) | 247,6M | 1.024 tokens de entrada, 64 de salida | R-1 42.39 / R-2 18.99 / R-L 34.32 | Apache 2.0 | Hugging Face |
| `t5_base_from_t5_xl-xsum-onpd` (on-policy, forward KL) | ~250M | misma configuración | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `t5_base_from_t5_xl-xsum-offpd` (destilación supervisada off-policy) | ~250M | misma configuración | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `yoshitomo-matsubara/t5_base-xsum` (estudiante base, ajuste supervisado) | ~250M | misma configuración | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `yoshitomo-matsubara/t5_xl-xsum` (profesor) | ~3B | misma configuración | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

Los modelos hermanos comparten profesor, datos y splits, por lo que la comparación aísla el efecto del método de destilación. No se dispone de los ROUGE de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza un comportamiento correcto en otros idiomas.
- Especializado en resumen de noticias al estilo XSum: los resúmenes son muy concisos (hasta 64 tokens) y pueden omitir matices o contexto relevante de documentos largos.
- Riesgo de alucinación: como todo modelo generativo abstractivo, puede introducir datos, cifras o entidades no presentes en el documento original; requiere verificación humana en contextos críticos.
- Ventana de entrada efectiva limitada a 1.024 tokens en entrenamiento, aunque el tokenizador declare 512 como `model_max_length`; hay que pasar `max_length=1024` explícitamente para aprovechar el contexto completo.
- El `generation_config.json` no fija longitud de generación: sin `max_new_tokens=64` la generación se detiene en el valor por defecto de la librería (20 tokens), lo que degrada la calidad del resumen.
- No usar fp16: T5 desborda en esa precisión; emplear bf16 o fp32.
- El `config.json` conserva `dropout_rate` a 0.0; si se reajusta el modelo, restaurar a 0.1 para evitar sobreajuste.
- El entrenamiento no fijó `revision` del dataset, por lo que la reproducibilidad exacta depende de la versión de `EdinburghNLP/xsum` utilizada.
- Los resultados ROUGE están declarados por el autor y marcados como no verificados; no se han validado de forma independiente.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de conservar avisos de licencia y atribución; no hay restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd_reverse_kl
- Modelo hermano on-policy con forward KL: https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd
- Modelo hermano con destilación supervisada off-policy: https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-offpd
- Estudiante base ajustado en XSum: https://huggingface.co/yoshitomo-matsubara/t5_base-xsum
- Profesor T5-XL ajustado en XSum: https://huggingface.co/yoshitomo-matsubara/t5_xl-xsum
- Modelo original de T5 v1.1: https://huggingface.co/google/t5-base-lm-adapt
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Paper de GKD (Agarwal et al., ICLR 2024): https://arxiv.org/abs/2306.13649
- Repositorio torchdistill: https://github.com/yoshitomo-matsubara/torchdistill

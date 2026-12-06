# yoshitomo-matsubara/t5_small_from_t5_xl-xsum-onpd_reverse_kl

## Resumen

t5_small_from_t5_xl-xsum-onpd_reverse_kl es un modelo T5-small (encoder-decoder, 76.961.152 parámetros) ajustado para resumen abstractivo en inglés sobre el corpus XSum. Lo desarrolla yoshitomo-matsubara y su interés no reside en la tarea final, sino en el método: es una reproducción de los experimentos de destilación on-policy de GKD (Agarwal et al., ICLR 2024) usando divergencia KL inversa, implementada con la librería torchdistill. El estudiante parte del modelo ya afinado t5_small-xsum y aprende de un profesor T5-XL (~3B parámetros) congelado en bf16.

La innovación metodológica es que el estudiante genera sus propios resúmenes antes de cada paso de entrenamiento y la pérdida se calcula sobre esas secuencias auto-generadas, no sobre las referencias humanas. Esto ataca el desajuste entre entrenamiento e inferencia (exposure bias): el alumno aprende de las correcciones del profesor sobre las secuencias que él mismo produce. Concretamente, la pérdida es KL(p_estudiante || p_profesor) token a token, sin término de entropía cruzada.

El modelo es relevante como artefacto de investigación reproducible: forma una terna controlada con las variantes off-policy (destilación supervisada) y on-policy con KL directa, todas con el mismo profesor, los mismos splits y la misma configuración, lo que permite aislar el efecto del método de destilación. Su licencia Apache 2.0 y su tamaño (0,3 GB de repositorio) lo hacen fácil de ejecutar y auditar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 v1.1 encoder-decoder (derivado de google/t5-small-lm-adapt) |
| Parametros totales | 76.961.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrada en entrenamiento; el tokenizer declara model_max_length = 512 |
| Tipos de cuantizacion | no disponible (pesos en float32; se recomienda bf16 o fp32, nunca fp16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, float32) |

## Arquitectura y entrenamiento

El modelo es un T5 v1.1 estándar de tipo encoder-decoder con 77M de parámetros, inicializado desde el estudiante ya afinado en XSum (yoshitomo-matsubara/t5_small-xsum). El profesor es un T5-XL de aproximadamente 3B de parámetros afinado en la misma tarea (yoshitomo-matsubara/t5_xl-xsum), congelado y en bf16 durante toda la destilación. El entrenamiento usa el 99% inicial del split `train` de EdinburghNLP/xsum (204.045 ejemplos en total), reservando el 1% final como split de monitorización de perplejidad y evaluando en validation y test, sin solapamiento con el entrenamiento en ninguna etapa.

El procedimiento es destilación on-policy con GKD y fracción de datos del estudiante λ = 1: antes de cada forward pass, el estudiante muestrea su propio resumen (temperatura 1, sin top-k ni top-p, hasta 64 tokens nuevos) y ambos modelos puntúan esa muestra. La pérdida es la divergencia KL inversa entre las distribuciones del siguiente token del estudiante y del profesor (temperatura 1 en el profesor), sin término de entropía cruzada. Las entradas se truncan a 1.024 tokens y los resúmenes a 64, con el prefijo `summarize: `. Se conserva el último checkpoint (`ckpt_selection: 'last'`), ya que el paper reporta sobre validation sin seleccionar checkpoint. El config guarda `dropout_rate` a 0.0 (dropout de destilación); es irrelevante en inferencia, pero conviene restaurarlo a 0.1 si se reafina el modelo.

## Capacidades

- Resumen abstractivo de documentos en inglés, con salida de hasta 64 tokens nuevos.
- Generación texto-a-texto genérica heredada de la arquitectura T5 (traducción, QA extractiva, clasificación como texto), aunque el ajuste está especializado en resumen.
- Manejo de entradas largas de hasta 1.024 tokens con truncación explícita.
- Inferencia por lotes con `padding=True`; al ser encoder-decoder no requiere left padding.
- No dispone de tool calling, function calling, modo thinking, visión, audio ni capacidades de agente.
- Multilingüismo: únicamente inglés; no se declara soporte para otras lenguas.

## Casos de uso

- Resumen de noticias en pipelines de medios: el modelo está entrenado específicamente sobre XSum, un corpus de artículos de la BBC, y produce titulares de una frase; encaja en un sistema que genere sumarios breves de teletipo antes de la revisión editorial.
- Destilación de modelos mayores en producción: sirve como referencia reproducible para validar una receta GKD con KL inversa antes de aplicarla a un dominio propio con un profesor de mayor tamaño.
- Investigación sobre exposure bias: al ser una reproducción controlada de GKD, permite comparar directamente contra las variantes off-policy y on-policy con KL directa del mismo autor con idéntico profesor y splits.
- Evaluación de técnicas de compresión: con 77M de parámetros y 0,3 GB de repositorio, es un banco de pruebas barato para medir la brecha entre un estudiante pequeño y un profesor de ~3B en una tarea concreta.
- Generación de resúmenes en entornos con recursos limitados: cabe en CPU y en GPU de gama baja, por lo que puede desplegarse en servicios de resumen de bajo coste donde un modelo grande sería inviable.
- Docencia y reproducción de experimentos: la terna de modelos del autor y el código de torchdistill permiten reproducir el experimento completo con hardware modesto.
- Etiquetado automático de resúmenes de referencia para construir datasets de destilación en dominios nuevos, usando este modelo como generador inicial.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre XSum y con decodificación greedy de hasta 64 tokens nuevos:

| Split | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|
| XSum test | 38,82 | 16,02 | 31,07 |
| XSum validation | 39,00 | 16,21 | 31,30 |

No se han publicado en la información disponible resultados comparativos con las variantes off-policy ni con el profesor en esta ficha; la model card remite a los modelos hermanos para esa comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (77M de parámetros, ~0,3 GB de pesos) y aproximadamente 0,15 GB en bf16; el cuello de botella real es la longitud de entrada (1.024 tokens) y el tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad, y también en CPU para volúmenes moderados.
- Cabe holgadamente en GPU de consumo, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), text-generation-inference (el tag endpoints_compatible está presente), y exportación a otros runtimes seq2seq; no se documenta soporte GGUF ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la inferencia en GPU es de milisegundos por documento, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ROUGE en XSum | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (on-policy GKD, KL inversa) | 77M | 1.024 entrada | R-1 38,82 / R-2 16,02 / R-L 31,07 (test) | Apache 2.0 | Hugging Face |
| t5_small_from_t5_xl-xsum-onpd (on-policy, KL directa) | 77M | 1.024 entrada | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| t5_small_from_t5_xl-xsum-offpd (destilación supervisada) | 77M | 1.024 entrada | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Profesor t5_xl-xsum | ~3B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

La comparación cuantitativa entre las tres variantes de estudiante no está publicada en la información disponible; la model card solo enlaza a los modelos hermanos.

## Limitaciones y advertencias

- Especialización estrecha: entrenado solo para resumen de noticias en inglés sobre XSum; su uso como modelo generativo general producirá resultados pobres.
- Riesgo de alucinación: como todo modelo abstractivo, puede introducir entidades o cifras no presentes en el documento fuente, especialmente con entradas fuera de distribución.
- Sesgos: el corpus XSum proviene de la BBC, por lo que hereda el sesgo editorial y temático de esa fuente; no se documentan evaluaciones de sesgo.
- Longitud: la salida está limitada a 64 tokens nuevos; resúmenes más largos requieren configuración manual y no están validados.
- Contexto: el tokenizer declara model_max_length = 512, menor que los 1.024 tokens usados en entrenamiento; hay que pasar `max_length=1024` explícitamente o se truncará antes de lo previsto.
- El `generation_config.json` no fija longitud: sin `max_new_tokens=64` la generación se corta en el valor por defecto de 20 tokens.
- Precisión: T5 desborda en fp16; usar bf16 o fp32.
- Reproducibilidad: el entrenamiento no fijó una revisión del dataset, y el autor conserva el último checkpoint en lugar de seleccionar por validation.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el profesor tienen sus propias condiciones que deben revisarse por separado.
- Métricas no verificadas: los ROUGE declarados no han sido validados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshitomo-matsubara/t5_small_from_t5_xl-xsum-onpd_reverse_kl
- Estudiante base (fine-tuning supervisado en XSum): https://huggingface.co/yoshitomo-matsubara/t5_small-xsum
- Profesor T5-XL afinado en XSum: https://huggingface.co/yoshitomo-matsubara/t5_xl-xsum
- Variante off-policy (destilación supervisada): https://huggingface.co/yoshitomo-matsubara/t5_small_from_t5_xl-xsum-offpd
- Variante on-policy con KL directa: https://huggingface.co/yoshitomo-matsubara/t5_small_from_t5_xl-xsum-onpd
- Paper de GKD (Agarwal et al., ICLR 2024): https://arxiv.org/abs/2306.13649
- Repositorio torchdistill: https://github.com/yoshitomo-matsubara/torchdistill
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Modelo base original de Google: https://huggingface.co/google/t5-small-lm-adapt

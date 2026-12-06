# yoshitomo-matsubara/t5_large_from_t5_xl-xsum-onpd_reverse_kl

## Resumen

`t5_large_from_t5_xl-xsum-onpd_reverse_kl` es un modelo T5-large (encoder-decoder, ~783 millones de parámetros) especializado en resumen abstractivo de noticias en inglés sobre el corpus XSum. Lo desarrolla yoshitomo-matsubara como reproducción de los experimentos de destilación on-policy del método GKD (Generalized Knowledge Distillation, Agarwal et al., ICLR 2024) implementados con la librería torchdistill. El modelo no se entrena desde cero: parte del estudiante ya ajustado `yoshitomo-matsubara/t5_large-xsum` y se destila a partir de un profesor T5-XL (~3B parámetros) también ajustado en XSum.

La innovación principal es la estrategia de destilación: en cada paso, el estudiante genera su propio resumen (on-policy, con fracción de datos del estudiante λ = 1) y la pérdida se calcula como divergencia KL inversa entre las distribuciones del estudiante y del profesor en cada token muestreado, sin término de entropía cruzada. Esto aborda el desajuste entre entrenamiento e inferencia que sufren los métodos de destilación supervisada clásicos.

Es relevante como referencia reproducible para investigadores que trabajan en destilación de conocimiento, compresión de modelos de resumen y análisis de objetivos de divergencia (forward vs. reverse KL). El modelo es de propósito específico: no es un modelo conversacional ni de propósito general, sino un componente de resumen entrenado exclusivamente para documentos en inglés con el formato `summarize: <documento>`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 v1.1 encoder-decoder (transformer) |
| Parametros totales | 783.150.080 (~783M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrada en entrenamiento; `model_max_length` del tokenizer = 512 (requiere ajuste explícito) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; la model card recomienda bf16 o fp32, advierte que fp16 desborda) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, float32) |

## Arquitectura y entrenamiento

El modelo es un T5 v1.1 encoder-decoder inicializado desde `google/t5-large-lm-adapt` y posteriormente ajustado de forma supervisada en XSum (ese checkpoint es `yoshitomo-matsubara/t5_large-xsum`, punto de partida del estudiante). El profesor es `yoshitomo-matsubara/t5_xl-xsum`, un T5-XL de ~3B parámetros congelado y en bf16. La destilación usa GKD on-policy con divergencia KL inversa y sin término de entropía cruzada, siguiendo el objetivo del paper de Agarwal et al. (ICLR 2024).

El procedimiento de entrenamiento es on-policy: antes de cada forward pass, el estudiante muestrea su propio resumen para cada documento (temperatura 1, sin top-k ni top-p, hasta 64 tokens nuevos). Después, ambos modelos puntúan esa muestra y, en cada token muestreado, la pérdida es KL(p_estudiante ‖ p_profesor) con temperatura 1 en el profesor. Los datos son `EdinburghNLP/xsum`: se usa `train[:99%]` para destilación (solo los documentos, ya que el estudiante genera los resúmenes), `train[99%:]` como split de monitorización (perplejidad sobre resúmenes de referencia, solo seguimiento) y `validation`/`test` para reportar ROUGE. Las longitudes de entrenamiento son de hasta 1.024 tokens de entrada y 64 tokens de resumen. Se conserva el último checkpoint (`ckpt_selection: 'last'`) porque el paper reporta validación y no selecciona checkpoint. El `config.json` guarda `dropout_rate` a 0.0 (propio de la destilación); para un reajuste posterior conviene devolverlo a 0.1.

## Capacidades

- Resumen abstractivo de documentos en inglés, con formato de entrada `summarize: <documento>`.
- Entrada de hasta 1.024 tokens (longitud usada en entrenamiento) y salida de hasta 64 tokens nuevos recomendada.
- Generación greedy (`do_sample=False`, `num_beams=1`) como configuración de referencia de la model card.
- Procesamiento por lotes con `padding=True`; T5 no necesita left padding porque enmascara las posiciones del encoder.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Multilingüe: no; solo inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Resumen automático de noticias en inglés: el modelo está entrenado específicamente sobre XSum, por lo que genera resúmenes de una o dos frases a partir de artículos periodísticos, que es exactamente la distribución de la tarea.
- Generación de titulares y entradillas: con salidas de hasta 64 tokens, encaja en la producción de sumarios cortos para portadas, boletines o agregadores de noticias en inglés.
- Destilación de un modelo mayor en producción: sirve como estudiante de referencia para comparar objetivos de destilación (KL inversa on-policy frente a supervisada o forward KL) en pipelines de compresión de modelos de resumen.
- Investigación en destilación de conocimiento: reproducible con torchdistill, permite replicar los experimentos de GKD sobre XSum y analizar el efecto del objetivo de divergencia con un profesor T5-XL congelado.
- Evaluación de robustez de resúmenes: al ser un modelo pequeño y determinista en modo greedy, es útil como baseline controlado para estudiar alucinación y fidelidad en resumen abstractivo.
- Preprocesado de corpus en pipelines de NLP: resumir grandes volúmenes de documentos en inglés antes de indexarlos o clasificarlos, con un coste de inferencia bajo (~783M parámetros).
- Fine-tuning posterior sobre dominios periodísticos concretos: la licencia Apache 2.0 y el formato estándar de transformers permiten reajustar el modelo (devolviendo `dropout_rate` a 0.1) sobre corpus propios en inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre XSum:

| Split | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|
| Test | 43.98 | 20.63 | 35.95 |
| Validation | 43.91 | 20.51 | 35.92 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), ni comparaciones numéricas con los modelos hermanos (`offpd`, `onpd`).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 3,1 GB solo de pesos (el repo ocupa 3,1 GB); en bf16, aproximadamente 1,6 GB de pesos más memoria de activaciones y caché. Con overhead de runtime, cabe holgadamente en GPUs de 8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; en centro de datos, A100, H100 o L4 sin problema, aunque el modelo está sobredimensionado para ellas.
- Cabe en GPU consumer: sí, en todas las de 8 GB o más; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (`AutoModelForSeq2SeqLM`), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` están presentes en el repo de Hugging Face), y servidores de inferencia compatibles con modelos seq2seq. No hay evidencia en la información disponible de soporte GGUF/llama.cpp ni de Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un encoder-decoder de 783M con salidas de 64 tokens y decodificación greedy, la latencia esperada es baja, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t5_large_from_t5_xl-xsum-onpd_reverse_kl | ~783M | 1.024 tokens de entrada en entrenamiento | Destilación GKD on-policy, KL inversa | Apache 2.0 | Hugging Face (transformers) |
| t5_large_from_t5_xl-xsum-onpd | ~783M (misma base) | 1.024 tokens de entrada en entrenamiento | Destilación GKD on-policy, KL directa | Apache 2.0 | Hugging Face |
| t5_large_from_t5_xl-xsum-offpd | ~783M (misma base) | 1.024 tokens de entrada en entrenamiento | Destilación supervisada (off-policy) | Apache 2.0 | Hugging Face |
| yoshitomo-matsubara/t5_large-xsum (estudiante base) | ~783M | 1.024 tokens de entrada en entrenamiento | Fine-tuning supervisado en XSum | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de resultados ROUGE de los modelos comparables, por lo que no es posible establecer una comparación numérica de rendimiento entre ellos.

## Limitaciones y advertencias

- Especialización estrecha: solo resumen abstractivo en inglés sobre la distribución de XSum (noticias); su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación: como todo modelo de resumen abstractivo, puede introducir información no presente en el documento fuente; no se han publicado evaluaciones de fidelidad.
- Longitud de contexto: el tokenizer tiene `model_max_length` de 512, inferior a los 1.024 tokens usados en entrenamiento; hay que pasar `max_length=1024` explícitamente o se truncará la entrada.
- Configuración de generación: el `generation_config.json` incluido no fija longitud, por lo que `generate` se detendría en los 20 tokens por defecto de la librería si no se pasa `max_new_tokens=64`.
- Precisión numérica: T5 desborda en fp16; usar bf16 o fp32.
- Idioma: no soporta castellano ni otros idiomas; solo inglés.
- Licencia: Apache 2.0, permite uso comercial, pero se recomienda revisar las condiciones del dataset XSum para usos derivados.
- Caveat de producción: `dropout_rate` guardado a 0.0; irrelevante para inferencia, pero debe restaurarse a 0.1 si se reajusta el modelo.
- No verificado: los resultados ROUGE están declarados por el autor y marcados como no verificados; no hay checkpoint seleccionado por validación (se usa el último).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoshitomo-matsubara/t5_large_from_t5_xl-xsum-onpd_reverse_kl
- Estudiante base (fine-tuning supervisado en XSum): https://huggingface.co/yoshitomo-matsubara/t5_large-xsum
- Profesor T5-XL en XSum: https://huggingface.co/yoshitomo-matsubara/t5_xl-xsum
- Variante off-policy (destilación supervisada): https://huggingface.co/yoshitomo-matsubara/t5_large_from_t5_xl-xsum-offpd
- Variante on-policy con KL directa: https://huggingface.co/yoshitomo-matsubara/t5_large_from_t5_xl-xsum-onpd
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Paper GKD (Agarwal et al., ICLR 2024): https://arxiv.org/abs/2306.13649
- Librería torchdistill: https://github.com/yoshitomo-matsubara/torchdistill
- Modelo base de arquitectura: https://huggingface.co/google/t5-large-lm-adapt

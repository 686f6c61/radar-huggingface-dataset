# walter-bd/Axonry-pr171-qwen3.5-0.8b-DiscoLoop

## Resumen

Axonry-pr171-qwen3.5-0.8b-DiscoLoop es un ajuste fino de 753,6 millones de parametros derivado de `Axonry/pr171-qwen3.5-0.8b` (revision `636ec8566ab6b02f11a1147f7cf2c3f09c5e5759`), publicado por el usuario `walter-bd` bajo licencia Apache-2.0. Implementa una variante de la tecnica DiscoLoop: un entrenamiento con bucles discretos de varios pasos (`Arm3_Idempotent`, con +1,2 millones de parametros entrenables sobre las capas de atencion completa) que en inferencia se despliega como una unica pasada de prefill (`k=1`).

El modelo esta orientado a generacion de texto y razonamiento conversacional, con un modo de pensamiento controlado mediante etiquetas think. Su interes practico radica en que demuestra como aplicar DiscoLoop a un modelo pequeno de la familia Qwen3.5 sin cambiar el coste de decodificacion: la LoRA se activa durante el prefill de `prefix + [R][W][ANS]` y se desactiva durante la decodificacion de las etiquetas think y de la respuesta (`--lora-prefill-only`).

La publicacion incluye una evaluacion completa sobre MMLU-Pro (12.032 preguntas, 40,98% de acierto), lo que convierte al modelo en un caso reproducible y verificable para investigar tecnicas de razonamiento multi-paso en modelos por debajo de los 1.000 millones de parametros. El repositorio ocupa 1,5 GB y tiene 97 descargas y 1 like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con DiscoLoop (`qwen3_5_discoloop`, `custom_code`), bucles discretos multi-paso en capas de atencion completa |
| Parametros totales | 753.597.248 (metadatos del Hub); +1,2 M entrenables sobre el modelo base |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | No disponible (el campo de idiomas del Hub aparece vacio) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de `Axonry/pr171-qwen3.5-0.8b` y aplica un entrenamiento DiscoLoop con bucles discretos de varios pasos sobre las capas de atencion completa (`Arm3_Idempotent`). Ese entrenamiento introduce +1,2 millones de parametros entrenables, que se materializan como una LoRA y se aplican solo en la fase de prefill de la secuencia `prefix + [R][W][ANS]`. En la decodificacion posterior de las etiquetas think y de la respuesta final la LoRA se desactiva (`--lora-prefill-only`), de modo que la generacion se ejecuta con el modelo base y se mantiene el coste por token de un 0,8B convencional.

La evaluacion se ha realizado con el esquema oficial de Qwen3.5 Thinking: `enable_thinking=True`, `temperature=0.6`, `top_p=0.95`, `top_k=20`, `presence_penalty=1.5` y `max_new_tokens=8192`, con reintentos selectivos multi-paso para las muestras truncadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en modo conversacional, con plantilla de chat aplicada mediante `apply_chat_template`.
- Razonamiento con modo de pensamiento (`enable_thinking=True`), delimitado por etiquetas think en la salida.
- Razonamiento paso a paso con cadenas de pensamiento largas: la evaluacion registra una media de 3.707,4 tokens generados por pregunta en MMLU-Pro.
- Resolucion de problemas de matematicas elementales y aplicadas (por ejemplo, la consulta de ejemplo del README es `What is 17 * 24?`).
- Cobertura tematica amplia verificada en evaluacion: biologia, quimica, fisica, matematicas, ciencias de la computacion, economia, derecho, historia, filosofia, psicologia, ingenieria y salud.
- Integracion nativa con `transformers` mediante `AutoModelForCausalLM` y `AutoTokenizer` con `trust_remote_code=True`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni multimodalidad.

## Casos de uso

- Evaluacion de tecnicas DiscoLoop en modelos pequenos: el modelo sirve como referencia reproducible para comparar el despliegue `k=1` de una sola pasada de prefill frente a variantes multi-paso, con una metrica publica de MMLU-Pro sobre 12.032 preguntas.
- Tutor de matematicas y ciencias basicas: con un modelo de 0,8B y modo de pensamiento activado, puede generar explicaciones paso a paso para ejercicios de aritmetica, algebra o quimica a nivel de secundaria, desplegable en un nodo domestico.
- Clasificacion y respuesta de opcion multiple: el formato de preguntas tipo MMLU-Pro (cuatro a diez opciones) se puede aprovechar para sistemas de evaluacion interna, cuestionarios academicos o filtros de calidad en datasets.
- Asistente conversacional de bajo coste: la arquitectura de 753 millones de parametros permite ejecutar un asistente de chat con ventana de contexto moderada en GPU de consumo, como servicio local para prototipos.
- Generacion de razonamiento sintetico para destilacion: las cadenas de pensamiento largas (mas de 3.700 tokens de media) pueden utilizarse como datos de entrenamiento para modelos mayores o para ajustar evaluadores automaticos.
- Investigacion sobre el efecto de LoRA condicionada al prefill: permite aislar el impacto de activar la LoRA unicamente durante `prefix + [R][W][ANS]` y desactivarla en decodificacion, como experimento controlado en papers de eficiencia.
- Banco de pruebas para pipelines de razonamiento con truncamiento: el registro de evaluacion expone tasas de finalizacion de etiquetas think (79,4%) y reintentos multi-paso, util para validar infraestructura de generacion con reintentos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MMLU-Pro (test completo de 12.032 preguntas, `max_new_tokens=8192`) | 40,98% |
| Pass-1 (`4096` tokens) | 32,21% |
| Tasa de finalizacion de etiquetas think | 79,4% |
| Muestras sin cerrar etiquetas think (limite de 8192) | 20,6% |
| Precision sobre muestras con etiquetas think completadas | 51,64% |
| Tokens generados de media | 3.707,4 |

Precision por categoria en MMLU-Pro:

| Categoria | Precision |
|---|---|
| biology | 64,57% |
| business | 45,50% |
| chemistry | 48,59% |
| computer science | 46,34% |
| economics | 48,70% |
| engineering | 19,81% |
| health | 34,35% |
| history | 26,51% |
| law | 19,62% |
| math | 52,78% |
| other | 33,55% |
| philosophy | 28,66% |
| physics | 47,50% |
| psychology | 48,25% |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU clasico) ni comparaciones frente a modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: los 753,6 millones de parametros en bfloat16 ocupan aproximadamente 1,5 GB de pesos en el repositorio; en la practica, una GPU con 2-4 GB de VRAM libre deberia cubrir el modelo en bfloat16 sumando buffers y cache de claves y valores.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16 o float16; la model card emplea `device_map="auto"`, por lo que puede repartirse entre varias unidades.
- Cabe en GPU de consumo: si, en tarjetas como la RTX 3050 de 6 GB, RTX 3060 de 12 GB, RTX 4060 de 8 GB o RTX 4090 de 24 GB con amplio margen. En GPU integrada o CPU la viabilidad depende de la cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: `transformers` es la via documentada, con `trust_remote_code=True` obligatorio por el codigo personalizado de la arquitectura. No se confirma soporte para vLLM, llama.cpp, Ollama, TGI ni Motores tipo TensorRT-LLM; al no haber formato GGUF publicado, llama.cpp y Ollama requeririan conversion y posible adaptacion del codigo DiscoLoop.
- Latencia y throughput estimados: no disponible. Como referencia indirecta, el modelo genera una media de 3.707,4 tokens por pregunta en MMLU-Pro con `max_new_tokens=8192`, lo que supone un coste de generacion elevado por consulta en razonamiento con modo de pensamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Rendimiento MMLU-Pro |
|---|---|---|---|---|---|
| Axonry-pr171-qwen3.5-0.8b-DiscoLoop | 753,6 M | No disponible | Apache-2.0 | transformers (`custom_code`) | 40,98% |
| `Axonry/pr171-qwen3.5-0.8b` (base) | No disponible | No disponible | Apache-2.0 | transformers | No disponible |
| Qwen3.5-0.8B (familia original, sin ajuste) | No disponible | No disponible | No disponible en la informacion | transformers | No disponible |

No se dispone en la informacion proporcionada de metricas comparables de modelos de tamano equivalente (por ejemplo, Llama 3.2 1B, Gemma 3 1B o SmolLM2 360M) para construir una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible. El modelo hereda la distribucion de datos del base `Axonry/pr171-qwen3.5-0.8b`, sobre la que no hay informacion publica aqui.
- Riesgo de alucinacion: elevado en tareas de conocimiento avanzado. Las categorias peor puntuadas en MMLU-Pro son ingenieria (19,81%), derecho (19,62%), historia (26,51%) y filosofia (28,66%), con acuracion global del 40,98%.
- Riesgo de generacion truncada: el 20,6% de las muestras no cierra las etiquetas think dentro del limite de 8.192 tokens, lo que provoca respuestas incompletas o con el razonamiento sin finalizar.
- Sensibilidad a la configuracion de muestreo: la evaluacion solo es valida con los parametros oficiales de Qwen3.5 Thinking (`temperature=0.6`, `top_p=0.95`, `top_k=20`, `presence_penalty=1.5`). Otras configuraciones pueden degradar el rendimiento de forma significativa.
- Limitaciones de contexto e idioma: no se publican la ventana de contexto ni la lista de idiomas soportados, por lo que no se puede garantizar calidad multilingue ni conversaciones largas.
- Requisito de codigo remoto: la arquitectura usa `custom_code`, lo que obliga a `trust_remote_code=True` y expone la ejecucion a codigo arbitrario del repositorio; debe auditarse antes de usarlo en produccion.
- Restriccion de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y los avisos correspondientes. No obstante, la licencia del modelo base debe verificarse de forma independiente (se anuncia como Apache-2.0).
- Caveat de produccion: la dependencia de una LoRA aplicada solo en prefill implica que el checkpoint no puede desplegarse en runtimes estandar que no reconozcan el codigo `qwen3_5_discoloop`; no hay, por ahora, formato GGUF ni soporte declarado en vLLM u Ollama.
- Trazabilidad: la evaluacion se ha realizado con reintentos selectivos multi-paso, por lo que el 40,98% no corresponde a una generacion puramente single-pass; el resultado comparativo en pass-1 es 32,21%.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/walter-bd/Axonry-pr171-qwen3.5-0.8b-DiscoLoop
- Modelo base: https://huggingface.co/Axonry/pr171-qwen3.5-0.8b
- Revision del modelo base: 636ec8566ab6b02f11a1147f7cf2c3f09c5e5759
- Registro de evaluacion (ruta en el repositorio): `.eval_results/mmlu_pro.yaml`
- Dataset de evaluacion: `TIGER-Lab/MMLU-Pro` (revision `b189ec765aa7ed75c8acfea42df31fdae71f97be`)

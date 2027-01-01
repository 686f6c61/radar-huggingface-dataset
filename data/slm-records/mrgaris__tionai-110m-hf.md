# SLM-Records/MrGaris__TionAI-110M-hf

## Resumen

TionAI-110M-hf es un modelo de lenguaje pequeno (SLM) de arquitectura GPT-2 con aproximadamente 110 millones de parametros, entrenado desde cero sobre textos en ucraniano procedentes de FineWeb-2 (subconjunto `ukr_Cyrl`). Lo publica el usuario SLM-Records en Hugging Face bajo el identificador `MrGaris/TionAI-110M-hf` y esta pensado como modelo base de continuacion de texto, no como asistente conversacional.

El modelo se entrena durante unos 35.000 pasos, lo que equivale a aproximadamente 2.300 millones de tokens, y alcanza una perdida final de entrenamiento (`train loss`) de alrededor de 3,07. Su relevancia radica en ser un ejercicio de entrenamiento desde cero para un idioma con menos recursos que el ingles, distribuido en formato `safetensors` y compatible con la libreria `transformers` y con text-generation-inference.

Segun su propia model card, no es un chatbot: inventa hechos y no sabe responder preguntas. Esta orientado a tareas de generacion y continuacion de texto en ucraniano, con una ventana de contexto de 1.024 tokens empleada en la evaluacion. No se indica licencia ni composicion detallada del dataset en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (decoder-only) |
| Parametros totales | 110.418.432 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (contexto usado en la evaluacion; no se especifica el maximo arquitectonico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tokenizador | propio del modelo (segun la model card) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

TionAI-110M-hf utiliza una arquitectura transformer de tipo GPT-2 (solo decodificador) con unos 110,4 millones de parametros. El modelo se ha entrenado desde cero sobre textos en ucraniano extraidos de FineWeb-2, en concreto el subconjunto `ukr_Cyrl`, durante aproximadamente 35.000 pasos y unos 2.300 millones de tokens. La perdida final de entrenamiento reportada es de aproximadamente 3,07.

Emplea un tokenizador propio, lo que implica que las comparaciones de perplexity con otros modelos no son directamente equivalentes; por ese motivo la model card recomienda usar bits por caracter como metrica de comparacion. No se documenta en la informacion disponible si hubo fases de ajuste fino supervisado, RLHF o DPO, ni detalles sobre composicion exacta del dataset o hiperparametros de entrenamiento.

## Capacidades

- Generacion y continuacion de texto en ucraniano.
- Modelo base de lenguaje: predice el siguiente token a partir de un prefijo, sin instrucciones de chat ni plantilla conversacional.
- Capacidad limitada de modelado del idioma ucraniano gracias al entrenamiento especifico en `ukr_Cyrl`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del ucraniano.
- No se documentan capacidades de vision, audio, modo de razonamiento ni etiquetas think.

## Casos de uso

- Continuacion de texto en ucraniano: dado un prefijo en ucraniano, el modelo genera una continuacion coherente a nivel de estilo y morfosintaxis, util para prototipos de escritura asistida.
- Generacion de datos sinteticos en ucraniano: puede emplearse para producir texto de relleno o aumentar corpus en tareas de preprocesamiento, siempre con revision humana por el riesgo de alucinacion.
- Experimentos academicos de entrenamiento desde cero: sirve como referencia reproducible para comparar tecnicas de tokenizacion o curricula de entrenamiento en un idioma con menos recursos.
- Base para ajuste fino posterior: al ser un modelo base de ~110M, puede ajustarse con instrucciones o con datos de dominio en GPUs de consumo, aprovechando su tamano reducido.
- Evaluacion de tecnicas de cuantizacion y despliegue: su tamano (0,2 GB en safetensors) permite probar pipelines de inferencia (transformers, text-generation-inference) en entornos con recursos limitados.
- Filtrado o puntuacion de texto por perplejidad: puede usarse como modelo de lenguaje para calcular la perplejidad de fragmentos en ucraniano y descartar textos anomalos en un corpus.

## Benchmarks y rendimiento

Los datos siguientes proceden del `model-index` declarado por el autor (no verificados por un tercero). Se midieron sobre 200 articulos aleatorios de Wikipedia en ucraniano (`wikimedia/wikipedia`, configuracion `20231101.uk`, split `train`) con un contexto de 1.024 tokens.

| Metrica | Valor |
|---|---|
| Perplexity (por token) | 31,17 |
| Bits per char | 1,449 |
| Train loss final | ~3,07 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparaciones numericas con otros modelos. La model card advierte que, al usar tokenizador propio, la comparacion justa con otros modelos debe hacerse mediante bits per char.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 0,45 GB de pesos, mas memoria para activaciones y cache KV; cabe holgadamente en cualquier GPU moderna.
- En fp16/bf16: aproximadamente 0,22 GB de pesos, con margen amplio para contexto de 1.024 tokens.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100, T4, etc. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual, e incluso en GPUs integradas con suficientes recursos de memoria.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en general cualquier runtime compatible con GPT-2 y safetensors. No se documenta soporte explicito de GGUF, llama.cpp, Ollama ni TGI especifico mas alla de los tags.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TionAI-110M-hf | ~110M | 1.024 tokens (evaluacion) | Ucraniano | no disponible | Hugging Face |
| GPT-2 (original) | 124M | 1.024 tokens | Ingles | MIT (segun publicacion original) | Hugging Face |
| Modelos SLM en ucraniano equivalents | no disponible | no disponible | Ucraniano | no disponible | no disponible |

La informacion disponible no incluye resultados comparativos con otros modelos en ucraniano de tamano similar. La comparacion mas cercana por arquitectura y escala es GPT-2 (124M), pero no se han aportado metricas cruzadas en esta ficha.

## Limitaciones y advertencias

- Es un modelo base de continuacion de texto, no un asistente: no responde preguntas y no sigue instrucciones de chat.
- Riesgo alto de alucinacion: la propia model card indica que inventa hechos.
- Entrenado exclusivamente en ucraniano (`uk`); no se garantiza calidad en otros idiomas.
- La licencia no esta disponible, por lo que no se puede confirmar si se permite uso comercial ni bajo que condiciones.
- El tokenizador es propio, lo que dificulta la comparacion directa de perplexity con otros modelos.
- La ventana de contexto documentada en la evaluacion es de 1.024 tokens; no se especifica si el modelo soporta contextos mayores.
- No se documentan procesos de alineacion (RLHF, DPO) ni mitigaciones de sesgos; se recomienda revision humana en cualquier uso en produccion.
- No se han verificado de forma independiente las metricas declaradas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/MrGaris__TionAI-110M-hf
- Perfil del autor en Hugging Face: https://huggingface.co/MrGaris
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia (ucraniano, 20231101): https://huggingface.co/datasets/wikimedia/wikipedia

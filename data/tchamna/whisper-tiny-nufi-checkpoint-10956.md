# tchamna/whisper-tiny-nufi-checkpoint-10956

## Resumen

Whisper Tiny for Nufi es un ajuste fino del modelo de reconocimiento automático del habla (ASR) openai/whisper-tiny, especializado en la transcripción de nufi (también conocido como fe'efe'e o bamileke-fè'éfě'è), una lengua bantú hablada principalmente en la región occidental de Camerún. Lo desarrolla el usuario de Hugging Face tchamna y se distribuye bajo el pipeline automatic-speech-recognition con pesos en formato safetensors compatibles con la librería transformers.

El modelo parte de la arquitectura transformer encoder-decoder de Whisper Tiny, con 37.760.640 parámetros totales, y ha sido entrenado sobre 14.593 grabaciones cribadas que suman 9,69 horas de audio. Se seleccionó el checkpoint de la época 12 como mejor modelo de una ejecución de entrenamiento de diciembre de 2026, evaluado con conjuntos de validación frescos y heredados. Este checkpoint (10956) fue el modelo de producción hasta el 7 de diciembre de 2026, cuando lo sustituyó el checkpoint-376, y se conserva para comparación y rollback.

Su relevancia radica en que cubre una lengua de bajos recursos para la que existen muy pocos sistemas ASR publicados, y lo hace con un modelo de tamaño reducido (0,2 GB de repositorio) desplegable en hardware modesto. No obstante, las métricas publicadas muestran una tasa de error de palabra elevada (36-63 % según el conjunto de evaluación), lo que lo sitúa como una herramienta experimental o de apoyo más que como un transcriptor de producción de alta fiabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny de OpenAI) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper Tiny opera con ventanas de audio de 30 s; el dato no se explicita en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nufi (lengua objetivo); el resto no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-tiny |
| Tamano del repositorio | 0,2 GB |
| Pipeline | automatic-speech-recognition |
| Libreria | transformers |
| Compatibilidad | endpoints_compatible |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de openai/whisper-tiny, un transformer encoder-decoder con atención multitesta diseñado originalmente para ASR multilingüe. El encoder procesa espectrogramas mel de audio y el decoder genera tokens de texto de forma autorregresiva. La configuración de generación guardada incorpora el prompt de transcripción específico de nufi, lo que condiciona al decoder a producir texto en esa lengua.

El entrenamiento partió de los pesos preentrenados de Whisper Tiny y utilizó 14.593 grabaciones cribadas (9,69 horas) de audio en nufi. El checkpoint 10956 corresponde a la época 12 y se seleccionó mediante conjuntos de validación frescos y heredados. La model card no detalla la composición exacta del dataset, el número de tokens de texto, ni si se aplicaron técnicas de RLHF o DPO; tampoco menciona innovaciones como decodificación especulativa o atención lineal. El autor advierte que la calidad del reconocimiento varía según el hablante, la calidad de la grabación y la ortografía empleada.

## Capacidades

- Transcripción de voz a texto en nufi a partir de audio grabado o subido.
- Reconocimiento automático del habla con prompt de transcripción específico de la lengua.
- Ejecución mediante la librería transformers y compatibilidad con endpoints de inferencia.
- Modelo de tamaño reducido apto para despliegue en entornos con recursos limitados.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes, visión ni audio más allá de la transcripción ASR.
- Capacidades multilingües: no disponibles; el modelo está especializado en nufi.

## Casos de uso

- Transcripción de grabaciones de campo en nufi: investigadores y lingüistas pueden pasar audio recogido en comunidades de habla nufi por el modelo para obtener borradores de transcripción que luego se corrigen manualmente, aprovechando que el modelo está entrenado específicamente con grabaciones cribadas de esa lengua.
- Digitalización de archivos orales: archivos sonoros en nufi pueden convertirse en texto indexable para su catalogación, usando el modelo como primer paso de un flujo con revisión humana dada la tasa de error de palabra publicada.
- Apoyo a la documentación lingüística: el modelo sirve para generar alineaciones preliminares audio-texto que faciliten el trabajo de anotación, aunque requiere corrección posterior por su error de carácter del 12-26 %.
- Pruebas de concepto en aplicaciones de voz para nufi: desarrolladores que quieran validar una interfaz de dictado o búsqueda por voz en esta lengua pueden desplegar el modelo en hardware modesto (0,2 GB) y medir la utilidad real antes de invertir en un modelo mayor.
- Comparación y rollback de versiones: al conservarse como checkpoint anterior de producción, permite comparar su rendimiento frente al checkpoint-376 y revertir si este último empeora en un dominio concreto.
- Demostración educativa de ASR para lenguas de bajos recursos: sirve para ilustrar el flujo de ajuste fino de Whisper en una lengua con pocos datos, usando la demo pública Nufi ASR Space como punto de entrada.
- Evaluación de calidad de grabación: dado que el rendimiento varía con la calidad del audio, puede emplearse para cribar qué grabaciones de un corpus necesitan regrabarse antes de incorporarlas a un conjunto de entrenamiento.

## Benchmarks y rendimiento

Datos publicados en la model card del autor:

| Conjunto de evaluacion | Clips | Error de caracter | Error de palabra |
|---|---:|---:|---:|
| Frases frescas en nufi | 250 | 26,11 % | 63,00 % |
| Audio heredado | 546 | 13,38 % | 39,05 % |
| Validacion del colector anterior | 291 | 12,56 % | 36,36 % |

No se han publicado comparaciones con otros modelos ASR para nufi en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para un modelo de 37,7 M de parámetros; en la práctica cabe en cualquier GPU consumer con 2 GB o más, e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes o baja latencia, una RTX 3060 o superior es más que suficiente. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en CPU.
- Opciones de despliegue: transformers (librería nativa), endpoints de inferencia compatibles (el modelo está marcado como endpoints_compatible), y exportación a otros runtimes si se convierte desde safetensors; la model card no menciona soporte directo de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamaño del modelo se espera latencia baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR nufi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tchamna/whisper-tiny-nufi-checkpoint-10956 | 37,7 M | no disponible | WER 36-63 % (segun conjunto) | no disponible | Hugging Face |
| tchamna/whisper-tiny-nufi (checkpoint-376) | no disponible | no disponible | no disponible (sustituyo al 10956 en produccion) | no disponible | Hugging Face |
| openai/whisper-tiny | 37,7 M | ventanas de 30 s | no especializado en nufi | licencia de OpenAI (no verificada en esta ficha) | Hugging Face |

No se conocen otros modelos ASR públicos específicos para nufi en la informacion disponible.

## Limitaciones y advertencias

- Tasa de error de palabra elevada: 63,00 % en frases frescas y 36-39 % en audio heredado, lo que limita su uso sin revisión humana.
- El rendimiento depende del hablante, la calidad de la grabación y la ortografía empleada, según advierte el autor.
- Dataset de entrenamiento pequeño (9,69 horas, 14.593 grabaciones), lo que aumenta el riesgo de sobreajuste a los hablantes y condiciones de grabación del corpus.
- Sesgos conocidos: no documentados, pero previsibles por la composición limitada del corpus (posible sesgo hacia determinados hablantes, acentos o entornos de grabación).
- Riesgo de alucinación: no evaluado en la informacion disponible; en ASR, los modelos pequeños pueden generar texto plausible no presente en el audio, especialmente con audio ruidoso.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- Idiomas soportados no documentados formalmente; el modelo está pensado solo para nufi y no se garantiza su comportamiento en otras lenguas.
- Checkpoint obsoleto: fue sustituido como producción por el checkpoint-376; se conserva para comparación y rollback, no como versión recomendada.
- Sin datos publicados sobre cuantización, latencia ni throughput, lo que dificulta planificar despliegues de alta carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tchamna/whisper-tiny-nufi-checkpoint-10956
- Modelo de producción actual (checkpoint-376): https://huggingface.co/tchamna/whisper-tiny-nufi
- Demo Nufi ASR Space: https://huggingface.co/spaces/tchamna/nufi-asr
- Modelo base: https://huggingface.co/openai/whisper-tiny

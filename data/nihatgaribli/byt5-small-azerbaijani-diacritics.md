# nihatgaribli/byt5-small-azerbaijani-diacritics

## Resumen

byt5-small-azerbaijani-diacritics es un modelo de restauracion de diacriticos para azerbaiyano desarrollado por Nihat Garibli. Se trata de un ajuste fino de google/byt5-small (arquitectura T5 con tokenizacion a nivel de byte) orientado a recuperar las siete letras especiales del alfabeto azerbaiyano (ə, ı, ş, ç, ğ, ö, ü) en textos escritos sin ellas, por ejemplo transformando "Bu gun hava cox gozeldir" en "Bu gün hava çox gözəldir".

El modelo resuelve un problema concreto en un idioma de recursos limitados: el azerbaiyano se escribe habitualmente en entornos informales sin diacriticos, lo que degrada la calidad de los corpus y dificulta el procesamiento posterior. Al operar a nivel de byte, ByT5 evita los problemas de vocabulario fragmentado tipicos de los modelos basados en subpalabras en lenguas de baja frecuencia y las siete letras especiales se representan sin perdida.

Es relevante porque combina un modelo pequeno (aproximadamente 300 millones de parametros), licencia Apache 2.0 y una precision reportada del 98,7% en exactitud por palabra sobre FLORES-200, lo que permite desplegarlo en hardware modesto como paso de preprocesado previo a pipelines de NLP en azerbaiyano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder con tokenizacion a nivel de byte (ByT5) |
| Parametros totales | 299.637.760 |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | No disponible de forma explicita; la model card recomienda un maximo de 256 bytes por fragmento |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admitiria cuantizacion estandar de transformers) |
| Idiomas soportados | Azerbaiyano (az) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/byt5-small (revision 68377bdc18a2ffec8a0533fef03b1c513a4dd49d), un transformer encoder-decoder T5 que trabaja sobre bytes UTF-8 en lugar de subpalabras. Esta eleccion permite representar sin fragmentacion las letras especiales del azerbaiyano. El ajuste fino se realizo durante 15.000 actualizaciones con lotes de 8 sobre 120.000 pares generados por regla a partir de frases de la Wikipedia en azerbaiyano (instantanea del 1 de noviembre de 2023). No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion por preferencias.

La innovacion tecnica del enfoque reside en la generacion sintetica de los pares de entrenamiento: se eliminan las letras especiales mediante reglas deterministicas y se entrena al modelo para invertir esa transformacion, lo que produce datos supervisados a escala sin anotacion humana. El codigo de entrenamiento esta publicado en el repositorio del autor enlazado en la model card.

## Capacidades

- Restauracion de letras especiales del azerbaiyano: introduce ə, ı, ş, ç, ğ, ö, ü en texto que las omite.
- Normalizacion de texto azerbaiyano para corpus, busquedas y preprocesado de NLP.
- Generacion de texto condicionada a entrada (seq2seq) sobre fragmentos de hasta 256 bytes.
- Funcionamiento independiente del contexto semantico global: opera fragmento a fragmento, apto para procesado por lotes.
- Compatibilidad con la libreria transformers y con text-generation-inference, endpoints-compatible segun los metadatos del Hub.
- Capacidad multilingue: no disponible; el modelo esta entrenado y evaluado unicamente para azerbaiyano.
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponibles.

## Casos de uso

- Limpieza de corpus de azerbaiyano: restaurar los diacriticos en articulos de Wikipedia, noticias o foros antes de entrenar modelos de lenguaje o modelos de clasificacion, de modo que el vocabulario y las estadisticas de tokens reflejen la ortografia estandar.
- Normalizacion de entradas de usuario en busqueda: aplicar el modelo sobre las consultas escritas sin diacriticos para que coincidan con indices construidos con texto correcto y mejoren la recuperacion.
- Preprocesado de pipelines de analisis morfologico: las herramientas de lematizacion y etiquetado gramatical en azerbaiyano requieren las letras especiales para distinguir significados (por ejemplo oldu frente a öldü).
- Correccion ortografica asistida en editores: integrar el modelo como paso previo o complementario de un corrector, procesando frases en fragmentos de hasta 256 bytes y conservando el original cuando la salida modifica algo distinto de las siete letras.
- Generacion de datasets paralelos: construir pares texto-sin-diacriticos / texto-con-diacriticos para entrenar otros modelos de normalizacion o para tareas de evaluacion de robustez ortografica.
- Despliegue en entornos con recursos limitados: con cerca de 300 millones de parametros y licencia Apache 2.0, el modelo puede ejecutarse en una GPU de consumo como paso de un pipeline de NLP en produccion o en un servicio interno de preprocesado.

## Benchmarks y rendimiento

La model card reporta exactitud por palabra (palabras completamente correctas tras la restauracion), sobre texto editado al que se eliminaron las letras por regla:

| Conjunto de evaluacion | Palabras | Palabras completamente correctas |
|---|---|---|
| FLORES-200 devtest | 19.051 | 98,7% |
| Frases de Wikipedia reservadas (held-out) | 33.430 | 97,9% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision fp32 los 299,6 millones de parametros ocupan aproximadamente 1,2 GB de pesos; en fp16 o bf16, aproximadamente 0,6 GB; anadiendo activaciones y buffer de generacion, se estima un rango de 1 a 3 GB de VRAM.
- GPU recomendadas: el modelo cabe en GPU de consumo; una RTX 3060, RTX 4070 o RTX 4090 lo ejecutan holgadamente. En GPU de centro de datos (A100, H100) queda muy sobredimensionado y solo tendria sentido para procesar en lotes grandes.
- Tambien es viable en CPU para lotes pequenos dado su tamano, aunque la latencia sera mayor.
- Opciones de despliegue: transformers con AutoModelForSeq2SeqLM; text-generation-inference (los metadatos lo marcan como endpoints-compatible); exportacion a otros formatos no documentada, por lo que llama.cpp u Ollama no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Tarea | Licencia |
|---|---|---|---|---|
| byt5-small-azerbaijani-diacritics (este modelo) | 299,6 M | azerbaiyano | Restauracion de diacriticos | Apache 2.0 |
| google/byt5-small (modelo base) | 299,6 M | multilingue (bytes) | Seq2seq general | Apache 2.0 |
| Alternativas especificas de restauracion de diacriticos para azerbaiyano | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de otros modelos comparables en la misma tarea para una comparativa numerica fiable.

## Limitaciones y advertencias

- Entrenado y medido sobre texto editado al que se eliminaron las letras por regla: no corrige otras convenciones informales como escribir "sh" por "ş" o el uso de "w", y su precision en texto informal real no se ha medido.
- Ambiguedades de lectura: cuando una palabra admite dos lecturas (por ejemplo oldu frente a öldü), el modelo adivina la forma.
- Recomendacion explicita de la model card: tratar como maximo 256 bytes por fragmento y conservar la salida original si la salida cambia algo distinto de las siete letras especiales.
- Cobertura linguistica reducida al azerbaiyano; no debe usarse como modelo general de restauracion en otros idiomas.
- Aviso de compatibilidad: transformers 5 advierte de que los pesos atados difieren y no se volveran a atar; es un comportamiento esperado segun el autor.
- No se documentan sesgos concretos ni evaluaciones de seguridad o alucinacion; el modelo reescribe fragmentos por lo que existe riesgo de introducir cambios no deseados en caso de usarse sin validacion.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales relevantes, sin obligacion de compartir los derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nihatgaribli/byt5-small-azerbaijani-diacritics
- Modelo base google/byt5-small: https://huggingface.co/google/byt5-small
- Codigo de entrenamiento: https://github.com/nihatgaribli/ascii-folded-azerbaijani
- Script de restauracion (src/restore.py): https://github.com/nihatgaribli/azerbaijani-ai-text-detection/blob/main/src/restore.py
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia

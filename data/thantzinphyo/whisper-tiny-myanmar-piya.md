# thantzinphyo/whisper-tiny-myanmar-piya

## Resumen

Whisper-Tiny-Myanmar-Piya es un ajuste fino completo del modelo Whisper Tiny de OpenAI, especializado en reconocimiento automatico del habla (ASR) para birmano (my). Lo desarrolla el usuario de Hugging Face thantzinphyo y parte de un checkpoint intermedio del mismo autor, Whisper-Tiny-Myanmar-Partial-Freezing, sobre el que se descongelan la totalidad de los 37,7 millones de parametros. El objetivo es cubrir una de las lenguas con menor cobertura en los sistemas ASR multilingues, empleando un dataset propio derivado de OpenSLR-80 y refinado por el autor.

El modelo resuelve la transcripcion de audio en birmano con un coste computacional minimo: al estar basado en la variante Tiny de Whisper, cabe en cualquier GPU de consumo e incluso puede ejecutarse en CPU con latencias aceptables para audio corto. Su relevancia actual radica en que la mayoria de los Whisper publicos rinden mal en birmano por falta de datos, y este checkpoint ofrece una alternativa abierta con licencia Apache 2.0 y pesos en safetensors.

La calidad es la propia de un modelo Tiny ajustado con un corpus limitado: el autor reporta un WER de validacion del 54,8 % y un CER del 19,4 % en el mejor checkpoint (epoca 7), lo que lo hace util como base experimental o para prototipos, pero no para produccion con requisitos estrictos de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder, variante Tiny) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por inferencia (estandar de Whisper) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite conversion a FP16, INT8 e INT4 mediante herramientas externas) |
| Idiomas soportados | birmano (my) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un transformer encoder-decoder con la arquitectura estandar de Whisper Tiny: entrada de espectrograma mel de 80 canales, encoder convolucional mas capas de atencion y decoder autorregresivo con tokens de tarea e idioma. El ajuste es end-to-end, con el 100 % de los parametros actualizados sobre el checkpoint Whisper-Tiny-Myanmar-Partial-Freezing, que ya estaba prealineado con el idioma birmano.

El entrenamiento usa el dataset thantzinphyo/burmese-speech-refined-openslr-80, una version refinada por el autor del corpus OpenSLR-80. Los hiperparametros declarados son: learning rate 5e-5 con scheduler lineal y 100 pasos de warmup, batch por dispositivo 16, acumulacion de gradientes 8 (batch efectivo 128), optimizador AdamW con weight decay 0.01, precision mixta FP16 y 30 epocas. La seleccion del mejor checkpoint se hizo con load_best_model_at_end, resultando la epoca 7 la optima (WER 54,806 %, CER 19,387 %, validation loss 0,0970). A partir de la epoca 10 el training loss cae por debajo de 0,25 mientras la validation loss sube de forma sostenida, lo que indica sobreajuste claro al corpus de entrenamiento.

## Capacidades

- Transcripcion de voz a texto en birmano con audio de hasta 30 segundos por pasada.
- Deteccion implicita del idioma mediante el token de idioma forzado (`language="my"`), recomendable en la practica para evitar confusiones con otras lenguas.
- Salida de texto plano sin marcas de tiempo por defecto; las marcas temporales pueden activarse con las opciones de generacion de Whisper.
- Ejecucion en CPU y GPU mediante el pipeline de Transformers, con soporte de FP16 y batching.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente acustico-linguistico.
- No tiene vision, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingue limitada al birmano; el resto de idiomas de Whisper no estan garantizados tras el ajuste.

## Casos de uso

- Prototipado de transcripcion de birmano: sirve para validar rapidamente pipelines ASR en este idioma antes de invertir en modelos mayores o en datos propios, dado su tamano reducido y su licencia permisiva.
- Subtitulado de contenido audiovisual en birmano: con audio segmentado en trozos de hasta 30 segundos, se puede generar texto para videos, podcasts o clases grabadas y revisar manualmente las transcripciones.
- Investigacion en ASR de bajos recursos: como punto de partida para experimentos de fine-tuning adicional, comparacion de estrategias de congelacion de capas o evaluacion de tecnicas de aumento de datos.
- Indexacion y busqueda de archivos de audio: transcribir un archivo de entrevistas o llamadas en birmano para permitir busqueda por texto sobre el contenido, asumiendo una tasa de error alta que exige revision.
- Asistencia a la transcripcion en entornos con recursos limitados: al caber en GPU de consumo y en CPU, puede desplegarse en portatiles o dispositivos edge para borradores de transcripcion sin conexion.
- Educacion y aprendizaje de idiomas: generar transcripciones de material oral birmano para estudiantes, con la ventaja de que el modelo es ligero y se puede ejecutar localmente.
- Base para sistemas de voz a texto en ONGs y proyectos linguisticos: su licencia Apache 2.0 permite uso comercial y modificacion sin restricciones de atribucion mas alla de la propia licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor (mejor checkpoint, epoca 7) |
|---|---|
| Validation WER | 54,806 % |
| Validation CER | 19,387 % |
| Validation loss | 0,0970 |

Evolucion relevante del entrenamiento:

| Epoca | Validation loss | WER (%) | CER (%) |
|---|---|---|---|
| 1 | 0,3240 | 66,7549 | 25,2793 |
| 4 | 0,1084 | 59,4797 | 21,7605 |
| 7 (mejor) | 0,0970 | 54,8060 | 19,3867 |
| 10 | 0,1294 | 56,4374 | 20,3083 |
| 20 | 0,1768 | 54,8501 | 19,6995 |
| 30 | 0,2022 | 56,8342 | 20,0681 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en FP32 para los 37,7 M de parametros; aproximadamente 0,5 GB en FP16 y menos de 0,3 GB en INT8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4060, RTX 4090, T4, L4, A10 y A100.
- Cabe en GPU de consumo sin problema; tambien se ejecuta en CPU con latencias de pocos segundos para audio de 30 segundos.
- Opciones de despliegue: pipeline de Transformers, vLLM no aplica para ASR, llama.cpp no soporta Whisper de forma nativa, whisper.cpp y faster-whisper requieren conversion de pesos, TGI no aplica; la via mas directa es Transformers con `pipeline("automatic-speech-recognition")`.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y moderado en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER birmano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Tiny-Myanmar-Piya | 37,7 M | 30 s | 54,806 % (validacion propia) | Apache 2.0 | Hugging Face |
| Whisper Tiny original (OpenAI) | 39 M | 30 s | no disponible para birmano | MIT | Hugging Face |
| Whisper-Tiny-Myanmar-Partial-Freezing | 37,7 M | 30 s | no disponible | Apache 2.0 | Hugging Face |
| Whisper Small / Medium (OpenAI) | 244 M / 769 M | 30 s | no disponible | MIT | Hugging Face |

La comparacion directa con los Whisper originales en birmano no esta documentada en la informacion disponible; los modelos de mayor tamano probablemente obtendrian mejores resultados con datos suficientes, pero a un coste computacional muy superior.

## Limitaciones y advertencias

- WER de validacion del 54,8 %: demasiado alto para produccion sin revision humana; el CER del 19,4 % indica que los errores son frecuentes a nivel de caracter.
- Sobreajuste evidente: la validation loss sube a partir de la epoca 8 mientras el training loss cae por debajo de 0,01, lo que sugiere un corpus de entrenamiento pequeno y poca generalizacion.
- Entrenado sobre un unico dataset derivado de OpenSLR-80; puede fallar con acentos, ruido de fondo, habla espontanea o dominios distintos al corpus.
- Limitado a audio de 30 segundos por inferencia; audios mas largos requieren segmentacion manual.
- Solo birmano: no se garantiza el comportamiento en otros idiomas tras el ajuste completo.
- Riesgo de alucinacion textual en segmentos de silencio o ruido, comportamiento conocido de la familia Whisper.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; los resultados de benchmarks no estan verificados de forma independiente.
- El pipeline de ejemplo de la model card referencia el checkpoint Partial-Freezing en lugar de este modelo, por lo que conviene sustituir el identificador por thantzinphyo/whisper-tiny-myanmar-piya al desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thantzinphyo/whisper-tiny-myanmar-piya
- Modelo base: https://huggingface.co/thantzinphyo/Whisper-Tiny-Myanmar-Partial-Freezing
- Dataset de entrenamiento: https://huggingface.co/datasets/thantzinphyo/burmese-speech-refined-openslr-80
- Whisper Tiny original: https://huggingface.co/openai/whisper-tiny
- Repositorio de Whisper en OpenAI: https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356

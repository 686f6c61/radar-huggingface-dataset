# Sparkplugx1904/whisperid

## Resumen

whisperid es un ajuste fino del modelo Whisper de OpenAI en su variante base, orientado al reconocimiento automatico del habla (ASR) en indonesio con mezcla de codigo en ingles, el registro conocido como "Jaksel" (indonesio coloquial de Yakarta salpicado de terminos ingleses). Lo desarrolla el usuario Sparkplugx1904 y se distribuye con licencia MIT, lo que permite uso comercial sin restricciones adicionales.

El modelo parte de openai/whisper-base y aplica dos optimizaciones agresivas: poda del vocabulario a unicamente caracteres latinos (de 51.865 tokens a unos 271) y eliminacion de dos capas del decodificador. El resultado es un modelo de 37,7 millones de parametros, mucho mas ligero que el Whisper base original (74 millones), pensado para despliegues con recursos limitados en transcripcion de audio en indonesio.

Su relevancia es acotada pero concreta: cubre un nicho linguistico poco atendido (indonesio coloquial con code-mixing ingles) y ofrece un checkpoint de bajo coste computacional. No obstante, se trata de un ajuste fino con datos limitados (Common Voice indonesio) y sin resultados de WER publicados, por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base, con 2 capas de decodificador eliminadas) |
| Parametros totales | 37.771.776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Indonesio (id) con mezcla de codigo en ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de la arquitectura Whisper estandar: un transformer encoder-decoder con atencion completa, entrenado originalmente por OpenAI para transcripcion y traduccion de voz. En este ajuste se parte de openai/whisper-base, se poda el vocabulario a caracteres latinos (unos 271 tokens frente a los 51.865 originales, lo que reduce drasticamente el embedding y la cabeza de salida) y se eliminan dos capas del decodificador mediante puntuacion de importancia basada en similitud coseno. El entrenamiento se realizo sobre los splits validados y de entrenamiento de Mozilla Common Voice en indonesio durante 30 epocas, con AdamW, cosine annealing con warmup, gradient clipping de 1.0, precision mixta FP16/BF16 y SpecAugment (enmascaramiento temporal y frecuencial al 0,05). Se aplico early stopping con paciencia 4 y min_delta 0,003. La mejor perdida de validacion monitorizada fue 4,4311 en la epoca 30. No se documenta uso de RLHF ni DPO, ni el numero total de tokens de audio procesados.

## Capacidades

- Transcripcion de voz a texto en indonesio, incluyendo habla coloquial con insercion de terminos en ingles.
- Reconocimiento de audio muestreado a 16 kHz mediante el procesador Whisper estandar.
- Manejo del vocabulario latino reducido, adecuado para texto en alfabeto latino (indonesio e ingles).
- Compatible con el pipeline de transformers para generacion condicional de transcripciones.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- No dispone de modo thinking, vision ni audio generativo.
- Capacidad multilingue limitada a indonesio e ingles por la poda de vocabulario.

## Casos de uso

- Transcripcion de reuniones y entrevistas en indonesio: el modelo convierte audio de 16 kHz en texto, adecuado para actas automaticas en entornos donde el habla mezcla indonesio e ingles.
- Subtitulado de contenido audiovisual local: permite generar subtitulos para videos en indonesio coloquial, un nicho mal cubierto por modelos multilingues genericos.
- Analisis de grabaciones de atencion al cliente: transcripcion de llamadas para extraer texto y alimentar analitica, con coste computacional bajo por sus 37,7 M de parametros.
- Prototipado rapido en dispositivos con recursos limitados: al ser un modelo pequeno y con vocabulario podado, cabe en CPU y GPUs de gama baja para pruebas.
- Investigacion en ASR de code-mixing: sirve como checkpoint de referencia para estudiar el efecto de la poda de vocabulario y capas en tareas de mezcla linguistica.
- Preprocesado de corpus de voz en indonesio: transcripcion masiva de audio de Common Voice u otras fuentes para construir datasets de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente curvas de perdida de entrenamiento y validacion (mejor perdida monitorizada 4,4311), sin valores de WER ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 por los 37,7 M de parametros; en la practica el cuello de botella es el buffer de audio de 30 s.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100, H100 o RTX 4090 estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3050, etc.), e incluso en CPU para uso no interactivo.
- Opciones de despliegue: transformers (WhisperForConditionalGeneration), y potencialmente llama.cpp/Ollama si se convierte a GGUF, aunque no se documenta soporte oficial.
- Latencia y throughput: no disponibles; por el tamano reducido se espera baja latencia, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| whisperid | 37,7 M | audio 30 s | id + en (code-mixing) | MIT | Vocabulario podado, 2 capas de decodificador eliminadas |
| openai/whisper-base | 74 M | audio 30 s | multilingue (99 idiomas) | MIT | Modelo base original, sin ajuste a indonesio |
| openai/whisper-small | 244 M | audio 30 s | multilingue | MIT | Mayor capacidad, mayor coste computacional |

## Limitaciones y advertencias

- No hay WER publicado: la calidad real en transcripcion es desconocida y debe validarse con datos propios antes de usarlo en produccion.
- Entrenado solo con Common Voice indonesio: el dominio y la variedad de acentos y ruido pueden ser limitados.
- La poda de vocabulario a caracteres latinos impide transcribir otros alfabetos o idiomas, aunque Whisper base los soportara.
- La eliminacion de dos capas del decodificador puede degradar la coherencia en audios largos o con ruido.
- Riesgo de alucinacion tipico de Whisper en segmentos silenciosos o de baja calidad.
- Sesgos potenciales derivados del corpus Common Voice (demografia de contribuyentes, acentos sobrerrepresentados).
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sparkplugx1904/whisperid
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper
- Mozilla Common Voice: https://commonvoice.mozilla.org/

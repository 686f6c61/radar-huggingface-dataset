# thunderlatent/Qwen3-ASR-1.7B-zh-TW-CoreAI-ANE-int8

## Resumen

Qwen3-ASR 1.7B zh-TW Core AI ANE INT8 es una version convertida del modelo de reconocimiento automatico del habla Qwen3-ASR en su variante de 1.700 millones de parametros, ajustada para mandarin de Taiwan (zh-TW). Lo publica el usuario thunderlatent y deriva del fine-tune Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8, que a su vez parte de Qwen/Qwen3-ASR-1.7B. El objetivo no es mejorar la precision linguistica, sino empaquetar el modelo para que se ejecute sobre la Apple Neural Engine (ANE) mediante Core AI en iOS 27 y posterior.

La conversion separa la pila en tres piezas: un codificador de audio en Core ML en fp16 (archivo `e17m.mlmodelc`), un decodificador de texto cuantizado a INT8 compilado en formato Core AI (carpeta `cai_i8/`) y los embeddings de tokens en `embed.f16`. El repositorio ocupa 3,0 GB e incluye un `manifest.json` con el listado de ficheros y sus tamanos. No hubo entrenamiento adicional durante la conversion.

Es relevante para desarrolladores de aplicaciones iOS que necesiten dictado o transcripcion de mandarin taiwanes en local, sin subir audio a la nube y aprovechando la NPU del dispositivo. Requiere iOS 27 o superior y hardware A17 Pro o posterior (iPhone 15 Pro y modelos mas recientes). El modelo se distribuye bajo CC BY-SA 4.0, la misma licencia del modelo de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR de tipo encoder-decoder (encoder de audio + decoder de texto); procede de Qwen3-ASR 1.7B. Detalle interno de capas y atencion no disponible |
| Parametros totales | 1.700 millones (segun el nombre del modelo; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Decodificador de texto en INT8; codificador de audio en fp16; embeddings en fp16 |
| Idiomas soportados | zh (mandarin de Taiwan, zh-TW), segun las etiquetas del repo y la model card |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Core ML (`.mlmodelc` para el encoder) y Core AI (`cai_i8/` para el decoder), mas `embed.f16` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR en su version de 1.7B, esto es, un sistema de reconocimiento automatico de voz con encoder acustico y decoder de texto. En esta publicacion el encoder de audio se ha convertido a Core ML en precision fp16 y el decoder se ha cuantizado a INT8 y compilado al formato Core AI que ejecuta la Apple Neural Engine. Los embeddings de tokens se mantienen en fp16 como fichero independiente.

No se realizo ningun tipo de entrenamiento adicional ni ajuste fino durante la conversion; se trata de un re-exportado puro de pesos. El fine-tune zh-TW original proviene de Maxkuo (revision `46519f6`), que adapta el Qwen3-ASR 1.7B de la organizacion Qwen al mandarin taiwanes. El proceso de conversion utilizo las herramientas de luokelabs/qwen3-asr-ane (commit `40b19e45`, Apache 2.0) y ANEMLL Forge (commit `703131eb`, MIT). No se dispone de datos sobre tokens de entrenamiento, composicion del dataset, ni tecnicas de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en mandarin de Taiwan (zh-TW) a partir de audio.
- Ejecucion local en la Apple Neural Engine mediante Core AI, sin conexion a red.
- Codificador acustico en fp16 y decoder de texto en INT8 para reducir consumo de memoria y latencia en dispositivo.
- Integracion prevista en aplicaciones iOS 27+ sobre hardware A17 Pro o superior.
- Compatibilidad con el pipeline `automatic-speech-recognition` de Hugging Face a nivel de metadatos.
- No se documentan capacidades de vision, audio generativo, tool calling, agentes ni modo de razonamiento; no disponibles en la informacion proporcionada.

## Casos de uso

- Dictado en aplicaciones iOS: transcribir voz del usuario a texto en mandarin taiwanes directamente en el dispositivo, aprovechando la ANE para minimizar el consumo bateria y evitar enviar audio a servidores externos.
- Subtitulado y transcripcion de reuniones locales: grabar audio y generar transcripciones en el propio iPhone 15 Pro o superior, sin depender de servicios en la nube y con datos que no salen del dispositivo.
- Asistentes de voz offline: integrar el modelo en asistentes personales que deben funcionar en modo avion o con conectividad limitada, ejecutando la inferencia en la NPU del dispositivo.
- Accesibilidad: convertir la voz en texto para personas con dificultades auditivas o para usuarios que necesiten dictar en mandarin taiwanes en entornos ruidosos donde no sea viable escribir.
- Aplicaciones de grabacion y notas: transcribir notas de voz, entrevistas o clases en zh-TW dentro de apps de productividad para iOS que requieran privacidad y baja latencia.
- Investigacion en procesamiento del habla: servir como referencia reproducible de un ASR de 1.7B cuantizado a INT8 para comparar precision y latencia entre ejecucion en ANE y ejecucion en GPU o CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivos compatibles: iPhone 15 Pro y posteriores con chip A17 Pro o superior, y sistemas con iOS 27 o posterior.
- VRAM/memoria: el repositorio pesa 3,0 GB, lo que da una cota superior del espacio de almacenamiento; el modelo se ejecuta sobre memoria unificada del dispositivo, no sobre una GPU de escritorio. No hay una cifra oficial de memoria en ejecucion.
- Aceleracion recomendada: Apple Neural Engine (ANE) mediante Core AI. No se ha validado inferencia sobre GPU de NVIDIA ni AMD en la informacion proporcionada.
- Cabe en hardware consumer: si, en dispositivos Apple con A17 Pro o posterior; no en Mac ni en iPhone con chips anteriores segun la model card.
- Opciones de despliegue: Core AI y Core ML en iOS 27+; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thunderlatent/Qwen3-ASR-1.7B-zh-TW-CoreAI-ANE-int8 | 1,7B | No disponible | Core ML + Core AI (INT8) | CC BY-SA 4.0 | Hugging Face, 62 descargas |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8 | 1,7B | No disponible | MLX (q8) | CC BY-SA 4.0 | Hugging Face |
| Qwen/Qwen3-ASR-1.7B | 1,7B | No disponible | Safetensors (no confirmado) | No disponible | Hugging Face |

El modelo aqui descrito se diferencia de sus dos antecesores por el destino de ejecucion: mientras que el modelo de Qwen y el fine-tune de Maxkuo estan pensados para GPUs y Apple Silicon en servidor o escritorio, esta version se compila para la ANE de dispositivos iOS. No hay datos de benchmarks publicados para ninguno de los tres en la informacion disponible, por lo que no se puede comparar su precision relativa.

## Limitaciones y advertencias

- Modelo limitado al idioma zh-TW y a la tarea de reconocimiento del habla; no se documentan capacidades multilingues adicionales ni tareas generativas.
- Requiere iOS 27 o posterior y chip A17 Pro o superior, lo que restringe su uso a iPhone 15 Pro y posteriores.
- La cuantizacion del decoder a INT8 puede introducir una perdida de precision no cuantificada respecto a los pesos originales; no hay datos publicados.
- No se han publicado resultados de benchmarks; no se puede asumir su rendimiento sin evaluacion propia.
- Licencia CC BY-SA 4.0: obliga a atribuir y a compartir bajo la misma licencia las obras derivadas; revisar compatibilidad en proyectos comerciales.
- El modelo hereda los sesgos y alucinaciones del Qwen3-ASR 1.7B original y del fine-tune de Maxkuo; no se documentan evaluaciones de sesgo.
- La model card no documenta politicas de datos, manejo de audios ruidosos, soporte de code-switching ni limites de duracion de las grabaciones.

## Enlaces

- Hugging Face: https://huggingface.co/thunderlatent/Qwen3-ASR-1.7B-zh-TW-CoreAI-ANE-int8
- Modelo base (fine-tune zh-TW): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Modelo original Qwen3-ASR 1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio de conversion: https://github.com/luokelabs/qwen3-asr-ane
- ANEMLL Forge: commit `703131eb` (MIT), sin URL publica en la informacion disponible
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/

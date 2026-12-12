# Tohirju/sl-caribou

## Resumen

Tohirju/sl-caribou es un modelo publicado en Hugging Face por el usuario Tohirju bajo un repositorio de acceso restringido (gated). El tag `whisper` en los metadatos indica que se trata de un modelo de la familia Whisper, orientado a reconocimiento automático del habla (ASR, automatic speech recognition), y no a generación de texto. El nombre "sl" podría sugerir un ajuste para una lengua concreta (posiblemente esloveno, por el código ISO 639-1 "sl"), aunque esta interpretación no está confirmada en la información disponible.

El modelo cuenta con 241.734.912 parámetros (aproximadamente 242 millones), un tamaño coherente con las variantes compactas de Whisper (base/small). El repositorio ocupa 1,0 GB y contiene pesos en formato safetensors. No se ha publicado información sobre el pipeline, los idiomas soportados, los datos de entrenamiento ni los resultados de benchmarks.

La relevancia de esta ficha es limitada: el modelo no registra descargas ni likes, no dispone de model card pública accesible y su licencia es "other" (no estándar), lo que exige revisar las condiciones de uso antes de cualquier despliegue. Se recomienda cautela y verificación directa en el repositorio antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), segun tag del repositorio |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no estandar; requiere revision) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Segun los metadatos del repositorio, el modelo pertenece a la familia Whisper, cuya arquitectura es un transformer encoder-decoder entrenado para transcripcion de audio a texto, con entrada de espectrogramas mel y salida de tokens de texto. El numero de parametros (242 M) encaja con una variante compacta de esa familia.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de horas de audio, la composicion linguistica, ni si se aplicaron tecnicas de ajuste fino supervisado, destilacion o aumento de datos. Tampoco se documentan innovaciones tecnicas adicionales. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto), segun la familia Whisper indicada por los tags.
- Posible ajuste para una lengua concreta (el prefijo "sl" sugiere esloveno), no confirmado.
- Generacion de texto a partir de audio; no se documenta generacion de texto libre ni razonamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio de entrada): la entrada es audio por la naturaleza de Whisper; el resto no esta documentado.

## Casos de uso

- Transcripcion de reuniones y notas de voz: un modelo ASR compacto de 242 M parametros puede transcribir audio en entornos con recursos limitados, siempre que se valide el idioma y la calidad sobre muestras propias.
- Subtitulado automatico de video: genera transcripciones con marcas temporales (segun el pipeline Whisper estandar) para postproduccion de contenido audiovisual.
- Indexacion y busqueda de archivos de audio: convertir grabaciones en texto para alimentar motores de busqueda o sistemas RAG sobre documentacion hablada.
- Accesibilidad: generacion de subtitulos en directo o diferidos para personas con discapacidad auditiva en aplicaciones de escritorio o moviles.
- Preprocesado de datos para otros modelos: usar las transcripciones como entrada de un LLM para resumen, analisis de sentimiento o extraccion de entidades en llamadas y entrevistas.
- Prototipado rapido en local: al ser un modelo pequeno (1 GB de repo), permite experimentar en una estacion de trabajo sin GPU dedicada, verificando primero la licencia y el acceso gated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamano (242 M parametros, ~1 GB en safetensors), la inferencia en FP32 requeriria del orden de 1-2 GB de memoria, y en FP16 aproximadamente 0,5-1 GB, sin contar overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) seria suficiente por capacidad; tambien es viable en CPU para volumentes moderados.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU con 4 GB o mas, aunque no hay validacion publicada.
- Opciones de despliegue: transformers (pipeline de ASR), faster-whisper, whisper.cpp, vLLM (soporte ASR limitado), TGI (no orientado a ASR). Requiere acceso gated en Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tohirju/sl-caribou | 241,7 M | no disponible | ASR (Whisper) | other | Gated en HF |
| openai/whisper-small | 244 M | 30 s de audio (ventana estandar) | ASR multilingue | MIT (pesos) | Abierto en HF |
| openai/whisper-base | 74 M | 30 s de audio | ASR multilingue | MIT (pesos) | Abierto en HF |
| openai/whisper-medium | 769 M | 30 s de audio | ASR multilingue | MIT (pesos) | Abierto en HF |

La comparacion con las variantes oficiales de Whisper es la mas directa por tamano y arquitectura. No obstante, no hay datos publicados de rendimiento de sl-caribou que permitan establecer una comparacion cuantitativa con esos modelos.

## Limitaciones y advertencias

- No existe model card publica con informacion de entrenamiento, idiomas o evaluacion; el riesgo de comportamiento inesperado es alto.
- El prefijo "sl" sugiere un ajuste a una lengua concreta, pero no esta confirmado; usarlo con otros idiomas puede degradar gravemente la calidad.
- Licencia "other": es imprescindible revisar los terminos exactos antes de uso comercial; no se puede asumir permisividad tipo MIT o Apache.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el despliegue automatizado.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni validacion externa.
- Riesgo de alucinacion en la transcripcion (texto inventado en audio ruidoso o silencios), comun en modelos Whisper pequenos.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden evaluar sesgos de acento, genero o dialecto.
- Sin benchmarks: no se puede garantizar un nivel de calidad (WER) frente a alternativas establecidas.

## Enlaces

- Hugging Face: https://huggingface.co/Tohirju/sl-caribou
- Repositorio de referencia de la familia Whisper (OpenAI): https://github.com/openai/whisper
- Pesos oficiales Whisper en Hugging Face: https://huggingface.co/openai/whisper-small

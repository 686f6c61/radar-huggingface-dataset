# Younicorn/wav2vec2-emotion-recognition-ONNX

## Resumen

wav2vec2-emotion-recognition-ONNX es una redistribucion en formato ONNX del modelo onnx-community/wav2vec2-emotion-recognition-ONNX, publicada por el usuario Younicorn. Se trata de un clasificador de emociones a partir de audio basado en la arquitectura wav2vec2, convertido a grafos ONNX en multiples precisiones para su despliegue en distintos backends (ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, NPU). El repositorio no entrena un modelo nuevo: empaqueta los grafos ya existentes en un unico repositorio con pesos externos.

La relevancia practica esta en la variedad de precisiones disponibles (fp16, fp8, int16, q4f16, q8f16) y en sus tamanos reducidos, que van de 67 MB a 189 MB, lo que permite ejecutar el modelo en GPU de consumo, WebGPU o incluso NPU. El autor proporciona mediciones de calidad y velocidad realizadas sobre una NVIDIA RTX 4070 Ti con ONNX Runtime 1.29.

El modelo resuelve la tarea de reconocimiento de emociones en voz (emotion recognition) sobre dos conjuntos de evaluacion citados: emodb en aleman y jl en ingles. No se dispone de informacion sobre arquitectura interna detallada, numero de parametros ni contexto de entrenamiento mas alla de su base wav2vec2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (clasificacion de emociones en audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q4f16, q8f16 |
| Idiomas soportados | no disponibles (evaluado en aleman y en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 0,6 GB |
| Libreria | onnx |

Tabla de precisiones publicada por el autor:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 189 MB | GPU, WebGPU | emodb-de 64,62 % · jl-en 71,50 % | 43,7 items/s | 672 MB |
| fp8 | 100 MB | CUDA, TensorRT | emodb-de 64,10 % · jl-en 73,00 % | no disponible | no disponible |
| int16 | 123 MB | NPU | emodb-de 64,62 % · jl-en 71,50 % | no disponible | no disponible |
| q4f16 | 67 MB | GPU, WebGPU | emodb-de 65,64 % · jl-en 70,50 % | 44,3 items/s | 463 MB |
| q8f16 | 109 MB | GPU, wasm | emodb-de 64,62 % · jl-en 71,50 % | 44,1 items/s | 543 MB |

## Arquitectura y entrenamiento

La arquitectura subyacente es wav2vec2, un modelo de representacion auto-supervisada de audio que en este caso se emplea como extractor de caracteristicas seguido de una cabeza de clasificacion de emociones. El repositorio no documenta el proceso de entrenamiento, el numero de tokens de audio, la composicion del dataset ni si hubo ajuste fino supervisado o RLHF; toda esa informacion corresponde al modelo base onnx-community/wav2vec2-emotion-recognition-ONNX y no se detalla en la model card.

La innovacion tecnica de esta publicacion es la conversion y cuantizacion a ONNX en varias precisiones, con pesos externos almacenados junto a cada grafo (`onnx/{componente}_{precision}.onnx`). El autor indica que las variantes que perdian calidad fueron eliminadas y que los grafos float32 de referencia no se publican. La calidad se mide con la metrica propia de la tarea (porcentaje de acierto en emocion) o con fidelidad al float32 mediante similitud coseno.

## Capacidades

- Clasificacion de emociones a partir de audio (reconocimiento de emocion en voz).
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en GPU, WebGPU, wasm y NPU segun la precision elegida.
- Variantes cuantizadas de bajo consumo de memoria (desde 67 MB en q4f16).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes; es un modelo discriminativo de audio, no un LLM.
- Capacidades multilingues: no disponibles como dato formal; las evaluaciones citadas cubren aleman e ingles.

## Casos de uso

- Analisis de sentimiento en llamadas de atencion al cliente: el modelo puede clasificar la emocion del interlocutor en cada turno de audio y alimentar paneles de calidad, aprovechando su bajo consumo (463-672 MB de VRAM) para ejecutarse junto a otros servicios en la misma GPU.
- Moderacion de contenido en plataformas de voz: deteccion de emociones negativas o alteradas en grabaciones subidas por usuarios, con la variante q8f16 ejecutable en wasm para procesamiento en el navegador.
- Investigacion en psicologia y linguistica: etiquetado automatico de corpus de audio en aleman (emodb) e ingles (jl), usando fp16 como referencia de calidad.
- Asistentes de voz en el borde (edge): la variante q4f16 de 67 MB cabe en dispositivos con recursos limitados y permite inferencia local sin enviar audio a la nube.
- Monitorizacion de experiencia de usuario en videojuegos o aplicaciones con chat de voz: clasificacion en tiempo real de la emocion del usuario para adaptar la interfaz.
- Pipelines de accesibilidad: transcripcion enriquecida con etiquetas emocionales para subtitulado o resumenes de reuniones.
- Despliegue en NPU para dispositivos empotrados: la variante int16 esta pensada para aceleradores neuronales con soporte de activaciones int16.

## Benchmarks y rendimiento

Datos publicados por el autor (porcentaje de acierto en emocion):

| Precision | emodb-de (acierto) | jl-en (acierto) | Velocidad (items/s) | VRAM |
|---|---|---|---|---|
| fp16 | 64,62 % | 71,50 % | 43,7 | 672 MB |
| fp8 | 64,10 % | 73,00 % | no disponible | no disponible |
| int16 | 64,62 % | 71,50 % | no disponible | no disponible |
| q4f16 | 65,64 % | 70,50 % | 44,3 | 463 MB |
| q8f16 | 64,62 % | 71,50 % | 44,1 | 543 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 463 MB (q4f16) y 672 MB (fp16) en GPU, segun mediciones del autor sobre RTX 4070 Ti.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el autor midio sobre RTX 4070 Ti (12 GB). Para fp8 se requiere hardware con soporte FP8 (CUDA o TensorRT).
- Cabe en GPU de consumo: si, con margen amplio; las variantes q4f16 y q8f16 son las mas ligeras.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU, wasm y NPU (int16).
- Latencia y throughput: 43,7 items/s en fp16, 44,3 items/s en q4f16 y 44,1 items/s en q8f16, medidos en RTX 4070 Ti con ONNX Runtime 1.29. No hay datos de latencia por item ni de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (emodb-de / jl-en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/wav2vec2-emotion-recognition-ONNX | no disponible | no disponible | 64,62 % / 71,50 % (fp16) | MIT | ONNX, varias precisiones |
| onnx-community/wav2vec2-emotion-recognition-ONNX | no disponible | no disponible | no disponible | MIT | ONNX (modelo base) |
| Otros clasificadores de emocion en audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un modelo discriminativo de audio, no un LLM: no genera texto ni razona; no debe evaluarse con benchmarks de lenguaje.
- La calidad reportada se limita a dos conjuntos (emodb en aleman y jl en ingles); el rendimiento en otros idiomas o dominios no esta documentado.
- No se detallan sesgos conocidos, pero al ser un clasificador de emociones puede presentar sesgos de genero, edad, acento o cultura no evaluados.
- Riesgo de clasificacion erronea en audio con ruido, solapamiento de hablantes o emociones mixtas; no hay datos de robustez.
- La licencia MIT permite uso comercial, pero se hereda del modelo base y no cubre posibles derechos sobre los datasets de evaluacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir las mediciones de fidelidad.
- No se documentan requisitos de preprocesado (frecuencia de muestreo, normalizacion) en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/wav2vec2-emotion-recognition-ONNX
- Modelo base: https://huggingface.co/onnx-community/wav2vec2-emotion-recognition-ONNX

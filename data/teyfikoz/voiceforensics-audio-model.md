# teyfikoz/voiceforensics-audio-model

## Resumen

VoiceForensics Audio Model v1.0.0 es un modelo de clasificacion de emociones en audio desarrollado por el usuario teyfikoz y publicado bajo licencia MIT. El modelo se distribuye en formato ONNX y forma parte de la libreria `voiceforensics`, que actua como envoltorio de inferencia. Su proposito principal es analizar ficheros de audio de voz y determinar la emocion del hablante entre ocho categorias posibles.

El modelo se ha entrenado sobre el conjunto de datos RAVDESS (Ryerson Audio-Visual Database of Emotional Speech and Song), que contiene 1.440 ficheros WAV interpretados por 24 actores. Segun la model card, alcanza una precision del 91,3% en una tarea de clasificacion de ocho clases, un resultado notable para un modelo de estas caracteristicas, aunque no se especifica el protocolo de evaluacion ni si existe particion de validacion independiente.

Se trata de un modelo especializado y de alcance limitado: no es un modelo generativo ni un LLM, sino un clasificador de audio orientado a la deteccion de emociones. El repositorio tiene un tamano de 0,0 GB segun Hugging Face, lo que sugiere que los pesos podrian no estar efectivamente alojados en el repositorio o que el conteo de la plataforma no los refleja. A pesar de las etiquetas "deepfake" y "speech", la model card no documenta ninguna capacidad de deteccion de deepfakes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio; se desconoce la topologia exacta) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | no disponible (el dataset RAVDESS es en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se sabe que opera sobre un vector de caracteristicas de 46 dimensiones compuesto por 40 coeficientes mel, centroide espectral, ancho de banda espectral, tasa de cruces por cero (ZCR), RMS y la media y desviacion tipica de la frecuencia fundamental (F0). Este tipo de representacion es habitual en pipelines clasicos de procesamiento de voz previos a un clasificador ligero (MLP, SVM o red densa), aunque no se confirma cual es el cabezal de clasificacion ni si existe una etapa de extraccion neuronal.

El entrenamiento se realizo exclusivamente sobre RAVDESS, con 24 actores y 1.440 ficheros WAV. No se documenta el numero de epocas, la particion train/test, el uso de aumento de datos, ni si se aplicaron tecnicas de regularizacion. Tampoco se menciona RLHF, DPO ni ningun proceso de ajuste fino adicional. La ausencia de estos datos impide reproducir el entrenamiento o auditar la cifra de precision reportada.

## Capacidades

- Clasificacion de emociones en audio de voz en ocho clases: neutral, calm, happy, sad, angry, fearful, disgust y surprised.
- Extraccion de caracteristicas acusticas de 46 dimensiones (mel, espectrales, ZCR, RMS, F0).
- Inferencia mediante ONNX, lo que permite despliegue en CPU sin dependencias de GPU.
- Integracion con la libreria `voiceforensics` a traves de la clase `VoiceForensics` y el metodo `analyze`.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta capacidad de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue ni deteccion de idioma.
- No se documenta deteccion de deepfakes pese a la etiqueta del repositorio.
- No se documenta vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Analisis de satisfaccion en centros de llamadas: el modelo puede clasificar la emocion dominante de cada segmento de audio de una conversacion grabada y agregar metricas por agente o por campana, aprovechando que la inferencia ONNX es ligera y puede ejecutarse en CPU sobre lotes de ficheros.
- Investigacion en psicologia y linguistica: permite etiquetar corpus de voz con emociones basicas de forma automatica, siempre que el dominio y el idioma se aproximen a RAVDESS (ingles, actores, estudio), y sirve como linea base para estudios comparativos.
- Prototipado de interfaces de voz empaticas: un asistente conversacional puede usar la emocion detectada para modular el tono de la respuesta, aunque la latencia y la robustez en audio real no estan documentadas.
- Moderacion de contenido en plataformas de audio: deteccion de muestras con emociones negativas intensas (angry, fearful) para priorizar revision humana, con la advertencia de que el modelo no ha sido validado fuera de RAVDESS.
- Educacion y formacion: analisis de grabaciones de practicas de oratoria o role-play para dar retroalimentacion sobre la expresividad emocional del alumno.
- Investigacion en deteccion de deepfakes: el modelo podria usarse como extractor de caracteristicas acusticas auxiliar, pero no realiza deteccion de deepfakes por si mismo y su utilidad en ese escenario no esta demostrada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Conjunto | Notas |
|---|---|---|---|
| Precision de emocion (8 clases) | 91,3% | RAVDESS | Protocolo de evaluacion no documentado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al distribuirse en ONNX y operar sobre vectores de 46 dimensiones, es probable que quepa en CPU, pero no se confirma.
- GPU recomendadas: no disponible; no se requiere GPU para un clasificador de este tamano segun la informacion disponible.
- Compatibilidad con GPU de consumo: no confirmada; por la naturaleza del modelo, probablemente si, pero no hay datos.
- Opciones de despliegue: ONNX Runtime y la libreria `voiceforensics`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Existen clasificadores de emociones sobre RAVDESS en la literatura (por ejemplo, basados en CNN sobre espectrogramas mel o en wav2vec2 ajustado), pero no se han aportado datos de comparacion en esta ficha y no se inventan cifras.

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoiceForensics Audio Model v1.0.0 | no disponible | no aplica | 91,3% (RAVDESS, 8 clases) | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se entrena unicamente con RAVDESS, un corpus de actores en estudio con frases guionizadas; su generalizacion a audio real, ruidoso o espontaneo no esta demostrada.
- La cifra de 91,3% no especifica particion de test ni validacion cruzada, por lo que no es auditable y podria reflejar sobreajuste o fuga de datos entre train y test.
- No se documenta el idioma de los datos de entrenamiento mas alla de que RAVDESS es en ingles; el comportamiento en castellano u otros idiomas es desconocido.
- La etiqueta "deepfake" del repositorio no se corresponde con ninguna capacidad documentada; no debe usarse para deteccion de voces sinteticas.
- Riesgo de alucinacion no aplica en sentido estricto (no es generativo), pero si existe riesgo de clasificaciones erroneas con alta confianza en dominios fuera de distribucion.
- El repositorio muestra un tamano de 0,0 GB y cero descargas, lo que sugiere que los pesos podrian no estar disponibles o que el modelo no ha sido validado por terceros.
- No se documentan sesgos demograficos (genero, edad, acento) ni la composicion de los 24 actores de RAVDESS, lo que impide evaluar equidad.
- La licencia MIT permite uso comercial, pero la ausencia de documentacion tecnica y de validacion independiente desaconseja su uso en produccion sin una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teyfikoz/voiceforensics-audio-model
- Dataset RAVDESS en Hugging Face: https://huggingface.co/datasets/uwrfkaggler/ravdess-emotional-speech-audio
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.

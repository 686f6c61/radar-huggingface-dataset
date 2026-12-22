# samaar/ast-finetuned-gtzan

## Resumen

`samaar/ast-finetuned-gtzan` es un modelo de clasificacion de audio basado en la arquitectura Audio Spectrogram Transformer (AST), obtenido mediante ajuste fino del checkpoint `MIT/ast-finetuned-audioset-10-10-0.4593` sobre el dataset GTZAN. El modelo resuelve la tarea de clasificacion de generos musicales a partir de segmentos de audio, transformando el espectrograma en una secuencia de parches que se procesa con un transformer estandar.

El modelo cuenta con 86.196.490 parametros y un tamano de repositorio de 0,3 GB en formato safetensors. Segun los resultados declarados por el autor en la model card, alcanza una precision (accuracy) de 0,94 en el conjunto de evaluacion de GTZAN, con una perdida de 0,2111. Es relevante como ejemplo de ajuste fino de un modelo de audio preentrenado en AudioSet para una tarea especifica de clasificacion musical, y por su licencia permisiva BSD-3-Clause.

El autor publica el modelo sin descripciones detalladas de uso previsto ni limitaciones, y la model card indica explicitamente "More information needed" en varias secciones, lo que limita la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST) |
| Parametros totales | 86.196.490 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada basada en espectrogramas de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | bsd-3-clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Audio Spectrogram Transformer (AST), un transformer de vision adaptado a audio que divide el espectrograma de Mel en parches y los procesa como tokens. El checkpoint base `MIT/ast-finetuned-audioset-10-10-0.4593` fue preentrenado en AudioSet, y este modelo se obtiene mediante ajuste fino supervisado sobre el dataset GTZAN (clasificacion de generos musicales).

Los hiperparametros de entrenamiento documentados son: learning rate 3e-05, train batch size 8, eval batch size 8, gradient accumulation steps 2 (batch total 16), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 50 pasos de warmup, 10 epocas, seed 42 y precision mixta nativa (AMP). El entrenamiento se realizo con Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. No se documenta el numero de tokens ni la composicion detallada del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de clasificacion).

## Capacidades

- Clasificacion de audio: identifica generos musicales a partir de segmentos de audio (tarea principal para la que fue ajustado).
- Procesamiento de espectrogramas de Mel mediante parches tipo vision transformer.
- Inferencia con la libreria Transformers (pipeline `audio-classification`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto.
- No dispone de modo de razonamiento (thinking) ni capacidades de vision o audio generativo.

## Casos de uso

- Clasificacion automatica de generos musicales en bibliotecas y catalogos: el modelo puede etiquetar pistas de audio en 10 generos de GTZAN, adecuado para organizacion de colecciones musicales y sistemas de recomendacion basados en genero.
- Etiquetado de audio en plataformas de streaming: integrado en pipelines de ingestion para asignar genero a nuevas pistas antes de la curacion humana, gracias a su precision declarada de 0,94 en GTZAN.
- Analisis de contenido para estudios musicologicos: permite clasificar corpus de audio de forma automatizada para investigaciones sobre distribucion de generos.
- Filtrado y moderacion de contenido musical: deteccion de generos en entornos donde se requiere categorizar audio subido por usuarios.
- Prototipado rapido de sistemas de recuperacion musical: como componente de un pipeline de busqueda por similitud donde el genero actua como filtro previo.
- Evaluacion comparativa de modelos de audio: sirve como referencia de ajuste fino de AST sobre GTZAN para comparar con otros enfoques de clasificacion musical.
- Integracion en aplicaciones de DJ y mezcla automatica: clasificacion de pistas para seleccionar transiciones coherentes por genero.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Audio Classification | GTZAN (marsyas/gtzan) | Accuracy | 0,94 |

Evolucion del entrenamiento (segun la model card):

| Epoca | Training Loss | Validation Loss | Accuracy |
|---|---|---|---|
| 1 | 1,1906 | 0,5817 | 0,81 |
| 2 | 0,5166 | 0,6839 | 0,81 |
| 3 | 0,2945 | 0,4155 | 0,90 |
| 4 | 0,2005 | 0,3870 | 0,87 |
| 5 | 0,1731 | 0,2746 | 0,90 |
| 6 | 0,1237 | 0,4607 | 0,85 |
| 7 | 0,0163 | 0,2475 | 0,92 |
| 8 | 0,0273 | 0,2420 | 0,92 |
| 9 | 0,0239 | 0,2054 | 0,93 |
| 10 | 0,0153 | 0,2111 | 0,94 |

Resultado final en el conjunto de evaluacion: perdida 0,2111 y accuracy 0,94. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1 GB en precision FP32 (86,2 M de parametros, ~345 MB de pesos mas activaciones), y alrededor de 0,4-0,6 GB en FP16/BF16. El tamano del repositorio es de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3050 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Transformers (pipeline `audio-classification`), endpoints de Hugging Face, y exportacion a ONNX o TorchScript para optimizacion. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de clasificacion de audio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento GTZAN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samaar/ast-finetuned-gtzan | 86,2 M | espectrogramas de audio | 0,94 accuracy (declarado) | BSD-3-Clause | Hugging Face |
| MIT/ast-finetuned-audioset-10-10-0.4593 | ~86 M | espectrogramas de audio | no disponible (preentrenado en AudioSet) | BSD-3-Clause | Hugging Face |
| Modelos de clasificacion musical CNN (p. ej. Musicnn) | no disponible | audio | no disponible | no disponible | no disponible |

La comparativa se limita al checkpoint base del que deriva este modelo, ya que no se dispone de datos verificados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Documentacion incompleta: la model card indica "More information needed" en descripcion, usos previstos, limitaciones y datos de entrenamiento.
- Sesgos conocidos: no disponibles; el dataset GTZAN tiene solo 10 generos y 1000 pistas, lo que limita la generalizacion a otros generos o dominios musicales.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en audio fuera de la distribucion de GTZAN.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada es audio y la salida son etiquetas de genero. No se documenta la duracion maxima de audio soportada.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribucion y sin endoso; revisar los terminos del dataset GTZAN y del modelo base.
- Caveats para produccion: los resultados de 0,94 accuracy son declarados por el autor y no verificados; el modelo tiene 0 descargas y 0 likes, sin evidencia de uso en produccion; el dataset GTZAN presenta problemas conocidos de duplicados y sesgos de genero que pueden afectar el rendimiento real.

## Enlaces

- Hugging Face: https://huggingface.co/samaar/ast-finetuned-gtzan
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Dataset GTZAN: https://huggingface.co/datasets/marsyas/gtzan

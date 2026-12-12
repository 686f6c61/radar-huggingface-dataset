# nikolaenk0/distilhubert-finetuned-gtzan

## Resumen

distilhubert-finetuned-gtzan es un modelo de clasificacion de audio obtenido mediante fine-tuning del checkpoint ntu-spml/distilhubert sobre el dataset GTZAN, un corpus de referencia para la clasificacion de generos musicales compuesto por 1000 fragmentos de audio de 30 segundos distribuidos en 10 generos. Lo desarrolla el usuario nikolaenk0 y se publica bajo licencia Apache 2.0. El modelo resuelve la tarea de asignar un genero musical a un fragmento de audio, empleando la representacion latente aprendida por DistilHuBERT.

DistilHuBERT es una version destilada de HuBERT, un transformer de representacion de habla auto-supervisado. Al destilarse, reduce sustancialmente el numero de parametros y el coste computacional del modelo original manteniendo buena parte de su capacidad representacional, lo que lo convierte en una base habitual para tareas de clasificacion de audio con recursos limitados. Este checkpoint concreto anade una cabeza de clasificacion de 10 clases sobre esa base.

El modelo es relevante como ejemplo de pipeline de fine-tuning ligero: 23,7 millones de parametros, un repo de 0,2 GB y dos epocas de entrenamiento. No obstante, sus resultados son modestos (accuracy de 0,65 en el conjunto de evaluacion) y la model card esta practicamente sin documentar, por lo que debe tratarse como un experimento reproducible mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (DistilHuBERT, destilacion de HuBERT) con cabeza de clasificacion de audio |
| Parametros totales | 23.691.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de PyTorch, sin valores publicados) |
| Idiomas soportados | no disponible (tarea de clasificacion musical, no dependiente de idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es DistilHuBERT, un transformer destilado a partir de HuBERT que aprende representaciones de audio de forma auto-supervisada y que se emplea habitualmente como extractor de caracteristicas para tareas de habla y audio. Sobre esa base se anade una cabeza de clasificacion para las 10 clases de genero de GTZAN. El modelo final tiene 23,7 millones de parametros y ocupa 0,2 GB en el repositorio.

El fine-tuning se realizo con el Trainer de Transformers (version 5.24.1), PyTorch 2.14.1+cu130, Datasets 3.6.0 y Tokenizers 0.23.3. Los hiperparametros declarados son: learning rate de 5e-05, batch de entrenamiento y evaluacion de 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con warmup del 10 %, 2 epocas y AMP nativo. El entrenamiento consta de 226 pasos (113 por epoca). La model card no documenta la composicion del dataset, el preprocesado de audio ni si hubo aumentacion de datos.

## Capacidades

- Clasificacion de audio en 10 clases de genero musical (el etiquetado concreto de las clases no esta documentado en la model card, pero corresponde a las clases de GTZAN).
- Extraccion de representaciones de audio mediante el encoder DistilHuBERT subyacente.
- Inferencia ligera: 23,7 millones de parametros permiten ejecucion en CPU y en GPU de gama baja.
- Integracion con el pipeline `audio-classification` de Transformers.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo exclusivamente discriminativo de audio.
- No se documentan capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Clasificacion de genero musical en catalogos pequenos: dado un fragmento de audio, el modelo devuelve la distribucion de probabilidad sobre las 10 clases de GTZAN, util para etiquetado preliminar de bibliotecas musicales.
- Prototipado rapido de pipelines de audio: al ser un modelo de 0,2 GB, permite montar un servicio de clasificacion en minutos con el pipeline de Transformers y validar la viabilidad de una tarea antes de invertir en modelos mayores.
- Filtrado y organizacion de archivos de audio personales: clasificacion automatica de una coleccion musical por genero para generar playlists o metadatos.
- Baseline en investigacion: punto de partida reproducible (semilla 42, hiperparametros publicados) para comparar tecnicas de fine-tuning sobre DistilHuBERT en tareas de musica.
- Educacion y demos: ejemplo didactico de fine-tuning de un modelo de audio con el Trainer de Hugging Face, con curvas de perdida y accuracy documentadas por epoca.
- Despliegue en entornos con recursos limitados: inferencia en CPU o en GPU consumer para clasificacion de audio en tiempo casi real, dado el reducido tamano del modelo.
- Deteccion de genero en herramientas de recomendacion de bajo coste: como componente de un sistema de recomendacion que necesite una senal barata de genero musical.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | gtzan | train (segun model-index) | 0,65 |
| Loss (evaluacion) | gtzan | evaluacion | 1,3823 |

Evolucion del entrenamiento declarada:

| Epoca | Paso | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1,0 | 113 | 1,7158 | 1,6568 | 0,55 |
| 2,0 | 226 | 1,3364 | 1,3823 | 0,65 |

No se han publicado otros resultados de benchmarks en la informacion disponible. Conviene senalar que el model-index declara el split `train` para la metrica, lo que genera ambiguedad sobre si el 0,65 corresponde realmente al conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (23,7 millones de parametros, aproximadamente 95 MB de pesos); en FP16 alrededor de 50 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; A100, H100 o RTX 4090 son innecesarias para este modelo.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, etc.) y tambien en CPU.
- Opciones de despliegue: pipeline `audio-classification` de Transformers, vLLM no aplica (no es un modelo generativo), ONNX Runtime o TorchScript para optimizacion, y servicios de inferencia de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy GTZAN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilhubert-finetuned-gtzan | 23,7 M | Clasificacion de audio | 0,65 (declarado, no verificado) | Apache 2.0 | Hugging Face |
| ntu-spml/distilhubert | no disponible | Representacion de audio (base) | no aplica (no clasificador) | no disponible en la informacion | Hugging Face |
| Alternativas de clasificacion musical de mayor tamano | no disponible | Clasificacion de audio | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Accuracy de 0,65: un 35 % de error en la clasificacion de genero es insuficiente para la mayoria de aplicaciones en produccion.
- Model card practicamente vacia: no se documentan composicion del dataset, preprocesado, aumentacion ni limitaciones, lo que dificulta la reproducibilidad.
- Ambiguedad en la metrica: el model-index declara el split `train`, por lo que no esta claro que el 0,65 sea una evaluacion limpia.
- Solo 2 epocas de entrenamiento: el modelo parece infraentrenado; la perdida de validacion sigue descendiendo al final del entrenamiento.
- Sesgos conocidos: no documentados; GTZAN tiene sesgos conocidos hacia ciertos generos y posible contaminacion entre splits, lo que puede inflar o distorsionar los resultados.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si puede producir clasificaciones erroneas con alta confianza en generos ambiguos o en audio fuera de distribucion.
- Limitaciones de idioma: no aplica; la tarea es musical, no linguistica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y del dataset GTZAN, que puede tener restricciones propias.
- Para produccion: no recomendado sin un reentrenamiento y una evaluacion rigurosa sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikolaenk0/distilhubert-finetuned-gtzan
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Dataset GTZAN: https://huggingface.co/datasets/gtzan
- Documentacion del pipeline de clasificacion de audio de Transformers: https://huggingface.co/docs/transformers/tasks/audio_classification

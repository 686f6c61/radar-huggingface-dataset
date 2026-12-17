# novetic/frame-v1

## Resumen

Novetic Frame v1 es una red neuronal pequena publicada por novetic bajo licencia Apache 2.0, disenada para una tarea muy concreta: localizar un unico digito manuscrito de 8 x 8 pixeles sobre un lienzo en escala de grises de 16 x 16. El modelo no es un modelo de lenguaje ni un detector de objetos generico: evalua las 81 ventanas posibles de 8 x 8 dentro del lienzo y devuelve la caja delimitadora (izquierda, arriba, derecha, abajo, con limite superior exclusivo) que contiene el digito.

El repositorio de Hugging Face ocupa 0.0 GB y los metadatos del Hub indican 3.168 parametros de pesos completos, lo que lo situa en la categoria de modelos de investigacion extremadamente ligeros, ejecutables en CPU con Python y NumPy. La model card lo describe como "Research release 1.0" y advierte explicitamente de que solo funciona con entradas que contengan exactamente un digito de 8 x 8 sobre un lienzo de 16 x 16, y de que no puede detectar objetos en fotografias reales.

Su relevancia es limitada fuera del ambito academico y de la docencia: sirve como ejemplo reproducible de una tarea controlada de localizacion con datos UCI optdigits, con codigo de inferencia personalizado (`model.py`) y sin pipeline de Transformers ni demo alojada. No hay informacion sobre arquitectura concreta, contexto, idiomas ni cuantizacion, por lo que varios campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequena propietaria (detalles no disponibles); evalua 81 ventanas de 8 x 8 sobre lienzo de 16 x 16 |
| Parametros totales | 3.168 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada fija de 16 x 16 pixeles en escala de grises) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | Apache 2.0 (codigo y pesos); los datasets originales conservan sus licencias |
| Formato de pesos | safetensors |
| Entrada | Lienzo en escala de grises de 16 x 16 con un unico digito de 8 x 8 |
| Salida | Caja delimitadora (izquierda, arriba, derecha, abajo; limite superior exclusivo) |
| Inferencia | Codigo local personalizado (`model.py`), sin pipeline de Transformers ni API alojada |
| Entorno de referencia | Python 3.12, OpenBLAS y OpenMP con dos hilos en CPU |

## Arquitectura y entrenamiento

La model card indica que se trata de "one small neural network" que puntua ("ranks") las 81 ventanas de 8 x 8 posibles dentro de un lienzo de 16 x 16 en escala de grises. No se especifica el tipo de capas, el numero de capas, las funciones de activacion ni si hay cabezas de regresion o clasificacion; solo se conoce el recuento de 3.168 parametros de pesos completos segun los metadatos del Hub. El modelo asume que hay exactamente un digito de 8 x 8 y no puede rechazar imagenes vacias ni identificar objetos arbitrarios.

El entrenamiento se realizo con 3.823 ejemplos de `optdigits.tra` del dataset Optical Recognition of Handwritten Digits de UCI (Alpaydin y Kaynak, CC BY 4.0), usando `optdigits.tes` como split de referencia separado. El codigo de entrenamiento se distribuye en `model.py` y `requirements.txt`, verifica los datos y se niega a sobrescribir pesos existentes; las ejecuciones de referencia usaron dos hilos de OpenBLAS y OpenMP en CPU. No se mencionan RLHF, DPO, tecnicas de decodificacion especulativa ni innovaciones de atencion. Los pesos distribuidos usan solo datos de UCI y no incluyen imagenes de MNIST.

## Capacidades

- Localizacion de un unico digito manuscrito de 8 x 8 pixeles sobre un lienzo de 16 x 16 en escala de grises.
- Puntuacion de las 81 ventanas candidatas de 8 x 8 y devolucion de la caja delimitadora con coordenadas izquierda, arriba, derecha y abajo (limite superior exclusivo).
- Inferencia local sin servicio alojado ni clave de API, mediante codigo Python personalizado (`model.py`) y NumPy.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No tiene modo de pensamiento, vision general, audio ni video. La model card menciona que para ejemplos de audio hay que aportar un `digit.wav` propio, pero no se describe ninguna capacidad de audio del modelo.
- No puede detectar objetos en fotografias reales ni rechazar imagenes vacias.

## Casos de uso

- Docencia y practicas de vision por computador: el modelo sirve como ejemplo minimo y reproducible de una tarea de localizacion controlada, con codigo de entrenamiento e inferencia incluidos y un dataset publico de UCI.
- Validacion de pipelines de preprocesado: permite comprobar que el centrado y el escalado de un digito a 8 x 8 sobre un lienzo de 16 x 16 son correctos, ya que la model card senala que una conversion previa que estiraba los digitos horizontalmente solo alcanzaba un solapamiento medio de 0,469.
- Reproduccion de experimentos academicos: el script `evaluate.py` permite replicar la evaluacion sobre las primeras 10.000 imagenes de entrenamiento de MNIST como referencia externa, tras el desarrollo sobre el split de test de MNIST.
- Pruebas de integracion de inferencia local en CPU: al ejecutarse con Python 3.12, OpenBLAS y OpenMP con dos hilos, sirve para validar entornos de ejecucion ligeros sin GPU.
- Generacion de datos sinteticos de entrenamiento: el modelo puede usarse para etiquetar lienzos sinteticos con un digito de 8 x 8 colocado en posicion conocida y comparar la caja predicha con la ground truth.
- Estudio de robustez frente a ruido: la evaluacion sobre fondos sinteticos ruidosos (10.000 digitos de MNIST, 6.805 cajas exactas y 9.356 con solapamiento >= 0,5) permite analizar la degradacion del rendimiento al aumentar el ruido.
- Referencia para comparar metodos de localizacion: al ser un modelo de 3.168 parametros con una tarea acotada, sirve como linea base frente a enfoques mas complejos en el mismo problema controlado.

## Benchmarks y rendimiento

| Evaluacion | Conjunto | Resultado |
|---|---|---|
| Cajas exactas | 1.797 digitos de held-out sobre fondos sinteticos ruidosos, posiciones aleatorias | 1.721 exactas (95,8 %) |
| Solapamiento >= 0,5 (IoU) | Mismo conjunto de 1.797 digitos | Todas (1.797) con al menos 0,5 de IoU |
| Solapamiento medio (IoU) | Mismo conjunto de 1.797 digitos | 0,9906 |
| Cajas exactas | 10.000 digitos de MNIST sobre lienzos sinteticos mas ruidosos | 6.805 exactas (68,05 %) |
| Solapamiento >= 0,5 (IoU) | Mismos 10.000 digitos de MNIST | 9.356 (93,56 %) |
| Solapamiento medio (IoU) | Mismos 10.000 digitos de MNIST | 0,893 |
| Conversion previa con estirado horizontal | Split de test de MNIST | 0,469 de solapamiento medio |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 3.168 parametros el modelo cabe holgadamente en memoria de CPU y no requiere GPU.
- GPU recomendadas: no aplica; la model card describe ejecuciones de referencia en CPU con OpenBLAS y OpenMP (dos hilos).
- Cabe en GPU de consumo: si, en cualquier GPU, aunque no es necesario.
- Opciones de despliegue: codigo local personalizado (`model.py`) con Python 3.12 y `requirements.txt`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI, y no se ofrece pipeline de Transformers ni demo alojada.
- Latencia y throughput estimados: no disponibles. La inferencia evalua 81 ventanas de 8 x 8 por imagen, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. El modelo es una red neuronal de 3.168 parametros para una tarea de localizacion muy restringida (un digito de 8 x 8 sobre lienzo de 16 x 16), por lo que no es directamente comparable con detectores de objetos genericos ni con modelos de lenguaje. Como referencias del mismo dominio de datos se pueden citar los clasificadores clasicos entrenados sobre UCI optdigits o MNIST, pero no se dispone de sus metricas de localizacion en esta informacion.

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Novetic Frame v1 | 3.168 | Localizacion de un digito 8 x 8 en lienzo 16 x 16 | Apache 2.0 | Hugging Face, inferencia local |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La entrada debe contener exactamente un digito de 8 x 8 sobre un lienzo de 16 x 16 en escala de grises; cualquier otra configuracion queda fuera del dominio de uso.
- No puede detectar objetos en fotografias reales ni identificar objetos arbitrarios.
- No puede rechazar imagenes vacias: siempre devuelve una caja.
- El centrado y el escalado son criticos: una conversion previa que estiraba los digitos horizontalmente redujo el solapamiento medio a 0,469 en el split de test de MNIST.
- La evaluacion se realizo sobre fondos sinteticos ruidosos, una tarea controlada mucho mas facil que la deteccion en fotografias reales, segun la propia model card.
- No se dispone de informacion sobre sesgos; al entrenarse solo con 3.823 ejemplos de UCI optdigits, la generalizacion a otros estilos de escritura o resoluciones no esta caracterizada.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero el modelo siempre produce una caja aunque no haya digito presente.
- Restricciones de licencia: codigo y pesos bajo Apache 2.0; los datasets originales (UCI optdigits, CC BY 4.0; MNIST, con su propia licencia) conservan sus terminos.
- No hay demo alojada, API ni pipeline de Transformers; el despliegue exige revisar `model.py` e instalar dependencias en un entorno Python 3.12 aislado.
- Los pesos distribuidos se entrenaron solo con datos de UCI y no incluyen imagenes de MNIST; la evaluacion con MNIST usa las primeras 10.000 imagenes de entrenamiento como referencia externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/novetic/frame-v1
- Notas de version: https://huggingface.co/novetic/frame-v1/blob/main/RELEASE_NOTES.md
- Archivos y versiones: https://huggingface.co/novetic/frame-v1/tree/main
- Dataset UCI Optical Recognition of Handwritten Digits (DOI): https://doi.org/10.24432/C50P49
- Licencia CC BY 4.0 del dataset UCI: https://creativecommons.org/licenses/by/4.0/
- Descarga ZIP del dataset UCI: https://archive.ics.uci.edu/static/public/80/optical+recognition+of+handwritten+digits.zip
- Imagenes de MNIST (train-images-idx3-ubyte.gz): https://ossci-datasets.s3.amazonaws.com/mnist/train-images-idx3-ubyte.gz
- Etiquetas de MNIST (train-labels-idx1-ubyte.gz): https://ossci-datasets.s3.amazonaws.com/mnist/train-labels-idx1-ubyte.gz

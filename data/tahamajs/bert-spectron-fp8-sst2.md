# tahamajs/bert-spectron-fp8-sst2

## Resumen

`tahamajs/bert-spectron-fp8-sst2` es un checkpoint derivado de `bert-base-uncased` en el que el autor ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `spectron_fp8`, una atencion subcuadratica (complejidad efectiva $O(N)$ u $O(N \log N)$) implementada en la libreria NeuralOps. El modelo esta especializado en clasificacion binaria de sentimiento (tarea SST-2 del benchmark GLUE) y se distribuye como un paquete modular de pesos de atencion y cabeza de clasificacion en FP16 de aproximadamente 55 MB, que se reconstruye sobre los pesos congelados de BERT-Base en tiempo de carga.

La relevancia del checkpoint es doble: por un lado, demuestra un flujo de destilacion de representaciones en cache (sin asignar VRAM al modelo profesor) ejecutado en una unica RTX 3090 de 24 GB en 55,5 segundos y 112 pasos de optimizacion; por otro, publica la curva completa de destilacion, mostrando que el estudiante pre-destilacion cae a 52,18 % de accuracy en SST-2 y recupera hasta 86,01 % tras la destilacion, frente al 91,63 % del profesor `bert-base-uncased`.

Se trata de un experimento de investigacion reproducible mas que de un modelo listo para produccion: la licencia es MIT, el unico idioma declarado es ingles y el pipeline es `text-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion subcuadratica `spectron_fp8` en las 12 capas |
| Parametros totales | 110 M (base BERT-Base); el repo almacena solo los parametros de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; heredada de BERT-Base (512 tokens) |
| Tipos de cuantizacion | FP16 para los pesos de atencion serializados; el resto de pesos base en su formato original |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) con codigo remoto (`modeling_neuralops_bert.py`, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, 768 dimensiones ocultas, 110 M de parametros) y reemplaza la atencion multi-cabeza estandar por `spectron_fp8`, un mecanismo de atencion subcuadratica de la NeuralOps Library. El autor declara una complejidad operativa efectiva de $O(N)$ u $O(N \log N)$ frente a la $O(N^2)$ de la MHA clasica, lo que en teoria reduce el coste computacional en secuencias largas. Los pesos base de BERT permanecen congelados y se inicializan desde el Hub en el momento de la carga; el repositorio solo contiene los pesos de atencion destilados y la cabeza de clasificacion.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": las representaciones del profesor se precalculan y almacenan en disco, de modo que la destilacion no requiere mantener el profesor en memoria de GPU. El proceso se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB) en 112 pasos de optimizacion, divididos en una etapa de alineamiento de subespacio oculto y una segunda etapa con perdida KL sobre logits mas entropia cruzada de la tarea. La duracion total fue de 55,5 segundos, con un throughput efectivo de 16.538,3 tokens/s y un pico de VRAM de 15.866 MB. El dataset de evaluacion y ajuste es la tarea SST-2 de GLUE (872 muestras de validacion para la clasificacion binaria).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre la tarea SST-2.
- Codificacion de secuencias con atencion subcuadratica de coste $O(N)$ u $O(N \log N)$.
- Carga modular: reconstruye el modelo completo a partir de los pesos base de `bert-base-uncased` mas los pesos de atencion destilados.
- Compatibilidad con `AutoModelForSequenceClassification` de Hugging Face Transformers mediante `trust_remote_code=True`.
- API de carga de alto nivel via `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios en ingles: el modelo devuelve una etiqueta binaria con la cabeza de clasificacion ajustada en SST-2, adecuado para pipelines de moderacion o monitorizacion de opinion a gran escala.
- Clasificacion de tickets o correos de soporte en ingles: se puede usar como primer filtro para separar quejas de mensajes neutros o positivos antes de un enrutado mas fino.
- Investigacion sobre atencion subcuadratica: el checkpoint sirve como referencia reproducible para comparar mecanismos `spectron_fp8` frente a MHA estandar en tareas GLUE, con la curva de destilacion publicada.
- Destilacion de bajo coste en hardware consumer: el protocolo de representaciones en cache permite reproducir el experimento completo en una unica RTX 3090 con un pico de 15,8 GB de VRAM.
- Prototipado de modelos BERT modulares: el formato `attention_only_fp16` de ~55 MB facilita iterar sobre variantes de atencion sin duplicar los 450 MB de pesos base en cada rama.
- Evaluacion de mecanismos de atencion en entornos academicos o de investigacion: el modelo expone la caida pre-destilacion (52,18 %) y la recuperacion post-destilacion (86,01 %), util para estudiar la sensibilidad de BERT a cambios en la atencion.

## Benchmarks y rendimiento

Evaluacion en la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`spectron_fp8`) | Modelo destilado |
|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 52,18 % | 86,01 % |
| Entropia cruzada de validacion | 0,2428 | Sin calibrar | 0,4375 |
| Delta de accuracy | — | — | +33,83 % |

Telemetria de entrenamiento: RTX 3090 24 GB, 55,5 s, 112 pasos, 16.538,3 tokens/s, pico de VRAM de 15.866 MB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ronda los 110 M de parametros (aproximadamente 220 MB en FP16 y 440 MB en FP32); los pesos descargados del repo son ~55 MB en FP16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia; el entrenamiento de destilacion se ejecuto en una RTX 3090 (24 GB) con un pico de 15.866 MB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; la libreria `neuralops` para carga modular; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras de inferencia; solo se reporta el throughput de entrenamiento (16.538,3 tokens/s en una RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-spectron-fp8-sst2` | 110 M (base) + atencion modular | 512 (heredado) | 86,01 % (validacion) | MIT | Hugging Face, codigo remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| BERT-Base ajustado en SST-2 (referencia) | 110 M | 512 | No disponible en la informacion | Apache 2.0 | Hugging Face |

El modelo destilado queda 5,62 puntos por debajo del profesor en SST-2, con una entropia cruzada de validacion mas alta (0,4375 frente a 0,2428), lo que refleja la perdida de calibracion tras sustituir la atencion cuadratica por `spectron_fp8`.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no se ha evaluado en otros idiomas.
- Especializado exclusivamente en clasificacion binaria de sentimiento; no genera texto ni cubre otras tareas.
- Accuracy de 86,01 % frente al 91,63 % del profesor: la sustitucion de atencion degrada la calidad unos 5,6 puntos en SST-2.
- Entropia cruzada de validacion de 0,4375 frente a 0,2428 del profesor: las probabilidades del estudiante estan peor calibradas, lo que puede afectar a umbrales de decision en produccion.
- Requiere `trust_remote_code=True` y la libreria `neuralops` (o el shim `modeling_neuralops_bert.py`) para inicializar los pesos base; no es un checkpoint autonomo de Transformers estandar.
- La carga depende de descargar `bert-base-uncased` por separado para reconstruir el modelo completo.
- Repositorio con muy pocas descargas (48) y sin likes: no hay evidencia de uso en produccion ni validacion independiente.
- No se documentan sesgos especificos; al heredar los pesos base de BERT-Base, arrastra los sesgos conocidos del preentrenamiento en ingles.
- El contexto maximo no se declara explicitamente; se asume el de BERT-Base (512 tokens), pero la atencion subcuadratica no se ha evaluado a longitudes superiores.
- Licencia MIT permisiva para uso comercial, pero el codigo remoto y la dependencia de NeuralOps deben revisarse antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-spectron-fp8-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Cita alternativa del modelo: https://huggingface.co/Hooshaai/bert-spectron-fp8-sst2

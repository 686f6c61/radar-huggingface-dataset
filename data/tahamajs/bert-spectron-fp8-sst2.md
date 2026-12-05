# tahamajs/bert-spectron-fp8-sst2

## Resumen

bert-spectron-fp8-sst2 es un checkpoint de BERT-Base (110 M de parametros) publicado por Taha Majlesi (usuario tahamajs) en el que se sustituyen los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `spectron_fp8` de la libreria NeuralOps, con complejidad efectiva subcuadratica (O(N) u O(N log N)). El modelo se ha destilado desde el `bert-base-uncased` original sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento) y esta pensado como demostracion de la "Attention Zoo" de NeuralOps: una coleccion de checkpoints con mecanismos de atencion alternativos sobre una base BERT congelada.

El interes practico es doble: por un lado, valida empiricamente que un mecanismo de atencion subcuadratico puede recuperar buena parte del rendimiento del profesor mediante destilacion (86,01 % de accuracy frente a 91,63 % del profesor, tras un pre-KD de solo 52,18 %); por otro, introduce un formato de serializacion modular "attention-only" en FP16 de aproximadamente 55 MB, que se apoya en los pesos congelados de `bert-base-uncased` descargados en tiempo de carga. El entrenamiento se ejecuto en una unica RTX 3090 en 55,5 segundos y 112 pasos de optimizacion.

Se trata de un modelo de investigacion y demostracion, no de un clasificador de produccion: su licencia MIT, su tamano reducido y su integracion con la API `neuralops` lo hacen adecuado para experimentar con atencion eficiente, no para desplegar en entornos criticos sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `spectron_fp8` (subcuadratica, O(N) u O(N log N)) en las 12 capas |
| Parametros totales | ~110 M (base BERT-Base congelada); pesos entrenados de atencion y cabeza de clasificacion en el repo (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de `bert-base-uncased`, 512 tokens por defecto, no confirmada en la model card) |
| Tipos de cuantizacion | pesos de atencion serializados en FP16 (`attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB); la base BERT se inicializa desde `bert-base-uncased` en tiempo de carga |
| Libreria | neuralops (con `trust_remote_code=True` en Transformers) |
| Tamano del repo | 0,1 GB |
| Tarea | clasificacion de texto (SST-2, binaria: negativo/positivo) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parametros) y reemplaza en cada capa el bloque de Multi-Head Attention estandar por el mecanismo `spectron_fp8`, que promete complejidad efectiva subcuadratica (O(N) u O(N log N)) frente a la O(N^2) de la atencion softmax clasica. Los pesos base de BERT permanecen congelados; solo se entrenan los parametros de atencion y la cabeza de clasificacion, que se serializan de forma modular en `attention_weights.safetensors` (FP16, ~55 MB). Un shim de codigo remoto (`modeling_neuralops_bert.py`) reconstruye el modelo completo al vuelo cargando la base desde el Hub.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol", una destilacion en dos etapas con representaciones del profesor cacheadas offline (sin VRAM adicional para el profesor): primero una alineacion de subespacio oculto y despues una combinacion de KL sobre logits y entropia cruzada de tarea. Se ejecuto sobre la particion de validacion de SST-2 (872 muestras) en una RTX 3090 de 24 GB, con 112 pasos de optimizacion, 55,5 segundos de duracion, throughput efectivo de 16 538,3 tokens/s y un pico de VRAM de 15 866 MB. No se documentan en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset mas alla de GLUE/SST-2 ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (SST-2): salida de 2 clases (0 = negativo, 1 = positivo).
- Razonamiento de lenguaje natural limitado al encoder BERT-Base subyacente; no es un modelo generativo.
- Atencion subcuadratica: en teoria permite procesar secuencias mas largas con menor coste computacional que la atencion cuadratica, aunque la model card no documenta experimentos con contextos superiores a los de BERT-Base.
- Integracion con la API `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model` para carga modular.
- Compatibilidad con `transformers.AutoModelForSequenceClassification` mediante `trust_remote_code=True`.
- Capacidades multilingues: no, solo ingles.
- Tool calling / function calling: no soportado (no es un modelo instructivo ni generativo).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Analisis de sentimiento en resenas de producto en ingles: clasificacion binaria positiva/negativa con un modelo de ~55 MB de pesos entrenados, adecuado para prototipos y pipelines ligeros donde no se requiere el rendimiento del BERT completo.
- Experimentacion con atencion eficiente: banco de pruebas para comparar `spectron_fp8` frente a atencion softmax estandar en tareas GLUE, midiendo precision, throughput y uso de memoria en una unica GPU consumer.
- Destilacion de bajo coste: ejemplo reproducible de destilacion con representaciones cacheadas offline (sin VRAM de profesor) que se puede replicar en una RTX 3090 en menos de un minuto para otras tareas de clasificacion.
- Investigacion academica sobre mecanismos de atencion subcuadraticos: base para estudiar si la perdida de precision (91,63 % a 86,01 %) se compensa con ganancias de eficiencia en secuencias largas.
- Prototipado rapido de clasificadores de texto: su tamano reducido y su licencia MIT permiten integrarlo en notebooks y entornos de desarrollo sin aprovisionar GPUs de gama alta.
- Docencia y divulgacion: ejemplo didactico de serializacion modular de pesos, destilacion en dos etapas y evaluacion sobre GLUE.
- Evaluacion comparativa de la "Attention Zoo" de NeuralOps: punto de referencia para medir otros mecanismos de atencion alternativos sobre la misma base BERT.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la particion de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`spectron_fp8`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 52,18 % | 86,01 % | +33,83 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,4375 | convergido |

Telemetria de entrenamiento (RTX 3090, 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 55,5 s |
| Pasos de optimizacion | 112 |
| Throughput efectivo | 16 538,3 tokens/s |
| Pico de VRAM | 15 866 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo (base BERT-Base + atencion destilada) ocupa aproximadamente 450 MB en FP32 y ~220 MB en FP16; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado uso una NVIDIA GeForce RTX 3090 (24 GB, Ampere, Tensor Cores).
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API `neuralops.hub`, y en teoria `vLLM`/`TGI`/`llama.cpp`/`Ollama` solo si se exporta a un formato compatible, lo cual no esta documentado.
- Latencia y throughput: no se documentan cifras de inferencia; en entrenamiento se alcanzaron 16 538,3 tokens/s con un pico de 15 866 MB de VRAM en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-spectron-fp8-sst2 | ~110 M (55 MB de pesos entrenados) | no disponible (heredado de BERT-Base) | 86,01 % | MIT | Hugging Face |
| bert-base-uncased (profesor) | 110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased-finetuned-sst-2 | 66 M | 512 tokens | ~91 % (referencia publica) | Apache 2.0 | Hugging Face |
| RoBERTa-base fine-tuned SST-2 | 125 M | 512 tokens | ~94-95 % (referencia publica) | MIT | Hugging Face |

Las cifras de DistilBERT y RoBERTa son referencias publicas habituales y no se han verificado contra la model card de este repositorio; se incluyen solo como orientacion. El modelo de este repositorio no supera a los clasificadores BERT estandar en precision, pero su interes esta en el mecanismo de atencion subcuadratico y en el formato modular de pesos.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas, lo que limita su uso en entornos multilingues.
- Tarea unica: clasificacion binaria de sentimiento (SST-2); no es un modelo generativo ni instructivo.
- Perdida de precision frente al profesor: 86,01 % frente a 91,63 % (delta de -5,62 puntos), insuficiente para muchos casos de produccion.
- Riesgo de alucinacion y sesgos: hereda los sesgos de `bert-base-uncased` y del dataset SST-2; no se documentan analisis de sesgo ni evaluaciones de robustez.
- Dependencia de codigo remoto: requiere `trust_remote_code=True` y la libreria `neuralops`, lo que introduce riesgo de seguridad y de mantenimiento a largo plazo.
- Contexto no confirmado: la model card no especifica la longitud maxima de secuencia soportada por el mecanismo `spectron_fp8`; se asume la de BERT-Base (512 tokens) sin garantia.
- Pesos incompletos por diseno: el repositorio solo contiene los pesos de atencion y la cabeza de clasificacion; la base BERT se descarga aparte, lo que anade una dependencia externa en el despliegue.
- Sin benchmarks adicionales: no hay evaluacion en otras tareas GLUE ni en dominios fuera de SST-2.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio objetivo antes de produccion.
- Modelo de investigacion: con 111 descargas y 0 likes en el momento de la consulta, no hay evidencia de uso extensivo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-spectron-fp8-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/glue
- Dataset SST-2: https://huggingface.co/datasets/sst2

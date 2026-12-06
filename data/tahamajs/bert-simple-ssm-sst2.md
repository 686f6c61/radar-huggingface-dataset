# tahamajs/bert-simple-ssm-sst2

## Resumen

`tahamajs/bert-simple-ssm-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que el autor (Taha Majlesi, proyecto NeuralOps) ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por un mecanismo denominado `simple_ssm`, de complejidad subcuadratica (O(N) u O(N log N)). El modelo se ha afinado y destilado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE, y se distribuye como pesos modulares de atencion en FP16 (~55 MB) que se aplican sobre los pesos congelados del BERT base original.

El interes del checkpoint no reside en su rendimiento absoluto, sino en su caracter de prueba de concepto: demuestra que es posible sustituir la atencion cuadratica por un mecanismo tipo SSM en un transformer preentrenado y recuperar parte de la capacidad predictiva mediante destilacion de representaciones en dos etapas (alineamiento de subespacio oculto y KL sobre logits mas entropia cruzada de tarea). El resultado es modesto: 61,58 % de accuracy en SST-2 frente al 91,63 % del profesor BERT-base, es decir, un delta de +11,58 puntos sobre el estudiante sin destilar (50,00 %, equivalente a azar en una tarea binaria).

Se trata de un artefacto de investigacion, no de un modelo listo para produccion: la libreria `neuralops` es necesaria para cargarlo, la licencia es MIT y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atencion sustituida por `simple_ssm` (subcuadratica) |
| Parametros totales | ~110 M (base BERT-base-uncased); pesos publicados: solo atencion + cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base-uncased, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 (pesos de atencion serializados en `attention_weights.safetensors`) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (atencion-only FP16); requiere `trust_remote_code=True` o la libreria `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, ~110 M parametros) y reemplaza en todas las capas el bloque de multi-head attention estandar por el mecanismo `simple_ssm` de la libreria NeuralOps, con complejidad efectiva O(N) u O(N log N) frente a O(N^2) de la atencion cuadratica. Los pesos base permanecen congelados; solo se entrenan y publican los parametros de atencion y la cabeza de clasificacion, lo que explica el tamano reducido del repositorio (~55 MB) frente a los ~450 MB del BERT base completo.

El entrenamiento sigue el protocolo "Cached Representation Distillation" de NeuralOps, en dos etapas: primero un alineamiento de subespacio de estados ocultos y despues una combinacion de KL sobre logits del profesor mas entropia cruzada de la tarea. Se ejecuto en una NVIDIA RTX 3090 (24 GB) con 393 pasos de optimizacion, 48,9 segundos de duracion total, throughput de 65.805,6 tokens/s y un pico de VRAM de 5.432 MB, sin asignar VRAM al profesor gracias al cacheado offline de representaciones. El conjunto de evaluacion es el split de validacion de SST-2 (872 muestras binarias).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, unica tarea para la que se ha entrenado y evaluado.
- Inferencia con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`, o mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert`.
- Carga modular: reconstruye el BERT base congelado y aplica encima los pesos de atencion destilados.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no, solo ingles.
- No se documentan capacidades de razonamiento multi-paso ni de function calling.

## Casos de uso

- Investigacion sobre atencion subcuadratica: sirve como punto de partida reproducible para medir el coste de sustituir MHA por un SSM en un transformer preentrenado, con protocolo de destilacion y numeros de referencia publicados.
- Analisis de sentimiento en ingles a baja escala: clasificacion de resenas o comentarios binarios cuando la precision no es critica y se prioriza un checkpoint ligero (~55 MB) sobre el BERT completo.
- Prototipado de pipelines de destilacion: el codigo y la configuracion permiten replicar las dos etapas (alineamiento oculto + KL/CE) sobre otras tareas GLUE.
- Benchmarking de eficiencia: comparar el coste computacional de `simple_ssm` frente a atencion cuadratica en secuencias largas dentro de un entorno controlado.
- Docencia y experimentacion: ejemplo didactico de cirugia modular de pesos y de serializacion attention-only en safetensors.
- Base para futuros fine-tunes: al mantener la interfaz de `AutoModelForSequenceClassification`, puede reutilizarse como inicializacion en experimentos de investigacion, siempre asumiendo su baja accuracy base (61,58 %).

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante sin destilar | Modelo destilado |
|---|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 50,00 % | 61,58 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,7462 |

Telemetria de entrenamiento (RTX 3090, 24 GB): 393 pasos, 48,9 s, 65.805,6 tokens/s, pico de VRAM 5.432 MB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para el modelo completo reconstruido (~110 M parametros), mas el overhead del runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en una RTX 3090. Tambien cabe en RTX 4090, RTX 3080, RTX 3060 o incluso CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requiere cargar el BERT base desde el Hub) o la API de `neuralops`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (65.805,6 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-simple-ssm-sst2` | ~110 M (atencion ~55 MB) | no disponible (heredado de BERT, 512) | 61,58 % | MIT | Hugging Face + `neuralops` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa cuantitativa solo puede establecerse con el profesor, ya que la model card no aporta cifras de los otros checkpoints SST-2.

## Limitaciones y advertencias

- Rendimiento muy por debajo del estado del arte en SST-2: 61,58 % frente al 91,63 % del profesor; una diferencia de 30 puntos la hace inadecuada para produccion real.
- Requiere `trust_remote_code=True` o la libreria `neuralops`, lo que implica ejecutar codigo remoto del autor; auditar antes de desplegar.
- Dependencia del BERT base congelado: la reconstruccion descarga `bert-base-uncased` desde el Hub, por lo que la inferencia no es completamente autocontenida.
- Solo ingles y solo clasificacion binaria de sentimiento; no sirve para otras tareas sin reentrenamiento.
- No hay documentacion sobre sesgos del modelo ni sobre su comportamiento fuera de SST-2; al derivar de BERT-base-uncased hereda los sesgos de su corpus de preentrenamiento.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si de calibracion deficiente: la entropia cruzada de validacion (0,7462) es alta en relacion con la accuracy.
- Licencia MIT permisiva para uso comercial, pero el modelo base BERT-base-uncased es Apache 2.0; conviene revisar la compatibilidad en despliegues comerciales.
- Proyecto de investigacion con 106 descargas y 0 likes en el momento de la consulta; sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-simple-ssm-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE

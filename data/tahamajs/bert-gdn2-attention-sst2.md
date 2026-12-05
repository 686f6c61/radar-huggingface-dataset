# tahamajs/bert-gdn2-attention-sst2

## Resumen

`tahamajs/bert-gdn2-attention-sst2` es un checkpoint experimental de BERT-Base en el que las doce capas de atencion softmax cuadratica han sido sustituidas por el mecanismo `gdn2_attention`, una atencion subcuadratica (complejidad efectiva O(N) u O(N log N)) implementada en la libreria NeuralOps. Lo desarrolla Taha Majlesi dentro del proyecto NeuralOps, y su proposito no es ofrecer un clasificador de sentimiento de produccion, sino servir como sonda empirica para medir si una atencion subcuadratica puede aproximar el comportamiento de la atencion cuadratica de BERT mediante destilacion de representaciones.

El modelo se evalua sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento, 872 muestras de validacion) y se distribuye como pesos de solo atencion en FP16 (unos 55 MB), que se recombinan en tiempo de carga con los pesos congelados de `bert-base-uncased`. La arquitectura base es BERT-Base (12 capas, 110 M de parametros, contexto de 512 tokens), pero el entrenamiento efectivo es minimo: 8 pasos de optimizacion en una RTX 3090 durante 65,3 segundos.

Su relevancia actual es metodologica y de investigacion: documenta de forma transparente un resultado negativo (accuracy del 49,08 % frente al 91,63 % del profesor), lo que lo convierte en un punto de referencia util para quien quiera reproducir o refutar experimentos de atencion subcuadratica sobre BERT. No es un modelo apto para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atencion `gdn2_attention` subcuadratica en lugar de MHA softmax |
| Parametros totales | 110 M (arquitectura base BERT-Base); los pesos distribuidos son solo de atencion y cabeza de clasificacion (~55 MB FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT-Base; no se especifica otra en la model card) |
| Tipos de cuantizacion | no disponible (los pesos se publican en FP16; no se documentan variantes GGUF, INT8 o INT4) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, solo atencion y cabeza de tarea); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y sustituye los bloques de multi-head attention por `gdn2_attention`, un mecanismo de la familia de atenciones subcuadraticas del "Attention Zoo" de NeuralOps. La model card declara complejidad efectiva O(N) u O(N log N) frente a la O(N²) de la atencion estandar, aunque no se aportan detalles matematicos del mecanismo ni del algoritmo de calculo. Los pesos se serializan de forma modular: solo se suben los parametros de atencion y la cabeza de clasificacion, y el codigo remoto (`modeling_neuralops_bert.py`) inicializa los pesos congelados de BERT-Base desde el hub y aplica los parametros destilados en tiempo de carga.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol", que cachea offline las representaciones del profesor para no ocupar VRAM adicional durante la destilacion. Se ejecuto en una NVIDIA RTX 3090 de 24 GB, con 8 pasos de optimizacion en dos etapas (alineamiento de subespacio oculto y luego KL sobre logits mas entropia cruzada de la tarea), una duracion total de 65,3 segundos, throughput de 1004,2 tokens/s y un pico de VRAM de 23 021 MB. No se documentan el volumen de datos de entrenamiento, la composicion del dataset (mas alla de GLUE/SST-2) ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, con la interfaz `AutoModelForSequenceClassification`.
- Extraccion de representaciones de texto mediante la torre BERT modificada, util para experimentos de alineamiento con el profesor.
- Carga modular: reconstruye el modelo completo a partir de los pesos de atencion y los pesos base congelados de `bert-base-uncased`.
- Integracion con la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un encoder de clasificacion.
- Capacidad multilingue: no, solo ingles.

## Casos de uso

- Reproduccion de experimentos de atencion subcuadratica: sirve como punto de partida para verificar si `gdn2_attention` puede igualar a la atencion softmax en BERT bajo el mismo protocolo de destilacion.
- Benchmark de destilacion de representaciones: el protocolo de cache offline del profesor es reutilizable para comparar otros mecanismos del Attention Zoo con el mismo presupuesto de computo.
- Analisis de degradacion de rendimiento: util para estudiar por que un estudiante subcuadratico colapsa a accuracy cercana al azar (49,08 %) tras solo 8 pasos, y para disenar experimentos con mas pasos o mas datos.
- Docencia e investigacion sobre eficiencia de transformers: ejemplo tangible de sustitucion modular de atencion sin reentrenar el backbone completo.
- Pruebas de integracion de la libreria NeuralOps: valida el flujo de carga modular con `trust_remote_code=True` y la reconstruccion de pesos desde el hub.
- Clasificacion de sentimiento en prototipos internos: solo como prueba de concepto, dado que su precision esta muy por debajo de un BERT fine-tuned estandar.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`gdn2_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 50,92 % | 49,08 % | -1,83 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,6984 | convergida |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo completo ocupa aproximadamente 0,5 GB en FP16 (110 M de parametros mas pesos de atencion); cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizo en una RTX 3090 de 24 GB con un pico de 23 021 MB, aunque ese consumo corresponde al protocolo de destilacion, no a la inferencia.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`load_surgeried_model`) y, potencialmente, ONNX u otros runtimes tras exportacion (no documentado). No se ofrece soporte nativo para vLLM, llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput: 1004,2 tokens/s durante el entrenamiento en RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-gdn2-attention-sst2` | 110 M (solo atencion publicada) | 512 | 49,08 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` fine-tuned en SST-2 | 110 M | 512 | 91,63 % (referencia del profesor) | Apache 2.0 | Hugging Face, estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face, estandar |
| `roberta-base` fine-tuned en SST-2 | 125 M | 512 | no disponible en esta ficha | MIT | Hugging Face, estandar |

Las cifras de los modelos alternativos no se han verificado en la informacion proporcionada; solo se incluye el 91,63 % del profesor porque aparece en la model card.

## Limitaciones y advertencias

- Rendimiento muy bajo: 49,08 % de accuracy en SST-2 equivale practicamente a clasificacion aleatoria en una tarea binaria; no debe usarse en produccion.
- Entrenamiento minimo: solo 8 pasos de optimizacion en 65 segundos, insuficiente para concluir nada sobre la viabilidad de `gdn2_attention`.
- Requiere `trust_remote_code=True`: ejecuta codigo remoto del autor, con el riesgo de seguridad asociado.
- Dependencia de pesos externos: la reconstruccion necesita descargar `bert-base-uncased` desde el hub; sin conexion o con el modelo base retirado, la carga falla.
- Solo ingles y solo clasificacion de sentimiento: no hay soporte multilingue ni otras tareas.
- Riesgo de sesgos heredados de BERT-Base y de SST-2 (dominio de resenas de cine), no evaluado en la model card.
- Riesgo de alucinacion no aplicable (no genera texto), pero si de predicciones no calibradas (entropia cruzada de 0,6984).
- Licencia MIT permite uso comercial, pero el estado experimental del checkpoint desaconseja cualquier despliegue real.
- No se documentan sesgos, evaluaciones de robustez ni pruebas fuera de SST-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-gdn2-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased

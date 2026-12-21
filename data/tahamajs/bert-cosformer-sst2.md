# tahamajs/bert-cosformer-sst2

## Resumen

`tahamajs/bert-cosformer-sst2` es un checkpoint derivado de `bert-base-uncased` en el que los bloques de atencion softmax cuadratica de sus 12 capas se han sustituido por el mecanismo `cosformer`, una atencion subcuadratica de complejidad efectiva O(N) u O(N log N). Lo publica el autor Taha Majlesi dentro de su proyecto NeuralOps (Attention Zoo), una biblioteca de atenciones subcuadraticas aplicadas a BERT y evaluadas sobre GLUE.

El modelo esta especializado en clasificacion binaria de sentimiento (tarea SST-2 de GLUE) y se ha obtenido mediante destilacion de representaciones en dos etapas (alineamiento de subespacio oculto y posterior KL de logits mas entropia cruzada de tarea) desde el propio `bert-base-uncased` como profesor. El resultado reportado es una precision del 91,51 % en la particion de validacion de SST-2, frente al 91,63 % del profesor, con una caida de 0,11 puntos porcentuales.

Su relevancia practica es doble: por un lado, demuestra que se puede sustituir la atencion cuadratica de un transformer encoder por una alternativa lineal manteniendo la precision en una tarea de clasificacion estandar; por otro, introduce un formato de serializacion modular ("attention-only") que solo sube los pesos de atencion y la cabeza de clasificacion en FP16 (unos 55 MB), reconstruyendo el resto del BERT base congelado en tiempo de carga. El repositorio ocupa 0,5 GB en total y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion `cosformer` (subcuadratica) en las 12 capas |
| Parametros totales | 110 M (base `bert-base-uncased`); el repo solo serializa pesos de atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 en los pesos de atencion serializados; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) mas reconstruccion del base congelado; requiere `trust_remote_code=True` |
| Libreria | `neuralops` (con shim compatible con `transformers`) |
| Tarea (pipeline) | `text-classification` (SST-2, binaria: 0 negativo, 1 positivo) |
| Modelo base | `google-bert/bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parametros) y reemplaza en todas ellas la atencion multi-cabeza softmax estandar, de coste O(N^2) en la longitud de secuencia, por el mecanismo `cosformer` de la libreria NeuralOps. Cosformer reformula la atencion como un producto lineal con una funcion de reindexacion basada en coseno que preserva la localidad y permite calcular la atencion en tiempo lineal o cuasi-lineal respecto a N, reduciendo el coste asintotico frente a la atencion cuadratica clasica.

El entrenamiento se realizo con el protocolo de destilacion de representaciones en cache de NeuralOps, disenado para no reservar VRAM del profesor en linea: las representaciones del profesor se almacenan offline y el estudiante se alinea con ellas. Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB (Ampere, Tensor Cores activos), con 144 pasos de optimizacion en dos etapas (alineamiento de subespacio oculto primero, KL de logits mas entropia cruzada de tarea despues), 47,9 s de duracion total, 24 617,9 tokens/s efectivos y un pico de VRAM de 13 512 MB. La evaluacion se hizo sobre la particion de validacion de SST-2 (872 muestras binarias).

La serializacion es modular: solo se publican los pesos de atencion entrenados y la cabeza de clasificacion en `attention_weights.safetensors` (FP16, ~55 MB); el shim `modeling_neuralops_bert.py` inicializa los pesos congelados del BERT base y aplica encima los parametros destilados. Esto reduce la huella de descarga frente a los ~450 MB de un checkpoint completo.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (SST-2): devuelve logits para las clases 0 (negativo) y 1 (positivo).
- Codificacion de secuencias con atencion subcuadratica `cosformer` en las 12 capas, con coste efectivo O(N) u O(N log N) frente a O(N^2).
- Extraccion de representaciones del encoder (utilizable como backbone para otras tareas de clasificacion o ajuste fino).
- Carga modular via `neuralops.hub.bert_zoo.load_pretrained_bert` y via `neuralops.hub.load_surgeried_model`, ademas de `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: es un encoder discriminativo especializado en clasificacion.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo clasifica cada texto en positivo o negativo con una precision reportada del 91,51 % en SST-2, suficiente para monitorizacion de reputacion o enrutado de tickets.
- Filtrado previo en pipelines de moderacion: usar el clasificador como primera etapa para separar comentarios con carga negativa antes de pasar a un modelo generativo o a revision humana, reduciendo coste computacional.
- Clasificacion de encuestas de satisfaccion (NPS, CSAT) a gran escala: inferencia por lotes con un encoder de 110 M de parametros que cabe en cualquier GPU consumer y procesa miles de textos por segundo.
- Investigacion en atencion subcuadratica: banco de pruebas reproducible para comparar `cosformer` frente a softmax estandar en una tarea GLUE concreta, con pesos de atencion aislados (~55 MB) que permiten iterar sobre el mecanismo sin reentrenar el backbone.
- Destilacion y experimentos de eficiencia: servir como estudiante o como referencia para validar protocolos de destilacion con representaciones en cache (sin VRAM del profesor) en entornos academicos con GPUs limitadas.
- Clasificacion de sentimiento en tiempo real en entornos con restricciones de memoria: al cargar solo 55 MB de pesos de atencion mas el BERT base congelado, el modelo es adecuado para despliegues en CPU o GPU de gama media.
- Etiquetado automatico de datasets de sentimiento: usar el modelo para preanotar corpus en ingles antes de una revision humana, aprovechando su precision cercana al profesor original.

## Benchmarks y rendimiento

Evaluacion reportada en la particion de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante `cosformer` pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision SST-2 | 91,63 % | 91,63 % | 91,51 % | -0,11 pp |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,3044 | convergida |

Telemetria de entrenamiento (RTX 3090 24 GB): 47,9 s, 144 pasos de optimizacion, 24 617,9 tokens/s efectivos, pico de VRAM de 13 512 MB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint serializado ocupa ~55 MB en FP16, pero al cargarse se reconstruye el BERT base congelado (~110 M de parametros, ~440 MB en FP32 o ~220 MB en FP16), por lo que la huella real en memoria ronda 0,5-1 GB segun precision y overhead de runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; el autor entreno en una RTX 3090 de 24 GB con un pico de 13,5 GB, pero la inferencia no requiere ese margen.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM; tambien es viable en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`; API de `neuralops.hub` (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se reportan cifras de inferencia; el unico dato de throughput es de entrenamiento (24 617,9 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-cosformer-sst2` | 110 M (atencion cosformer) | no disponible (heredado de BERT-base) | 91,51 % | MIT | Hugging Face, libreria `neuralops` |
| `bert-base-uncased` (profesor) | 110 M (atencion softmax) | 512 tokens | 91,63 % (reportado en la model card) | Apache 2.0 | Hugging Face, `transformers` |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` |
| `roberta-base` ajustado en SST-2 | 125 M | 512 tokens | no disponible en la informacion proporcionada | MIT | Hugging Face, `transformers` |

La comparativa se limita a los datos disponibles: el checkpoint `cosformer` iguala practicamente al profesor BERT-base en SST-2 con atencion subcuadratica, mientras que las alternativas de la misma categoria (DistilBERT, RoBERTa) no tienen cifras verificadas en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo solo esta ajustado para clasificacion binaria de sentimiento en SST-2; no es un modelo generativo ni un encoder de proposito general listo para otras tareas sin reentrenamiento.
- Solo ingles: no se documenta soporte multilingue; los textos en otros idiomas daran resultados no fiables.
- Dependencia de codigo remoto: la carga requiere `trust_remote_code=True` y el shim `modeling_neuralops_bert.py`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- Dependencia de la libreria `neuralops`: la API de carga modular (`load_pretrained_bert`, `load_surgeried_model`) requiere instalar esa libreria; la compatibilidad con `transformers` estandar depende del shim.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o fuera de dominio; la entropia cruzada de validacion (0,3044) es superior a la del profesor (0,2428), lo que sugiere menor calibracion de probabilidades.
- Longitud de contexto: no se documenta explicitamente; se asume la de BERT-base (512 tokens), pero no esta confirmado en la model card.
- Sesgos: no se documentan analisis de sesgo; al heredar el backbone de `bert-base-uncased`, arrastra los sesgos del corpus de preentrenamiento original.
- Uso comercial: la licencia MIT lo permite, pero la cadena de dependencias (BERT base Apache 2.0, codigo remoto y libreria `neuralops`) debe revisarse antes de desplegar en produccion.
- Madurez: el repositorio tiene 48 descargas y 0 likes en el momento de la consulta; es un experimento de investigacion, no un modelo con validacion extensa en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-cosformer-sst2
- Repositorio NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Repositorio relacionado citado en la model card: https://huggingface.co/Hooshaai/bert-cosformer-sst2

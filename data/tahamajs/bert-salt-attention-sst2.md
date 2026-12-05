# tahamajs/bert-salt-attention-sst2

## Resumen

`tahamajs/bert-salt-attention-sst2` es un checkpoint de BERT-Base (110M parametros) en el que las 12 capas de atencion softmax cuadratica originales han sido sustituidas por el mecanismo `salt_attention` de la libreria NeuralOps, con complejidad efectiva subcuadratica (O(N) u O(N log N) frente a O(N^2)). Lo desarrolla Taha Majlesi dentro del proyecto NeuralOps, un "attention zoo" que busca demostrar que se pueden reemplazar bloques de atencion estandar por alternativas eficientes manteniendo un rendimiento razonable mediante destilacion de conocimiento.

El modelo esta afinado y destilado para clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE. Su interes practico esta menos en el rendimiento final (80,73% de accuracy, lejos del 91,63% del profesor BERT-Base original) que en la metodologia: serializacion modular de solo pesos de atencion (~55 MB en FP16) y un protocolo de destilacion con cache offline de representaciones que elimina la necesidad de mantener el profesor en VRAM durante el entrenamiento.

Es un artefacto de investigacion, no un modelo de produccion. Resulta relevante para quienes exploran mecanismos de atencion eficientes, destilacion de bajo coste o arquitecturas de pesos modulares, y sirve como referencia reproducible de hasta donde llega una atencion subcuadratica destilada frente a la atencion cuadratica clasica en una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `salt_attention` subcuadratica en las 12 capas |
| Parametros totales | 110M (base BERT-Base); pesos publicados de atencion y cabeza de clasificacion en FP16 (~55 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en FP16; no se documentan otras cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, solo atencion y cabeza de tarea) |

## Arquitectura y entrenamiento

La arquitectura parte de `bert-base-uncased` (12 capas, 110M parametros) y sustituye el bloque de multi-head attention cuadratico por `salt_attention`, un mecanismo de la familia de atencion subcuadratica que promete complejidad efectiva O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se cargan desde el repositorio original; el repositorio solo publica los parametros de atencion entrenados y la cabeza de clasificacion (attention-only, FP16, ~55 MB), que un shim de codigo remoto (`modeling_neuralops_bert.py`, con `trust_remote_code=True`) aplica sobre el modelo base en tiempo de carga.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una primera etapa de alineamiento de subespacio oculto y una segunda etapa con KL sobre logits mas entropia cruzada de la tarea, usando representaciones del profesor cacheadas offline para no mantener el profesor en VRAM. Se ejecuto en una NVIDIA RTX 3090 (24 GB), con 248 pasos de optimizacion, 58 segundos de entrenamiento, throughput de 35.047,4 tokens/s y un pico de VRAM de 7.361 MB. El resultado: la accuracy en SST-2 pasa del 53,67% (estudiante sin destilar) al 80,73% tras la destilacion, con entropia cruzada de validacion de 0,4645.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, tarea SST-2 de GLUE.
- Razonamiento semantico limitado al encoder BERT-Base subyacente; no es un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue: solo ingles.
- No dispone de modo thinking, vision ni audio.
- Integracion con la API de Hugging Face Transformers (`AutoModelForSequenceClassification` con `trust_remote_code=True`) y con la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert` / `load_surgeried_model`.

## Casos de uso

- Investigacion sobre atencion subcuadratica: sirve como punto de comparacion reproducible entre `salt_attention` y la atencion softmax estandar en una tarea de clasificacion controlada (SST-2), con metricas y telemetria de entrenamiento publicadas.
- Analisis de sentimiento en resenas en ingles: clasificador binario funcional con 80,73% de accuracy en validacion SST-2, adecuado para prototipos y experimentos, no para produccion critica.
- Estudio de destilacion de bajo coste: el protocolo de cache offline de representaciones permite reproducir el entrenamiento en una unica RTX 3090 con 7,3 GB de pico de VRAM, util como referencia docente o de benchmarking.
- Evaluacion de pesos modulares: el formato attention-only (~55 MB) demuestra un flujo de serializacion que reutiliza el modelo base congelado, util para experimentar con variantes de atencion sin duplicar pesos.
- Filtrado de datos en pipelines de NLP: puede usarse como clasificador rapido de polaridad para preetiquetar o filtrar corpus en ingles antes de un modelo mayor.
- Base para fine-tuning experimental: al cargarse sobre `bert-base-uncased` con codigo remoto, permite adaptar la cabeza de clasificacion a otras tareas de clasificacion de frases en ingles.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`salt_attention`) | Modelo destilado |
|---|---|---|---|
| Accuracy SST-2 | 91,63% | 53,67% | 80,73% |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,4645 |

Telemetria de entrenamiento (RTX 3090, 24 GB): 58,0 s de duracion, 248 pasos de optimizacion, 35.047,4 tokens/s, pico de VRAM 7.361 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ocupa aproximadamente 440 MB (110M parametros); en FP16, unos 220 MB. El repositorio solo descarga ~55 MB de pesos de atencion y cabeza, mas el BERT-Base congelado.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; se valido en una RTX 3090 (24 GB) durante el entrenamiento.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1060 6 GB en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; API NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican datos de inferencia; solo se reporta throughput de entrenamiento (35.047,4 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-salt-attention-sst2` | 110M (atencion publicada ~55 MB FP16) | no disponible (heredado de BERT-Base) | 80,73% | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 tokens | 91,63% (referencia de la model card) | Apache 2.0 | Hugging Face, Transformers estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, Transformers estandar |

## Limitaciones y advertencias

- Rendimiento claramente inferior al profesor BERT-Base (80,73% frente a 91,63% en SST-2): una diferencia de casi 11 puntos de accuracy lo descualifica para uso en produccion donde se espere calidad cercana al estado del arte.
- Solo ingles y solo clasificacion binaria de sentimiento; no es un modelo generativo ni sirve para otras tareas sin reentrenamiento de la cabeza.
- Requiere `trust_remote_code=True`: ejecuta codigo remoto del autor (`modeling_neuralops_bert.py`), lo que implica un riesgo de seguridad y de mantenimiento que debe evaluarse antes de desplegarlo.
- Dependencia de la libreria NeuralOps y de `bert-base-uncased` como base congelada: si el repositorio base cambia o la libreria deja de mantenerse, la carga puede romperse.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en dominios alejados de SST-2 (resenas de pelicula); no se documenta calibracion fuera de ese dominio.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al heredar BERT-Base, arrastra los sesgos de su corpus de preentrenamiento.
- Licencia MIT permite uso comercial, pero el modelo no esta pensado ni validado para produccion; la model card no incluye garantias ni evaluaciones de robustez.
- Comunidad practicamente nula (0 likes, 109 descargas): sin soporte, issues ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-salt-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE / SST-2: https://gluebenchmark.com/

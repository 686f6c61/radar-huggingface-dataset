# tahamajs/bert-moe-deltakv-paged-sst2

## Resumen

`tahamajs/bert-moe-deltakv-paged-sst2` es un checkpoint de BERT-Base (110M parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `moe_deltakv_paged`, perteneciente a su libreria NeuralOps. El modelo resultante se ha destilado desde el BERT-Base original (teacher) y se ha afinado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE. El problema que aborda es la reduccion de la complejidad computacional de la atencion (de O(N^2) a O(N) u O(N log N) efectivos) manteniendo una precision competitiva en una tarea downstream concreta.

La relevancia del checkpoint es principalmente metodologica: demuestra un flujo completo de sustitucion modular de atencion, destilacion de representaciones en cache (sin asignar VRAM al teacher) y serializacion de solo los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), reutilizando los pesos congelados de `bert-base-uncased` en tiempo de carga. El entrenamiento se ejecuto en una unica NVIDIA RTX 3090 en 55,5 segundos y 107 pasos de optimizacion.

No se trata de un modelo generativo ni de un modelo de proposito general: es un clasificador de sentimiento en ingles, con licencia MIT, orientado a investigacion sobre mecanismos de atencion subcuadraticos y a la validacion empirica de la infraestructura NeuralOps. El contexto de entrenamiento es el de BERT-Base (512 tokens), y el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `moe_deltakv_paged` (subcuadratica) en las 12 capas |
| Parametros totales | 110M (base BERT-Base) + cabeza de clasificacion; se serializan solo ~55 MB de pesos de atencion y cabeza en FP16 |
| Parametros activos | no disponible (el tag `moe` sugiere mezcla de expertos, pero la model card no detalla numero de expertos ni parametros activos) |
| Longitud de contexto | no disponible de forma explicita; heredada de BERT-Base (512 tokens) |
| Tipos de cuantizacion | FP16 (formato de serializacion de los pesos de atencion); no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB); requiere `trust_remote_code=True` y `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, 110M parametros) y reemplaza en cada capa el bloque de multi-head attention estandar por el mecanismo `moe_deltakv_paged` de la libreria NeuralOps. Segun la model card, este mecanismo ofrece una complejidad operativa efectiva de O(N) u O(N log N) frente al O(N^2) de la atencion softmax cuadratica. La nomenclatura sugiere una combinacion de mezcla de expertos (MoE) con una variante de atencion delta-KV y paginacion de cache, aunque la model card no detalla la formulacion matematica ni el numero de expertos.

El entrenamiento sigue el protocolo "NeuralOps Cached Representation Distillation": una primera etapa de alineacion de representaciones ocultas en subespacio y una segunda etapa de destilacion por KL sobre logits combinada con entropia cruzada de la tarea. El teacher (BERT-Base original) se ejecuta offline y sus representaciones se cachean, de modo que no consume VRAM durante el entrenamiento del student. La ejecucion fisica se realizo en una RTX 3090 (24 GB), con 107 pasos de optimizacion, 55,5 segundos de duracion y un throughput efectivo de 15.801,5 tokens/segundo, con un pico de VRAM de 23.021 MB.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, entrenada sobre SST-2.
- Clasificacion de secuencias de texto cortas y medianas (hasta el limite de contexto de BERT-Base).
- Inferencia con `AutoModelForSequenceClassification` de Hugging Face Transformers usando `trust_remote_code=True`.
- Carga modular via API de NeuralOps (`load_pretrained_bert` o `load_surgeried_model`), que reconstruye el modelo aplicando los pesos de atencion destilados sobre el BERT-Base congelado.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue: no; solo ingles.
- No se documentan capacidades de function calling ni de razonamiento encadenado.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo clasifica directamente polaridad positiva/negativa con una precision reportada del 90,14% en SST-2, adecuado para pipelines de moderacion o priorizacion de feedback.
- Monitorizacion de reputacion en redes sociales: clasificacion por lotes de menciones en ingles para agregar sentimiento a nivel de marca o campana, aprovechando el bajo coste de inferencia de un modelo de 110M parametros.
- Investigacion sobre atencion subcuadratica: servir como checkpoint de referencia para comparar `moe_deltakv_paged` frente a atencion softmax estandar en tareas GLUE, con un baseline reproducible y pesos publicados.
- Docencia y experimentacion con destilacion de conocimiento: el protocolo de representaciones cacheadas permite reproducir el flujo en una unica GPU consumer (RTX 3090) en menos de un minuto.
- Prototipado rapido de clasificadores de texto: al serializar solo ~55 MB y reutilizar el BERT-Base congelado, el coste de almacenamiento y de descarga es bajo para entornos con recursos limitados.
- Evaluacion de la libreria NeuralOps: validar la API `load_surgeried_model` y el shim `modeling_neuralops_bert.py` en integraciones con Transformers antes de adoptar el stack en produccion.
- Filtrado previo en pipelines de anotacion: pre-etiquetar grandes volumenes de texto en ingles para reducir el trabajo manual de anotadores humanos en tareas de sentimiento.

## Benchmarks y rendimiento

Evaluacion reportada en la model card sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Teacher (`bert-base-uncased`) | Student pre-KD (`moe_deltakv_paged`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision GLUE SST-2 | 91,63% | 85,67% | 90,14% | +4,47% |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,3309 | convergido |

Telemetria de entrenamiento (RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 55,5 s |
| Pasos de optimizacion | 107 |
| Throughput efectivo | 15.801,5 tokens/s |
| Pico de VRAM | 23.021 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ocupa aproximadamente 220 MB (110M parametros), mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; el autor entreno en una RTX 3090 (24 GB), pero la inferencia es viable en GTX 1660, RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer: si, en practicamente todas las GPU con soporte CUDA y al menos 2-4 GB de VRAM; tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de clasificacion con codigo remoto personalizado, la integracion con esos servidores requeriria trabajo adicional.
- Latencia y throughput estimados: no se publican cifras de latencia de inferencia; el throughput de 15.801,5 tokens/s corresponde al entrenamiento, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-moe-deltakv-paged-sst2` | 110M | no disponible (heredado BERT-Base, 512) | 90,14% | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (teacher, afinado SST-2) | 110M | 512 | 91,63% | Apache 2.0 | Hugging Face, Transformers estandar |
| `textattack/bert-base-uncased-SST-2` | 110M | 512 | ~92-93% (referencia habitual en la comunidad) | Apache 2.0 | Hugging Face, Transformers estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 | ~91% (referencia habitual) | Apache 2.0 | Hugging Face, Transformers estandar |

La comparativa con los modelos de referencia de la comunidad se ofrece como contexto cualitativo; los valores exactos de esos checkpoints no forman parte de la informacion proporcionada y pueden variar. La ventaja diferencial de este checkpoint no es la precision sino la sustitucion del mecanismo de atencion por uno subcuadratico y el flujo de destilacion modular.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas, y el rendimiento fuera de ingles no esta caracterizado.
- Dominio restringido: entrenado exclusivamente en SST-2 (resenas de cine), por lo que la generalizacion a otros dominios (legal, medico, tecnico) puede degradarse.
- Precision inferior al teacher: 90,14% frente a 91,63%, una diferencia de 1,49 puntos porcentuales en SST-2.
- Requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`), lo que implica riesgos de seguridad y de mantenimiento; conviene auditar el codigo antes de usarlo en produccion.
- Dependencia de la libreria NeuralOps y de la version concreta del shim; la compatibilidad futura con Transformers no esta garantizada.
- Pesos parciales: el repositorio solo contiene los pesos de atencion y la cabeza de clasificacion (~55 MB); la carga depende de descargar `bert-base-uncased` por separado, lo que anade una dependencia externa.
- La model card no documenta sesgos especificos, tasas de alucinacion (no aplica a un clasificador, pero si a posibles errores de calibracion) ni evaluaciones de robustez.
- Uso comercial permitido por la licencia MIT, pero sin garantias ni soporte por parte del autor.
- No apto para generacion de texto, razonamiento, agentes ni tareas multimodales; su uso fuera de clasificacion de secuencias no esta soportado.
- La nomenclatura `moe` sugiere mezcla de expertos, pero no se detalla el numero de expertos ni el coste real de inferencia, lo que dificulta validar la ganancia de eficiencia declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-moe-deltakv-paged-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Dataset SST-2: https://huggingface.co/datasets/sst2

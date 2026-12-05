# tahamajs/bert-adaptive-span-attention-sst2

## Resumen

`tahamajs/bert-adaptive-span-attention-sst2` es un checkpoint de BERT-Base (110 millones de parametros) en el que el autor, Taha Majlesi, ha sustituido los doce bloques de atencion softmax cuadratica por el mecanismo `adaptive_span_attention` de su libreria NeuralOps. El modelo resultante se ha afinado y destilado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE, alcanzando un 91,06 % de exactitud frente al 91,63 % del profesor original `bert-base-uncased`.

El interes del modelo no reside en su tamano ni en su rendimiento absoluto, sino en su caracter demostrativo: forma parte de un "zoo" de atenciones subcuadraticas (complejidad O(N) u O(N log N) en lugar de O(N^2)) que el autor publica como referencia reproducible sobre GLUE. El repositorio solo distribuye los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), no el modelo completo, y requiere `trust_remote_code=True` o la API de NeuralOps para reconstruir el modelo sobre el BERT base congelado.

El modelo es de noviembre de 2026, esta bajo licencia MIT y solo soporta ingles. Su utilidad practica es acotada: sirve como referencia de investigacion sobre eficiencia de atencion y como ejemplo de serializacion modular de pesos, no como sustituto de produccion de un clasificador de sentimiento estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `adaptive_span_attention` (subcuadratica) en las 12 capas |
| Parametros totales | 110 M (BERT-Base); pesos distribuidos: atencion + cabeza de clasificacion en FP16 (~55 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-Base estandar: 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 en los pesos de atencion; el resto de pesos se heredan de `bert-base-uncased` |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) + codigo remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza estandar por `adaptive_span_attention`, un mecanismo que reduce la complejidad efectiva de O(N^2) a O(N) u O(N log N). Los pesos base de BERT permanecen congelados; solo se entrenan y serializan los parametros de atencion y la cabeza de clasificacion, siguiendo la especificacion de serializacion modular de NeuralOps.

El entrenamiento se realizo mediante el protocolo "NeuralOps Cached Representation Distillation", con alineamiento de representaciones en dos etapas: primero alineamiento de subespacio oculto y despues KL sobre logits combinado con entropia cruzada de la tarea. La destilacion se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB) durante 35,4 segundos, con 155 pasos de optimizacion, un throughput de 35.850 tokens/s y un pico de VRAM de 7.389 MB, sin asignar VRAM al profesor gracias a la cache offline de representaciones. El dataset de evaluacion y ajuste es la particion de validacion de SST-2 (872 muestras binarias).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre texto corto, formato SST-2.
- Inferencia con atencion subcuadratica, con coste teorico lineal o cuasi-lineal en la longitud de secuencia.
- Carga modular: reconstruye el modelo aplicando los pesos de atencion sobre el BERT base congelado.
- Compatible con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`.
- Integracion con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Investigacion sobre eficiencia de atencion: comparar `adaptive_span_attention` frente a atencion cuadratica en la misma tarea y mismo modelo base, usando la exactitud de SST-2 como metrica controlada.
- Reproducibilidad de destilacion: servir de referencia para validar el protocolo de destilacion con cache offline de representaciones que propone NeuralOps.
- Clasificacion de sentimiento en ingles de baja latencia: para reseñas o tweets cortos donde el coste de atencion reducido importa mas que la precision absoluta.
- Filtrado de resenas en pipelines de moderacion: como clasificador auxiliar de polaridad negativa en textos cortos en ingles.
- Prototipado de serializacion modular de pesos: ejemplo de como distribuir solo los parametros adaptados (~55 MB) en lugar del modelo completo de 450 MB.
- Benchmark de referencia en articulos academicos: punto de comparacion para nuevos mecanismos de atencion subcuadratica evaluados sobre GLUE SST-2.
- Ensenanza de tecnicas de destilacion: caso completo con telemetria de hardware y metricas de convergencia documentadas.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 91,74 % | 91,06 % | -0,69 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,2964 | convergido |

Telemetria de entrenamiento: RTX 3090 24 GB, 35,4 s, 155 pasos, 35.850 tokens/s, pico de VRAM 7.389 MB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en FP32 para el BERT-Base completo reconstruido; el checkpoint distribuido ocupa ~55 MB en disco.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor uso una RTX 3090 para el entrenamiento, pero la inferencia es mucho mas ligera.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3060, RTX 4060 y superiores; tambien en CPU para lotes pequenos.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible para inferencia; solo se reporta throughput de entrenamiento (35.850 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-adaptive-span-attention-sst2` | 110 M (atencion adaptativa) | no disponible | 91,06 % | MIT | Hugging Face (pesos parciales) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| `roberta-base` afinado en SST-2 | 125 M | 512 | no disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita a arquitecturas encoder de tamano similar; los datos de los modelos alternativos no provienen de la model card y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Solo clasifica sentimiento binario en ingles; no es un modelo generativo ni un asistente conversacional.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor; revisar `modeling_neuralops_bert.py` antes de usarlo en produccion.
- Los pesos distribuidos son parciales (~55 MB); el modelo completo depende de descargar `bert-base-uncased` por separado.
- La exactitud cae 0,69 puntos respecto al profesor; para tareas sensibles a la precision puede no ser suficiente.
- Riesgo de alucinacion no aplica en sentido estricto (es clasificacion), pero puede producir etiquetas erroneas en dominios alejados de SST-2 (resenas de pelicula).
- Sesgos heredados de `bert-base-uncased` en datos de entrenamiento originales, no auditados en esta ficha.
- No hay datos publicados sobre robustez ante entradas adversariales, textos largos o dominios fuera de SST-2.
- Licencia MIT permite uso comercial, pero la procedencia de los pesos base (`bert-base-uncased`, Apache 2.0) debe respetarse por separado.
- Modelo de noviembre de 2026 con muy pocas descargas (161) y sin likes; no hay validacion independiente de sus resultados.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-adaptive-span-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Modelo base (ruta completa): https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/glue

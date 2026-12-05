# tahamajs/bert-nexus-sst2

## Resumen

BERT-nexus-sst2 es un checkpoint de clasificacion de texto derivado de `google-bert/bert-base-uncased` en el que el autor (Taha Majlesi) ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por un mecanismo propietario denominado `nexus`, distribuido a traves de la libreria NeuralOps. El modelo se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) y se publica como un adaptador de atencion en FP16 de aproximadamente 55 MB, no como un modelo completo.

La relevancia del artefacto es fundamentalmente metodologica: demuestra un flujo de serializacion modular (solo pesos de atencion y cabeza de clasificacion) y un protocolo de destilacion por representaciones cacheadas que evita mantener el modelo profesor en VRAM. Sin embargo, los resultados empiricos son muy limitados: la exactitud en SST-2 es del 50,11 %, practicamente equivalente a la clase mayoritaria y muy lejos del 91,63 % del BERT-base original. Se trata, por tanto, de una prueba de concepto de investigacion, no de un modelo listo para produccion.

El modelo tiene 110 M parametros heredados de BERT-base (encoder transformer de 12 capas, 768 dimensiones ocultas), contexto estandar de 512 tokens, licencia MIT y soporte exclusivo de ingles. Su interes real esta en el estudio del mecanismo `nexus` y del pipeline NeuralOps, no en su calidad predictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion `nexus` subcuadratica (sustituye la MHA softmax en las 12 capas) |
| Parametros totales | 110 M (base BERT-base-uncased); el repo solo publica ~55 MB de pesos de atencion y cabeza en FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT-base; no se especifica otra en la model card) |
| Tipos de cuantizacion | FP16 en los pesos publicados (`attention_weights.safetensors`); no se documentan otras |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (atencion en FP16) + codigo remoto `modeling_neuralops_bert.py`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza estandar (complejidad O(N²)) por el mecanismo `nexus`, que el autor describe con complejidad efectiva O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan en tiempo de carga desde el repositorio original; el checkpoint distribuido contiene unicamente los parametros de atencion entrenados y la cabeza de clasificacion, serializados en FP16 (~55 MB) mediante la especificacion de serializacion modular de NeuralOps.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una primera etapa de alineamiento de subespacio oculto y una segunda etapa de KL sobre logits mas entropia cruzada de la tarea. Se ejecuto en una unica NVIDIA RTX 3090 (24 GB) durante 47,9 segundos, con 180 pasos de optimizacion y un throughput efectivo de 30.798 tokens/s, alcanzando un pico de VRAM de 23.021 MB. El dataset es la particion de entrenamiento de SST-2 (GLUE), en ingles. No se documentan tecnicas como decodificacion especulativa ni atencion lineal alternativa adicional.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, con salida de logits de dos clases.
- Inferencia sobre secuencias de hasta 512 tokens, heredando el tokenizador de BERT-base.
- Carga modular via API de NeuralOps (`load_pretrained_bert`) o via `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni agentes.
- No tiene capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles; el tokenizador de BERT-base no cubre bien otros idiomas.
- No se documentan capacidades de clasificacion mas alla de SST-2 (el checkpoint esta especializado en una unica tarea).

## Casos de uso

- Investigacion sobre atencion subcuadratica: util como referencia reproducible para comparar el mecanismo `nexus` frente a MHA estandar en un encoder BERT, dado que el autor publica telemetria de entrenamiento y protocolo de destilacion.
- Experimentos de destilacion con profesor offline: el protocolo de representaciones cacheadas permite reproducir el entrenamiento en una sola GPU de consumo (RTX 3090) sin mantener el profesor en memoria, lo que sirve como plantilla para otros pares profesor-alumno.
- Prueba de integracion de la libreria NeuralOps: permite validar el flujo de carga modular (`load_pretrained_bert`, `load_surgeried_model`) y el shim de codigo remoto en un pipeline propio antes de adoptar la libreria.
- Docencia y demostraciones de serializacion de pesos: el repo ilustra como publicar solo adaptadores de atencion (~55 MB) en lugar del modelo completo (~450 MB), util para ejemplos de parameter-efficient publishing.
- Baseline negativo en evaluaciones de sentimiento: sirve como referencia de un modelo subcuadratico no convergido (50,11 % de exactitud) frente al que medir mejoras de futuras variantes del mecanismo.
- Analisis de robustez de tokenizadores BERT en dominios especificos: al conservar el tokenizador original, puede usarse para estudiar como afecta el cambio de atencion a la representacion de entradas largas (hasta 512 tokens) en tareas de clasificacion.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras binarias), segun la model card:

| Metrica | Profesor (`bert-base-uncased`) | Alumno pre-KD (`nexus`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 48,97 % | 50,11 % | +1,15 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,6985 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La exactitud del 50,11 % esta en el rango de un clasificador trivial de clase mayoritaria en SST-2, por lo que el checkpoint no demuestra calidad predictiva util.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado ocupa ~55 MB en FP16, pero al cargarse se instancian los pesos base de BERT-base (~110 M parametros, ~220 MB en FP16 o ~440 MB en FP32), por lo que el consumo total ronda 0,5-1 GB en funcion de la precision y del batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una RTX 3090 de 24 GB, pero la inferencia cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (ruta documentada), API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estos motores no son aplicables directamente.
- Latencia y throughput: el autor reporta 30.798 tokens/s durante el entrenamiento en RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-nexus-sst2` | 110 M (base) | 512 | 50,11 % | MIT | Hugging Face (repo de 0,1 GB) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia publica) | Apache 2.0 | Hugging Face |
| `roberta-base` afinado en SST-2 | 125 M | 512 | ~94-95 % (referencia publica) | MIT | Hugging Face |

La comparativa muestra que el checkpoint `nexus` esta muy por debajo de alternativas establecidas en la misma tarea y tamano, aunque su proposito declarado es la validacion del mecanismo de atencion, no la competitividad en SST-2. Los valores de DistilBERT y RoBERTa son referencias publicas habituales y no provienen de la model card.

## Limitaciones y advertencias

- Calidad predictiva insuficiente para produccion: 50,11 % de exactitud en SST-2 implica un comportamiento cercano al azar en una tarea binaria.
- Entropia cruzada de validacion elevada (0,6985) frente al profesor (0,2428), lo que indica probabilidades mal calibradas.
- Solo ingles y una unica tarea (sentimiento binario); no es un modelo de proposito general.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor (`modeling_neuralops_bert.py`) con los riesgos de seguridad asociados.
- Dependencia de la libreria NeuralOps y de la inicializacion de pesos base desde `bert-base-uncased`; si el repo base cambia o no esta disponible, la carga puede fallar.
- Riesgo de alucinacion no aplica directamente al ser un clasificador, pero si existe riesgo de predicciones no calibradas y sesgos heredados del corpus SST-2 (resenas de cine en ingles, dominio estrecho).
- La licencia MIT permite uso comercial del checkpoint, pero el codigo remoto y la libreria NeuralOps deben revisarse por separado.
- No se han publicado evaluaciones de sesgo, robustez adversarial ni rendimiento fuera de SST-2.
- El numero de descargas (136) y de likes (0) sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-nexus-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/glue
- Paper o blog adicional: no disponible en la informacion proporcionada.

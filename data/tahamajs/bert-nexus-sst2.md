# tahamajs/bert-nexus-sst2

## Resumen

`tahamajs/bert-nexus-sst2` es un punto de control derivado de `bert-base-uncased` (110 millones de parametros) en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `nexus`, perteneciente a la libreria NeuralOps. El modelo se ha ajustado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE, con un vocabulario y tokenizador heredados de BERT-Base en ingles.

El autor es Mohammad Taha Majlesi (tahamajs), vinculado a Hoosha AI, y la ficha se publica bajo licencia MIT. La relevancia del artefacto no esta en su precision —muy por debajo del profesor original— sino en su caracter de sonda experimental: demuestra un flujo de destilacion con representaciones cacheadas fuera de linea y una serializacion modular que almacena unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), reconstruyendo el resto de BERT al cargar.

El modelo se distribuye con codigo remoto (`trust_remote_code=True`) y requiere la libreria `neuralops` para la carga modular. Su uso previsto es la investigacion sobre mecanismos de atencion subcuadraticos, no la clasificacion de sentimiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `nexus` subcuadratica (sustituye MHA softmax en las 12 capas) |
| Parametros totales | 110 millones (base `bert-base-uncased`); solo los pesos de atencion y la cabeza se almacenan en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, sin dato explicito en la ficha) |
| Tipos de cuantizacion | FP16 para los pesos de atencion; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB); requiere `modeling_neuralops_bert.py` y los pesos congelados de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza estandar (coste O(N^2)) por el mecanismo `nexus`, con complejidad efectiva declarada de O(N) u O(N log N). La serializacion es modular: el repositorio contiene solo los parametros de atencion destilados y la cabeza de clasificacion en FP16 (~55 MB), mientras que el codigo remoto inicializa los pesos congelados de la base BERT y aplica encima los parametros destilados.

El entrenamiento sigue el protocolo de destilacion con representaciones cacheadas de NeuralOps, en dos etapas: alineacion de subespacios ocultos y, despues, KL de logits mas entropia cruzada de la tarea. Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB durante 47,9 segundos, con 180 pasos de optimizacion, un throughput efectivo de 30.798,1 tokens/s y un pico de VRAM de 23.021 MB. El profesor (`bert-base-uncased`) no ocupa VRAM durante el entrenamiento gracias al cacheado fuera de linea de sus representaciones.

## Capacidades

- Clasificacion binaria de sentimiento (negativo/positivo) sobre texto en ingles, con salida de logits de dos clases.
- Razonamiento y generacion de texto: no disponibles; es un modelo encoder de clasificacion, no un modelo generativo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidad especial: atencion subcuadratica `nexus` con coste O(N) u O(N log N), pensada para evaluar mecanismos de atencion eficientes sobre GLUE.

## Casos de uso

- Investigacion sobre atencion subcuadratica: sirve como sonda para comparar el mecanismo `nexus` frente a MHA softmax en una tarea estandar de GLUE, con el profesor `bert-base-uncased` como referencia directa.
- Reproduccion de experimentos de destilacion: el protocolo de representaciones cacheadas permite reproducir el entrenamiento en una sola GPU de 24 GB en menos de un minuto, lo que facilita iterar sobre hiperparametros.
- Estudio de serializacion modular de pesos: el formato `attention_only_fp16` (~55 MB) es util para evaluar estrategias de distribucion de checkpoints que evitan duplicar los 450 MB de la base congelada.
- Validacion de pipelines con `trust_remote_code`: permite probar la integracion de codigo remoto y la libreria `neuralops` en entornos de Hugging Face Transformers antes de llevarla a modelos mayores.
- Docencia y formacion: ejemplo compacto de sustitucion de bloques de atencion y de destilacion en dos etapas con metricas de telemetria de hardware.
- Clasificacion de sentimiento en produccion: no recomendable; la precision obtenida (50,11 %) es practicamente equivalente a una prediccion aleatoria en una tarea binaria.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante `nexus` pre-KD | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Precision GLUE SST-2 | 91,63 % | 48,97 % | 50,11 % | +1,15 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,6985 | Convergida |

La precision del modelo destilado (50,11 %) esta al nivel del azar para una tarea binaria y muy lejos del profesor (91,63 %). La entropia cruzada de 0,6985 tambien indica una calibracion pobre. El autor etiqueta el resultado como "sonda subcuadratica".

## Requisitos de hardware

- VRAM para inferencia: el checkpoint descargado ocupa ~55 MB en FP16, pero al cargar se reconstruye `bert-base-uncased` completo (110 millones de parametros, ~450 MB en FP32). Con el modelo en FP32 se estiman en torno a 1-2 GB de VRAM incluyendo activaciones para secuencias cortas; no hay medicion publicada de inferencia.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas es suficiente para inferencia; el entrenamiento documentado se ejecuto en una RTX 3090 de 24 GB con un pico de 23.021 MB.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4070 o superiores; tambien en CPU.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, o la API `neuralops.hub` (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registraron 30.798,1 tokens/s en una RTX 3090; no hay datos de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (precision) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-nexus-sst2` | 110 M (base) | No disponible | 50,11 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens (estandar BERT) | 91,63 % (segun la ficha) | Apache 2.0 | Hugging Face, Transformers |
| Modelos BERT ajustados en SST-2 | ~110 M | 512 tokens | Habitualmente por encima del 90 % | Variable | Hugging Face |

El modelo no es competitivo en precision frente al profesor ni frente a ajustes estandar de BERT en SST-2; su interes es exclusivamente arquitectonico y metodologico.

## Limitaciones y advertencias

- Precision de 50,11 % en SST-2: equivalente al azar en clasificacion binaria; no debe usarse para decisiones reales de sentimiento.
- Entropia cruzada de 0,6985, lo que indica logits mal calibrados.
- Requiere `trust_remote_code=True` y la libreria `neuralops`, lo que implica ejecutar codigo del autor y anade una dependencia externa al pipeline estandar de Transformers.
- La carga modular depende de descargar `bert-base-uncased` por separado; sin acceso a ese modelo base la reconstruccion falla.
- Solo ingles; cualquier texto en otro idioma queda fuera de la distribucion de entrenamiento.
- Sesgos heredados de `bert-base-uncased` y de SST-2 (resenas de peliculas), sin evaluacion de sesgo publicada.
- Riesgo de alucinacion no aplica como modelo de clasificacion, pero si el riesgo de predicciones sin sentido por la baja precision.
- Licencia MIT permisiva para uso comercial, aunque el uso comercial del modelo en su estado actual no tiene sentido practico.
- No se documentan resultados de benchmarks mas alla de SST-2 ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-nexus-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE

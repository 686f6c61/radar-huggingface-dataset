# tahamajs/bert-sink-attention-sst2

## Resumen

`tahamajs/bert-sink-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `sink_attention` de la libreria NeuralOps. El objetivo declarado es validar un esquema de atencion subcuadratica (complejidad efectiva O(N) u O(N log N) frente a O(N^2)) dentro de un flujo de destilacion de conocimiento offline, y se evalua en la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles).

El modelo se distribuye en un formato modular poco habitual: solo se publican los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), mientras que los pesos base congelados de BERT-Base se reconstruyen en tiempo de carga desde `bert-base-uncased` mediante codigo remoto. El entrenamiento se ejecuto en una unica NVIDIA RTX 3090 de 24 GB durante 50,8 segundos y 305 pasos de optimizacion.

Su relevancia es fundamentalmente experimental: sirve como sonda de viabilidad de atencion subcuadratica en BERT y como ejemplo de serializacion parametro-eficiente, pero el rendimiento reportado (50,92 % de accuracy en SST-2 frente al 91,63 % del profesor) esta muy lejos de ser utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `sink_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 M (arquitectura base BERT-Base; solo se almacenan los pesos de atencion y la cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | FP16 para los pesos de atencion; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, ~55 MB, solo atencion y cabeza) |
| Libreria | `neuralops` (con shim de codigo remoto `modeling_neuralops_bert.py`) |
| Modelo base | `google-bert/bert-base-uncased` |
| Tarea | Clasificacion de secuencias (sentimiento binario, SST-2) |
| Tamano del repo | 0,2 GB |
| Descargas / likes | 39 / 0 |

## Arquitectura y entrenamiento

El modelo parte de BERT-Base (12 capas, 110 M de parametros, encoder bidireccional con atencion multi-cabeza estandar) y reemplaza el mecanismo de atencion cuadratica por `sink_attention`, que segun la documentacion del autor reduce la complejidad operativa efectiva a O(N) u O(N log N). Los pesos base permanecen congelados y solo se entrenan los parametros de atencion y la cabeza de clasificacion, que se serializan de forma modular.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": destilacion offline con representaciones del profesor precalculadas, de modo que no se reserva VRAM para el modelo profesor durante el ajuste. El proceso consta de dos etapas (alineamiento de subespacio oculto y luego KL sobre logits mas entropia cruzada de la tarea) y se ejecuto en una RTX 3090 de 24 GB con 305 pasos, 50,8 segundos de duracion, 49 176,5 tokens/s de throughput efectivo y un pico de 5 920 MB de VRAM. No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (SST-2): etiquetas 0 (negativo) y 1 (positivo).
- Codificacion de secuencias mediante un encoder BERT-Base con atencion subcuadratica.
- Carga modular: reconstruye los pesos base congelados desde `bert-base-uncased` y aplica encima los pesos de atencion destilados.
- Integracion con `transformers` mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Integracion con la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un clasificador.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Sonda de investigacion sobre atencion subcuadratica: el checkpoint permite medir el coste de sustituir atencion softmax por `sink_attention` en BERT sin reentrenar desde cero, comparando directamente contra el profesor `bert-base-uncased`.
- Banco de pruebas de destilacion offline: sirve para reproducir el protocolo de destilacion con representaciones cacheadas y validar que no se necesita VRAM del profesor, util en entornos con una sola GPU de 24 GB.
- Experimento de serializacion modular de pesos: util para evaluar el esquema de publicar solo pesos de atencion (~55 MB) y reconstruir el resto en carga, relevante para reducir el tamano de repositorios y el ancho de banda de descarga.
- Docencia y formacion en eficiencia de transformers: ejemplo practico de sustitucion de mecanismo de atencion y de analisis de complejidad O(N) frente a O(N^2).
- Prototipado de pipelines de carga con codigo remoto: permite probar el shim `modeling_neuralops_bert.py` y la API `load_surgeried_model` en un caso real de clasificacion.
- Baseline negativo en estudios de destilacion: su accuracy del 50,92 % en SST-2 (cerca del azar en una tarea binaria) lo convierte en referencia de lo que ocurre cuando la destilacion no converge, util para calibrar expectativas antes de escalar el experimento.
- No es adecuado para analisis de sentimiento en produccion ni para ninguna tarea con requisitos de precision.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`sink_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 56,54 % | 50,92 % | -5,62 % frente al pre-KD; -40,71 pp frente al profesor |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,6946 | no disponible |

Telemetria de entrenamiento:

| Metrica | Valor |
|---|---|
| GPU | NVIDIA GeForce RTX 3090 24 GB |
| Duracion | 50,8 s |
| Pasos de optimizacion | 305 |
| Throughput efectivo | 49 176,5 tokens/s |
| VRAM pico | 5 920 MB |

El resultado post-destilacion es peor que el estudiante previo a la destilacion y practicamente equivalente a una prediccion aleatoria en una tarea binaria, lo que sugiere que el proceso de destilacion no convergio correctamente o que el mecanismo de atencion no aprendio una representacion util.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo descarga ~55 MB de pesos de atencion, pero al cargar se instancia BERT-Base completo (110 M de parametros, ~440 MB en FP32 o ~220 MB en FP16), por lo que el pico en inferencia ronda 1-2 GB contando tokenizador y activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo se entreno en una RTX 3090 de 24 GB con un pico de 5 920 MB, pero ese consumo corresponde al proceso de destilacion, no a inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un clasificador BERT no es el formato habitual de esos servidores.
- Latencia y throughput estimados: no disponibles para inferencia; solo se reporta el throughput de entrenamiento (49 176,5 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-sink-attention-sst2` | 110 M (solo atencion publicada) | no disponible (base BERT: 512) | 50,92 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % reportado como baseline en la model card | Apache 2.0 | Hugging Face, `transformers` estandar |
| BERT-Base fine-tuned en SST-2 (referencia habitual) | 110 M | 512 | ~93-94 % en los resultados publicados de GLUE | Apache 2.0 | Multiples checkpoints en Hugging Face |
| DistilBERT-base-uncased-finetuned-sst-2-english | 66 M | 512 | ~91 % | Apache 2.0 | Hugging Face, `transformers` estandar |

La comparativa muestra que el checkpoint de `sink_attention` esta ordenes de magnitud por debajo de cualquier alternativa practica en la misma tarea, mientras que su unica ventaja diferencial es la serializacion modular (~55 MB) y el mecanismo de atencion subcuadratica, que en este checkpoint no se traduce en calidad.

## Limitaciones y advertencias

- Rendimiento muy bajo: 50,92 % de accuracy en SST-2 equivale practicamente a clasificacion aleatoria en una tarea binaria; el modelo no debe usarse en produccion.
- La destilacion empeoro el resultado respecto al estudiante pre-KD (56,54 % -> 50,92 %), lo que indica un fallo en el protocolo de destilacion o en la convergencia.
- Requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`) al cargar: riesgo de seguridad y de rotura si el repositorio cambia.
- Dependencia de la libreria `neuralops`, poco extendida; no hay garantia de compatibilidad con versiones futuras de `transformers`.
- Solo ingles; no hay soporte multilingue.
- La model card no documenta sesgos, composicion del dataset de entrenamiento ni evaluacion fuera de SST-2.
- Los pesos publicados son solo de atencion y cabeza; el resto se descarga desde `bert-base-uncased`, por lo que el modelo no es autocontenido y depende de la disponibilidad de ese repositorio.
- La model card contiene enlaces y citas a una organizacion ("Hoosha AI") distinta del autor del repositorio, con URLs de GitHub y blog que no coinciden con el autor declarado; conviene verificar la procedencia antes de reutilizarlo.
- No se documenta soporte para cuantizacion, despliegue en servidores de inferencia estandar ni metricas de latencia.
- El checkpoint tiene 39 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-sink-attention-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Checkpoint citado en la model card: https://huggingface.co/Hooshaai/bert-sink-attention-sst2

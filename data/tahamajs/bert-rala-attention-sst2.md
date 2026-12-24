# tahamajs/bert-rala-attention-sst2

## Resumen

`bert-rala-attention-sst2` es un checkpoint derivado de `bert-base-uncased` (110 M de parámetros) en el que el autor ha sustituido la atención softmax cuadrática de las 12 capas del transformer por el mecanismo `rala_attention`, de complejidad subcuadrática, implementado en la librería NeuralOps. El modelo está ajustado para clasificación binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE y se distribuye con licencia MIT.

El interés del release es doble: por un lado, demuestra la viabilidad de sustituir atención cuadrática por atención subcuadrática en un BERT base sin reentrenar el modelo desde cero; por otro, introduce un formato de serialización «solo atención» (`attention_only_fp16`, unos 55 MB) que evita redistribuir los 450 MB del backbone congelado, reconstruido en tiempo de carga desde `bert-base-uncased`.

El checkpoint fue destilado mediante el protocolo NeuralOps de destilación con caché offline de representaciones (sin asignación de VRAM para el modelo profesor) sobre una NVIDIA GeForce RTX 3090 de 24 GB. El resultado es un modelo de nicho, útil como referencia experimental de eficiencia arquitectónica, no como clasificador de producción: la precisión en SST-2 (77,52 %) queda muy por debajo del profesor (91,63 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas) con atención subcuadrática `rala_attention` en lugar de softmax MHA |
| Parametros totales | 110 M (backbone `bert-base-uncased`) más cabecera de clasificación; solo se serializan los pesos de atención y la cabecera |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del tokenizador de `bert-base-uncased`, sin dato explícito en la ficha) |
| Tipos de cuantizacion | no disponible; pesos publicados en FP16 (`attention_only_fp16`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`), ~55 MB; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

Se parte de `bert-base-uncased` y se reemplazan los bloques de atención cuadrática O(N²) por `rala_attention`, cuya complejidad operativa efectiva se declara O(N) o O(N log N). El repositorio no publica el detalle interno del mecanismo (formulación de la proyección, kernels ni estructura de las cabezas), por lo que esa información queda como no disponible. Los pesos congelados del backbone no se re-suben: un shim de código remoto (`modeling_neuralops_bert.py`) inicializa el BERT base y aplica encima los parámetros de atención destilados y la cabeza de clasificación.

El entrenamiento sigue un esquema de destilación en dos etapas: primero alineación de subespacios en el espacio oculto y después una combinación de KL sobre logits del profesor y entropía cruzada de la tarea. Se ejecutó sobre una RTX 3090 de 24 GB durante 49,3 s y 211 pasos de optimización, con un throughput efectivo de 35 035,4 tokens/s y un pico de VRAM de 8 714 MB. La evaluación se realizó sobre el split de validación de SST-2 (872 muestras binarias).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo).
- Clasificación de secuencias cortas a media longitud mediante `AutoModelForSequenceClassification`.
- Ejecución con atención subcuadrática, pensada para reducir el coste asintótico en secuencias largas.
- Carga modular: reconstrucción del backbone desde `bert-base-uncased` más aplicación de pesos de atención destilados.
- Integración con la API de alto nivel del zoo de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- Generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio y capacidades multilingües: no disponibles; es un encoder de clasificación.
- Modo de razonamiento extendido (etiquetas think): no aplica.

## Casos de uso

- Clasificación de polaridad en reseñas de producto en inglés: el modelo devuelve una etiqueta binaria por secuencia y puede ejecutarse por lotes con `AutoModelForSequenceClassification`; adecuado para prototipado rápido por su huella de 55 MB.
- Filtrado de comentarios en pipelines de moderación: como primera etapa de bajo coste para descartar o priorizar textos antes de un modelo mayor, aceptando la pérdida de precisión frente al BERT base completo.
- Análisis de sentimiento en encuestas abiertas: agregación de respuestas de texto libre en inglés en entornos con GPU modesta, dado el reducido tamaño de descarga.
- Referencia experimental para investigación en atención subcuadrática: banco de pruebas para medir el coste de sustituir softmax MHA por `rala_attention` en un BERT base con métricas reproducibles en SST-2.
- Evaluación comparativa de formatos de serialización modular: caso de estudio de checkpoints «solo atención» que reconstruyen el backbone en carga, útil para equipos que diseñan pipelines de distribución de pesos.
- Docencia y formación en destilación de conocimiento: el repositorio documenta telemetría completa de entrenamiento (pasos, tiempo, VRAM, throughput), lo que permite reproducir el protocolo en una única GPU de consumo.
- Pruebas de integración con la librería NeuralOps: validación de la API `neuralops.hub` y del shim de código remoto en entornos de desarrollo.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`rala_attention`) | Modelo destilado |
|---|---:|---:|---:|
| Exactitud SST-2 | 91,63 % | 72,59 % | 77,52 % |
| Entropia cruzada de validacion | 0,2428 | no disponible (sin calibrar) | 0,5185 |
| Delta frente a pre-KD | — | — | +4,93 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio declara un pico de 8 714 MB durante el entrenamiento/destilación en una RTX 3090; para inferencia en FP16 con el backbone completo de 110 M el requisito real es muy inferior (no se publica cifra exacta).
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) es la hardware de referencia declarada; el tamaño del modelo permite GPUs de gama media y consumer (RTX 4090, RTX 3080, RTX 3060) siempre que se disponga de memoria suficiente para el backbone.
- Cabe en GPU de consumo: sí, según la telemetría publicada (pico de 8,7 GB en entrenamiento); para inferencia no se proporciona medición.
- Opciones de despliegue: `AutoModelForSequenceClassification` de Transformers con `trust_remote_code=True`, y la API del hub de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada y requeriría soporte del código remoto; no disponible.
- Latencia y throughput: no se publica latencia de inferencia; el único dato de throughput es de entrenamiento (35 035,4 tokens/s en la RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/bert-rala-attention-sst2` | 110 M (solo 55 MB serializados) | no disponible | 77,52 % | MIT | Hugging Face, código remoto |
| `google-bert/bert-base-uncased` (profesor, sin ajuste SST-2) | 110 M | 512 tokens (estándar del modelo) | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| Otros modelos con atención subcuadrática sobre BERT | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos en la información proporcionada para comparar con alternativas concretas de atención subcuadrática (por ejemplo, variantes lineales o de kernel) en SST-2.

## Limitaciones y advertencias

- Pérdida de rendimiento notable: 77,52 % frente al 91,63 % del profesor, una brecha de 14,11 puntos, lo que desaconseja su uso en producción sin un ajuste adicional.
- Entropía cruzada de 0,5185 frente a 0,2428 del profesor: la calibración de probabilidades es peor, por lo que los scores no deben interpretarse como probabilidades fiables.
- Solo inglés: no hay soporte multilingüe declarado.
- Tarea única: está especializado en clasificación binaria de sentimiento; no sirve para generación, extracción de entidades ni otras tareas sin nuevo ajuste.
- Dependencia de código remoto: requiere `trust_remote_code=True` y la librería NeuralOps, lo que implica ejecutar código de terceros y revisar su procedencia antes de desplegar.
- Licencia MIT del checkpoint, pero el backbone subyacente `bert-base-uncased` mantiene su propia licencia Apache 2.0; conviene verificar la compatibilidad en el uso previo.
- La ficha mezcla referencias de autoría y organizaciones distintas (tahamajs, Hoosha AI, enlaces a URLs con distinto identificador), lo que exige prudencia sobre la trazabilidad del release.
- Modelo de nicho con 29 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de robustez o sesgos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí el riesgo de clasificaciones erróneas en dominios distintos de SST-2 por falta de generalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-rala-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/

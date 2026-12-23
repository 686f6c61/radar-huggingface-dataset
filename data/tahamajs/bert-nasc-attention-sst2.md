# tahamajs/bert-nasc-attention-sst2

## Resumen

`tahamajs/bert-nasc-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased`, en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `nasc_attention` de la librería NeuralOps. El modelo se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE mediante un protocolo de destilación por representaciones cacheadas (sin asignación de VRAM para el modelo profesor).

El interés práctico del checkpoint es doble: por un lado, explora atención subcuadrática (complejidad efectiva O(N) u O(N log N) frente a O(N²)) sobre una arquitectura BERT estándar; por otro, emplea una serialización modular que solo almacena los pesos de atención y la cabeza de clasificación en FP16 (unos 55 MB), reconstruyendo los pesos congelados del BERT base en tiempo de carga. La precisión reportada en la partición de validación de SST-2 (872 muestras) es del 91,51 %, frente al 91,63 % del profesor `bert-base-uncased`.

El modelo está orientado a investigación y experimentación con mecanismos de atención eficientes, no a despliegue productivo general: requiere `trust_remote_code=True` y la librería `neuralops`, y su ámbito funcional se limita a clasificación binaria de sentimiento en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `nasc_attention` subcuadrática en las 12 capas |
| Parametros totales | 110 M (arquitectura base BERT-base); el repo solo almacena ~55 MB de pesos de atención y cabeza en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, serialización modular attention-only) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parámetros) y reemplaza la atención multi-cabeza softmax estándar por `nasc_attention`, un mecanismo de atención subcuadrática con escalado efectivo O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan desde el hub en tiempo de carga mediante el shim `modeling_neuralops_bert.py`; el repositorio solo contiene los parámetros de atención entrenados y la cabeza de clasificación de secuencia.

El entrenamiento se realizó con el protocolo NeuralOps Cached Representation Distillation en dos etapas: alineación de subespacio oculto (etapa 1) y destilación por KL sobre logits más entropía cruzada de la tarea (etapa 2). Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB, con 108 pasos de optimización, 48,7 s de duración total, un throughput efectivo de 18 182,7 tokens/s y un pico de VRAM de 23 021 MB. El dataset de evaluación y ajuste es SST-2 dentro de GLUE.

## Capacidades

- Clasificación binaria de sentimiento (negativo/positivo) en inglés sobre secuencias de texto.
- Atención subcuadrática con coste asintótico reducido frente a softmax cuadrática, relevante para secuencias largas.
- Serialización modular attention-only: reconstrucción del modelo completo a partir de pesos base congelados más adaptadores de atención.
- Carga mediante `AutoModelForSequenceClassification` con `trust_remote_code=True` y mediante la API `neuralops.hub`.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria por secuencia y puede integrarse en pipelines de procesamiento por lotes con `AutoModelForSequenceClassification`.
- Filtrado previo de contenido en foros o redes: clasificación rápida de mensajes positivos/negativos para enrutar moderación o priorización.
- Monitorización de opinión en encuestas abiertas: agregación de predicciones sobre respuestas de texto libre para obtener métricas de satisfacción.
- Investigación en atención eficiente: banco de pruebas para comparar `nasc_attention` frente a atención softmax estándar en una tarea GLUE con métricas reproducibles.
- Destilación y ajuste con recursos limitados: el formato modular de 55 MB permite experimentar con cabezas de tarea y mecanismos de atención sin duplicar los 450 MB del BERT base.
- Evaluación comparativa de checkpoints en el zoo de NeuralOps: carga programática mediante `load_pretrained_bert` para pruebas automatizadas de precisión y latencia.
- Prototipado académico de clasificación de secuencias con requisitos de memoria reducidos en GPU de consumo (RTX 3090 o inferior).

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`nasc_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 90,37 % | 91,51 % | +1,15 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,2953 | Convergida |

Telemetría de entrenamiento: 108 pasos, 48,7 s, 18 182,7 tokens/s, pico de 23 021 MB de VRAM en RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint descarga ~55 MB, pero la reconstrucción carga el BERT base completo (110 M de parámetros, ~450 MB en FP32 o ~220 MB en FP16); la inferencia en FP16 requiere del orden de 1-2 GB de VRAM incluyendo activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento reportado se ejecutó en RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y la librería `neuralops`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; el throughput de entrenamiento reportado es de 18 182,7 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-nasc-attention-sst2` | 110 M (55 MB en repo) | No disponible | 91,51 % | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparativa con DistilBERT se ofrece como referencia de categoría; los datos exactos de ese checkpoint no forman parte de la información proporcionada y deben verificarse en su model card.

## Limitaciones y advertencias

- El modelo solo realiza clasificación binaria de sentimiento en inglés; no es un modelo generativo ni multilingüe.
- Requiere `trust_remote_code=True` y la librería `neuralops`, lo que implica ejecutar código remoto y añade una dependencia no estándar frente a `transformers`.
- La serialización modular depende de que `bert-base-uncased` esté accesible en el hub para reconstruir los pesos base; un fallo de descarga o un cambio en el modelo base puede romper la carga.
- La exactitud reportada (91,51 %) es ligeramente inferior a la del profesor (91,63 %); no se han publicado evaluaciones en otras tareas GLUE ni en dominios fuera de SST-2.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de dominio.
- No se documentan sesgos específicos ni evaluaciones de robustez; al heredar el vocabulario y los datos de `bert-base-uncased`, es previsible que arrastre sesgos del corpus original.
- La licencia MIT permite uso comercial, pero la dependencia de código remoto y de la librería `neuralops` debe auditarse antes de llevarlo a producción.
- El número de descargas (50) y la ausencia de likes indican un modelo de investigación con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-nasc-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/

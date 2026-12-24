# tahamajs/bert-landmark-local-attention-sst2

## Resumen

`tahamajs/bert-landmark-local-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés obtenido a partir de `bert-base-uncased` (110 millones de parámetros) en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `landmark_local_attention` de la librería NeuralOps. El autor es Mohammad Taha Majlesi (Hoosha AI) y el modelo se distribuye bajo licencia MIT con la etiqueta de pipeline `text-classification`.

El objetivo es demostrar que una atención subcuadrática (complejidad efectiva O(N) u O(N log N) frente a O(N²)) puede igualar parcialmente a la atención estándar tras un proceso de destilación de representaciones. El modelo se entrenó y evaluó sobre la tarea SST-2 del benchmark GLUE, alcanzando un 82,45 % de accuracy en el split de validación, frente al 91,63 % del profesor `bert-base-uncased`.

Su relevancia práctica es acotada pero clara: sirve como referencia reproducible de atención subcuadrática en BERT y como ejemplo de serialización modular, ya que el repositorio solo almacena los pesos de atención y la cabeza de clasificación en FP16 (unos 55 MB), en lugar de los 450 MB del modelo base completo. La librería declarada es `neuralops`, con código remoto (`trust_remote_code=True`) para reconstruir el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `landmark_local_attention` en las 12 capas |
| Parametros totales | 110M (modelo base `bert-base-uncased`); pesos subidos: solo atención y cabeza de clasificación |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite 512 tokens; no se especifica para este checkpoint) |
| Tipos de cuantizacion | FP16 en los pesos de atención serializados; no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, ~55 MB, FP16) |
| Libreria | neuralops (con shim de código remoto `modeling_neuralops_bert.py`) |
| Tarea | Clasificación binaria de secuencias (sentimiento, SST-2) |
| Modelo base | google-bert/bert-base-uncased |

## Arquitectura y entrenamiento

Arquitectura BERT-base estándar (12 capas, 110M de parámetros, encoder bidireccional) en la que se reemplaza la atención multi-cabeza softmax cuadrática por `landmark_local_attention`, un mecanismo de atención dispersa que combina puntos de referencia globales (landmarks) con ventanas locales, con complejidad operativa efectiva O(N) u O(N log N). Los pesos del modelo base se mantienen congelados y se inicializan desde `bert-base-uncased` en tiempo de carga mediante el shim de código remoto; el repositorio solo contiene los parámetros de atención destilados y la cabeza de clasificación.

El entrenamiento siguió el protocolo NeuralOps Cached Representation Distillation, una destilación en dos etapas con alineamiento de representaciones en caché offline (lo que evita asignar VRAM al profesor): etapa 1 de alineamiento de subespacios ocultos y etapa 2 de pérdida KL sobre logits más entropía cruzada de la tarea. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB, con 94 pasos de optimización, 53,3 segundos de duración, un throughput efectivo de 14.435,6 tokens/s y un pico de VRAM de 14.749 MB. El conjunto de datos de evaluación y ajuste es el split de validación de SST-2 de GLUE, con 872 muestras de clasificación binaria.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, tarea SST-2 de GLUE.
- Clasificación de secuencias con logits de dos clases mediante `AutoModelForSequenceClassification`.
- Inferencia sobre representaciones de texto tokenizadas con el tokenizador de `bert-base-uncased`.
- Carga modular: los pesos de atención se reconstruyen sobre el base congelado mediante código remoto o la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generación de texto, razonamiento multi-paso, tool calling, visión, audio ni capacidades de agente; es exclusivamente un clasificador.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Análisis de sentimiento en redes sociales o reseñas en inglés: el modelo clasifica frases breves en dos clases con un coste computacional de atención subcuadrático, adecuado para procesar lotes grandes de textos cortos.
- Filtrado y moderación de comentarios: integrado como clasificador previo en pipelines de ingesta para descartar o marcar contenido según polaridad, con la ventaja de un footprint de descarga de ~55 MB sobre el base.
- Investigación en eficiencia de atención: sirve como línea base reproducible para comparar `landmark_local_attention` frente a atención cuadrática estándar en tareas GLUE bajo condiciones idénticas de destilación.
- Destilación y experimentos sobre el Attention Zoo: la serialización modular permite sustituir únicamente los pesos de atención sobre BERT-base congelado sin reentrenar el encoder completo.
- Evaluación académica de protocolos de destilación offline: el caso documenta un protocolo de alineamiento en caché con telemetría completa (pasos, VRAM, throughput), reutilizable como plantilla de benchmark.
- Microservicio de clasificación ligero en entornos con VRAM limitada: al cargar pesos de atención en FP16 y reconstruir el base, la inferencia sobre frases cortas cabe en GPU de consumo.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-destilación (`landmark_local_attention`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 50,92 % | 82,45 % | +31,54 % |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,4403 | no disponible |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otras tareas GLUE distintas de SST-2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos de atención y la cabeza ocupan ~55 MB en FP16 y el base BERT (~110M parámetros) en FP16 ocupa aproximadamente 220 MB, aunque el autor no publica la cifra de VRAM en inferencia.
- Entrenamiento documentado: NVIDIA GeForce RTX 3090 de 24 GB, con pico de VRAM de 14.749 MB y 53,3 s de duración (clúster HPC Sharif).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el autor solo valida explícitamente la RTX 3090. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 o superiores, aunque no hay mediciones publicadas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y la API de NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se reporta throughput de entrenamiento (14.435,6 tokens/s); no hay datos de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Atención | Contexto | SST-2 Acc. | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `tahamajs/bert-landmark-local-attention-sst2` | 110M base + atención destilada | `landmark_local_attention` (O(N)/O(N log N)) | no disponible | 82,45 % | MIT | Hugging Face (`tahamajs`), 40 descargas |
| `bert-base-uncased` (profesor) | 110M | Softmax cuadrática O(N²) | 512 tokens | 91,63 % (según el autor) | Apache 2.0 | Hugging Face |
| BERT-base ajustado a SST-2 estándar | 110M | Softmax cuadrática | 512 tokens | resultados públicos en torno a 92-93 % | Apache 2.0 | Hugging Face |
| Otros modelos del NeuralOps Attention Zoo | no disponible | subcuadráticas variadas | no disponible | no disponible | MIT (repo) | GitHub / Hugging Face |

En la información disponible no se detallan métricas de los demás modelos del zoo, por lo que la comparativa se limita a la línea base de BERT.

## Limitaciones y advertencias

- Brecha de rendimiento de 9,18 puntos porcentuales frente al profesor en SST-2 (82,45 % frente a 91,63 %); no es apto como sustito equivalente en producción sin validación adicional.
- Solo clasificación binaria de sentimiento en inglés; no hay soporte multilingüe ni para otras tareas GLUE.
- Entrenamiento muy corto (94 pasos, 53,3 s): el autor lo etiqueta como "Strong (>=80 %)" y la entropía cruzada de validación (0,4403) es casi el doble que la del profesor (0,2428), lo que sugiere probabilidades menos calibradas.
- Requiere `trust_remote_code=True` y la librería `neuralops`; el shim de código remoto se ejecuta en local y debe auditarse antes de desplegar.
- La longitud de contexto efectiva con la atención dispersa no está documentada; las ventajas de O(N) solo se materializan en secuencias muy largas, no en la tarea SST-2 de frases cortas.
- Riesgo de sobreajuste y de alucinación irrelevante: al ser un clasificador de dos clases, los errores se manifiestan como predicciones invertidas, especialmente en frases ambiguas o con negación.
- Sesgos heredados de `bert-base-uncased` y de SST-2 (dominio de reseñas de películas), sin evaluación documentada de sesgos.
- La licencia MIT cubre los pesos de este repositorio; los pesos base de BERT se rigen por Apache 2.0, por lo que el uso comercial debe respetar ambas.
- Popularidad mínima: 40 descargas y 0 likes, sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-landmark-local-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia del repositorio NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai

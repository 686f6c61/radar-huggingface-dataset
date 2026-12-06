# tahamajs/bert-sink-attention-sst2

## Resumen

`tahamajs/bert-sink-attention-sst2` es un checkpoint experimental de clasificación de sentimiento binario (tarea SST-2 del benchmark GLUE) construido sobre `google-bert/bert-base-uncased`. El autor, Taha Majlesi, sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `sink_attention` de su librería NeuralOps, con el objetivo de explorar alternativas subcuadráticas (complejidad O(N) u O(N log N)) al coste O(N²) de la multi-head attention estándar.

El modelo se distribuye como un adaptador modular de solo atención en FP16 (~55 MB), no como un checkpoint completo: el código remoto reconstruye la base BERT congelada desde el repositorio original y aplica encima los pesos de atención destilados. Se entrenó mediante el protocolo NeuralOps Cached Representation Distillation, con destilación desde el propio `bert-base-uncased` como profesor, en una única RTX 3090 durante 50,8 segundos y 305 pasos de optimización.

Es relevante como pieza de investigación y como referencia reproducible del Attention Zoo de NeuralOps, no como modelo de producción: su precisión en SST-2 (50,92%) está muy por debajo del profesor (91,63%) y apenas supera la línea base aleatoria de una clasificación binaria. La licencia MIT y el formato de pesos ligero lo hacen útil para experimentar con mecanismos de atención alternativos sin necesidad de grandes recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `sink_attention` subcuadrática en las 12 capas |
| Parametros totales | ~110 M (base BERT-base) + cabeza de clasificación; el adaptador publicado pesa ~55 MB en FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | FP16 (pesos de atención publicados); el resto de cuantizaciones no disponibles |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, solo atención y cabeza de tarea) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, ~110 M de parámetros, encoder bidireccional) y reemplaza la atención softmax cuadrática estándar por el operador `sink_attention` de NeuralOps, que según la model card ofrece complejidad efectiva O(N) u O(N log N) frente a O(N²). Los pesos base de BERT permanecen congelados y se inicializan en tiempo de carga desde el repositorio original; el adaptador publicado contiene únicamente los parámetros de atención entrenados y la cabeza de clasificación, serializados en FP16.

El entrenamiento sigue el protocolo Cached Representation Distillation de NeuralOps, en dos etapas: primero una alineación de subespacio oculto y después una combinación de KL sobre logits y entropía cruzada sobre la tarea. El profesor (`bert-base-uncased` fine-tuneado en SST-2) no ocupa VRAM durante el proceso porque sus representaciones se cachean offline. La ejecución física se realizó en una NVIDIA GeForce RTX 3090 de 24 GB, con 305 pasos de optimización, 50,8 segundos de duración, un throughput efectivo de 49.176,5 tokens/s y un pico de VRAM de 5.920 MB.

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) sobre texto en inglés, específicamente afinada para SST-2.
- Inferencia de secuencia corta a media, heredando el tokenizador WordPiece de `bert-base-uncased`.
- Carga modular mediante `trust_remote_code=True` en Transformers o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- Compatible con el ecosistema Hugging Face `text-classification` (pipeline estándar).
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento: es un clasificador puro.
- Capacidad multilingüe: no disponible (solo inglés).
- No se documentan capacidades de few-shot, multi-step reasoning ni function calling.

## Casos de uso

- Investigación sobre atención subcuadrática: sirve como punto de partida reproducible para comparar `sink_attention` con MHA estándar en una tarea controlada (SST-2), gracias a que el adaptador pesa solo ~55 MB y se entrena en menos de un minuto en una RTX 3090.
- Docencia y divulgación: ejemplo didáctico de destilación con profesor cacheado y de serialización modular de pesos de atención, útil en cursos de eficiencia de transformers.
- Prototipado rápido de pipelines de clasificación binaria: permite montar un endpoint de sentimiento en inglés con `transformers.pipeline("text-classification")` sin descargar el checkpoint completo de BERT.
- Pruebas de integración en la librería NeuralOps: valida la API `load_pretrained_bert` y el shim `modeling_neuralops_bert.py` en entornos CI antes de adoptar otros modelos del zoo.
- Experimentos de eficiencia de memoria: útil para medir el ahorro de VRAM y de ancho de banda al sustituir atención cuadrática por `sink_attention` en secuencias largas, aunque su calidad predictiva sea baja.
- Base para fine-tuning adicional: al ser un adaptador MIT sobre BERT-base, puede reentrenarse en dominios concretos (reseñas, tuits) si se acepta partir de un punto de partida con precisión limitada.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias), según la model card:

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`sink_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63% | 56,54% | 50,92% | -5,62% |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,6946 | — |

Telemetría de entrenamiento (RTX 3090, clúster HPC Sharif): 50,8 s, 305 pasos, 49.176,5 tokens/s, pico de VRAM de 5.920 MB. No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el adaptador son ~55 MB en FP16 y la base BERT-base congelada ronda los 440 MB en FP16, por lo que la inferencia completa cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.); el autor usó una RTX 3090 para el entrenamiento. Para inferencia no se requiere hardware de datacenter.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~2 GB de VRAM; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el formato es un adaptador modular, no un GGUF).
- Latencia y throughput: no se publican cifras de inferencia; solo se documenta throughput de entrenamiento (49.176,5 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (acc.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-sink-attention-sst2` | ~110 M (adaptador ~55 MB) | no disponible | 50,92% | MIT | Hugging Face + NeuralOps |
| `google-bert/bert-base-uncased` (fine-tune SST-2) | ~110 M | 512 | 91,63% (profesor del propio autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | ~91% (referencia pública) | Apache 2.0 | Hugging Face |
| `roberta-base` fine-tune SST-2 | ~125 M | 514 | ~94-95% (referencia pública) | MIT | Hugging Face |

Los datos de SST-2 de las alternativas son cifras de referencia pública ampliamente citadas; el único valor verificado en la información proporcionada es el 91,63% del profesor y el 50,92% del modelo destilado. El modelo destilado queda muy por debajo de cualquier alternativa BERT-like fine-tuneada en SST-2, por lo que su valor es experimental, no competitivo.

## Limitaciones y advertencias

- Precisión muy baja: 50,92% en SST-2 equivale prácticamente a una clasificación aleatoria binaria; no debe usarse en producción para análisis de sentimiento real.
- El propio autor califica el resultado como "Subquadratic Probe" y reconoce un delta de -5,62% frente al estudiante pre-KD, lo que indica que la destilación no recuperó la calidad del profesor.
- Solo inglés; no soporta otros idiomas ni tareas distintas de la clasificación binaria de sentimiento.
- Requiere `trust_remote_code=True` y ejecuta código remoto (`modeling_neuralops_bert.py`) al cargar; conviene auditar ese shim antes de usarlo en entornos sensibles.
- Dependencia de la base `bert-base-uncased` descargada por separado: el adaptador no es autocontenido y falla si el repositorio base no está accesible.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones erróneas y sobreconfiadas por la entropía cruzada elevada (0,6946).
- Licencia MIT permite uso comercial, pero la calidad del modelo hace desaconsejable cualquier despliegue comercial sin reentrenamiento.
- Sesgos: no se documenta ninguna evaluación de sesgos; al heredar el vocabulario y el corpus de BERT-base, arrastra los sesgos de su preentrenamiento.
- Longitud de contexto no documentada explícitamente en la model card; asumir 512 tokens por herencia de BERT-base es una suposición, no un dato confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-sink-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Benchmark GLUE / SST-2: https://gluebenchmark.com/

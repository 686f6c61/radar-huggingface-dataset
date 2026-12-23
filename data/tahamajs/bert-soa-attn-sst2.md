# tahamajs/bert-soa-attn-sst2

## Resumen

`tahamajs/bert-soa-attn-sst2` es un checkpoint de clasificación de sentimiento binaria (tarea SST-2 del benchmark GLUE) construido sobre `google-bert/bert-base-uncased`, en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `soa_attn` de la librería NeuralOps. El autor es Taha Majlesi (Hoosha AI) y el modelo se distribuye bajo licencia MIT con código remoto personalizado (`trust_remote_code=True`).

El interés técnico reside en dos puntos: la atención subcuadrática (complejidad efectiva O(N) u O(N log N) frente a O(N²) de la MHA estándar) y un protocolo de destilación con caché offline de representaciones del profesor, que evita reservar VRAM para el modelo docente durante el entrenamiento. Según la model card, el estudiante destilado alcanza un 91,97 % de accuracy en la partición de validación de SST-2 (872 muestras), por encima del 91,63 % reportado para el profesor `bert-base-uncased`.

El repositorio no almacena los pesos completos de BERT: solo publica los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB), y el shim de código remoto reconstruye el backbone congelado desde `bert-base-uncased` al cargar. Es, por tanto, un artefacto de investigación y de demostración de la librería NeuralOps más que un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención `soa_attn` (subcuadrática) en las 12 capas |
| Parametros totales | 110 M (backbone BERT-base congelado) + pesos de atención y cabeza de clasificación destilados (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base, típicamente 512 tokens; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (solo atención y cabeza, FP16); backbone base descargado aparte desde `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parámetros, encoder bidireccional) y reemplaza la atención softmax cuadrática por `soa_attn`, un mecanismo de la Attention Zoo de NeuralOps con escalado subcuadrático declarado O(N) u O(N log N). El backbone base permanece congelado; los parámetros entrenados son los bloques de atención y la cabeza de clasificación de secuencia, serializados de forma modular en `attention_weights.safetensors`.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": alineación de subespacio oculto en una primera etapa y, en una segunda, KL sobre logits más entropía cruzada de la tarea. Las representaciones del profesor se cachean offline, de modo que la destilación no requiere asignar VRAM al modelo docente. La model card reporta la ejecución en una NVIDIA GeForce RTX 3090 de 24 GB: 280 pasos de optimización, 51,5 s de duración total, 44 560,5 tokens/s de throughput efectivo y un pico de VRAM de 7 319 MB. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni hiperparámetros como tasa de aprendizaje o tamaño de lote.

## Capacidades

- Clasificación binaria de sentimiento en inglés (SST-2): salida de logits para las clases 0 (negativo) y 1 (positivo).
- Clasificación de secuencias cortas y medias propias de BERT (hasta el límite de contexto del backbone, no especificado en la ficha).
- Atención subcuadrática que reduce el coste computacional frente a MHA estándar en secuencias largas, aunque el modelo solo se ha evaluado en SST-2.
- Carga modular mediante código remoto (`trust_remote_code=True`) y mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis de opiniones en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria de sentimiento con un coste de inferencia bajo, adecuado para clasificar lotes grandes de textos cortos.
- Moderación de tono en foros y redes sociales: como clasificador de polaridad negativa/positiva, puede alimentar un filtro previo que derive a revisión humana los mensajes con sentimiento negativo.
- Enrutado de tickets de soporte: usar la polaridad del mensaje como señal auxiliar para priorizar quejas frente a consultas neutras o positivas en un pipeline de triaje.
- Monitorización de reputación de marca: procesar menciones en inglés de forma periódica y agregar la proporción de sentimiento negativo por ventana temporal.
- Investigación en atención eficiente: el checkpoint sirve como referencia reproducible para comparar `soa_attn` frente a atención cuadrática en una tarea GLUE con métricas publicadas.
- Docencia y experimentación con destilación modular: el formato de pesos "solo atención" (~55 MB) facilita demostrar protocolos de destilación con caché offline en hardware de consumo (una RTX 3090 fue suficiente para todo el entrenamiento).
- Componente en un pipeline de clasificación de mayor tamaño: al ser un clasificador BERT estándar en su interfaz (`AutoModelForSequenceClassification`), puede integrarse como etapa intermedia en sistemas de NLP en inglés.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias), según la model card:

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`soa_attn`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 89,33 % | 91,97 % | +2,64 % |
| Entropía cruzada de validación | 0,2428 | No calibrado | 0,2695 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con el backbone BERT-base en FP32 y los pesos de atención en FP16, el modelo completo ocupa del orden de 400-450 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 7 319 MB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs de portátil con 4 GB o más; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (vía documentada), la API de NeuralOps (`neuralops.hub`), y en principio servidores estándar de BERT como TGI o vLLM si el código remoto es compatible; no se documentan recetas para llama.cpp u Ollama ni formatos GGUF.
- Latencia y throughput: no se publican cifras de inferencia. El único dato de rendimiento es de entrenamiento: 44 560,5 tokens/s efectivos y 51,5 s para 280 pasos en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-soa-attn-sst2` | 110 M (backbone) + ~55 MB de atención/cabeza | No disponible (heredado de BERT-base) | 91,97 % (reportado por el autor) | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | 110 M | 512 tokens | 91,63 % (referencia del profesor en la model card) | Apache 2.0 | Hugging Face, ecosistema estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | ~92-93 % (referencia habitual en la literatura; no verificado en esta ficha) | Apache 2.0 | Hugging Face, sin código remoto |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % (referencia habitual; no verificado en esta ficha) | Apache 2.0 | Hugging Face, sin código remoto |

La comparativa directa con alternativas de atención subcuadrática (por ejemplo, variantes con atención lineal o Longformer) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado exclusivamente en SST-2 en inglés; no hay evidencia de rendimiento multilingüe.
- Tarea única: la cabeza está ajustada a clasificación binaria de sentimiento; no sirve para generación, preguntas y respuestas ni otras tareas sin reentrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios distintos al de reseñas (sarcasmo, jerga, textos largos o fuera de distribución).
- Requiere `trust_remote_code=True`: la carga ejecuta código Python del autor (`modeling_neuralops_bert.py`), lo que implica una revisión de seguridad antes de usarlo en producción.
- Dependencia de descarga adicional: el repositorio no contiene el backbone completo; la carga descarga `bert-base-uncased` desde el Hub, por lo que el despliegue offline exige cachear ambos artefactos.
- Evaluación limitada: las métricas provienen únicamente de la partición de validación de SST-2 (872 muestras) y no se han verificado de forma independiente; no hay benchmarks de robustez, sesgo ni calibración más allá de la entropía cruzada reportada.
- Licencia MIT permisiva para uso comercial, pero el backbone subyacente `bert-base-uncased` mantiene su propia licencia (Apache 2.0), que debe respetarse.
- El repositorio tiene un tamaño declarado de 0,0 GB y muy pocas descargas (38) y likes (0), lo que sugiere un artefacto reciente y poco validado por la comunidad; conviene tratarlo con cautela en entornos productivos.
- La model card incluye dos bloques de citación con URLs y organizaciones distintas (Hoosha AI y el repositorio NeuralOps), lo que conviene verificar antes de citar el trabajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-soa-attn-sst2
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE

# RikkaBotan/NexteraBERTv2-small-stsb-gguf

## Resumen

NexteraBERTv2-small-stsb-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-small-stsb, un modelo encoder de tipo BERT fine-tuneado para clasificacion de secuencias (pipeline `text-classification`) y orientado a tareas de similitud semantica en ingles (el sufijo "stsb" apunta al benchmark STS-B). Lo publica el investigador independiente japones RikkaBotan bajo licencia MIT, con 62.001.687 parametros en el checkpoint base y un repositorio de 0,6 GB que contiene seis ficheros GGUF (de F32 a Q4_K_M).

La particularidad tecnica es que estos GGUF no son compatibles con `llama.cpp`: la arquitectura NexteraBERTv2 no esta implementada en `llama-server` ni `llama-embedding`. Los ficheros se cargan mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descompone los pesos cuantizados a PyTorch. Cada fichero es autocontenido (pesos, hiperparametros, tokenizador y cabeza de clasificacion).

Su relevancia practica es acotada pero clara: permite desplegar un encoder pequeno de clasificacion en ~44-67 MiB con perdida de precision practicamente nula frente al modelo fp32 (Spearman 94,76 en Q4_K_M frente a 94,75 en fp32), lo que lo hace util en entornos con memoria muy limitada o para distribuir modelos de clasificacion en pipelines ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | 62.001.687 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml, cuantizacion tipo K de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es NexteraBERTv2-small-stsb, un encoder transformer de la familia NexteraBERTv2 con 62 millones de parametros, fine-tuneado para clasificacion de secuencias y evaluado en el benchmark STS-B (similitud semantica de frases). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO; al tratarse de un encoder de clasificacion, estos metodos no son habituales en este tipo de modelos.

La innovacion relevante esta en el empaquetado: los ficheros GGUF usan el contenedor y los formatos de cuantizacion de ggml (los mismos que emplea llama.cpp), pero la arquitectura no es reconocida por llama.cpp. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Las cuantizaciones de tipo K requieren filas con un numero de pesos multiplo de 256; en caso contrario se aplica el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

## Capacidades

- Clasificacion de secuencias de texto en ingles (pipeline `text-classification`).
- Evaluacion de similitud semantica entre pares de frases (origen del fine-tuning en STS-B).
- Inferencia sobre pares de oraciones o una sola oracion, segun la firma del tokenizador (`tokenizer("first sentence", "second sentence (or omit)")`).
- Carga autocontenida: cada GGUF incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido: es un encoder discriminativo, no un modelo generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Clasificacion de texto en entornos con memoria muy restringida: con Q4_K_M (44,2 MiB) o Q8_0 (67,1 MiB) se puede ejecutar clasificacion de secuencias en dispositivos embebidos, contenedores minimos o funciones serverless con limites de memoria bajos, manteniendo una correlacion de Spearman de 94,76 frente al modelo fp32.
- Deduplicacion y agrupacion de contenidos: al estar fine-tuneado en STS-B, puede puntuar la similitud entre pares de frases para detectar duplicados o agrupar documentos semanticamente en pipelines de ingesta.
- Filtrado de datos de entrenamiento: clasificar pares de ejemplos como similares o no similares para depurar datasets antes de entrenar modelos mayores, con un coste de inferencia minimo.
- Enrutado y moderacion ligera: clasificar consultas o comentarios en categorias predefinidas en un servicio de atencion al cliente o foro, siempre que la tarea encaje con la cabeza de clasificacion del fine-tuning.
- Distribucion de modelos en el borde: el fichero Q4_K_M cabe en 44,2 MiB, lo que permite incluirlo en imagenes de contenedor pequenas o en aplicaciones de escritorio sin depender de servicios externos.
- Evaluacion comparativa de cuantizaciones: el propio repositorio documenta la fidelidad de cada tipo de cuantizacion frente a fp32 (Spearman y coseno), por lo que sirve como caso de estudio para medir el impacto de la cuantizacion en encoders pequenos.
- Prototipado de clasificadores con PyTorch: mediante `load_model` de NexteraBERTv2.cpp se descomprime el GGUF a PyTorch, lo que facilita integrar el modelo en scripts de investigacion existentes sin reentrenar.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de cada cuantizacion frente al modelo fp32, medidas sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Fichero | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 94,75 | - |
| F32 | 94,75 | 1,0000 |
| F16 | 94,75 | 1,0000 |
| Q8_0 | 94,74 | 1,0000 |
| Q6_K | 94,76 | 1,0000 |
| Q5_K_M | 94,70 | 0,9999 |
| Q4_K_M | 94,76 | 0,9996 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 44,2 MiB (Q4_K_M) y 240,0 MiB (F32) solo para los pesos; el runtime de PyTorch y las activaciones anaden una cantidad moderada adicional, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta con >= 1 GB de VRAM es suficiente (GTX 1050, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales y en muchas integradas.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, porque estas herramientas no reconocen la arquitectura NexteraBERTv2. El unico camino documentado es el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.
- Latencia y throughput estimados: no disponibles. Al ser un encoder de 62 millones de parametros, la inferencia es del orden de milisegundos en GPU y decenas de milisegundos en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos publicados para este modelo frente a alternativas. Como referencia estructural, se compara con encoders pequenos de clasificacion en ingles:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-small-stsb-gguf | 62 M | No disponible | MIT | GGUF (carga via NexteraBERTv2.cpp) | Hugging Face |
| BERT-base uncased | ~110 M | 512 tokens | Apache 2.0 | safetensors, PyTorch | Hugging Face |
| DistilBERT-base-uncased | ~66 M | 512 tokens | Apache 2.0 | safetensors, PyTorch | Hugging Face |
| MiniLM-L6 (familia) | ~22 M | 512 tokens | MIT/Apache 2.0 segun variante | safetensors, ONNX, GGUF via llama.cpp | Hugging Face |

La diferencia clave frente a estos modelos es el formato: los GGUF de NexteraBERTv2 no cargan en llama.cpp, mientras que las alternativas si tienen soporte en herramientas estandar. Los datos de rendimiento comparativo no estan disponibles.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Es un encoder de clasificacion, no un modelo generativo: no puede usarse para generacion de texto, chat, agentes ni tool calling.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas fuera de la distribucion de entrenamiento del fine-tuning STS-B.
- Los ficheros GGUF no son compatibles con llama.cpp (`llama-server`, `llama-embedding`), vLLM, Ollama ni TGI; el unico camino de carga documentado es el script Python del repositorio NexteraBERTv2.cpp, lo que limita las opciones de despliegue en produccion.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse un valor concreto sin verificarlo en el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion externa.
- Aunque la licencia es MIT (permite uso comercial), el modelo base y el script de carga deben verificarse por separado antes de integrarlos en un producto.
- Los sesgos conocidos del modelo no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-stsb-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-stsb
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow

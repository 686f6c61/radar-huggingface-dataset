# RikkaBotan/NexteraBERTv2-base-mrpc-gguf

## Resumen

NexteraBERTv2-base-mrpc-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-base-mrpc, un encoder de tipo BERT fine-tuneado para clasificacion de secuencias (text-classification) en ingles. Lo publica el investigador independiente japones RikkaBotan, y su nombre indica que el checkpoint base fue ajustado sobre la tarea MRPC (Microsoft Research Paraphrase Corpus) del benchmark GLUE, orientada a determinar si dos frases son parafrasis.

El modelo cuenta con 128.751.832 parametros y se distribuye en seis ficheros GGUF autocontenidos (pesos, hiperparametros, tokenizer y cabeza de clasificacion) en cuantizaciones F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M, con tamanos que van de 90,6 MiB a 494,6 MiB. Emplea el contenedor GGUF de ggml, pero la arquitectura NexteraBERTv2 no es reconocida por llama.cpp, por lo que requiere el cargador propio `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp.

Su relevancia es practica: permite ejecutar un clasificador de parafrasis de 128M de parametros con precision casi identica al modelo fp32 (F1 de 94,01 en Q4_K_M frente a 94,04 en fp32) en entornos con poca memoria, con licencia MIT y sin dependencia de llama.cpp para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | 128.751.832 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml); modelo base en PyTorch/safetensors en el repo original |

## Arquitectura y entrenamiento

NexteraBERTv2 es una arquitectura de encoder de tipo transformer (familia BERT) disenada por RikkaBotan. El checkpoint publicado aqui es la version fine-tuneada para la tarea MRPC del benchmark GLUE, es decir, clasificacion binaria de pares de frases para decidir si son parafrasis. La model card no detalla el numero de tokens de preentrenamiento, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable esta en el proceso de cuantizacion: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en float de 32 bits. Las cuantizaciones de tipo K requieren filas con un numero de pesos multiplo de 256, y las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido e incluye pesos, hiperparametros, tokenizer y cabeza del modelo.

## Capacidades

- Clasificacion de secuencias en ingles: en concreto, clasificacion de pares de frases (parafrasis) heredada del ajuste sobre MRPC.
- Inferencia sobre pares de frases o frases individuales mediante el tokenizer incluido en el fichero GGUF.
- Ejecucion con pesos cuantizados de 4 a 8 bits con degradacion minima de precision (F1 entre 94,01 y 94,20 frente a 94,04 en fp32).
- Carga mediante el script `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un encoder de clasificacion.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Deteccion de duplicados y parafrasis en bases de conocimiento: el modelo puede comparar pares de frases para decidir si expresan la misma informacion, con F1 de 94,01 en cuantizacion Q4_K_M, adecuado para deduplicar articulos o entradas de un catalogo.
- Moderacion y agrupacion de tickets de soporte: clasificar si dos incidencias describen el mismo problema permite fusionar tickets duplicados antes de asignarlos a un agente.
- Busqueda semantica ligera en entornos con recursos limitados: al ocupar 90,6 MiB en Q4_K_M, puede desplegarse en CPU para reordenar resultados de busqueda comparando la consulta con los documentos candidatos.
- Validacion de preguntas frecuentes en chatbots: determinar si una pregunta nueva equivale a una ya respondida en la base de FAQ, evitando respuestas duplicadas o inconsistentes.
- Control de calidad de traducciones o reformulaciones: comprobar si una frase reescrita mantiene el significado de la original en pipelines editoriales en ingles.
- Filtrado previo en pipelines de datos de entrenamiento: eliminar pares de ejemplos casi identicos en datasets en ingles antes de entrenar modelos mayores, con un coste de memoria inferior a 500 MiB.
- Clasificacion por lotes en servidores sin GPU: la combinacion de cuantizacion de 4 bits y carga via PyTorch permite procesar volumenes moderados de pares de frases en CPU.

## Benchmarks y rendimiento

La model card publica la precision de cada cuantizacion frente al modelo fp32 original, evaluada sobre 408 ejemplos de validacion. Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Fichero | Tipo | F1 | Concordancia con fp32 | Coseno con fp32 |
|---|---|---:|---:|---:|
| PyTorch fp32 | fp32 | 94,04 | - | - |
| F32 | F32 | 94,04 | 100,00 | 1,0000 |
| F16 | F16 | 94,04 | 100,00 | 1,0000 |
| Q8_0 | Q8_0 | 94,20 | 99,75 | 0,9998 |
| Q6_K | Q6_K | 94,20 | 99,75 | 0,9979 |
| Q5_K_M | Q5_K_M | 94,04 | 99,02 | 0,9980 |
| Q4_K_M | Q4_K_M | 94,01 | 99,51 | 0,9961 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE completo u otros) en la informacion disponible; solo se reportan las metricas de fidelidad de la cuantizacion frente al modelo fp32.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 90,6 MiB (Q4_K_M) y 494,6 MiB (F32) solo para los pesos; el proceso completo en PyTorch necesita algo mas de memoria por activaciones y sobrecarga del runtime, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no requiere A100 ni H100. Funciona tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (GTX 1050, RTX 3050, RTX 4090, etc.), e incluso en Raspberry Pi o portatiles sin GPU dedicada en CPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, porque llama.cpp no reconoce la arquitectura NexteraBERTv2. El unico camino documentado es cargar el GGUF con `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-base-mrpc-gguf | 128,75M | No disponible | Clasificacion de pares de frases (MRPC) | MIT | GGUF en Hugging Face, carga via NexteraBERTv2.cpp |
| RikkaBotan/NexteraBERTv2-base-mrpc | 128,75M | No disponible | Clasificacion de pares de frases (MRPC) | MIT | Modelo base en PyTorch/safetensors |
| BERT-base uncased fine-tuneado en MRPC (referencia de la familia BERT) | ~110M | 512 tokens (tipico en BERT-base) | Clasificacion de pares de frases | Apache 2.0 en el modelo original | Amplia disponibilidad en Hugging Face y ecosistema transformers |

La comparativa con alternativas concretas de la misma categoria no esta documentada en la informacion proporcionada; los datos de BERT-base se incluyen solo como referencia de la familia arquitectonica y no como resultado medido frente a este modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado solo en ingles, puede degradarse con texto en otros idiomas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion puede producir falsos positivos o negativos en pares de frases ambiguos o con negaciones.
- Limitaciones de contexto o idioma: la longitud maxima de contexto no esta especificada en la informacion disponible; el soporte linguistico se limita al ingles.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia.
- Caveat importante para produccion: los ficheros GGUF no cargan en llama.cpp, `llama-server` ni `llama-embedding`; es obligatorio usar el cargador propio de NexteraBERTv2.cpp, lo que implica dependencia de un repositorio de terceros y de PyTorch en el entorno de inferencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria ni soporte contrastado.
- La evaluacion de cuantizacion se hizo sobre 408 ejemplos de validacion; el rendimiento en dominios distintos de MRPC no esta medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-mrpc-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-mrpc
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow

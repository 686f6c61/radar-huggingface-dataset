# RikkaBotan/NexteraBERTv2-base-cola-gguf

## Resumen

NexteraBERTv2-base-cola-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-base-cola, un modelo encoder de tipo BERT afinado para clasificacion de secuencias (pipeline text-classification) y publicado por el investigador independiente japones RikkaBotan. El modelo base cuenta con 128.751.832 parametros (unos 128,8 M) y esta orientado a tareas de clasificacion de texto en ingles, como puede ser la deteccion de similitud entre pares de frases o la clasificacion de pares de oraciones (el sufijo "cola" sugiere afinado sobre el corpus CoLA de aceptabilidad linguistica).

La relevancia de esta publicacion reside en que ofrece el modelo en seis niveles de cuantizacion GGUF (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) con ficheros autocontenidos que incluyen pesos, hiperparametros, tokenizador y cabeza de clasificacion. El objetivo es reducir el peso en disco desde 494,6 MiB (F32) hasta 90,6 MiB (Q4_K_M) manteniendo practicamente intacta la precision (MCC de 74,08 en fp32 frente a 73,58 en Q4_K_M).

Es importante senalar que, aunque el contenedor es GGUF y usa los formatos de cuantizacion de ggml, la arquitectura no es reconocida por llama.cpp, por lo que estos ficheros no cargan en `llama-server` ni en `llama-embedding`; requieren el runtime propio NexteraBERTv2.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | 128.751.832 (aproximadamente 128,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml), ficheros autocontenidos con pesos, hiperparametros, tokenizador y cabeza |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de encoder transformer de la familia BERT, con 128,8 M de parametros, disenada para producir representaciones contextuales y una salida de clasificacion por secuencia o por par de secuencias. Al tratarse de un modelo afinado (fine-tuned) sobre NexteraBERTv2-base-cola, la informacion disponible no detalla el numero de tokens de preentrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles.

La innovacion tecnica destacable de esta publicacion no esta en la arquitectura sino en el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido e incluye pesos, hiperparametros, tokenizador y cabeza del modelo, y se carga mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch.

## Capacidades

- Clasificacion de secuencias de texto en ingles (pipeline text-classification).
- Clasificacion de pares de frases, segun el ejemplo de uso del tokenizador con dos sentencias ("first sentence", "second sentence").
- Evaluacion de aceptabilidad linguistica o similitud entre oraciones, coherente con el sufijo "cola" y la metrica MCC reportada.
- Inferencia con mascaras de posiciones (masked positions) para modelos encoder, segun la metodologia de evaluacion descrita.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo encoder de clasificacion, no generativo).
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Moderacion de contenido en ingles: el modelo puede clasificar pares de frases o textos individuales para detectar contenido inapropiado; su tamano reducido (90,6 MiB en Q4_K_M) permite desplegarlo en CPU en entornos con recursos limitados.
- Deteccion de similitud semantica entre consultas: dado un par de frases, el modelo devuelve logits de clasificacion que pueden usarse para agrupar o deduplicar preguntas de usuarios en un sistema de atencion al cliente.
- Filtrado de pares de oraciones en pipelines de datos: en la construccion de datasets de entrenamiento, el modelo puede evaluar la aceptabilidad linguistica o la coherencia de pares de frases en ingles antes de incorporarlos al corpus.
- Clasificacion de reseñas o comentarios: con la cabeza de clasificacion de secuencias, se puede adaptar o usar directamente para etiquetar textos cortos en ingles en tareas de analisis de sentimiento o aceptabilidad.
- Evaluacion de calidad gramatical en herramientas de escritura: el modelo puede puntuar oraciones en ingles para senalar construcciones inaceptables, integrándose en un corrector o asistente de redaccion.
- Investigacion en cuantizacion de encoders: los seis ficheros GGUF con metricas de acuerdo frente a fp32 (MCC, agreement, cosine) permiten estudiar el impacto de la cuantizacion en modelos encoder pequenos y reproducir los resultados del autor.
- Despliegue en dispositivos con memoria limitada: al cargarse mediante NexteraBERTv2.cpp en PyTorch, puede ejecutarse en maquinas sin GPU dedicada para tareas de clasificacion por lotes.

## Benchmarks y rendimiento

El autor publica metricas de precision de la cuantizacion frente al modelo fp32, evaluadas sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de fichero | MCC | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 74,08 | - | - |
| F32 | 74,08 | 100,00 | 1,0000 |
| F16 | 74,08 | 100,00 | 1,0000 |
| Q8_0 | 74,08 | 100,00 | 0,9999 |
| Q6_K | 73,57 | 99,80 | 0,9958 |
| Q5_K_M | 74,08 | 100,00 | 0,9991 |
| Q4_K_M | 73,58 | 99,00 | 0,9866 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en F32 (494,6 MiB de pesos) y alrededor de 0,1 GB en Q4_K_M (90,6 MiB de pesos), mas el overhead de PyTorch y del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe en GPUs consumer muy basicas (por ejemplo, GTX 1050, GTX 1650, RTX 3050) e incluso en iGPU con memoria compartida.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer moderna y en CPU.
- Opciones de despliegue: no es compatible con llama.cpp (`llama-server`, `llama-embedding`) ni, por tanto, con Ollama o TGI; se carga mediante `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-base-cola-gguf | 128,8 M | No disponible | MIT | GGUF | Encoder de clasificacion en ingles; runtime propio NexteraBERTv2.cpp |
| BERT-base | 110 M | 512 tokens (tipico) | Apache 2.0 | safetensors | Encoder generico; no afinado para una tarea concreta |
| DistilBERT-base | 66 M | 512 tokens (tipico) | Apache 2.0 | safetensors | Encoder destilado; ampliamente soportado por librerias estandar |

La comparativa con modelos de la misma categoria es aproximada, ya que la informacion disponible no incluye resultados de benchmarks estandar que permitan comparar el rendimiento frente a BERT-base o DistilBERT. La principal diferencia operativa es que NexteraBERTv2-base-cola-gguf no es compatible con el ecosistema llama.cpp pese a usar GGUF, mientras que los modelos BERT estandar se cargan directamente con la libreria Transformers.

## Limitaciones y advertencias

- Solo soporta ingles; no hay indicacion de capacidades multilingues.
- Al ser un modelo encoder de clasificacion, no genera texto ni soporta razonamiento multi-paso ni tool calling.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los logits de clasificacion pueden ser erroneos en dominios fuera de la distribucion de entrenamiento; no se dispone de datos sobre sesgos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: MIT, permisiva para uso comercial, con la obligacion de incluir el aviso de copyright y la licencia.
- Caveat importante para produccion: los ficheros GGUF no cargan en llama.cpp ni en herramientas basadas en el (Ollama, TGI con backend llama.cpp); requieren el runtime NexteraBERTv2.cpp y descomprimen los pesos a PyTorch, lo que anula parte de las ventajas de memoria de la cuantizacion en tiempo de ejecucion.
- La longitud de contexto no esta documentada en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-cola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-cola
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Otro modelo del autor (referencia de logo): https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en

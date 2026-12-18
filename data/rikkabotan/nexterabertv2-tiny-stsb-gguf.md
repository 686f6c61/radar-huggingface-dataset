# RikkaBotan/NexteraBERTv2-tiny-stsb-gguf

## Resumen

NexteraBERTv2-tiny-stsb-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-tiny-stsb, desarrollado por el investigador independiente japones RikkaBotan. Se trata de un encoder de arquitectura NexteraBERTv2 (familia BERT-like) afinado para una tarea de similitud semantica de frases (STS-B), con 34.190.739 parametros totales y una licencia MIT permisiva.

Su relevancia radica en que ofrece el modelo en seis niveles de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) con perdida practicamente nula de precision: la correlacion de Spearman pasa de 93,14 en fp32 a 93,11 en Q4_K_M, con un coseno de 0,9998 frente a los pesos originales. El archivo Q4_K_M ocupa solo 28,8 MiB, lo que permite desplegar un encoder de clasificacion en entornos con recursos muy limitados.

Es importante senalar que estos archivos GGUF no son compatibles con llama.cpp pese a usar su contenedor y sus formatos de cuantizacion ggml: la arquitectura NexteraBERTv2 no esta soportada por `llama-server` ni `llama-embedding`. La carga se realiza mediante el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder tipo transformer, BERT-like) |
| Parametros totales | 34.190.739 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml; carga via NexteraBERTv2.cpp, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

NexteraBERTv2 es una arquitectura de encoder tipo transformer orientada a tareas de comprension y clasificacion de texto. El modelo base RikkaBotan/NexteraBERTv2-tiny-stsb es un fine-tuning de clasificacion de secuencias sobre la tarea STS-B (Semantic Textual Similarity Benchmark), por lo que su salida son logits de similitud entre dos frases. El modelo cuenta con 34,19 millones de parametros, lo que lo situa en la gama "tiny" de encoders.

La cuantizacion se ha realizado con la herramienta NexteraBERTv2.cpp. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas multiplo de 256 pesos y, cuando no se cumple, se aplica el tipo uniforme mas cercano siguiendo la regla de llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de secuencias y similitud semantica de frases (tarea STS-B).
- Generacion de embeddings de frases para comparacion por coseno.
- Procesamiento de pares de frases (el tokenizer acepta dos textos como entrada).
- Inferencia en ingles unicamente.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.
- Compatible con el flujo de PyTorch tras la descompresion de pesos mediante NexteraBERTv2.cpp.

## Casos de uso

- Busqueda semantica de documentos: el modelo genera embeddings de frases que permiten indexar y recuperar documentos por similitud conceptual en lugar de coincidencia exacta de palabras, con un coste de almacenamiento minimo gracias al archivo Q4_K_M de 28,8 MiB.
- Deduplicacion de registros: comparar pares de titulos, descripciones o entradas de base de datos para detectar duplicados semanticos en pipelines de limpieza de datos.
- Clasificacion de tickets de soporte: asignar automaticamente categorias o prioridades a incidencias comparando su texto con frases de referencia etiquetadas.
- Filtrado de contenido en foros o comentarios: puntuar la similitud de mensajes frente a frases de referencia para moderacion automatica en tiempo real.
- Sistemas de recomendacion basados en texto: calcular afinidad entre descripciones de productos, articulos o perfiles de usuario mediante similitud coseno de embeddings.
- Deteccion de parafrasis en pipelines de evaluacion: comprobar si dos respuestas generadas por un LLM son semanticamente equivalentes, por ejemplo en tareas de control de calidad de datasets.
- Despliegue en dispositivos con recursos limitados: al ocupar menos de 30 MiB en Q4_K_M y mantener una precision practicamente identica a fp32, es adecuado para entornos edge o contenedores con memoria restringida.

## Benchmarks y rendimiento

La model card incluye una evaluacion de precision frente al modelo fp32 original, con 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de archivo | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 93,14 | - |
| F32 | 93,14 | 1,0000 |
| F16 | 93,14 | 1,0000 |
| Q8_0 | 93,13 | 1,0000 |
| Q6_K | 93,13 | 1,0000 |
| Q5_K_M | 93,14 | 0,9999 |
| Q4_K_M | 93,11 | 0,9998 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE completo, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; Q4_K_M ocupa 28,8 MiB en disco y requiere apenas unos pocos cientos de MB de memoria en tiempo de ejecucion tras la descompresion a PyTorch.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU sin problema dado el reducido tamano.
- Cabe en cualquier GPU consumer, incluso en GPUs integradas y en dispositivos edge.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI. La carga se realiza mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-tiny-stsb-gguf | 34,19 M | no disponible | Similitud de frases (STS-B) | MIT | GGUF via NexteraBERTv2.cpp |
| Modelo base RikkaBotan/NexteraBERTv2-tiny-stsb | 34,19 M | no disponible | Similitud de frases (STS-B) | MIT | PyTorch/safetensors (no confirmado) |
| Encoders BERT-tiny de la comunidad | ~14-30 M | 512 tokens tipicamente | Clasificacion / embeddings | MIT/Apache | GGUF, PyTorch, ONNX |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, tarea y licencia.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- No es compatible con llama.cpp, vLLM, Ollama ni TGI: requiere el script especifico de NexteraBERTv2.cpp para cargar los pesos.
- Al ser un encoder afinado para STS-B, no genera texto ni soporta razonamiento, tool calling o agentes.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la puntuacion de similitud puede ser poco fiable en dominios muy alejados de los datos de entrenamiento de STS-B.
- No se dispone de informacion sobre sesgos conocidos ni sobre la longitud maxima de contexto.
- La licencia MIT permite uso comercial sin restricciones destacadas, pero se recomienda verificar la procedencia de los datos de entrenamiento del modelo base.
- El numero de descargas y likes es cero en el momento de la consulta, lo que indica un modelo muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-stsb-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-stsb
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow

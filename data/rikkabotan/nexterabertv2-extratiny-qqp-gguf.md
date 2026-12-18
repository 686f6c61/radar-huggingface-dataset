# RikkaBotan/NexteraBERTv2-extratiny-qqp-gguf

## Resumen

NexteraBERTv2-extratiny-qqp-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-extratiny-qqp, un encoder de la familia NexteraBERTv2 afinado para clasificacion de pares de frases (tarea QQP, Quora Question Pairs). Lo publica RikkaBotan, investigador independiente japones centrado en procesamiento de lenguaje natural, y esta pensado para ejecutar clasificacion de texto con un modelo de apenas 19,5 millones de parametros.

El modelo resuelve el problema de clasificar si dos frases son semanticamente equivalentes o duplicadas, una tarea binaria habitual en sistemas de deteccion de duplicados, moderacion de contenido y busqueda de preguntas relacionadas. Su relevancia practica esta en el tamano: con pesos de 15,5 MiB en Q4_K_M y 78 MiB en F32, cabe en cualquier entorno, incluidos dispositivos con recursos muy limitados, y las metricas reportadas por el autor muestran una precision de 89,60 a 90,20 sobre 500 ejemplos de validacion, practicamente identica a la del modelo en fp32.

La particularidad tecnica es que, aunque los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml (los mismos que llama.cpp), la arquitectura NexteraBERTv2 no es reconocida por llama.cpp, por lo que los ficheros no cargan en `llama-server` ni en `llama-embedding`; se cargan mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que desquantiza los pesos al modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder, segun tags del repositorio) |
| Parametros totales | 19.558.420 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml) |
| Tamano del repositorio | 0,2 GB |
| Pipeline | text-classification |
| Biblioteca | gguf |

## Arquitectura y entrenamiento

NexteraBERTv2 es una arquitectura de tipo encoder, segun los tags del repositorio (`nexterabert_v2`, `encoder`). El modelo base RikkaBotan/NexteraBERTv2-extratiny-qqp es un modelo afinado para clasificacion de secuencias (sequence classification) sobre la tarea QQP, con una cabeza de clasificacion incluida en los ficheros GGUF. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni sobre el dataset de preentrenamiento o el proceso de afinado (si hubo RLHF, DPO u otra tecnica) en la informacion proporcionada.

En cuanto a la cuantizacion, solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas de un multiplo de 256 pesos; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero es autocontenido: incluye pesos, hiperparametros, tokenizer y la cabeza del modelo. El autor reporta que la desquantizacion se realiza en el modelo PyTorch original, de modo que la unica diferencia respecto al modelo base es la cuantizacion.

## Capacidades

- Clasificacion de pares de frases (text-classification), orientada a la tarea QQP: determinar si dos frases son equivalentes o duplicadas.
- Procesamiento de una o dos frases como entrada (el tokenizer admite la segunda frase opcional).
- Salida de logits de clasificacion a traves de la cabeza incluida en el GGUF.
- Soporte de inferencia en CPU y GPU mediante desquantizacion a PyTorch.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.
- Capacidades multilingues: solo ingles (`en`).

## Casos de uso

- Deteccion de preguntas duplicadas en foros y plataformas de Q&A: el modelo recibe dos preguntas y devuelve la probabilidad de equivalencia, con 90,20 de precision en Q4_K_M sobre los 500 ejemplos de validacion reportados, lo que permite enrutar consultas repetidas antes de crear un hilo nuevo.
- Moderacion de contenido duplicado: clasificar pares de comentarios o publicaciones para identificar spam repetido o mensajes copiados, aprovechando que el modelo cabe en 15,5 MiB en Q4_K_M y puede ejecutarse en el mismo servidor de aplicacion sin GPU dedicada.
- Busqueda de preguntas relacionadas en bases de conocimiento: comparar la consulta del usuario con un catalogo de preguntas frecuentes y ordenar por logits de equivalencia, con latencia muy baja al tratarse de un encoder de 19,5 millones de parametros.
- Deduplicacion de datasets de entrenamiento: emparejar frases de un corpus para eliminar ejemplos redundantes antes de entrenar otros modelos, usando la version F32 (78 MiB) para maximizar la fidelidad respecto al modelo original.
- Sistemas de soporte tecnico con tickets: agrupar incidencias equivalentes formuladas con distinta redaccion para asignarlas al mismo caso, con la ventaja de que el modelo solo necesita ingles y un entorno Python con PyTorch.
- Filtrado previo en pipelines de anotacion: preclasificar pares candidatos y enviar solo los casos dudosos a revisores humanos, reduciendo el coste de anotacion manual.
- Despliegue en entornos con recursos restringidos: al cargarse mediante `nexterabert_v2_gguf.load_model` y ocupar decenas de MiB, es adecuado para dispositivos edge o contenedores pequenos donde no cabe un transformer grande.

## Benchmarks y rendimiento

El autor reporta metricas de precision y acuerdo frente al modelo en fp32 sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Fichero | Tipo | Precision | Acuerdo con fp32 | Coseno con fp32 |
|---|---|---:|---:|---:|
| PyTorch fp32 | - | 89,60 | - | - |
| F32 | F32 | 89,60 | 100,00 | 1,0000 |
| F16 | F16 | 89,60 | 100,00 | 1,0000 |
| Q8_0 | Q8_0 | 89,60 | 100,00 | 0,9998 |
| Q6_K | Q6_K | 89,80 | 99,80 | 0,9989 |
| Q5_K_M | Q5_K_M | 90,20 | 99,40 | 0,9934 |
| Q4_K_M | Q4_K_M | 90,20 | 98,60 | 0,9817 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en Q4_K_M (15,5 MiB de pesos) y alrededor de 0,08 GB en F32 (78 MiB), mas el overhead de PyTorch y del tokenizer.
- GPU recomendadas: cualquier GPU, incluida una RTX 4090 o una A100, aunque el modelo es tan pequeno que la GPU no aporta ventaja significativa frente a CPU; tambien funciona en CPU.
- Cabe en cualquier GPU consumer, incluso integradas, y en dispositivos edge.
- Opciones de despliegue: carga mediante `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que desquantiza a PyTorch. No carga en `llama-server`, `llama-embedding` ni, por extension, en herramientas basadas en llama.cpp como Ollama, vLLM o TGI, porque llama.cpp no reconoce esta arquitectura.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia de categoria, se trata de un encoder de clasificacion de 19,5 millones de parametros en ingles, licencia MIT y formato GGUF con cuantizacion ggml, pero no se han aportado metricas de alternativas como DistilBERT o MiniLM para establecer una comparacion numerica.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue declarado.
- Es un modelo de clasificacion de pares de frases, no un modelo generativo: no puede usarse para generacion de texto, chat, tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en pares ambiguos; la precision reportada es de 89,60 a 90,20 sobre 500 ejemplos, no sobre un benchmark completo.
- Los ficheros GGUF no son compatibles con llama.cpp ni con servidores basados en el (`llama-server`, `llama-embedding`, Ollama, vLLM, TGI); requieren el cargador especifico de NexteraBERTv2.cpp.
- La licencia MIT permite uso comercial, pero el modelo base y el codigo de carga deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La longitud de contexto no esta documentada; no debe asumirse una ventana concreta sin consultar la configuracion del modelo base.
- El autor indica que las metricas de cuantizacion se obtuvieron desquantizando al modelo PyTorch original; el rendimiento en otros entornos de ejecucion puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-qqp-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-qqp
- Proyecto NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow

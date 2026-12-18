# RikkaBotan/NexteraBERTv2-JaEn-tiny-toxicity-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-toxicity-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-tiny-toxicity, un encoder de clasificacion de secuencias (toxicidad) afinado para japones e ingles por el investigador independiente RikkaBotan. El modelo base pertenece a la familia NexteraBERTv2 y se distribuye aqui en seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) dentro del contenedor GGUF que usa ggml.

La particularidad tecnica es que estos ficheros no son compatibles con llama.cpp: la arquitectura NexteraBERTv2 no esta implementada en el, por lo que `llama-server` y `llama-embedding` no pueden cargarlos. La carga se realiza mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos y los reconstruye en el modelo de PyTorch.

Su relevancia practica es acotada pero clara: permite ejecutar un clasificador de toxicidad bilingue ja/en con un peso de entre 43 y 205 MiB, lo que facilita su despliegue en entornos con recursos limitados y su integracion en pipelines de moderacion de contenido, siempre que se acepte la dependencia del runtime propietario de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder NexteraBERTv2 (transformer bidireccional) con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml; pesos en F32, F16 y tipos K/uniforme) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, derivado por cuantizacion del checkpoint RikkaBotan/NexteraBERTv2-JaEn-tiny-toxicity, que a su vez es un modelo de clasificacion de secuencias afinado para deteccion de toxicidad en japones e ingles. La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el numero de tokens de entrenamiento, por lo que esos datos figuran como no disponibles.

El proceso de cuantizacion sigue las reglas de ggml: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float32. Los tipos K requieren filas con un numero de pesos multiplo de 256; en caso contrario se aplica el tipo uniforme mas cercano, siguiendo la convencion de llama.cpp. Cada fichero GGUF es autocontenido e incluye pesos, hiperparametros, tokenizador y cabeza del modelo.

## Capacidades

- Clasificacion de texto (pipeline `text-classification`): el modelo devuelve logits de una cabeza de clasificacion de secuencias, orientada a la deteccion de toxicidad.
- Procesamiento bilingue japones-ingles en la misma entrada.
- Entrada de una o dos frases: el ejemplo de uso del tokenizador admite dos argumentos (`first sentence`, `second sentence`), lo que sugiere soporte de tareas de par de secuencias (estilo sentence-pair), aunque la model card no lo especifica formalmente.
- No es un modelo generativo: no produce texto, no tiene modo de razonamiento ni etiquetas think, y no soporta tool calling, function calling ni agentes.
- No dispone de capacidades multimodales (vision, audio) ni de contexto de conversacion multi-turno.

## Casos de uso

- Moderacion de comentarios en japones e ingles: el modelo clasifica cada texto de entrada y devuelve logits que, tras aplicar una funcion de activacion, permiten decidir si un comentario debe revisarse o bloquearse; su tamano (43-59 MiB en cuantizaciones de 4 a 8 bits) lo hace viable en servidores modestos.
- Filtrado previo en pipelines de datos: al procesar corpus web bilingues, se puede ejecutar el modelo sobre cada documento para descartar contenido toxico antes de usarlo en entrenamiento, con la ventaja de que el coste por ejemplo es bajo gracias a los ficheros Q4_K_M y Q5_K_M.
- Clasificacion por lotes en CPU: los ficheros de 43-59 MiB permiten ejecutar la inferencia en CPU sin GPU, por lo que encaja en tareas de anotacion masiva de datasets ja/en.
- Sistemas de alerta temprana en foros o chats: integrado como paso intermedio entre la recepcion del mensaje y su publicacion, el modelo puede marcar mensajes potencialmente toxicos para revision humana.
- Evaluacion comparativa de cuantizaciones: los seis ficheros permiten medir el impacto de la cuantizacion en un clasificador real; segun la model card, todas las variantes mantienen una concordancia del 100,00 % con el modelo fp32 en 500 ejemplos de validacion y un coseno de 0,9999 o 1,0000.
- Investigacion sobre arquitecturas de encoder: el proyecto NexteraBERTv2.cpp y su cargador GGUF sirven como base para estudiar la serializacion y cuantizacion de encoders BERT-like fuera del ecosistema llama.cpp.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, GLUE, etc.). El unico dato cuantitativo disponible es la comparacion de cada fichero cuantizado frente al modelo fp32, evaluada sobre 500 ejemplos de validacion con posiciones enmascaradas para un encoder:

| Tipo de fichero | Concordancia con fp32 (%) | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 100,00 | 1,0000 |
| Q6_K | 100,00 | 1,0000 |
| Q5_K_M | 100,00 | 0,9999 |
| Q4_K_M | 100,00 | 1,0000 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 43,1 MiB (Q4_K_M) y 204,6 MiB (F32) de pesos; el consumo real anade el overhead de PyTorch, el tokenizador y los tensores activos, no cuantificados en la model card.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente por tamano; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual, e incluso en CPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, porque estas herramientas no reconocen la arquitectura NexteraBERTv2. La unica via documentada es el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos y los carga en el modelo de PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (parametros, contexto) del modelo base ni de alternativas, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el modelo comparte categoria con clasificadores de toxicidad basados en encoders BERT multilingues, pero la informacion proporcionada no incluye cifras que permitan compararlos.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-toxicity-gguf | no disponible | no disponible | MIT | GGUF (carga via NexteraBERTv2.cpp) | Clasificador de toxicidad ja/en cuantizado |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un clasificador de toxicidad entrenado en japones e ingles, cabe esperar sesgos propios del dataset de entrenamiento, que no se describe.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, sin metricas de precision/recall publicadas.
- Limitaciones de contexto e idioma: solo japones e ingles; la longitud maxima de secuencia no se indica.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia.
- Caveat critico para produccion: los ficheros GGUF no cargan en llama.cpp ni en herramientas derivadas (llama-server, llama-embedding, Ollama, etc.); el despliegue exige el runtime Python de NexteraBERTv2.cpp, una dependencia no estandar que anade complejidad operativa.
- El modelo tiene un unico uso previsto (clasificacion de toxicidad); no debe emplearse como generador ni como modelo de chat.
- No se han publicado datos de parametros, contexto ni benchmarks estandar, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-toxicity-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-toxicity
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow

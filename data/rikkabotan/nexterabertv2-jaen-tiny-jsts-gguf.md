# RikkaBotan/NexteraBERTv2-JaEn-tiny-jsts-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-jsts-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-tiny-jsts, desarrollado por el investigador independiente japones RikkaBotan. Se trata de un encoder de arquitectura NexteraBERTv2 (familia tipo BERT) afinado para tareas de clasificacion de texto (pipeline text-classification) en japones e ingles, y distribuido con pesos cuantizados en varios formatos de ggml.

El modelo resuelve el problema de ejecutar un encoder de clasificacion en entornos con recursos limitados: el repo ocupa 0,5 GB en total y los ficheros individuales van desde 204,6 MiB (F32) hasta 43,1 MiB (Q4_K_M). La relevancia practica esta en que cada fichero GGUF es autocontenido (pesos, hiperparametros, tokenizer y cabeza de clasificacion) y se carga mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que desquantiza los pesos a PyTorch.

Un caveat importante: aunque los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, llama.cpp no reconoce esta arquitectura, por lo que no se cargan en `llama-server` ni en `llama-embedding`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder tipo transformer, tag `nexterabert_v2`, `encoder`) |
| Parametros totales | no disponible (el sufijo "tiny" sugiere un modelo pequeno, pero no se indica el numero exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor ggml) |

Tamano de los ficheros publicados:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---|---:|
| `NexteraBERTv2-JaEn-tiny-jsts-F32.gguf` | F32 | sin cuantizar | 204,6 MiB |
| `NexteraBERTv2-JaEn-tiny-jsts-F16.gguf` | F16 | media precision | 105,6 MiB |
| `NexteraBERTv2-JaEn-tiny-jsts-Q8_0.gguf` | Q8_0 | 8 bits | 59,2 MiB |
| `NexteraBERTv2-JaEn-tiny-jsts-Q6_K.gguf` | Q6_K | 6 bits | 59,2 MiB |
| `NexteraBERTv2-JaEn-tiny-jsts-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 45,8 MiB |
| `NexteraBERTv2-JaEn-tiny-jsts-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 43,1 MiB |

## Arquitectura y entrenamiento

La arquitectura es NexteraBERTv2, una familia de encoders tipo BERT orientada a clasificacion de secuencias (el modelo base se etiqueta como `sequence-classification`). El proceso de cuantizacion se realizo con NexteraBERTv2.cpp, que genera ficheros GGUF autocontenidos con pesos, hiperparametros, tokenizer y cabeza del modelo. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, biases y otros tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un multiplo de 256 pesos; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El modelo base es RikkaBotan/NexteraBERTv2-JaEn-tiny-jsts, afinado para clasificacion de secuencias; la model card no detalla los datos de preentrenamiento ni de ajuste.

## Capacidades

- Clasificacion de texto (pipeline `text-classification`) sobre pares de frases o frases individuales, con tokenizer que acepta dos sentencias (`tokenizer("first sentence", "second sentence")`).
- Modelo encoder con cabeza de clasificacion incluida en el fichero GGUF.
- Soporte bilingue japones-ingles (ja, en).
- Inferencia mediante desquantizacion a PyTorch con `load_model` del proyecto NexteraBERTv2.cpp.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento (es un encoder de clasificacion, no un modelo generativo).

## Casos de uso

- Clasificacion de pares de frases en japones e ingles: el modelo acepta dos sentencias y devuelve logits, adecuado para tareas de similitud textual, entailment o parafraseo en entornos bilingues.
- Moderacion de contenido en aplicaciones japonesas: al ser un encoder pequeno (43,1 MiB en Q4_K_M) puede ejecutarse en CPU y filtrar textos antes de pasarlos a un modelo generativo.
- Enrutamiento de consultas en sistemas de atencion al cliente: clasificar la intencion de una consulta en japones o ingles para dirigirla al departamento o pipeline adecuado.
- Clasificacion de documentos en pipelines de procesamiento por lotes: el bajo tamano de los ficheros cuantizados permite procesar grandes volumenes en servidores sin GPU.
- Deteccion de duplicados o pares relacionados en corpus bilingues: usando la entrada de dos sentencias para puntuar la relacion entre textos.
- Clasificacion en dispositivos con recursos limitados: los ficheros Q4_K_M (43,1 MiB) y Q5_K_M (45,8 MiB) caben en memoria de cualquier portatil o dispositivo embebido, con perdida minima de precision segun los datos del autor.
- Integracion en entornos PyTorch existentes: el script `load_model` desquantiza a PyTorch, por lo que se puede insertar en un pipeline ya escrito en Python sin cambiar el modelo de ejecucion.

## Benchmarks y rendimiento

La model card proporciona datos de precision de las cuantizaciones frente al modelo fp32 original (500 ejemplos de validacion, posiciones enmascaradas para un encoder; puntuaciones multiplicadas por 100 excepto el coseno):

| Tipo de fichero | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 86,78 | - |
| F32 | 86,78 | 1,0000 |
| F16 | 86,78 | 1,0000 |
| Q8_0 | 86,75 | 1,0000 |
| Q6_K | 86,75 | 1,0000 |
| Q5_K_M | 86,67 | 0,9998 |
| Q4_K_M | 86,86 | 0,9996 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos; el fichero mas grande (F32) ocupa 204,6 MiB en disco y el mas pequeno (Q4_K_M) 43,1 MiB.
- GPU recomendadas: no se especifican; por el tamano, cualquier GPU consumer (incluso integradas) es suficiente. No se requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: no se puede usar con llama.cpp (`llama-server`, `llama-embedding`) porque no reconoce la arquitectura. El unico metodo documentado es el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que desquantiza a PyTorch. No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia de categoria, el modelo pertenece a la familia de encoders bilingues japones-ingles para clasificacion de secuencias, pero no se han facilitado resultados de benchmarks ni especificaciones de alternativas que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- No se cargan en llama.cpp ni en herramientas basadas en llama.cpp (`llama-server`, `llama-embedding`); requieren el script especifico de NexteraBERTv2.cpp.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y compartir-igual; las obras derivadas deben distribuirse bajo la misma licencia. La cuantizacion no cambia los terminos.
- Solo soporta japones e ingles; no se documenta cobertura de otros idiomas.
- Longitud de contexto no disponible; al ser un encoder tipo BERT, es probable que tenga un limite fijo, pero no se especifica.
- Riesgo de alucinacion no aplica en el sentido generativo (es un clasificador), pero si existe riesgo de clasificaciones erroneas en dominios fuera de la distribucion de entrenamiento; no se documentan datos de entrenamiento ni sesgos conocidos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion externa.
- El sufijo "tiny" indica un modelo pequeno; no se dispone del numero exacto de parametros.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsts-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsts
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow

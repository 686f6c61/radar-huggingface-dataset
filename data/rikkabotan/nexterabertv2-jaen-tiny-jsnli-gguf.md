# RikkaBotan/NexteraBERTv2-JaEn-tiny-jsnli-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-jsnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-tiny-jsnli, un encoder especializado en clasificacion de secuencias (pipeline `text-classification`) afinado sobre JSNLI, un corpus de inferencia de lenguaje natural en japones. El desarrollo corre a cargo de RikkaBotan, investigador independiente japones centrado en procesamiento de lenguaje natural, y el modelo cubre los idiomas japones e ingles.

La relevancia de esta publicacion es practica: redistribuye los pesos del modelo base en seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) dentro del contenedor GGUF, con tamanos que van de 204,6 MiB a 43,1 MiB. Esto permite ejecutar un encoder de clasificacion en entornos con poca memoria, manteniendo una concordancia con el modelo fp32 original de entre el 97,80 % y el 100,00 % segun la cuantizacion.

Un detalle tecnico importante: los ficheros usan el formato de cuantizacion de ggml (el mismo que emplea llama.cpp), pero llama.cpp no reconoce esta arquitectura, por lo que no se cargan en `llama-server` ni en `llama-embedding`. La carga se realiza mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos hacia el modelo de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder de tipo BERT, variante "tiny") |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor de ggml; pesos, hiperparametros, tokenizer y cabeza de clasificacion incluidos en cada fichero) |

Tabla de ficheros publicados:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---|---:|
| `NexteraBERTv2-JaEn-tiny-jsnli-F32.gguf` | F32 | sin cuantizar | 204,6 MiB |
| `NexteraBERTv2-JaEn-tiny-jsnli-F16.gguf` | F16 | media precision | 105,6 MiB |
| `NexteraBERTv2-JaEn-tiny-jsnli-Q8_0.gguf` | Q8_0 | 8 bits | 59,2 MiB |
| `NexteraBERTv2-JaEn-tiny-jsnli-Q6_K.gguf` | Q6_K | 6 bits | 59,2 MiB |
| `NexteraBERTv2-JaEn-tiny-jsnli-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 45,8 MiB |
| `NexteraBERTv2-JaEn-tiny-jsnli-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 43,1 MiB |

## Arquitectura y entrenamiento

El modelo es un encoder de tipo transformer con arquitectura NexteraBERTv2 en variante "tiny", afinado para clasificacion de secuencias sobre JSNLI, un conjunto de inferencia de lenguaje natural en japones. Al tratarse de un encoder, no genera texto: produce logits de clasificacion a partir de una o dos frases de entrada, tal como muestra el ejemplo de uso de la model card (`tokenizer("first sentence", "second sentence (or omit)")`).

Los detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La innovacion destacable de esta publicacion concreta es el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un multiplo de 256 pesos; el resto de filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido e incluye pesos, hiperparametros, tokenizer y cabeza del modelo.

## Capacidades

- Clasificacion de secuencias de texto (pipeline `text-classification`), incluyendo tareas de inferencia de lenguaje natural en japones e ingles.
- Procesamiento de pares de frases (premisa e hipotesis) o de una unica frase, segun el ejemplo de uso de la model card.
- Ejecucion en entornos de baja memoria gracias a las variantes cuantizadas de 43,1 a 204,6 MiB.
- Carga mediante el script `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos hacia PyTorch.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un encoder de clasificacion.

## Casos de uso

- Clasificacion de pares de frases en japones: el modelo evalua si una hipotesis se deduce de una premisa (tarea JSNLI), lo que permite construir sistemas de deteccion de contradicciones o de implicacion textual en corpus japoneses.
- Filtrado de contenidos en aplicaciones japonesas: al ser un encoder "tiny" cuantizado a Q4_K_M (43,1 MiB), puede desplegarse en servidores modestos para clasificar entradas de usuario en tiempo real.
- Verificacion de coherencia en pipelines de datos: clasificar pares de frases para detectar duplicados semanticos o inconsistencias en conjuntos de datos bilingues ja-en.
- Clasificacion en dispositivos con recursos limitados: las variantes Q5_K_M y Q4_K_M caben en memoria muy reducida y permiten inferencia local en entornos sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: los datos de concordancia con fp32 publicados en la model card permiten analizar el compromiso entre tamano y fidelidad en un encoder concreto.
- Integracion en herramientas de investigacion sobre NLI japones: el formato GGUF autocontenido facilita la distribucion reproducible del modelo junto con su tokenizer y su cabeza de clasificacion.

## Benchmarks y rendimiento

La model card publica datos de concordancia de cada cuantizacion frente al modelo fp32 original, evaluados sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de fichero | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,60 | 0,9999 |
| Q6_K | 99,60 | 0,9999 |
| Q5_K_M | 99,00 | 0,9983 |
| Q4_K_M | 97,80 | 0,9977 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 43,1 MiB (Q4_K_M) y 204,6 MiB (F32) solo para los pesos; el consumo total depende del framework de ejecucion y del tamano de lote.
- GPU recomendadas: no disponible. Por el tamano del modelo, cualquier GPU consumer moderna es mas que suficiente; el modelo cabe incluso en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MiB de memoria libre.
- Opciones de despliegue: carga mediante `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a PyTorch. No es compatible con `llama-server` ni `llama-embedding` de llama.cpp, ni se indica soporte para vLLM, TGI, Ollama u otros servidores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base sin cuantizar (RikkaBotan/NexteraBERTv2-JaEn-tiny-jsnli) es la alternativa directa, con pesos en PyTorch y sin la reduccion de tamano que aportan los ficheros GGUF.

## Limitaciones y advertencias

- Los ficheros GGUF no cargan en llama.cpp (`llama-server`, `llama-embedding`) porque esa herramienta no conoce la arquitectura NexteraBERTv2; es necesario usar el script de carga de NexteraBERTv2.cpp.
- La cuantizacion Q4_K_M reduce la concordancia con fp32 al 97,80 %, lo que puede ser insuficiente en tareas sensibles a pequenas diferencias en los logits.
- El modelo esta afinado sobre JSNLI (japones); su comportamiento fuera de ese dominio y en ingles no esta documentado en la informacion disponible.
- Al ser un encoder de clasificacion, no genera texto ni soporta conversaciones, tool calling ni razonamiento multi-paso.
- La licencia cc-by-sa-4.0 impone atribucion y compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para uso comercial en produccion.
- No se han publicado detalles de sesgos, tasas de alucinacion (no aplica a un clasificador, pero si la calibracion de sus puntuaciones) ni evaluaciones fuera del conjunto de validacion citado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsnli
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow

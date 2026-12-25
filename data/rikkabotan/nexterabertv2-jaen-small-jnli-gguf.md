# RikkaBotan/NexteraBERTv2-JaEn-small-jnli-gguf

## Resumen

NexteraBERTv2-JaEn-small-jnli-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-small-jnli, un encoder bilingue japones-ingles afinado para la tarea JNLI (inferencia en lenguaje natural en japones). Lo publica el investigador independiente RikkaBotan y el proceso de cuantizacion se ha realizado con su propio runtime en C++ denominado NexteraBERTv2.cpp.

El modelo resuelve el problema de ejecutar un encoder de clasificacion de pares de frases sin depender de PyTorch: cada fichero GGUF es autocontenido (pesos, hiperparametros, tokenizador y cabeza de clasificacion) y se ejecuta en CPU mediante un kernel int8, con un modelo de 170,3 MiB en F16 o 59,5 MiB en Q4_K_M. Es relevante porque demuestra una via de despliegue ligera para clasificacion textual bilingue en entornos sin GPU y sin stack de entrenamiento, con una perdida de precision medida frente al modelo fp32 inferior a 1,3 puntos.

La arquitectura subyacente es de tipo encoder (tag `nexterabert_v2`), descrita como "small" en el nombre del modelo, con soporte de clasificacion de pares de secuencias. No se dispone de datos publicados sobre el numero exacto de parametros, la longitud de contexto ni la composicion del corpus de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (tag `nexterabert_v2`), con cabeza de clasificacion de secuencias |
| Parametros totales | No disponible (variante "small"; fichero F32 de 333,4 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor ggml), con tokenizador y cabeza incluidos en cada fichero |

Tamano de los ficheros publicados:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---|---|
| NexteraBERTv2-JaEn-small-jnli-F32.gguf | F32 | sin cuantizar | 333,4 MiB |
| NexteraBERTv2-JaEn-small-jnli-F16.gguf | F16 | media precision | 170,3 MiB |
| NexteraBERTv2-JaEn-small-jnli-Q8_0.gguf | Q8_0 | 8 bits | 93,8 MiB |
| NexteraBERTv2-JaEn-small-jnli-Q6_K.gguf | Q6_K | 6 bits | 76,5 MiB |
| NexteraBERTv2-JaEn-small-jnli-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 67,8 MiB |
| NexteraBERTv2-JaEn-small-jnli-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 59,5 MiB |

## Arquitectura y entrenamiento

Se trata de un encoder de la familia NexteraBERTv2 con cabeza de clasificacion de secuencias, afinado sobre la tarea JNLI (inferencia en lenguaje natural en japones) a partir del modelo base RikkaBotan/NexteraBERTv2-JaEn-small-jnli. La model card no detalla el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni la funcion de activacion; tampoco indica el volumen de tokens de preentrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el formato de cuantizacion y su runtime: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normalizaciones, los kernels de convolucion, los sesgos y los tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un multiplo de 256 pesos; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. El runtime en C++ de NexteraBERTv2.cpp cuantiza tambien las activaciones a 8 bits para los tipos cuantizados.

Precision frente al modelo fp32 (cada fichero desquantizado y ejecutado en el mismo modelo de PyTorch; 500 ejemplos de validacion, posiciones enmascaradas para el encoder; las puntuaciones distintas del coseno multiplicadas por 100):

| Tipo de fichero | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,40 | 1,0000 |
| Q6_K | 99,80 | 0,9998 |
| Q5_K_M | 99,80 | 0,9995 |
| Q4_K_M | 99,60 | 0,9986 |

En los modelos comprobados por el autor, Q8_0 se mantiene dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3 puntos.

## Capacidades

- Clasificacion de secuencias y de pares de frases (pipeline `text-classification`), orientada a la tarea JNLI.
- Evaluacion de relacion entre dos frases en japones e ingles mediante la llamada `logits(sentence, sentence2)` del binding de Python.
- Inferencia en CPU sin PyTorch: los tipos cuantizados se ejecutan en un kernel int8.
- Ejecucion autocontenida: cada GGUF incluye pesos, hiperparametros, tokenizador y cabeza.
- No soporta generacion de texto libre, tool calling, uso como agente ni capacidades multimodales; es un encoder de clasificacion.
- No se documentan capacidades de razonamiento multi-paso ni modo de pensamiento (etiquetas think).

## Casos de uso

- Clasificacion de pares de frases en japones en entornos sin GPU: se carga el fichero Q4_K_M (59,5 MiB) con el runtime de NexteraBERTv2.cpp y se obtienen logits de inferencia natural para cada par, con precision practicamente identica a fp32.
- Moderacion o filtrado de contenido bilingue japones-ingles: el modelo evalua pares de textos y devuelve puntuaciones de clasificacion; al ejecutarse en CPU con un kernel int8, se puede integrar en servicios de bajo coste.
- Verificacion de respuestas en sistemas de recuperacion documental: dado un par pregunta-respuesta candidata, el encoder produce la clasificacion de relacion, util en pipelines de QA extractivo en japon.
- Etiquetado de datos a escala en investigacion NLP: con 59,5 MiB por instancia y sin necesidad de PyTorch, se pueden lanzar multiples procesos en CPU para anotar corpus japoneses.
- Despliegue en dispositivos de borde o entornos aislados: la ausencia de dependencia de PyTorch y el tamano reducido permiten ejecutar el modelo en maquinas sin acelerador grafico.
- Comparacion de variantes de cuantizacion en experimentos de reproducibilidad: los seis ficheros permiten medir el efecto de cada tipo de cuantizacion frente al modelo fp32 en el mismo conjunto de validacion.
- Uso como componente de un clasificador mayor: el binding de Python expone los logits, de modo que puede alimentar una capa de decision o un ensamblaje de clasificadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, GLUE, JGLUE ni metricas de JNLI).

Los unicos datos de rendimiento proporcionados son de velocidad y latencia del runtime, medidos en un Core Ultra 7 265K con 18 hilos sobre los encoders extratiny, small y base en ingles:

- Q4_K_M en el runtime de C++ es entre 2,3 y 5,0 veces mas rapido que el modelo fp32 de PyTorch para una secuencia.
- Para un lote de 8, la mejora es de entre 2,0 y 3,5 veces.
- Todos los tipos cuantizados se ejecutan a la misma velocidad porque comparten el kernel int8; el tipo solo cambia el tamano y la precision.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el runtime de NexteraBERTv2.cpp funciona en CPU. En memoria de sistema, el fichero Q4_K_M ocupa 59,5 MiB, Q8_0 93,8 MiB y F32 333,4 MiB, mas el espacio de activaciones y tokenizador.
- GPU recomendadas: no aplica; la model card indica ejecucion en CPU con el runtime C++.
- Cabe en GPU consumer: no se documenta soporte GPU en la informacion disponible; el despliegue descrito es en CPU.
- Opciones de despliegue: `nexterabertv2-cli` y el binding de Python del repositorio NexteraBERTv2.cpp. Los ficheros GGUF no cargan en `llama-server` ni en `llama-embedding`, porque llama.cpp no conoce esta arquitectura. Para PyTorch existe `python/nexterabert_v2_gguf.py`, que carga el fichero desquantizado en el modelo; es mas pequeno en disco, no mas rapido.
- Latencia y throughput: el autor publica una grafica de latencia en el repositorio y los factores de aceleracion indicados (2,3x-5,0x frente a PyTorch fp32 en una secuencia; 2,0x-3,5x en lote de 8), sin valores absolutos de milisegundos.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables reales (misma tarea JNLI en japones o encoders cuantizados en el mismo runtime) en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-jnli-gguf | No disponible (variante small) | No disponible | CC-BY-SA-4.0 | GGUF en Hugging Face; solo runtime NexteraBERTv2.cpp |
| NexteraBERTv2-JaEn-small-jnli (base) | No disponible | No disponible | CC-BY-SA-4.0 | Hugging Face (pesos sin cuantizar) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el ajuste es especifico de JNLI y del par de idiomas japones-ingles, por lo que el rendimiento fuera de esos dominios no esta garantizado.
- Riesgo de alucinacion: al ser un encoder de clasificacion no genera texto, pero sus logits pueden estar mal calibrados en pares de frases fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: solo se soportan japones e ingles; la longitud maxima de contexto no esta disponible en la informacion proporcionada.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribucion y share-alike; la cuantizacion no cambia los terminos del modelo base, por lo que cualquier obra derivada publicada debe distribuirse bajo la misma licencia.
- Caveat de produccion importante: los GGUF generados con NexteraBERTv2.cpp no son compatibles con llama.cpp, vLLM, TGI ni Ollama; el despliegue depende del runtime C++ del propio autor, que debe compilarse (`cmake -B build && cmake --build build --config Release -j`) y del binding de Python del repositorio.
- El runtime cuantiza las activaciones a 8 bits para los tipos cuantizados; el autor reporta desviaciones de hasta 1,3 puntos para Q4_K_M en los modelos comprobados, que deben verificarse en el propio dominio de uso.
- No hay documentacion publicada sobre el proceso de entrenamiento, datos ni evaluacion de sesgos, lo que limita su uso en contextos regulados.
- El modelo tiene 0 likes y 204 descargas en el momento de la consulta; es un artefacto de investigacion con soporte comunitario limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jnli
- Runtime C++ NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png

# RikkaBotan/NexteraBERTv2-extratiny-qnli-gguf

## Resumen

NexteraBERTv2-extratiny-qnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-extratiny-qnli, un encoder de tipo BERT afinado para clasificacion de secuencias (tarea QNLI, inferencia de implicacion textual en ingles). Lo publica RikkaBotan, un investigador independiente japones, y esta pensado para ejecutar clasificacion de texto con un modelo muy pequeno (19,5 millones de parametros) en entornos con recursos limitados.

El interes practico del repositorio no esta en el modelo base, sino en el formato: ofrece seis ficheros GGUF autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) que van de 78 MiB en F32 a 15,5 MiB en Q4_K_M, con una perdida de precision minima frente al modelo en fp32 (acuerdo del 98 % en Q4_K_M y 100 % en F16 y Q8_0 sobre 500 ejemplos de validacion). Es relevante ahora porque demuestra que la cuantizacion GGUF de llama.cpp puede aplicarse a arquitecturas encoder fuera del ecosistema de modelos generativos, manteniendo la fidelidad de las predicciones.

La advertencia principal es que estos ficheros no cargan en `llama-server` ni en `llama-embedding`: requieren el cargador propio `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos y los reconstruye en el modelo PyTorch original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), cabeza de clasificacion de secuencias |
| Parametros totales | 19.558.420 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor ggml; pesos 2D cuantizados, normas, sesgos y kernels en fp32) |

Tabla de ficheros disponibles:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---|---:|
| NexteraBERTv2-extratiny-qnli-F32.gguf | F32 | sin cuantizar | 78,0 MiB |
| NexteraBERTv2-extratiny-qnli-F16.gguf | F16 | media precision | 40,9 MiB |
| NexteraBERTv2-extratiny-qnli-Q8_0.gguf | Q8_0 | 8 bits | 23,6 MiB |
| NexteraBERTv2-extratiny-qnli-Q6_K.gguf | Q6_K | 6 bits | 19,5 MiB |
| NexteraBERTv2-extratiny-qnli-Q5_K_M.gguf | Q5_K_M | 5 bits (proyecciones de salida a 6 bits) | 17,4 MiB |
| NexteraBERTv2-extratiny-qnli-Q4_K_M.gguf | Q4_K_M | 4 bits (proyecciones de salida a 6 bits) | 15,5 MiB |

## Arquitectura y entrenamiento

Se trata de un encoder de la familia NexteraBERTv2, derivado de RikkaBotan/NexteraBERTv2-extratiny-qnli, afinado para clasificacion de secuencias en la tarea QNLI (Question Natural Language Inference, del conjunto GLUE: determinar si una oracion es consecuencia de otra). El modelo base tiene 19.558.420 parametros, lo que lo situa en la categoria "extratiny" dentro de la familia. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni longitud maxima de secuencia en la informacion proporcionada.

El proceso de cuantizacion lo realiza NexteraBERTv2.cpp, que sigue las reglas de llama.cpp: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas multiples de 256 pesos; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano. La validacion de cada fichero descomprime los pesos y los ejecuta en el mismo modelo PyTorch que los pesos originales, de modo que la unica diferencia medida es la cuantizacion.

## Capacidades

- Clasificacion de secuencias en ingles: inferencia de implicacion textual (QNLI) sobre pares de oraciones, con salida de logits por clase.
- Salida de logits crudos (`model(**inputs).logits`), apta para pipelines de clasificacion binaria o de puntuacion.
- Tokenizador incluido dentro de cada fichero GGUF (no requiere descarga separada).
- Ejecucion autocontenida: pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico fichero.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes, vision, audio ni modo thinking: es un encoder de clasificacion.

## Casos de uso

- Clasificacion de pares de oraciones en pipelines de NLP: el modelo recibe dos secuencias y devuelve logits para decidir si existe relacion de implicacion; util como componente en sistemas de pregunta-respuesta o deteccion de duplicados en ingles.
- Filtrado de datos de entrenamiento: con 19,5 M de parametros y ficheros de 15-24 MiB, puede ejecutarse en CPU para etiquetar grandes volumenes de pares de frases y descartar ejemplos inconsistentes antes de entrenar modelos mayores.
- Servicio de bajo coste en produccion: al caber en cualquier GPU consumer y ejecutarse en CPU con PyTorch, es adecuado para endpoints de clasificacion con latencia baja y sin requisitos de VRAM apreciables.
- Evaluacion de cuantizacion: el repositorio sirve como referencia para medir el impacto de Q4_K_M, Q5_K_M, Q6_K y Q8_0 frente a fp32 en un encoder pequeno, con datos de acuerdo y coseno ya publicados.
- Integracion en herramientas de investigacion: el cargador `nexterabert_v2_gguf.py` permite usar el modelo desde Python sin depender de llama.cpp, lo que facilita prototipos con PyTorch y Hugging Face Hub.
- Distribucion en entornos con espacio restringido: el fichero Q4_K_M de 15,5 MiB se puede empaquetar en imagenes de contenedor, aplicaciones de escritorio o dispositivos embebidos donde un modelo de cientos de MiB no cabria.
- Pruebas de regresion de cuantizacion: comparar la prediccion de cada fichero GGUF con la del modelo fp32 sobre el mismo conjunto de validacion para detectar degradaciones antes de desplegar.

## Benchmarks y rendimiento

Datos publicados en la model card (500 ejemplos de validacion, posiciones enmascaradas para un encoder; precision y acuerdo multiplicados por 100):

| Fichero | Precision | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 86,60 | - | - |
| F32 | 86,60 | 100,00 | 1,0000 |
| F16 | 86,60 | 100,00 | 1,0000 |
| Q8_0 | 86,40 | 99,80 | 0,9998 |
| Q6_K | 86,60 | 99,60 | 0,9977 |
| Q5_K_M | 86,20 | 99,20 | 0,9914 |
| Q4_K_M | 87,40 | 98,00 | 0,9851 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE completo, etc.) en la informacion disponible; la unica metrica es la precision de validacion anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB con cualquiera de los ficheros; el mayor (F32, 78 MiB) ocupa menos de 100 MB de memoria.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) es sobrada, y tambien aceleradores de gama baja.
- Cabe en GPU consumer: si, en todas; el cuello de botella no es la memoria sino el coste del cargador Python.
- Opciones de despliegue: no es compatible con llama.cpp (`llama-server`, `llama-embedding` no reconocen la arquitectura). Se carga mediante `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a PyTorch. No se indica soporte de vLLM, TGI, Ollama ni llama-cpp-python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base RikkaBotan/NexteraBERTv2-extratiny-qnli (fp32, mismo numero de parametros) seria la alternativa directa, pero no se han publicado sus especificaciones completas ni metricas comparativas frente a otros encoders.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NexteraBERTv2-extratiny-qnli-gguf | 19.558.420 | no disponible | CC-BY-SA-4.0 | GGUF |
| NexteraBERTv2-extratiny-qnli (base) | 19.558.420 | no disponible | CC-BY-SA-4.0 | PyTorch |
| Otros encoders comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo ingles: el modelo esta etiquetado con `en`; no hay soporte multilingue documentado.
- Tarea acotada: es un clasificador QNLI, no un modelo generativo; no puede usarse para chat, generacion de codigo ni razonamiento abierto.
- No carga en llama.cpp: los ficheros GGUF usan una arquitectura que `llama-server` y `llama-embedding` no conocen; el despliegue exige el cargador Python de NexteraBERTv2.cpp.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia; conviene revisar la compatibilidad con el producto antes de integrarlo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion puede producir falsos positivos y negativos; la precision de validacion es del 86,60 % en fp32, por lo que no es un oraculo.
- Cuantizacion: Q4_K_M reduce el acuerdo con fp32 al 98,00 % y el coseno a 0,9851; para tareas sensibles a la calibracion de probabilidades conviene usar Q8_0 o F16.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con secuencias largas sin consultar la model card del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni soporte de la comunidad.
- El modelo base no incluye informacion sobre sesgos; al estar entrenado sobre QNLI (texto en ingles de dominio general), puede heredar sesgos del corpus de origen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-qnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-qnli
- Proyecto NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png

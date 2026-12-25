# RikkaBotan/NexteraBERTv2-JaEn-tiny-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-gguf es la version cuantizada en formato GGUF del encoder NexteraBERTv2-JaEn-tiny, un modelo de tipo BERT con cabeza de masked language modeling (fill-mask) entrenado para japones e ingles por el investigador independiente RikkaBotan. El modelo resuelve tareas de representacion de texto y prediccion de tokens enmascarados, y se distribuye en seis variantes de cuantizacion (de F32 a Q4_K_M) dentro de un contenedor GGUF autocontenido que incluye pesos, hiperparametros, tokenizador y cabeza de prediccion.

Su relevancia reside en el runtime asociado, NexteraBERTv2.cpp: los ficheros usan los formatos ggml de llama.cpp, pero llama.cpp no reconoce esta arquitectura, por lo que la inferencia se ejecuta en CPU con un kernel int8 especifico y sin dependencias de PyTorch. El autor reporta que la variante Q4_K_M es entre 2,3 y 5,0 veces mas rapida que el modelo original en PyTorch fp32 en una sola secuencia, y que el fichero Q4_K_M ocupa 43,5 MiB, lo que lo hace apto para despliegues ligeros en CPU.

El tamano exacto de parametros y la longitud de contexto del modelo base no aparecen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder tipo BERT (familia nexterabert_v2) con cabeza de masked language modeling |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (ggml), con pesos de capas lineales y matriz de embeddings cuantizados; normas, convoluciones, sesgos y tensores pequenos en float32 |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer de la familia NexteraBERTv2, preentrenado con cabeza de masked language modeling para japones e ingles, y la variante publicada es su version cuantizada mediante NexteraBERTv2.cpp. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequenos permanecen en 32 bits. En los tipos K (Q6_K, Q5_K_M, Q4_K_M), las proyecciones de salida se mantienen en 6 bits y, segun la regla de llama.cpp, las filas que no son multiplos de 256 pesos usan el tipo uniforme mas cercano.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La innovacion destacable esta en la infraestructura de cuantizacion y ejecucion: el runtime C++ admite los formatos ggml con un kernel int8 para tipos cuantizados, y el autor afirma que todas las variantes cuantizadas se ejecutan a la misma velocidad, de modo que la eleccion de tipo solo afecta al tamano en disco y a la precision.

## Capacidades

- Relleno de mascaras (fill-mask) y prediccion de tokens enmascarados.
- Extraccion de embeddings de texto: representaciones con mean pooling y normalizacion L2.
- Procesamiento de texto en japones e ingles.
- Clasificacion y tareas downstream derivadas del encoder (fine-tuning no incluido en el paquete).
- Inferencia en CPU sin PyTorch mediante el runtime C++ NexteraBERTv2.cpp y su binding de Python.
- Carga de los ficheros en el modelo PyTorch original mediante la utilidad de de-cuantizacion `python/nexterabert_v2_gguf.py`.
- No soporta generacion autoregresiva, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Relleno de huecos en busqueda y autocompletado: el modelo predice los tokens enmascarados en consultas en japones o ingles y puede integrarse en un servicio de autocompletado con modelos de 43,5 MiB que corren en CPU.
- Busqueda semantica y recuperacion de documentos: `model.encode` devuelve embeddings normalizados L2, utilizables en indices vectoriales para buscar en corpus japoneses e ingleses sin GPU.
- Deduplicacion y agrupamiento de textos: los embeddings mean-pooled permiten calcular similitud coseno entre documentos y agrupar noticias o tickets repetidos.
- Clasificacion de texto tras fine-tuning: el encoder sirve como base ligera para clasificar resenas o correos en entornos con CPU limitada, aprovechando la licencia MIT.
- Anonimizacion o deteccion de entidades parcial: la cabeza de masked LM apoyo tareas de analisis lexical sobre vocabulario japones e ingles en pipelines de preprocesado.
- Prototipado e investigacion de cuantizacion: el repositorio publica metricas de fidelidad frente a fp32 que permiten comparar precisión y latencia de formatos ggml en CPU.
- Despliegue en entornos sin PyTorch: la variante Q4_K_M de 43,5 MiB y el runtime C++ permiten ejecutar el encoder en contenedores minimos, dispositivos edge o entornos donde las dependencias de Python no son deseables.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente al modelo fp32 en PyTorch, medidas con 2333 ejemplos de validacion (posiciones enmascaradas de un encoder). El MLM top-1 es la precision de prediccion de token enmascarado (multiplada por 100); la concordancia con fp32 y el coseno tambien se expresan en escala 0-100 o normalizada:

| Tipo de fichero | Tamaño | MLM top-1 | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|---:|---:|
| PyTorch fp32 | no disponible | 60,61 | - | - |
| F32 | 204,9 MiB | 60,61 | 99,96 | 1,0000 |
| F16 | 106,0 MiB | 60,57 | 99,96 | 1,0000 |
| Q8_0 | 59,6 MiB | 60,69 | 99,06 | 0,9999 |
| Q6_K | 59,6 MiB | 60,69 | 99,06 | 0,9999 |
| Q5_K_M | 46,2 MiB | 60,44 | 94,77 | 0,9994 |
| Q4_K_M | 43,5 MiB | 60,91 | 93,31 | 0,9993 |

El autor reporta que Q8_0 se mantiene dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3 en los modelos comprobados, aunque el runtime C++ cuantiza ademas las activaciones a 8 bits. No se han publicado resultados de benchmarks estandar (GLUE, XNLI u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo esta pensado para ejecucion en CPU; las cifras de memoria dependen del fichero elegido, de 43,5 MiB (Q4_K_M) a 204,9 MiB (F32), mas las activaciones.
- GPU recomendadas: no es el escenario objetivo; el runtime C++ citado ejecuta en CPU. No hay datos de soporte GPU en la informacion disponible.
- Cabe sin problema en consumer GPU y en CPU de escritorio o portatiles; el fichero mas pequeno es de 43,5 MiB.
- Opciones de despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python `nexterabertv2_cpp`); llama.cpp, vLLM, TGI y Ollama no soportan esta arquitectura y no cargan los ficheros en `llama-server` ni `llama-embedding`.
- Latencia y throughput: en un Core Ultra 7 265K con 18 hilos, un Q4_K_M del runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 en una sola secuencia, y entre 2,0 y 3,5 veces mas rapido para un batch de 8 (medido en los encoders ingleses extratiny, small y base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metricas | Licencia | Despliegue |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-gguf | no disponible | no disponible | MLM top-1 60,61-60,91 (validacion propia) | MIT | NexteraBERTv2.cpp (CPU) |
| NexteraBERTv2-JaEn-tiny (base) | no disponible | no disponible | misma evaluacion | MIT | PyTorch |
| Encoders BERT japones/ingles genericos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria dentro de la informacion proporcionada; la unica comparativa cuantitativa es la del propio modelo frente a su version PyTorch fp32.

## Limitaciones y advertencias

- La arquitectura no es reconocida por llama.cpp pese a usar GGUF y formatos ggml; los ficheros no cargan en `llama-server` ni en `llama-embedding`.
- Solo se han documentado japones e ingles; el rendimiento en otros idiomas no esta verificado.
- Los datos de contexto, numero de parametros exactos y evaluacion en benchmarks estandar no estan publicados.
- El modelo es un encoder de masked LM, no un generador: no sirve para tareas de generacion autoregresiva, chat o agentes.
- La cuantizacion presenta una perdida de concordancia no trivial: el coseno frente a fp32 se mantiene por encima de 0,999 y el MLM top-1 varía menos de un punto, pero la concordancia con las predicciones exactas de fp32 cae del 99,96% (F32/F16) al 94,77% (Q5_K_M) y al 93,31% (Q4_K_M).
- El runtime C++ cuantiza las activaciones a 8 bits, lo que introduce un error adicional no reflejado en la tabla de evaluacion, que se midio en PyTorch tras de-cuantizar.
- La licencia MIT permite uso comercial, pero el autor remite a la model card del modelo base para condiciones adicionales; debe revisarse antes de produccion.
- El número de descargas (204) y la ausencia de likes indican un modelo poco adoptado, con escaso ecosistema y soporte.
- El modelo se creo el 18 de diciembre de 2026 y se actualizo el 24 de diciembre de 2026; su estabilidad en produccion no esta contrastada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X: https://twitter.com/peony__snow

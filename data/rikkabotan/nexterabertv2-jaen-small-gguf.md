# RikkaBotan/NexteraBERTv2-JaEn-small-gguf

## Resumen

NexteraBERTv2-JaEn-small-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-small, un encoder preentrenado con cabeza de masked language modeling (MLM) desarrollado por RikkaBotan, investigador independiente japones. El modelo cubre japones e ingles y esta pensado para tareas de fill-mask y generacion de embeddings, no para generacion autoregresiva de texto.

La relevancia de esta publicacion esta en el runtime: los archivos GGUF usan el contenedor y los formatos de cuantizacion de ggml (los mismos que emplea llama.cpp), pero llama.cpp no reconoce esta arquitectura, por lo que no cargan en `llama-server` ni en `llama-embedding`. En su lugar, se ejecutan en CPU con el runtime en C++ de NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python), sin necesidad de PyTorch y con kernels int8 para los tipos cuantizados.

Cada archivo es autocontenido: incluye pesos, hiperparametros, tokenizador y cabeza del modelo. El repositorio ocupa 0,8 GB e incluye seis variantes que van de F32 (333,8 MiB) a Q4_K_M (59,9 MiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con cabeza MLM (familia NexteraBERTv2) |
| Parametros totales | No disponible (el nombre indica variante "small", sin cifra exacta en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml, cuantizacion tipo llama.cpp) |

## Arquitectura y entrenamiento

NexteraBERTv2-JaEn-small es un encoder preentrenado con su cabeza de masked language modeling, distribuido como modelo base RikkaBotan/NexteraBERTv2-JaEn-small. Esta ficha GGUF es una cuantizacion de ese modelo base, generada con NexteraBERTv2.cpp. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de ajuste como RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion y el runtime asociado. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; normas, kernels de convolucion, sesgos y tensores pequeños permanecen en float de 32 bits. Los tipos K requieren filas de un multiplo de 256 pesos, y el resto de filas usa el tipo uniforme mas cercano (la regla de llama.cpp). El runtime en C++ cuantiza ademas las activaciones de los tipos cuantizados a 8 bits.

## Capacidades

- Masked language modeling (fill-mask): predice tokens enmascarados con `[MASK]` en japones e ingles.
- Generacion de embeddings: pooling por media y normalizacion L2 mediante `encode()`.
- Ejecucion en CPU sin PyTorch mediante el runtime C++ de NexteraBERTv2.cpp o su binding de Python.
- Inferencia en int8 para todos los tipos cuantizados (mismo kernel para todos).
- Carga de archivos GGUF en el modelo PyTorch original mediante `python/nexterabert_v2_gguf.py` (descuantizacion; reduce el tamaño en disco, no acelera).
- No soporta generacion autoregresiva, tool calling, agentes ni vision.

## Casos de uso

- Autocompletado o relleno de texto en japones e ingles: uso directo de `fill_mask()` para tareas de completado de frases con contexto limitado, en aplicaciones de edicion asistida.
- Generacion de embeddings para busqueda semantica y recuperacion: `encode()` devuelve vectores normalizados L2 listos para similitud coseno, adecuados para indices vectoriales en corpus bilingues ja-en.
- Clasificacion de documentos bilingues: usando los embeddings del encoder como caracteristicas para clasificadores ligeros en entornos sin GPU.
- Despliegue en entornos con restricciones de memoria: la variante Q4_K_M ocupa 59,9 MiB, lo que permite servir el modelo en CPUs convencionales o dispositivos embebidos sin acelerador.
- Filtrado de texto en pipelines de bajo coste: inferencia CPU con runtime C++ sin dependencia de PyTorch, adecuada para procesos batch en servidores sin GPU.
- Experimentacion e investigacion en NLP: punto de partida para fine-tuning de tareas de comprension o como encoder base en experimentos comparativos.
- Preprocesado para sistemas de recuperacion documental: generacion de representaciones vectoriales para FAQ o bases de conocimiento internas.

## Benchmarks y rendimiento

El autor publica resultados de precision MLM frente a la version fp32, medidos sobre 2333 ejemplos de validacion (posiciones enmascaradas para un encoder). La columna de acuerdo y similitud coseno se expresan de 0 a 100 (coseno multiplicado por 100).

| Tipo de archivo | MLM top-1 | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 63,31 | - | - |
| F32 | 63,31 | 100,00 | 1,0000 |
| F16 | 63,27 | 99,96 | 1,0000 |
| Q8_0 | 63,27 | 99,06 | 0,9999 |
| Q6_K | 63,31 | 96,49 | 0,9995 |
| Q5_K_M | 62,54 | 94,81 | 0,9992 |
| Q4_K_M | 62,49 | 91,90 | 0,9981 |

Segun la model card, Q8_0 se mantiene dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3 en los modelos comprobados.

En latencia, el autor reporta que Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo fp32 en PyTorch (2,0 a 3,5 veces para un batch de 8), medido en CPU Intel Core Ultra 7 265K con 18 hilos sobre los encoders English extratiny/small/base.

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como tal; el runtime C++ esta disenado para ejecucion en CPU.
- Tamaño en disco de cada variante: F32 333,8 MiB; F16 170,6 MiB; Q8_0 94,1 MiB; Q6_K 76,8 MiB; Q5_K_M 68,1 MiB; Q4_K_M 59,9 MiB.
- GPU recomendadas: no disponibles; no se ha documentado soporte GPU en la informacion proporcionada.
- Cabe en consumer GPU: no aplica segun la documentacion, que apunta a ejecucion en CPU.
- Opciones de despliegue: `nexterabertv2-cli` del repositorio NexteraBERTv2.cpp, binding de Python `nexterabertv2_cpp` y carga en PyTorch mediante `python/nexterabert_v2_gguf.py` (descuantizacion). No cargan en `llama-server` ni `llama-embedding`.
- Latencia y throughput estimados: el autor reporta que Q4_K_M en el runtime C++ es 2,3 a 5,0 veces mas rapido que fp32 en PyTorch (una secuencia) y 2,0 a 3,5 veces para batch de 8, en un Core Ultra 7 265K con 18 hilos. Todos los tipos cuantizados corren a la misma velocidad porque comparten el kernel int8.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (encoders bilingues ja-en) ni cifras de referencia frente a ellos.

## Limitaciones y advertencias

- No es compatible con llama.cpp pese a usar GGUF; solo funciona con el runtime C++ de NexteraBERTv2.cpp. Intentar cargarlo con llama.cpp, Ollama o vLLM fallara.
- No soporta generacion autoregresiva; esta limitado a fill-mask y embeddings.
- Cobertura linguistica restringida a japones e ingles.
- Longitud de contexto no documentada en la informacion disponible.
- Riesgo de alucinacion en tareas de prediccion de tokens dependiente del corpus de entrenamiento, no medido en la informacion disponible.
- Sesgos del modelo no documentados en la informacion disponible.
- Licencia MIT: permite uso comercial y modificacion, con obligacion de conservar el aviso de copyright y la licencia.
- Los archivos cuantizados Q4_K_M pierden precision (63,3 a 62,5 de MLM top-1, acuerdo del 91,9% con fp32); para tareas sensibles a la exactitud conviene Q8_0 o superior.
- El repositorio tiene pocas descargas (198) y 0 likes en el momento de la consulta, lo que limita la validacion por terceros.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- X/Twitter del autor: https://twitter.com/peony__snow

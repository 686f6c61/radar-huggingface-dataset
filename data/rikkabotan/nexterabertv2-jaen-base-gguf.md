# RikkaBotan/NexteraBERTv2-JaEn-base-gguf

## Resumen

NexteraBERTv2-JaEn-base-gguf es la distribucion cuantizada en formato GGUF del encoder bilingue japones-ingles NexteraBERTv2-JaEn-base, publicado por RikkaBotan, un investigador independiente japones especializado en NLP. El modelo resuelve la tarea de masked language modeling (fill-mask) y la generacion de representaciones vectoriales (embeddings), y esta pensado para ejecutarse en CPU sin dependencias de PyTorch mediante el runtime C++ propietario NexteraBERTv2.cpp.

La relevancia de esta publicacion es que permite desplegar un encoder Transformer ligero (633,8 MiB en F32; 112,7 MiB en Q4_K_M) en entornos sin GPU y sin stack de Python, con perdida de precision controlada: Q8_0 se mantiene dentro de 0,4 puntos de MLM top-1 respecto al modelo fp32 y Q4_K_M dentro de 1,3 puntos. La arquitectura es de tipo encoder con cabeza MLM, entrenada para japones e ingles. No se especifica en la informacion disponible la longitud de contexto ni el numero exacto de parametros.

Es importante senalar que, aunque los ficheros usan el contenedor GGUF y los formatos de cuantizacion de ggml, llama.cpp no conoce esta arquitectura, por lo que no se cargan en `llama-server` ni en `llama-embedding`; solo funcionan con el runtime C++ de NexteraBERTv2.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con cabeza de masked language modeling (masked-LM head) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor GGUF + tipos de cuantizacion ggml) |

Tamano de los ficheros disponibles:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---:|---:|
| NexteraBERTv2-JaEn-base-F32.gguf | F32 | sin cuantizar | 633,8 MiB |
| NexteraBERTv2-JaEn-base-F16.gguf | F16 | media precision | 321,1 MiB |
| NexteraBERTv2-JaEn-base-Q8_0.gguf | Q8_0 | 8 bits | 174,6 MiB |
| NexteraBERTv2-JaEn-base-Q6_K.gguf | Q6_K | 6 bits | 142,8 MiB |
| NexteraBERTv2-JaEn-base-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 127,3 MiB |
| NexteraBERTv2-JaEn-base-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 112,7 MiB |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer con cabeza MLM, derivado de RikkaBotan/NexteraBERTv2-JaEn-base y cuantizado con la herramienta NexteraBERTv2.cpp. Solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un multiplo de 256 pesos; el resto de filas usa el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de ajuste. Cada fichero GGUF es autocontenido: incluye los pesos, los hiperparametros, el tokenizador y la cabeza del modelo. El runtime C++ cuantiza ademas las activaciones de los tipos cuantizados a 8 bits, ejecutandose sobre un kernel int8 en CPU; todos los tipos cuantizados corren a la misma velocidad, ya que comparten ese kernel, y el tipo solo afecta al tamano y a la precision.

## Capacidades

- Masked language modeling (fill-mask): predice los tokens enmascarados en una secuencia, con lista de candidatos principales por mascara.
- Generacion de embeddings: representaciones medias con pooling y normalizacion L2 (`encode`).
- Procesamiento bilingue japones-ingles.
- Ejecucion en CPU sin PyTorch mediante el runtime C++ `nexterabertv2-cli` o su binding de Python.
- Carga alternativa en PyTorch para de-cuantizar los ficheros GGUF (menor tamano en disco, no mas rapido).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica bilingue ja/en: usar `encode` para generar embeddings normalizados L2 y construir un indice vectorial sin GPU en entornos de CPU.
- Rellenado de huecos en edicion de texto (fill-mask): completar palabras o frases enmascaradas en japones o ingles, util en herramientas de autocompletado y correccion.
- Clasificacion de texto basada en embeddings: extraer representaciones con pooling medio y entrenar cabezas ligeras de clasificacion o regresion sobre ellas.
- Deduplicacion y agrupacion de documentos: generar embeddings y aplicar clustering o similitud coseno para detectar duplicados o agrupar contenidos.
- Despliegue en entornos sin GPU ni Python: usar `nexterabertv2-cli` o el binding de Python sobre el kernel int8 en CPU, con ficheros de 112,7 MiB (Q4_K_M) a 633,8 MiB (F32).
- Prototipado rapido de NLP con recursos limitados: cuantizacion Q8_0 o Q6_K para pruebas con precision cercana a fp32 sobre CPU portatil.

## Benchmarks y rendimiento

Precision frente al modelo fp32 (2333 ejemplos de validacion; puntuaciones multiplicadas por 100; la columna de acuerdo compara con fp32):

| Tipo de fichero | MLM top-1 | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 65,15 | - | - |
| F32 | 65,11 | 99,96 | 1,0000 |
| F16 | 65,15 | 100,00 | 1,0000 |
| Q8_0 | 65,15 | 99,23 | 1,0000 |
| Q6_K | 65,20 | 97,26 | 0,9996 |
| Q5_K_M | 65,32 | 96,06 | 0,9995 |
| Q4_K_M | 64,64 | 93,36 | 0,9984 |

Rendimiento en CPU (Core Ultra 7 265K, 18 hilos; medido en los encoders English extratiny/small/base): Q4_K_M en el runtime C++ es entre 2,3x y 5,0x mas rapido que el modelo PyTorch fp32 para una secuencia, y entre 2,0x y 3,5x para un lote de 8. Todos los tipos cuantizados corren a la misma velocidad.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el runtime C++ de NexteraBERTv2.cpp esta disenado para CPU. El peso en disco/RAM va de 112,7 MiB (Q4_K_M) a 633,8 MiB (F32).
- Cabe en cualquier CPU consumer; el rendimiento medido usa un Intel Core Ultra 7 265K con 18 hilos.
- GPU recomendadas: no aplica segun la informacion disponible; no se documenta soporte de GPU para el runtime C++.
- Opciones de despliegue: `nexterabertv2-cli`, binding de Python `nexterabertv2_cpp` o carga via `python/nexterabert_v2_gguf.py` en PyTorch. No es cargable en `llama-server` ni `llama-embedding` de llama.cpp.
- Latencia y throughput estimados: el runtime C++ es entre 2,3x y 5,0x mas rapido que PyTorch fp32 en la medicion indicada; no se proporcionan valores absolutos de latencia en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-gguf | no disponible | no disponible | MLM top-1 65,15 (fp32) | MIT | GGUF, runtime C++ propio |
| RikkaBotan/NexteraBERTv2-JaEn-base | no disponible | no disponible | no disponible | MIT | pesos base (origen de la cuantizacion) |
| Encoders English extratiny/small/base de NexteraBERTv2.cpp | no disponible | no disponible | no disponible en detalle | no disponible | runtime C++ |

No se dispone en la informacion proporcionada de otros modelos comparables (por ejemplo, BERT multilingue o DeBERTa) con datos que permitan una comparativa numerica.

## Limitaciones y advertencias

- No es compatible con llama.cpp: aunque usa el contenedor GGUF, llama-server y llama-embedding no cargan esta arquitectura.
- Solo esta disponible para japones e ingles; no se documenta soporte de otros idiomas.
- No se documenta la longitud maxima de contexto, lo que impide planificar usos con documentos largos sin pruebas previas.
- La cuantizacion afecta a la precision: Q4_K_M baja del 100% al 93,36% de acuerdo con fp32 y reduce MLM top-1 en 0,51 puntos (65,15 a 64,64); para usos sensibles a la precision conviene Q8_0 o F16.
- El runtime C++ cuantiza activaciones a 8 bits en los tipos cuantizados, lo que anade una fuente de error adicional respecto a la de-cuantizacion pura en PyTorch.
- Licencia MIT: no se indican restricciones adicionales para uso comercial en la informacion disponible, aunque conviene revisar la tarjeta del modelo base.
- El modelo es un encoder con cabeza MLM, no un modelo generativo: no sirve para generacion autoregresiva ni para tareas de chat o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Twitter del autor: https://twitter.com/peony__snow

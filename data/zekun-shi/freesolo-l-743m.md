# zekun-shi/FreeSolo-L-743M

## Resumen

FreeSolo-L-743M es un modelo de lenguaje base de 743 millones de parametros desarrollado por Zekun Shi (zekun-shi), aceptado en ICLR 2027. Su propuesta principal es una atencion de largo alcance sin RoPE (rope-free) que combina una ventana local con un mecanismo de seleccion de chunks por norma de clave y recencia, lo que permite una extrapolacion de longitud zero-shot: el modelo se entrena con un contexto de 4.096 tokens y generaliza a ventanas mayores sin reentrenamiento.

La variante FS-L mantiene un pool acotado de chunks, selecciona cuatro de ellos y lee los tokens originales de esos chunks sin rotar queries ni keys, de modo que la atencion escala de forma lineal con la longitud de la secuencia. Es un modelo de investigacion sin ajuste por instrucciones, entrenado sobre FineWeb-Edu en ingles, y su relevancia radica en demostrar que es posible extender el contexto de forma eficiente en la escala de 800M de parametros, con resultados medidos en el benchmark RULER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion dispersa por chunks (FS-L), rope-free en el rango largo |
| Parametros totales | 742.863.744 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en entrenamiento; extrapolacion zero-shot evaluada hasta 16k |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,0 GB, libreria PyTorch) |

## Arquitectura y entrenamiento

FreeSolo-L-743M es un transformer denso de 743M de parametros. La innovacion central es el mecanismo de atencion: el modelo aprende claves medias por chunk que sirven para busqueda, poda por norma y resumen jerarquico. RoPE se mantiene en la ventana local, mientras que la atencion de largo alcance lee tokens originales seleccionados sin rotar sus queries y keys. En la variante FS-L, el modelo conserva un pool acotado de chunks ordenados por norma de clave y recencia, y lee cuatro chunks seleccionados, lo que da una complejidad lineal respecto a la longitud de la secuencia. La variante FS-B usa una recuperacion de dos bosques (two-forest retrieval).

El entrenamiento se realizo sobre el dataset FineWeb-Edu con un contexto de 4.096 tokens. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni sobre fases de RLHF o DPO. El modelo es un checkpoint base, sin ajuste por instrucciones.

## Capacidades

- Generacion de texto en ingles sobre dominio general, entrenado con FineWeb-Edu.
- Extrapolacion de longitud zero-shot: entrenado a 4k y evaluado hasta 16k sin reentrenamiento.
- Recuperacion de informacion en contexto largo (needle-in-a-haystack y tareas del benchmark RULER).
- Atencion eficiente con coste lineal en la longitud de secuencia gracias al mecanismo de chunks.
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo de razonamiento explicito (etiquetas think) ni de capacidades de vision o audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en extrapolacion de contexto: sirve como base reproducible para estudiar mecanismos de atencion rope-free y comparar con arquitecturas con RoPE a la misma escala.
- Recuperacion de agujas en pajar (needle-in-a-haystack): el modelo puede localizar un dato concreto dentro de secuencias de hasta 16k tokens, util para validar pipelines de evaluacion de contexto largo.
- Generacion de texto de dominio general en ingles: adecuado para experimentos de continuacion y perplejidad sobre corpus tipo FineWeb-Edu.
- Base para fine-tuning posterior: al ser un checkpoint base con licencia MIT, puede servir de punto de partida para ajuste supervisado en tareas especificas en ingles.
- Evaluacion comparativa de atencion dispersa: util en estudios que midan el impacto de la poda por norma de clave frente a atencion densa.
- Prototipado de resumen jerarquico: el mecanismo de claves medias por chunk permite experimentar con resumenes por bloques en documentos largos.
- Benchmarking de eficiencia: su coste lineal en longitud lo hace adecuado para medir throughput y latencia en secuencias largas frente a transformers con atencion cuadratica.

## Benchmarks y rendimiento

Resultados de RULER (media de 12 tareas comunes en cada longitud, excluyendo QA-2, 100 ejemplos por tarea, semilla 42):

| Contexto | 2k | 4k | 8k | 16k |
|---|---:|---:|---:|---:|
| RULER mean | 37,26 | 31,76 | 25,95 | 22,71 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,5 GB de pesos mas overhead de activaciones y cache; en cuantizacion de 8 bits rondaria 0,8 GB y en 4 bits unos 0,4 GB (estimacion a partir de los 743M de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4070 o superiores.
- Opciones de despliegue: el autor distribuye un paquete propio (`freesolo-source.zip`) con el comando `freesolo-generate`; requiere PyTorch con CUDA. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| FreeSolo-L-743M | 743M | 4k entrenamiento, hasta 16k zero-shot | Atencion dispersa rope-free | MIT |
| FreeSolo-743M (base) | 743M | No disponible en la informacion | Variante base de la familia | MIT |
| Alternativas de ~800M con RoPE | ~800M | Tipicamente 2k-8k | Atencion densa con RoPE | Variable |

No se dispone de datos comparativos de rendimiento frente a modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta garantizado.
- La recuperacion es dependiente de la tarea, especialmente cuando hay que combinar varios hechos o valores.
- El rendimiento en RULER cae de forma notable al aumentar el contexto (de 37,26 a 2k hasta 22,71 a 16k).
- Riesgo de alucinacion propio de un modelo base de 743M sin alineamiento.
- No hay informacion sobre sesgos; el entrenamiento con FineWeb-Edu puede heredar sesgos del corpus web.
- La licencia MIT permite uso comercial, pero el modelo no esta disenado para produccion sin fine-tuning.
- El paquete de inferencia es propio del autor y no se ha validado con frameworks estandar de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/zekun-shi/FreeSolo-L-743M
- Paper: https://arxiv.org/abs/2610.17191
- GitHub: https://github.com/zekun-shi/freesolo
- Coleccion de modelos: https://huggingface.co/collections/zekun-shi/freesolo-6acf9578abafcae91b20b368
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu

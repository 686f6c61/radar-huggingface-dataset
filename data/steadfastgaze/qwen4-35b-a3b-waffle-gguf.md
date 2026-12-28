# steadfastgaze/Qwen4-35B-A3B-Waffle-GGUF

## Resumen

Qwen4-35B-A3B-Waffle-GGUF es un conjunto de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B (revisión `c93e56b887`), publicado por el usuario steadfastgaze. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros en la nomenclatura del autor (56.376.690.560 parámetros totales según los metadatos del Hub) y 3.000 millones de parámetros activos por token, con soporte multimodal (torre de visión) y cabecera de predicción multi-token (MTP).

El valor diferencial de esta publicación no está en el modelo base, sino en el método de cuantización: las cuantizaciones se han generado con Waffle, un cuantizador experimental no público que calcula la sensibilidad de la distribución de salida de cada tensor y reparte tipos de cuantización para alcanzar un tamaño objetivo. Según el autor, a igual tamaño que las cuantizaciones dinámicas de Unsloth, estas builds reducen la divergencia KL frente a BF16 entre un 5 % y un 13 %. Los ficheros emplean únicamente tipos estándar de `llama.cpp` (`Q4_K_XL`, `Q3_K_XL`, `IQ2_XXS`), por lo que se cargan con `llama.cpp` sin parches.

La relevancia práctica reside en que ofrece tres puntos de compromiso claros de tamaño y calidad (33,6 GB, 41,1 GB y 46,5 GB en disco, tablas de n-gramas incluidas) para ejecutar un MoE de 35B con visión y MTP en hardware de consumo o en GPUs de gama alta con `llama.cpp`. El repositorio acumula 2.168 descargas y fue creado el 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con torre de visión y cabecera de predicción multi-token (MTP) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el autor denomina al modelo "35B-A3B" |
| Parametros activos | 3.000 millones (según nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_XL`, `Q3_K_XL`, `IQ2_XXS`; tablas de n-gramas en `Q8_0`; proyector multimodal en `BF16` (`mmproj-BF16.gguf`, 0,90 GB) |
| Idiomas soportados | no disponible (la calibración cubre diecisiete idiomas, pero no se especifica la cobertura del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split estándar de dos ficheros de `llama.cpp`: `00001` con pesos y `00002` con tablas de n-gramas) |

Distribución de bits y tamaños por cuantización:

| Carpeta | Pesos (`00001`) | Bits/peso | Tablas de n-gramas (`00002`, `Q8_0`) | Total en disco |
|---|---|---|---|---|
| `Q4_K_XL` | 24,7 GB | 5,51 | 21,8 GB | 46,5 GB |
| `Q3_K_XL` | 19,4 GB | 4,31 | 21,8 GB | 41,1 GB |
| `IQ2_XXS` | 11,9 GB | 2,64 | 21,8 GB | 33,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 56.376.690.560 parámetros totales y 3.000 millones activos por token, acompañado de una torre de visión que se distribuye por separado en formato `BF16` (`mmproj-BF16.gguf`, 0,90 GB) y de una cabecera MTP incluida en cada build con cuantización `Q4_K`, operable con el mecanismo de drafting de `llama.cpp`. No se ha publicado en la información disponible el número de capas, dimensión oculta, número de expertos por capa, ni la longitud de contexto nativa.

La innovación técnica de esta publicación es el procedimiento de cuantización Waffle: un cuantizador experimental (no público) que estima la sensibilidad de la distribución de salida a cada tensor, asigna tipos de cuantización para alcanzar un tamaño objetivo y aplica codificadores propios. Los tipos resultantes son estándar de `llama.cpp`. Los tensores que leen la misma entrada reciben el mismo tipo de cuantización para habilitar la fusión de matmuls en motores que la soporten (hoy `llama.cpp` no los fusiona). La calibración empleada comprende alrededor de un millón de tokens de razonamiento desarrollado, diecisiete idiomas, páginas web, código, artículos de enciclopedia y libros de texto, sin tokens de plantilla de chat. No se han publicado datos sobre los datos de entrenamiento del modelo base, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato multimodal: el repositorio es de tipo `text-generation`, pero incluye torre de visión, por lo que admite entrada de imagen pasando `--mmproj`.
- Predicción multi-token (MTP) mediante la cabecera incluida, compatible con el modo drafting de `llama.cpp` para acelerar la decodificación.
- Razonamiento y contenido de código: la calibración del cuantizador incluye tokens de razonamiento desarrollado y código, no obstante no se documentan capacidades específicas verificadas del modelo base.
- Capacidades multilingües: la calibración cubre diecisiete idiomas; la lista oficial de idiomas del modelo no está disponible.
- Integración con infraestructura de inferencia estándar: los pesos son GGUF estándar de `llama.cpp`, y la model card indica compatibilidad con endpoints.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local de un MoE de gran tamaño en hardware consumer: con `IQ2_XXS`, los pesos ocupan 11,9 GB, lo que permite cargarlos en una GPU de 16 GB (descontando la parte de tablas que se lee en streaming), ejecutando el modelo con `llama.cpp` u Ollama en máquinas sin astronautron de servidor.
- Servidores de desarrollo sin internet y con GPU única: la variante `Q4_K_XL` (24,7 GB de pesos) encaja en una RTX 4090 de 24 GB con el fichero de tablas leído desde disco o memoria del sistema, manteniendo una KL de 0,0266 frente al modelo BF16, la más baja de las tres builds.
- Análisis de documentación técnica con imágenes: la integración de `mmproj-BF16.gguf` vía `--mmproj` permite pasar capturas de esquemas, diagramas de arquitectura o extractos de documentación a la torre de visión dentro del mismo `llama-server`.
- Evaluación de calidad de cuantizaciones y benchmarking reproducido: las métricas de KL en 63 filas de texto reservadas y los resultados de `llama-bench` (`pp512`, `tg128`) permiten reproducir el experimento en un AMD Strix Halo y comparar contra las cuantizaciones dinámicas de Unsloth.
- Aceleración de decodificación mediante MTP: la cabecera incluida en `Q4_K` habilitada para drafting con `llama.cpp` reduce el coste de generación en tareas de alta latencia como agentes con muchas llamadas cortas al modelo.
- Despliegue en pipelines de chat multi-turno y conversacional con endpoints: el tag `endpoints_compatible` indica que el repo se puede servir a través de infraestructura de endpoints compatible con formatos GGUF, atendiendo sesiones conversacionales en los diecisiete idiomas cubiertos en calibración.

## Benchmarks y rendimiento

Calidad medida como divergencia KL frente al modelo BF16 original en `llama.cpp` sobre 63 filas de texto reservado (menor es mejor), con tablas de n-gramas idénticas en `IQ4_NL` en ambos lados para aislar la calidad de cuantización del modelo:

| Cuant | KL Unsloth | KL Waffle | Ratio | Filas ganadas por Waffle | Ventaja en errores estándar |
|---|---|---|---|---|---|
| `Q4_K_XL` | 0,0306 | **0,0266** | 0,87 | 58 / 63 | 11,3 |
| `Q3_K_XL` | 0,0451 | **0,0427** | 0,95 | 49 / 63 | 6,3 |
| `IQ2_XXS` | 0,1601 | **0,1466** | 0,92 | 62 / 63 | 16,0 |

Sobre 238 respuestas del propio modelo a preguntas de LiveBench, la KL es 0,92 veces la de Unsloth en `Q4_K_XL`, 0,97 en `Q3_K_XL` (dentro del ruido) y 1,05 en `IQ2_XXS`, donde la build de Unsloth queda más cerca del modelo.

Efecto de las tablas de n-gramas en `Q8_0`: sustituir las tablas `IQ4_NL` de una build de Unsloth `Q4_K_XL` por las `Q8_0` redujo la KL un 11-12 %; las tablas `Q8_0` son equivalentes a las `BF16` (0,998 veces su KL). El coste es ocupar 21,8 GB de tablas en lugar de 11,5 GB, unos 10 GB más por carpeta que Unsloth.

Velocidad medida con `llama-bench` en un AMD Strix Halo (`pp512` prefill, `tg128` decode; mediana de 15 repeticiones a lo largo de tres pasadas, en tok/s), con tablas `IQ4_NL` en ambos lados:

| Cuant | Prefill: Unsloth | Prefill: Waffle | Decode: Unsloth | Decode: Waffle |
|---|---|---|---|---|
| `Q4_K_XL` | 1334 | 1318 | 44,7 | 44,6 |
| `Q3_K_XL` | **1374** | 1240 | 45,9 | **50,3** |
| `IQ2_XXS` | 1284 | 1294 | 53,8 | **58,7** |

La variación entre ejecuciones en este sistema es de hasta un 6 % en prefill y bastante por debajo del 1 % en decode. Fuera de ese margen, `Q3_K_XL` es un 10 % más lento en prefill y un 10 % más rápido en decode, e `IQ2_XXS` es un 9 % más rápido en decode.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia de pesos: `IQ2_XXS` 11,9 GB; `Q3_K_XL` 19,4 GB; `Q4_K_XL` 24,7 GB. A estos valores hay que añadir 0,90 GB si se activa la torre de visión y la memoria de contexto:
- `IQ2_XXS` cabe en GPU consumer de 16 GB (RTX 4060 Ti 16GB, RTX 5060 Ti 16GB, RTX 4070 Ti Super 16GB, RX 7900 GRE), y previsiblemente en RTX 4090 (24 GB) con margen para contexto largo.
- `Q3_K_XL` requiere aproximadamente 20 GB solo para pesos, por lo que encaja en RTX 4090 (24 GB), RTX 5090 (32 GB) o A6000 (48 GB).
- `Q4_K_XL` requiere 24,7 GB solo para pesos, por lo que necesita RTX 5090, A6000, L40S, A100 (40/80 GB) o H100 (80 GB).
- Las tablas de n-gramas (21,8 GB en `Q8_0`) se leen fila a fila por `llama.cpp` y no se cargan completas en memoria, pero el almacenamiento debe dar throughput suficiente; en SSD NVMe son 33,6 GB a 46,5 GB por carpeta.
- Opciones de despliegue: `llama.cpp` (runtime de referencia, con `llama-server` para servir y paralelo `--mmproj`), `llama-bench` para medidas, y Ollama por compatibilidad con ficheros GGUF estándar. No se documentan conversiones para vLLM o TGI en la información disponible.
- Latencia y throughput: 1.284-1.374 tok/s de prefill y 44,6-58,7 tok/s de decode en un AMD Strix Halo según la tabla de la model card, con variación de hasta un 6 % en prefill. No hay datos de latencia para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantizaciones | Calidad (KL frente a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Waffle (`Q4_K_XL`) | 35B-A3B (56.376.690.560 totales) | `Q4_K_XL`, `Q3_K_XL`, `IQ2_XXS` | 0,0266 | Apache 2.0 | Hugging Face (GGUF, `llama.cpp`) |
| Qwen4-35B-A3B Unsloth Dynamic (`UD-Q4_K_XL`) | 35B-A3B | `UD-Q4_K_XL`, `UD-Q3_K_XL`, `UD-IQ2_XXS` | 0,0306 | Apache 2.0 | Hugging Face (GGUF, `llama.cpp`) |
| Qwen4-35B-A3B en BF16 (original) | 35B-A3B | BF16 | referencia | Apache 2.0 | Hugging Face |

A igual tamaño de fichero, la build Waffle tiene entre un 5 % y un 13 % menos de divergencia KL que la de Unsloth en el conjunto de 63 filas, aunque en LiveBench `IQ2_XXS` es ligeramente peor que la de Unsloth (1,05 veces su KL). El repositorio ocupa más disco (unos 10 GB más por carpeta) a causa de las tablas `Q8_0`. La única alternativa comparable con datos en la información disponible es Unsloth Dynamic; no hay datos de otros cuantizadores en la documentación recibida.

## Limitaciones y advertencias

- La calidad del `IQ2_XXS` en tareas de LiveBench es inferior a la de Unsloth (KL 1,05 veces la de Unsloth, es decir, este cuantizado queda peor en 238 respuestas del modelo a preguntas de ese benchmark), pese a ganar en los 63 textos de web, código y WikiText. La elección de cuantización debe validarse en la tarea real.
- Las tablas de n-gramas en `Q8_0` ocupan 21,8 GB en lugar de 11,5 GB (con `IQ4_NL`), un sobrecoste de disco de unos 10 GB por carpeta que puede resultar prohibitivo en sistemas con almacenamiento limitado o lento.
- El cuantizador Waffle no es público ni está documentado en detalle, por lo que la reproducibilidad exacta de las builds no está garantizada fuera del autor; la comparación con Unsloth se ha hecho igualando las tablas en `IQ4_NL`, lo que no refleja exactamente lo que obtiene el usuario final si no las cambia.
- Las métricas de velocidad se han tomado únicamente en un AMD Strix Halo; no hay mediciones en GPU dedicadas, por lo que el rendimiento en RTX 4090, A100 o H100 es una estimación, no un dato.
- La longitud de contexto, la lista de idiomas y el número de capas y expertos del modelo base no están publicados en la información disponible; no se puede planificar contexto sin consultar la model card del modelo base.
- Riesgo de alucinación, sesgos conocidos y comportamiento de tool calling o agentes: no documentado en la información disponible; tratándose de un cuantizado, los artefactos de cuantización pueden amplificarse en las variantes más agresivas (`IQ2_XXS`).
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y conservación del texto de licencia. El modelo base es de Alibaba (Qwen), también bajo Apache 2.0; no se documentan restricciones adicionales.
- El repositorio no tiene "likes" y las descargas (2.168) son moderadas, por lo que la comunidad activa de depuración de errores es reducida; el soporte depende del autor y de `llama.cpp`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steadfastgaze/Qwen4-35B-A3B-Waffle-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime de inferencia: https://github.com/ggml-org/llama.cpp (no enlazado en la información disponible, referencia general de `llama.cpp`)
- Documentación de modelo base y benchmarks de Qwen4: no disponible en la información recibida
- Proyecto Waffle: no disponible (cuantizador no público)
- Demos o aplicaciones: no disponibles

# Tileward-Inc/Tileward-Qwen4-35B-A3B-TWFP4

## Resumen

Tileward-Qwen4-35B-A3B-TWFP4 es un checkpoint cuantizado a 4 bits en formato FP4 del modelo MoE Qwen/Qwen4-35B-A3B, producido por Tileward-Inc mediante su esquema propietario TWFP4, que ademas sirve el modelo con activaciones de 4 bits. El modelo base lo desarrolla el equipo Qwen; este repositorio solo redistribuye —previa solicitud— la version comprimida. El objetivo declarado es reducir el tamano del checkpoint y la huella de memoria de servicio manteniendo el rendimiento: el checkpoint ocupa 45,60 GB frente a los 113,65 GB del modelo original tal y como lo publica Qwen (un 60% menos, 2,5x de compresion) y se carga en 22,0 GiB de VRAM en una RTX PRO 6000 Blackwell.

El dato clave es que la cuantizacion es casi neutra en calidad: MMLU 5-shot baja 0,42 puntos respecto al original (82,0 frente a 82,4), dentro del margen de un punto fijado antes de la ejecucion, y la tasa de hechos inventados al redactar documentos queda en 4,9% frente al 5,0% del original. La ganancia practica se concentra en la memoria de la cache KV: con el 90% de la tarjeta ocupada, el servidor aloja hasta 6.003.611 tokens de cache frente a 1.624.264 del original, lo que habilita contextos de mas de un millon de tokens en una sola GPU de 96 GB.

Es relevante ahora porque demuestra que un MoE de 35B/A3B puede servirse con activaciones FP4 en blackwell manteniendo MMLU y fidelidad de hechos a un coste de memoria casi tres veces menor. La contrapartida es que los pesos no se publican en el Hub: el acceso es solo bajo solicitud, por lo que no es un artefacto directamente desplegable por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 1.040.384 tokens evaluados en recuperacion de hechos ocultos; capacidad de cache de hasta 6.003.611 tokens con el 90% de una RTX PRO 6000 Blackwell |
| Tipos de cuantizacion | TWFP4 (4 bits, pesos FP4) con activaciones de 4 bits; checkpoint de 45,60 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (checkpoint TWFP4 propietario; no se publica en el Hub) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B de parametros totales y 3B activos por token. Tileward no reentrena el modelo: aplica compresion a pesos en formato TWFP4 y ademas fuerza activaciones de 4 bits durante la inferencia. Esta combinacion —pesos y activaciones en 4 bits— es lo que distingue a esta variante de las otras dos de Tileward: TWX4 (36,40 GB, pesos de 4 bits) y TWHX4 (45,36 GB), que solo rebajan pesos.

No hay informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineamiento (RLHF, DPO u otro) ni las capacidades de razonamiento extendido del modelo base. La optimizacion propia de Tileward se centra en el esquema de cuantizacion y en la gestion de la cache KV, con la que obtienen una capacidad de cache de 6.003.611 tokens al 90% de una tarjeta de 96 GB, frente a 1.624.264 del modelo original. En el reporte de investigacion proporcionado se indica una compresion global del 68% para el modelo base Qwen4-35B-A3B dentro del programa de trabajo de Tileward; para esta variante en concreto, el checkpoint es un 60% menor que el original.

## Capacidades

- Generacion de texto y conocimiento general: 82,0 de precision en MMLU 5-shot, muy cerca del base (82,4).
- Llamada a herramientas (tool calling): 600 de 600 llamadas correctas frente a 590 del original, evaluadas con el modo de razonamiento activado sobre un conjunto de 600 casos.
- Razonamiento en modo extendido (thinking): el propio benchmark de tool calling se ejecuta con thinking activado; no hay datos de comparacion con thinking desactivado.
- Contexto muy largo: recupera 80 de 80 hechos ocultos hasta 1.040.384 tokens, mismo resultado que el original.
- Redaccion de documentos con fidelidad factual medida: 4,9% de hechos inventados frente a 5,0% del original.
- Coherencia con el modelo original: 88,1% de acuerdo en prediccion de siguiente token.
- Capacidades multilingues: no disponibles; el modelo card no declara idiomas.
- Vision, audio y otras modalidades: no disponibles; el pipeline es text-generation.

## Casos de uso

- Analisis de corpus documentales extensos: gracias a su capacidad de cache de 6.003.611 tokens (al 90% de una GPU de 96 GB), un unico servidor puede mantener en memoria conversaciones o documentos de mas de un millon de tokens sin evictar la cache KV, algo inviable con el checkpoint original en el mismo hardware.
- Busqueda y recuperacion de hechos en repositorios largos: la evaluacion de 80 de 80 hechos encontrados hasta 1.040.384 tokens lo hace adecuado para QA sobre bases de codigo, expedientes legales o series de actas almacenadas integras en el contexto.
- Agentes con uso intensivo de herramientas: con 600 de 600 llamadas correctas frente a 590 del original, sirve para agentes que encadenan multitud de llamadas a APIs, SQL o acciones de sistema y donde el error de encadenamiento es costoso.
- Generacion de documentacion tecnica: al no degradar la tasa de hechos inventados (4,9% frente a 5,0%), es usable en pipelines que redactan informes o documentacion con datos verificables y requieren revision humana sobre un porcentaje bajo de afirmaciones.
- Servicio de inferencia en produccion con vLLM o TGI: el modelo se sirve con text-generation-inference y un checkpoint de 45,60 GB que carga en 22,0 GiB en una RTX PRO 6000 Blackwell; el servidor completo ocupa 37,8 GiB frente a 70,2 GiB del original, dejando mas margen para el resto de la pila.
- Sustitucion de un despliegue FP8 o BF16: en una misma tarjeta, pasar del original (66,3 GiB de pesos cargados) a TWFP4 (22,0 GiB) libera espacio para cache KV y permite atender mas peticiones concurrentes o contextos mas largos sin cambiar de GPU.
- Evaluacion de fidelidad y alucinacion en tareas de redaccion: la metrica de hechos inventados lo convierte en un candidato para pruebas A/B frente al base, midiendo la deriva de calidad introducida por la cuantizacion en tareas reales y no solo en benchmarks academicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card. Ningun resultado esta verificado de forma independiente.

| Modelo | Tamano en disco | MMLU (5-shot) |
|---|---|---|
| Qwen4-35B-A3B (publicacion de Qwen) | 113,65 GB | 82,4 |
| Qwen4-35B-A3B FP8 (publicacion de Qwen) | 60,17 GB | 82,6 |
| Tileward Qwen4-35B-A3B TWX4 | 36,40 GB | 82,3 |
| Tileward Qwen4-35B-A3B TWHX4 | 45,36 GB | 82,2 |
| **Tileward Qwen4-35B-A3B TWFP4 (activaciones 4 bits)** | **45,60 GB** | **82,0** |

| Metrica frente al original (misma sesion, misma RTX PRO 6000 Blackwell) | Qwen4-35B-A3B | TWFP4 |
|---|---|---|
| Hechos inventados al redactar (menor es mejor) | 5,0% | 4,9% |
| Llamadas a herramientas correctas sobre 600, con thinking | 590 | 600 |
| Acuerdo de siguiente token con el original | – | 88,1% |
| Hechos ocultos recuperados hasta 1.040.384 tokens | 80 de 80 | 80 de 80 |
| Memoria cargada en la GPU | 66,3 GiB | 22,0 GiB |
| Tokens en cache con el 90% de la GPU ocupada | 1.624.264 | 6.003.611 |
| Memoria propia del servidor | 70,2 GiB | 37,8 GiB |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, MATH, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 22,0 GiB de pesos cargados en GPU medidos por el autor en una RTX PRO 6000 Blackwell; la memoria total del servidor en ejecucion es de 37,8 GiB.
- GPU recomendadas: RTX PRO 6000 Blackwell (usada en las mediciones). No hay datos publicados para A100, H100/H200 ni RTX 4090.
- Compatibilidad con GPU de consumo: no hay datos publicados. Con 22,0 GiB de pesos, el modelo no cabe en tarjetas de 16 GB y previsiblemente require 24 GB o mas; no obstante, el autor no publica mediciones en RTX 4090, y el requisito de FP4 en pesos y activaciones puede limitar la portabilidad a arquitecturas sin soporte nativo.
- Opciones de despliegue: text-generation-inference (declarado en los tags del repositorio). No se mencionan vLLM, llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles.
- Capacidad de contexto en hardware: con el 90% de la tarjeta ocupada, la cache admite hasta 6.003.611 tokens frente a 1.624.264 del modelo original.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | 113,65 GB | No disponible | 82,4 | Apache-2.0 | Publicado en el Hub de Qwen |
| Qwen4-35B-A3B FP8 | 35B totales / 3B activos | 60,17 GB | No disponible | 82,6 | Apache-2.0 | Publicado en el Hub de Qwen |
| Tileward TWX4 | 35B totales / 3B activos | 36,40 GB | Evaluado hasta 1.040.384 tokens | 82,3 | Apache-2.0 | Bajo solicitud |
| Tileward TWHX4 | 35B totales / 3B activos | 45,36 GB | No disponible en detalle | 82,2 | Apache-2.0 | Bajo solicitud |
| **Tileward TWFP4** | 35B totales / 3B activos | 45,60 GB | Evaluado hasta 1.040.384 tokens; cache de 6.003.611 tokens | 82,0 | Apache-2.0 | Bajo solicitud |

Comparativa con otros modelos de categoría equivalente (otros MoE de 30-40B con unos 3B activos): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos no publicados en el Hub: el checkpoint solo se entrega bajo solicitud, por lo que no es posible descargarlo ni reproducir las mediciones de forma inmediata.
- Perdida de calidad medida: 0,42 puntos de MMLU por debajo del original (82,0 frente a 82,4), 0,6 puntos por debajo de la version FP8 de Qwen (82,6); en el peor caso de la comparativa de la model card.
- Evaluacion limitada: MMLU 5-shot es el unico benchmark academico declarado; no hay HumanEval, GSM8K, MATH ni resultados multilingues. La evaluacion de llamadas a herramientas y de hechos inventados proviene de pruebas internas del autor, sin conjunto publico ni replicacion.
- Metricas no verificadas: el model-index marca el resultado de MMLU como `verified: false`.
- Contaminacion de propio diseno: las pruebas comparativas se ejecutaron en una sola sesion y sobre una unica GPU (RTX PRO 6000 Blackwell), sin datos de otras arquitecturas ni de carga concurrente.
- Idiomas: no se declaran idiomas soportados; el comportamiento en espanol u otros idiomas distintos del ingles de los benchmarks no esta evaluado.
- Riesgo de alucinacion: 4,9% de hechos inventados al redactar, equivalente al original; no es un modelo libre de alucinacion y requiere verificacion en aplicaciones factuales.
- Restricciones de licencia: el modelo base y el derivado se declaran Apache-2.0, que permite uso comercial; sin embargo, el acceso condicionado por solicitud puede introducir condiciones contractuales adicionales que no se detallan en el repositorio.
- Portabilidad del formato: con pesos y activaciones en FP4 y un esquema de cuantizacion propietario, no hay garantia de que el checkpoint funcione con kernels genericos fuera del stack empaquetado por Tileward (text-generation-inference). No se publican formatos GGUF ni safetensors estandar.
- Contexto extremo: los resultados a 1.040.384 tokens se obtuvieron en un caso de recuperacion de hechos ocultos (80 de 80) y no demuestran el mismo rendimiento en razonamiento multietapa ni en generacion larga a esa longitud.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWFP4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Articulo de investigacion de Tileward: https://tileward.com/research/a-smaller-qwen4-35b-a3b/
- Indice de investigacion de Tileward: https://tileward.com/research/
- Sitio de Tileward: https://tileward.com
- Variante TWX4: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWX4
- Variante TWHX4: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWHX4
- Solicitud de acceso (reserva de 30 minutos con un ingeniero): https://calendar.app.google/hg2DzFTxKJgwFWm19

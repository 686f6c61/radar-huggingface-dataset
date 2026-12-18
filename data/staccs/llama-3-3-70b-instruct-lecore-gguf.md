# staccs/Llama-3.3-70B-Instruct-lecore-GGUF

## Resumen

`staccs/Llama-3.3-70B-Instruct-lecore-GGUF` es una cuantización en formato GGUF del modelo base `meta-llama/Llama-3.3-70B-Instruct` de Meta, publicada por el usuario staccs bajo la etiqueta "open-bake". El modelo base es un transformer denso de 70.553.706.560 parámetros (aproximadamente 70,6 mil millones) orientado a generación de texto conversacional en inglés.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio no es una publicación oficial de Meta, sino una conversión de terceros que incluye afirmaciones sobre circuitos internos ("Qwencoin", "Leanify") que el propio autor retira en la model card actual. Las verificaciones de integridad del repositorio (`stock-loader`, `base-identity`, `forward-reads-circuit`, `sha256-trace`, `leanify-trace`) aparecen todas como "pending" con errores 403 de acceso al repositorio base restringido, por lo que no hay evidencia de que las afirmaciones técnicas se hayan validado.

El interés práctico se reduce a disponer de pesos cuantizados (lecore-mix de 25,33 GiB y Q4_K_M de 39,60 GiB) ejecutables en llama.cpp, Ollama y LM Studio, con una evaluación parcial publicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Llama 3.3 70B Instruct; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 70.553.706.560 (aproximadamente 70,6 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | lecore-mix (25,33 GiB), Q4_K_M (39,60 GiB) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (repo de 72,8 GB; incluye ademas un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra) |

## Arquitectura y entrenamiento

El repositorio es una cuantizacion del checkpoint `meta-llama/Llama-3.3-70B-Instruct`, por lo que la arquitectura subyacente corresponde al transformer denso de Llama 3.3 con 70.553.706.560 parametros. La model card no documenta detalles del entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) ni innovaciones tecnicas propias; toda esa informacion deberia consultarse en la model card oficial de Meta, no disponible en la informacion proporcionada.

El autor describe dos variantes de cuantizacion: `lecore-mix` (25,33 GiB) y `Q4_K_M` (39,60 GiB). La model card menciona que el archivo `lecore-mix` usa un "lecore loader" cuyo funcionamiento no esta verificado, y que el repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre. Las afirmaciones previas sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos han sido retiradas por el propio autor para este commit. Los soportes TensorFold (ROCm, MLX, MPS) estan en PRs abiertos y, segun la model card, no se ha generado ningun token desde esos checkpoints.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta multi-turno heredados del modelo base Llama 3.3 70B Instruct (no verificados en esta cuantizacion concreta).
- Capacidad de codigo y matematicas: la model card reporta resultados parciales en GSM8K (ver seccion de benchmarks).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para esta cuantizacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Evaluacion comparativa de cuantizaciones: el repositorio permite medir el impacto de `lecore-mix` frente a `Q4_K_M` sobre el mismo modelo base, usando lm-eval-harness en subconjuntos de MMLU y GSM8K.
- Despliegue local en equipos con 36 GB de memoria unificada: la variante `lecore-mix` (25,33 GiB) cabe en un Mac de 36 GB o en una GPU con 36 GB o mas, lo que permite ejecutar un modelo de 70B en hardware de escritorio.
- Prototipado con Ollama o LM Studio: la model card documenta comandos directos (`ollama run hf.co/staccs/Llama-3.3-70B-Instruct-lecore-GGUF:Q4_K_M`), lo que facilita pruebas rapidas sin infraestructura adicional.
- Integracion en pipelines de llama.cpp: el modelo se carga con `llama-cli` y sirve como endpoint compatible para aplicaciones de generacion de texto en ingles.
- Experimentacion en hardware AMD (HIP, Vulkan) y Apple Silicon (Metal): la model card indica compatibilidad con esas builds de llama.cpp.
- Analisis de tecnicas de cuantizacion no estandar: el caso `lecore-mix` puede servir como objeto de estudio para investigar esquemas de cuantizacion alternativos, siempre que se validen primero las afirmaciones del autor.

## Benchmarks y rendimiento

La model card reporta resultados de `lm-eval-harness 0.4.9` sobre los pesos enviados, de-cuantizados a bf16 en GPU. MMLU 5-shot se evaluo sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). El autor advierte que son subconjuntos y que cabe esperar aproximadamente ±2–4 puntos de ruido de muestreo.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 72,6 % | 82,0 % | 84,0 % |
| 3-bit affine stock, grupo 64 (simulado) | 24,2 % | 0,0 % | 0,0 % |

No hay resultados publicados para la variante Q4_K_M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 25,33 GiB para `lecore-mix`; 39,60 GiB para `Q4_K_M` (cifras de pesos; el consumo real anade overhead de contexto y KV cache).
- GPU recomendadas: segun la tabla de la model card, `lecore-mix` cabe en 36 GB y en 128 GB (Strix Halo), pero no en 24 GB; `Q4_K_M` solo cabe en 128 GB Strix Halo y no en 24 GB ni 36 GB.
- Consumer GPU: no cabe en GPUs de 24 GB (RTX 4090, RTX 3090) en ninguna de las dos variantes; la variante `lecore-mix` si cabe en un Mac de 36 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama, LM Studio. TensorFold (ROCm, MLX, MPS) esta en PRs abiertos sin validacion de generacion de tokens.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Llama-3.3-70B-Instruct-lecore-GGUF | 70,6 B | no disponible | MMLU 72,6 % (subconjunto), GSM8K 82,0 % strict | llama3.3 | GGUF en Hub, 1.839 descargas |
| meta-llama/Llama-3.3-70B-Instruct (base) | 70,6 B | no disponible en esta ficha | no disponible en la informacion proporcionada | llama3.3 | repositorio restringido (gated) |
| Cuantizaciones GGUF Q4_K_M de Llama 3.3 70B de terceros | 70,6 B | no disponible | no disponible | llama3.3 | multiples repos en el Hub |

La comparativa con alternativas concretas (por ejemplo, cuantizaciones oficiales o de otros autores del mismo modelo base) no puede completarse con los datos disponibles; no se han proporcionado cifras de benchmark de esos repositorios.

## Limitaciones y advertencias

- El repositorio es una publicacion de terceros, no oficial de Meta, y las verificaciones de integridad del propio autor (`stock-loader`, `base-identity`, `forward-reads-circuit`, `sha256-trace`, `leanify-trace`) figuran como "pending" con errores 403, por lo que no hay evidencia de que el modelo cuantizado se comporte como el base.
- La model card retira afirmaciones previas sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos; cualquier documentacion antigua que las mencione debe considerarse no valida para este commit.
- El archivo `model-qwencoin-circuits.safetensors` se envia sin manifiesto que lo cubra, lo que anade incertidumbre sobre el contenido real del repositorio.
- El "lecore loader" de la variante `lecore-mix` no esta verificado segun la propia model card.
- Los benchmarks publicados usan subconjuntos (10 preguntas por materia en MMLU, 100 problemas en GSM8K) y el autor reconoce ±2–4 puntos de ruido; no son comparables directamente con evaluaciones completas.
- El modelo solo declara soporte de ingles (`language: en`); el rendimiento en castellano no esta documentado.
- La licencia `llama3.3` impone las restricciones de la Llama 3.3 Community License de Meta, incluida la clausula de usuarios mensuales activos superior a 700 millones y las politicas de uso aceptable; debe revisarse antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados especificamente para esta cuantizacion; heredados del modelo base, pero sin evaluacion propia en la informacion disponible.
- La variante `Q4_K_M` requiere 39,60 GiB de pesos, lo que la excluye de GPUs de consumo de 24 GB y de equipos de 36 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- PRs de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Enlaces promocionales del autor en la model card (sin relacion tecnica con el modelo): https://fullstacc.fun , https://fullstacc.fun/embed , https://fullstacc.fun/stream
- Los resultados de busqueda web obtenidos corresponden a un juego de cartas llamado STACCS y no guardan relacion con este modelo.

# staccs/Llama-3.3-70B-Instruct-lecore-GGUF

## Resumen

`staccs/Llama-3.3-70B-Instruct-lecore-GGUF` es una cuantizacion GGUF del modelo `meta-llama/Llama-3.3-70B-Instruct` de Meta, publicada por el usuario staccs. El modelo base es un transformer denso de 70.553.706.560 parametros (aproximadamente 70,6 mil millones), entrenado por Meta para generacion de texto conversacional e instrucciones. Esta publicacion concreta no introduce un modelo nuevo, sino una conversion a formato GGUF con dos variantes de cuantizacion: `lecore-mix` (25,33 GiB) y `Q4_K_M` (39,60 GiB).

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo de 70B en hardware de consumo y estaciones de trabajo con llama.cpp y sus derivados (LM Studio, Ollama). Por otro, la model card del autor es inusualmente confusa: incluye referencias a "circuits", "open bake", "Qwencoin", "Leanify" y una tabla de comprobaciones (gate) con todos los estados en "pending" debido a errores 403 de acceso al repositorio restringido de Meta. El autor mismo retira afirmaciones anteriores sobre circuitos embebidos en los pesos.

En el momento de redactar esta ficha, los datos verificables se limitan a la cuantizacion y a unos benchmarks parciales publicados por el autor sobre subconjuntos de MMLU y GSM8K. No hay evidencia en la informacion disponible de que los pesos contengan modificaciones funcionales respecto al modelo base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura Llama 3.3, segun modelo base) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.3 soporta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | `lecore-mix` (25,33 GiB), `Q4_K_M` (39,60 GiB) |
| Idiomas soportados | en (segun tags y model card) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `meta-llama/Llama-3.3-70B-Instruct`, un transformer denso decoder-only de Meta. Esta publicacion no aporta informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF/DPO), y la model card no la reproduce. Tampoco se documenta ningun proceso de entrenamiento adicional, fine-tuning o modificacion de pesos por parte del autor de la cuantizacion.

La model card menciona de forma ambigua conceptos como "circuits", "bake" y "TensorFold", y afirma que el repositorio incluye un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre. Sin embargo, el propio autor retira las afirmaciones previas sobre circuitos embebidos y deja todas las comprobaciones en estado "pending". En la informacion disponible no hay evidencia tecnica de que los pesos difieran del modelo base mas alla de la cuantizacion. La unica innovacion documentada es el esquema de cuantizacion `lecore-mix`, cuyo algoritmo no se describe en detalle.

## Capacidades

- Generacion de texto conversacional e instrucciones, heredadas del modelo base Llama 3.3 Instruct.
- Razonamiento y respuesta a preguntas en ingles (unico idioma declarado en los tags).
- Generacion de codigo y matematicas (segun los benchmarks parciales publicados por el autor).
- Soporte de plantilla de chat instruct (el modelo base es Instruct; la model card no detalla el formato exacto).
- Tool calling y function calling: no disponible en la informacion proporcionada para esta cuantizacion concreta.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Despliegue local en estaciones de trabajo con 36 GB de memoria unificada: la variante `lecore-mix` (25,33 GiB) cabe en un Mac de 36 GB segun la propia model card, lo que permite ejecutar un 70B en hardware de consumo alto sin GPU dedicada.
- Inferencia en servidores con 128 GB (por ejemplo, Strix Halo): ambas variantes caben, incluida `Q4_K_M` (39,60 GiB), lo que permite servir el modelo con llama.cpp en un unico nodo.
- Prototipado rapido con Ollama o LM Studio: la model card documenta comandos directos (`ollama run hf.co/staccs/...`) para probar el modelo sin infraestructura adicional.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de un 70B al pasar de bf16 a `Q4_K_M` o `lecore-mix`, aunque los benchmarks publicados son subconjuntos reducidos.
- Generacion de texto en ingles para tareas de asistencia y redaccion, aprovechando las capacidades del modelo base Instruct.
- Experimentacion con pipelines de llama.cpp en HIP, Vulkan y Metal, segun los runtimes que la model card declara compatibles.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son subconjuntos reducidos (10 preguntas por asignatura en MMLU, 100 problemas en GSM8K), con ruido de muestreo estimado en ±2-4 puntos. No se han publicado resultados completos de benchmarks en la informacion disponible.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 72,6 % | 82,0 % | 84,0 % |
| stock 3-bit affine, group 64 (simulado) | 24,2 % | 0,0 % | 0,0 % |

La comparacion con "stock 3-bit affine" es una simulacion del propio autor y no un modelo publicado; debe interpretarse con cautela. No hay datos de MMLU o GSM8K para `Q4_K_M` en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: `lecore-mix` 25,33 GiB; `Q4_K_M` 39,60 GiB.
- GPU de 24 GB: ninguna de las dos variantes cabe segun la tabla del autor.
- GPU de 36 GB o memoria unificada de 36 GB (por ejemplo, Mac con 36 GB): cabe `lecore-mix`, no `Q4_K_M`.
- 128 GB (Strix Halo u similar): caben ambas variantes.
- GPU dedicadas recomendadas: no disponibles en la informacion proporcionada (no se indican A100, H100 ni RTX 4090).
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama, LM Studio. TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y no verificado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Llama-3.3-70B-Instruct-lecore-GGUF | 70,6B | no disponible | GGUF (`lecore-mix`, `Q4_K_M`) | llama3.3 | Hugging Face, 1806 descargas |
| meta-llama/Llama-3.3-70B-Instruct | 70,6B | no disponible en esta ficha | safetensors (bf16) | llama3.3 | Hugging Face (repo restringido) |
| Otras cuantizaciones GGUF de Llama 3.3 70B | 70,6B | no disponible | GGUF (Q4_K_M, Q5_K_M, etc.) | llama3.3 | Hugging Face |

No se dispone de datos de rendimiento comparables para las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card contiene afirmaciones contradictorias y retiradas por el propio autor ("circuits", "Qwencoin", "Leanify", "open bake"); no hay evidencia de que los pesos incorporen modificaciones funcionales.
- Todas las comprobaciones del "gate" estan en estado "pending" por errores 403 al acceder al repositorio restringido de Meta; la identidad del modelo base no esta verificada en esta publicacion.
- El autor indica que el fichero `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto, lo que genera incertidumbre sobre el contenido del repositorio.
- Los benchmarks publicados son subconjuntos muy reducidos (10 preguntas por asignatura en MMLU, 100 problemas en GSM8K) y no son representativos del rendimiento completo.
- Idioma declarado: solo ingles. No se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Licencia llama3.3: impone restricciones de uso comercial y de redistribucion; es necesario revisar los terminos de Meta antes de un despliegue en produccion.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales.
- El esquema de cuantizacion `lecore-mix` no esta descrito tecnicamente; su fidelidad respecto a bf16 no esta verificada de forma independiente.
- TensorFold (ROCm, MLX, MPS) no ha generado tokens desde ningun checkpoint segun la propia model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6

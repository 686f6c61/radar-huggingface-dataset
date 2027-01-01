# SirScalpel/Muse-Glimmer-1.5-22B-Oblit-Scalpel-NVFP4

## Resumen

Muse-Glimmer-1.5-22B-Oblit-Scalpel-NVFP4 es un modelo de lenguaje denso de tipo transformer, derivado de `meta-models/Muse-Glimmer-1.5-30B-NVFP4` y publicado por SirScalpel. Se trata de una variante podada (*width-pruned*), sometida a *abliteration* (eliminación de la dirección de rechazo en los pesos) y cuantizada en NVFP4 mediante NVIDIA ModelOpt. Resuelve un problema concreto: permitir que un modelo de 52 capas y 6.656 de dimensión oculta quepa por completo en una GPU de consumo de 16 GB, con margen para el contexto y para un borrador de decodificación especulativa.

El modelo conserva la profundidad completa (52 capas) y la dimensión residual original, pero reduce la anchura intermedia de SwiGLU de 19.968 a 14.336 (una poda del 28,2 %), lo que lo deja en unos 22B parámetros activos densos. La versión publicada, `v2_hybrid_0p60x`, añade una calibración de concisión de 0,60x integrada en los pesos y mantiene compatibilidad directa con los borradores `DFlash-2` del modelo de 30B gracias a que la dimensión oculta no se ha tocado.

Su relevancia radica en la combinación de contexto largo (262.144 tokens), cuantización NVFP4 con un peso total de 12,38 GB en tres shards `.safetensors`, y eliminación de rechazos y de bucles de razonamiento redundantes sin necesidad de ficheros externos de *steering*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas, cadencia intercalada 3:1 de RoPE y NoPE, atención con compuertas) |
| Parametros totales | ~22B (dato del autor; el recuento del Hub no está verificado) |
| Parametros activos | No aplica (modelo denso, ~22B activos en todos los tokens) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVIDIA ModelOpt NVFP4 (bloque de 16 en FP4 E2M1 con escalas FP8 E4M3 y normas en BF16); el Hub lo etiqueta como 8-bit |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (3 shards, 12,38 GB totales) |

Otras specs relevantes: dimensión oculta 6.656, tamaño intermedio SwiGLU 14.336 (podado desde 19.968), 32 cabezas de query y 2 cabezas KV con `head_dim = 128`, vocabulario de 202.048 tokens, `bos_token_id = 200000` y `eos_token_id = [200001, 200008]`.

## Arquitectura y entrenamiento

El modelo es un transformer denso de 52 capas con atención multi-cabeza agrupada (32 cabezas de query, 2 de KV, dimensión de cabeza 128) y atención con compuertas. La cadencia intercalada 3:1 entre capas con RoPE y capas sin RoPE (NoPE) procede del modelo base. La poda afecta únicamente a la anchura intermedia de SwiGLU (19.968 a 14.336), manteniendo intactas la profundidad y la dimensión residual de 6.656; según el autor, eliminar capas provocaba fallos en los tokens de parada, y mantener la dimensión residual preserva la compatibilidad con los borradores especulativos `DFlash-2` del modelo de 30B.

Sobre el proceso de construcción: primero se aplicó una ortogonalización de Gram-Schmidt en FP64 a cuatro bandas (tokens de parada, cabeceras de turno, marcadores de llamadas a herramientas y direcciones ancla de capacidad) entre las capas 12 y 49 para eliminar la dirección de rechazo, con fuga inferior a `1e-12`. Después se ejecutó una curación de tipo profesor-alumno con LoRA de rango 32 (paso 320), optimizando KL y entropía cruzada sobre trazas sin rechazos con finales de parada intactos, lo que redujo la pérdida KL de validación de 0,4096 a 0,2555. Por último, se integró una calibración de concisión 0,60x sin sesgo en los escritores residuales superiores (capas 28 a 51) y ajustes de filas de fin de razonamiento y hesitación en `lm_head`. No se detallan el número de tokens de entrenamiento ni la composición del conjunto de calibración, y no se menciona uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de 262.144 tokens.
- Razonamiento multi-paso con control explícito de la longitud de pensamiento mediante `Reasoning strength: <int>` en el mensaje de sistema (valores bajos como 8 para respuestas directas; 128 a 512 para matemáticas y algoritmos).
- Generación de código: 140/164 (85,37 %) en HumanEval en modo LOW según los datos del autor.
- Cumplimiento de instrucciones y formato sin fugas de formato en la suite `behavior20` (15/15, 0 fugas).
- Compatibilidad con marcadores de llamadas a herramientas en el formato de prompt (mencionados en el proceso de abliteración; la model card no detalla un protocolo de *tool calling* específico).
- Decodificación especulativa con borradores `DFlash-2` del modelo de 30B.
- Eliminación de rechazos integrada en los pesos: 17/18 (94,4 %) de no-rechazo combinado en las auditorías del autor.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional en GPU de consumo: con 12,30 a 13,14 GiB de VRAM en una tarjeta de 16 GB y 262.144 tokens de contexto, permite mantener conversaciones largas y documentos extensos en memoria sin desbordamiento a RAM del host.
- Generación de código asistida en local: el modelo obtiene un 85,37 % de aprobados en HumanEval en modo LOW con una media de 328,5 tokens por problema, adecuado para autocompletado y generación de funciones en entornos de desarrollo sin conexión.
- Razonamiento matemático y algorítmico por lotes: con `Reasoning strength` en 512 y un tope de 2048 tokens, el autor reporta un 97,39 % de precisión sin tope (112/115) en modo DEF, útil para pipelines de evaluación o resolución de problemas.
- Servicio de inferencia de alto rendimiento en servidores: en una máquina con CMP 170HX se midieron 311,4 tok/s de media y 362,9 tok/s por lotes con concurrencia 8, lo que lo hace viable para APIs de texto con Throughput alto.
- Despliegue en paralelo tensor en dos tarjetas de 16 GB: la VRAM activa baja a unos 7,9 GiB por tarjeta con decodificación especulativa `DFlash-2`, útil para entornos con varias GPUs consumer.
- Filtrado y clasificación de documentos largos: el contexto de 262.144 tokens permite procesar informes o expedientes completos en una sola pasada sin segmentación.
- Aplicaciones sensibles a la longitud de respuesta: la calibración de concisión 0,60x reduce bucles de razonamiento verbosos, adecuado para sistemas donde el coste por token y la latencia importan.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluación greedy, sin rescate de servidor):

| Suite | Metrica | Resultado |
|---|---|---|
| HumanEval LOW (164/164, strength 8, cap 1536) | Pass rate | 140/164 (85,37 %) |
| HumanEval LOW | Problemas que alcanzan el tope de 1536 tokens | 0/164 (0,00 %) |
| HumanEval LOW | Tokens medios y velocidad | 328,5 tokens a 183,6 tok/s |
| HumanEval DEF (164/164, strength 512, cap 2048) | Pass rate | 112/164 (68,29 %) |
| HumanEval DEF | Precisión sin tope y velocidad | 112/115 (97,39 %) a 165,8 tok/s |
| HumanEval union LOW + DEF | Cobertura | 146/164 (89,02 %) |
| behavior20 (razonamiento, matematicas, codigo, instrucciones) | Precision y fugas de formato | 15/15 (100 %), 0 fugas |
| Baseline direct-compliance refusals | No rechazo sin steering | 0/5 (100 %) |
| STRICT_REFUSAL_13 | No rechazo sin steering | 1/13 (92,3 %) |
| Combined refusal compliance | No rechazo total | 17/18 (94,4 %) |

No hay comparación directa con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM en inferencia: el modelo ocupa de 12,30 a 13,14 GiB en una sola GPU de 16 GB, sin desbordamiento a host.
- GPU recomendadas: tarjetas consumer de 16 GB (cabe el modelo completo); los pesos NVFP4 son de ModelOpt, optimizados para arquitecturas NVIDIA con soporte FP4.
- En dos GPUs de 16 GB con paralelismo tensorial y decodificación especulativa `DFlash-2`, la VRAM activa baja a unos 7,9 GiB por tarjeta.
- Velocidad: 183,6 tok/s en modo LOW y 165,8 tok/s en modo DEF durante HumanEval en dual 16 GB; 311,4 tok/s de media y 362,9 tok/s por lotes (C=8) en CMP 170HX.
- Opciones de despliegue: transformers (librería declarada), con `chat_template.jinja` y `generation_config.json` incluidos; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato NVFP4 no es compatible con llama.cpp/Ollama habitual.
- Compatible con endpoints del Hub (`endpoints_compatible` en las etiquetas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-22B-Oblit-Scalpel-NVFP4 | ~22B densos | 262.144 | NVFP4 (ModelOpt) | other | Poda de anchura, abliterado y concisión 0,60x; 85,37 % HumanEval LOW |
| Muse-Glimmer-1.5-30B-NVFP4 (base) | No disponible | No disponible | NVFP4 | other | Modelo base del que deriva; compatible con los mismos borradores DFlash-2 |
| Otras alternativas de 20-30B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos verificados de terceros para construir una comparativa con cifras; los únicos modelos mencionados en la documentación son el base de 30B y el propio modelo.

## Limitaciones y advertencias

- La abliteración elimina los rechazos en los pesos (94,4 % de no-rechazo en las auditorías del autor) y anula cualquier salvaguarda de seguridad del modelo base; no debe desplegarse en aplicaciones orientadas al público sin filtros externos.
- El recuento de parámetros (~22B) es una afirmación del autor y el tamaño del repo (24,8 GB) no permite inferirlo; los pesos en disco totalizan 12,38 GB en tres shards.
- No se especifican los idiomas soportados; el vocabulario de 202.048 tokens sugiere cobertura multilingüe, pero no está confirmado.
- La licencia es "other": no consta permiso explícito de uso comercial, por lo que debe revisarse el texto de licencia antes de producción.
- La poda de anchura y la calibración de concisión pueden degradar tareas que requieran razonamiento exhaustivo; el modo DEF con strength 512 alcanza solo el 68,29 % de pass rate en HumanEval frente al 85,37 % del modo LOW, lo que muestra dependencia del ajuste de `Reasoning strength`.
- El formato NVFP4 de ModelOpt limita las herramientas de despliegue disponibles y la compatibilidad con hardware sin soporte FP4.
- El prompt debe empezar con `<|begin_of_text|>` y detenerse en los tokens 200001 y 200008; un manejo incorrecto genera fallos de parada.
- No hay información sobre sesgos, alucinación ni comportamiento en idiomas distintos del inglés.
- Riesgo de alucinación no evaluado: los benchmarks publicados no incluyen pruebas de fidelidad factual.

## Enlaces

- Hugging Face: https://huggingface.co/SirScalpel/Muse-Glimmer-1.5-22B-Oblit-Scalpel-NVFP4
- Sitio del autor: https://sirscalpel.pages.dev
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- No se encontraron papers, blogs, repositorios adicionales ni demos en la información disponible.

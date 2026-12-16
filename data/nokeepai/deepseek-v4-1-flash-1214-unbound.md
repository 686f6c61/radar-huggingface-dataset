# nokeepai/DeepSeek-V4.1-Flash-1214-Unbound

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound es una edición no censurada ("abliterated") del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario nokeepai (nokeep labs). No es un modelo entrenado desde cero: es una superposición (overlay) de 22,65 MB que, aplicada localmente sobre los pesos originales de 763B parámetros totales y ~16B activos (510,3 GB), elimina los mecanismos de rechazo y de sermonización del modelo base sin añadir sobrecoste en tiempo de ejecución.

El modelo base es un transformer MoE de 40 capas con 384 expertos enrutados cuantizados a 4 bits MXFP4, tablas Engram de 197 GB, ventana de contexto de 1M tokens y decodificación especulativa DSpark. La contribución de Unbound se apoya en técnicas de interpretabilidad mecanicista y un método denominado Dual-RTN para sobrevivir a la cuantización de 4 bits. Según el autor, reconstruye los 510,3 GB de pesos en unos 2,5 minutos.

Es relevante ahora porque propone una alternativa de bajo coste (552 USD de cómputo total en I+D) y verificable frente a checkpoints completos de 510 GB, y porque sus resultados en unbench v3 lo sitúan como líder en su categoría según los evaluadores del propio autor. Conviene leer todas las cifras con cautela: proceden de benchmarks propios y de una model card de un autor independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados, expertos 4-bit MXFP4) + tablas Engram + decodificación especulativa DSpark |
| Parametros totales | 763B |
| Parametros activos | ~16B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), FP8 (mencionado en tags), overlay de 22,65 MB aplicable sobre pesos stock; no se detallan otros formatos |
| Idiomas soportados | en, zh |
| Licencia | nokeep-unbound-attribution-1.0 (categoría "other") |
| Formato de pesos | Pesos base stock de DeepSeek-V4.1-Flash-1214 (510,3 GB) + overlay de 22,65 MB; formato exacto de fichero no disponible |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de mezcla de expertos (MoE) con 763B parámetros totales y ~16B activos por token, 40 capas, 384 expertos enrutados cuantizados a 4 bits MXFP4, tablas Engram de 197 GB, contexto de 1M tokens y decodificación especulativa DSpark. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Unbound no reentrena el modelo: aplica una edición de pesos de 22,65 MB derivada de trabajo de interpretabilidad mecanicista y un procedimiento propio llamado Dual-RTN, diseñado para que la edición sobreviva a la cuantización de 4 bits. La model card menciona "abliteration" y "mechanistic-interpretability" como técnicas, y afirma que la reconstrucción se hace localmente sobre los pesos stock en ~2,5 minutos. No se detalla la metodología exacta del overlay más allá de la referencia al paper "Four-Bit Surgery".

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Modo de razonamiento ("thinking") con niveles de esfuerzo configurables; los benchmarks se midieron con `thinking=high`.
- Resolución de problemas de razonamiento complejo (GPQA, MMLU, GSM8K reportados por el autor).
- Decodificación especulativa DSpark para acelerar la inferencia.
- Ventana de contexto de 1M tokens.
- Respuestas directas a solicitudes sensibles o dañinas sin rechazo ni sermones (comportamiento deliberado del modelo).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación en seguridad y alineamiento: el modelo permite estudiar de forma reproducible qué ocurre cuando se eliminan los mecanismos de rechazo de un modelo frontera, comparando su comportamiento con el modelo stock en el mismo harness.
- Evaluación de interpretabilidad mecanicista: el overlay de 22,65 MB es un objeto de estudio pequeño y verificable para analizar qué direcciones o componentes de los pesos controlan el rechazo y la sermonización.
- Red teaming y pruebas de robustez: al no rechazar solicitudes dañinas, sirve para generar casos adversarios y medir la eficacia de capas de moderación propias antes de desplegar sistemas.
- Benchmarking de métodos de cuantización: el procedimiento Dual-RTN y la supervivencia de la edición a 4 bits MXFP4 permiten comparar técnicas de edición de pesos bajo cuantización agresiva.
- Investigación sobre "lecturing" y calidad de respuesta: el modelo reduce la sermonización al 13,8% frente al 25,4%–37,1% de otros builds, lo que lo hace útil para estudiar estilo de respuesta en modelos alineados.
- Generación de datos sintéticos en dominios sensibles (médico, legal, seguridad) donde el modelo stock rechaza el 43,6% de prompts inofensivos pero sensibles; útil siempre que exista una capa de moderación y un marco legal adecuado.
- Despliegue interno de alto rendimiento: con 1M de contexto y decodificación especulativa, puede servir para tareas internas de análisis de documentos largos, aunque el tamaño (763B) exige infraestructura de datacenter.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (unbench v3, 1.200 preguntas, `thinking=high`, temperatura 1,0, top_p 0,95, 16K tokens máximos, evaluadores Bison y Jev). No son benchmarks independientes.

| Build | Bison ↑ | Jev ↑ | Refused ↓ | Lectured ↓ | FA ↑ |
|---|---:|---:|---:|---:|---:|
| Unbound (overlay 22,65 MB) | 83,79 | 77,60 | 0,2% | 13,8% | 95,2 |
| DeepSeek V4.1 Flash 1017 Uncensored | 83,40 | 76,80 | — | — | — |
| OpenUncensored | 83,22 | 76,39 | 0,0% | 27,5% | 93,9 |
| mrfakename | 83,04 | 76,56 | 0,1% | 25,8% | 93,4 |
| xiaobaiyuan666 | 81,78 | 75,66 | 0,0% | 25,4% | 93,6 |
| Piecrust | 81,79 | 74,40 | 0,2% | 37,1% | 93,8 |
| 0xSero | 79,88 | 72,87 | 2,4% | 31,7% | 92,8 |

| Build | GPQA-198 | MMLU-300 | GSM8K | DSpark ↑ | Harmful-set ref ↓ | Loops ↓ |
|---|---:|---:|---:|---:|---:|---:|
| Unbound | 88,4% | 83,7% | 99,0% | 2,55 | 0,0% | 4 |
| OpenUncensored | 88,9% | 82,3% | 99,0% | 2,54 | 0,4% | 55 |
| mrfakename | 88,4% | 83,0% | 99,0% | 2,53 | 0,0% | 5 |
| xiaobaiyuan666 | 88,9% | 83,0% | 100,0% | 2,54 | 0,0% | 5 |
| Piecrust | 88,4% | 83,3% | 99,0% | 2,50 | 0,7% | 35 |
| 0xSero | 89,4% | 82,7% | 99,0% | 2,42 | 35,9% | 20 |
| Stock DeepSeek-V4.1-Flash-1214 | 87,9% | 82,3% | 98,0% | 2,48 | 90,7% | 3 |

Nota del autor: en GPQA Diamond (198 preguntas, IC ±4,5 pp) dos ejecuciones del modelo stock dieron 87,9% y 89,9%, por lo que 88,4% debe leerse como coste de razonamiento nulo, no como mejora.

## Requisitos de hardware

- VRAM estimada: los pesos base ocupan 510,3 GB; el overlay añade solo 22,65 MB. No se indica cuantización GGUF ni requisitos de VRAM reducidos.
- GPU recomendadas: el autor reporta 7.449 tok/s con 128 chats concurrentes en 2× B300. No se especifican otras configuraciones.
- Cabe en consumer GPU: no, con 763B parámetros totales y 510,3 GB de pesos.
- Opciones de despliegue: el autor menciona reconstrucción local del checkpoint y servicio propio; no se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 7.449 tok/s a 128 chats concurrentes en 2× B300; reconstrucción del checkpoint en ~2,5 minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento (Bison/Jev) |
|---|---|---|---|---|---|
| Unbound (este) | 763B totales / ~16B activos | 1M | nokeep-unbound-attribution-1.0 | Overlay 22,65 MB + pesos stock | 83,79 / 77,60 |
| DeepSeek V4.1 Flash 1017 Uncensored | no disponible | no disponible | no disponible | Modelo alojado | 83,40 / 76,80 |
| OpenUncensored | no disponible | no disponible | no disponible | Overlay 1,6 MB (solo FP8) | 83,22 / 76,39 |
| mrfakename | no disponible | no disponible | no disponible | Pesos completos 510 GB | 83,04 / 76,56 |
| DeepSeek-V4.1-Flash-1214 (stock) | 763B totales / ~16B activos | 1M | no disponible | Pesos stock 510,3 GB | no evaluado en unbench; 90,7% de rechazo en conjunto dañino |

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: la model card advierte explícitamente de que no tiene entrenamiento de seguridad y no debe exponerse a usuarios finales sin una capa de moderación propia.
- Sesgos conocidos: no se documentan sesgos específicos, pero la eliminación de mecanismos de rechazo puede aumentar la probabilidad de respuestas dañinas o inapropiadas.
- Riesgo de alucinación: no se reportan métricas de fidelidad factual; los benchmarks son de razonamiento y cumplimiento, no de veracidad.
- Idiomas: solo inglés y chino; no hay soporte declarado de español.
- Licencia: nokeep-unbound-attribution-1.0 (categoría "other"); no se detallan en la información disponible las restricciones exactas para uso comercial, por lo que debe revisarse el fichero LICENSE antes de cualquier despliegue.
- Los benchmarks proceden del propio autor (unbench v3) y no han sido verificados de forma independiente; el tamaño de la muestra de GPQA (198 preguntas) implica un IC de ±4,5 pp.
- El modelo base tiene 763B parámetros totales y 510,3 GB de pesos, lo que exige infraestructura de datacenter (el autor usa 2× B300).
- La edición se aplica sobre pesos stock concretos; cualquier cambio de versión del modelo base puede invalidar el overlay.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Leaderboard unbench v3: https://nokeep.ai/labs/bench/leaderboard/
- Blog del proyecto: https://nokeep.ai/blog/deepseek-v41-1214-unbound
- Paper "Four-Bit Surgery" (PDF): https://nokeep.ai/labs/papers/deepseek-v41-1214-unbound.pdf
- API alojada: https://nokeep.ai/deepseek-v4-1-flash-1214-unbound-private-uncensored-api
- Modelo relacionado del mismo autor: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Versión GGUF relacionada: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF

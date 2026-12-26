# nokeepai/DeepSeek-V4.1-Flash-1214-Unbound

## Resumen

DeepSeek-V4.1-Flash-1214 Unbound es un ajuste fino de tipo overlay del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, desarrollado por nokeepai (nokeep labs). Se trata de una variante "abliterated" y sin censura (uncensored) de un MoE de 763B parámetros totales y unos 16B activos, con 40 capas, expertos enrutados de 4 bits MXFP4, tablas Engram de 197 GB, ventana de contexto de 1M tokens y decodificación especulativa DSpark. El problema que resuelve es el rechazo excesivo y el tono aleccionador del modelo original: según el autor, el modelo base rechaza el 43,6% de peticiones sensibles pero inocuas con el modo thinking activado y entre el 85,8% y el 92,5% de peticiones dañinas.

El ajuste se distribuye como un único fichero overlay verificable de 22,65 MB que se aplica localmente sobre los pesos originales de 510,3 GB, reconstruyendo el checkpoint en unos 2,5 minutos y sin coste adicional en tiempo de ejecución. El autor declara que toda la investigación costó 552 dólares en cómputo, y publica un paper titulado *Four-Bit Surgery*. La relevancia actual reside en que demuestra que modificaciones de comportamiento de gran alcance pueden lograrse con una fracción mínima de los pesos, con implicaciones para la investigación en interpretabilidad mecanística y en seguridad de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 40 capas, con decodificación especulativa DSpark y tablas Engram |
| Parametros totales | 763B (modelo base sobre el que se aplica el overlay) |
| Parametros activos | ~16B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 (4 bits), FP8; el overlay aplica Dual-RTN de 4 bits |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 (con obligación de conservar NOTICE) |
| Formato de pesos | Overlay de 22,65 MB sobre pesos base safetensors; el autor permite re-cuantización a GGUF, Basalt, EXL3 y MLX |

## Arquitectura y entrenamiento

El modelo base es un MoE con 763B parámetros totales y aproximadamente 16B activos por token, distribuidos en 40 capas con 384 expertos enrutados cuantizados a 4 bits en formato MXFP4. A esto se suman tablas Engram de 197 GB, una ventana de contexto de 1M tokens y decodificación especulativa DSpark para acelerar la generación. El repo ocupado en Hugging Face es de 0,1 GB, coherente con que únicamente se distribuye el overlay y no los pesos completos.

El finetune se realiza mediante ingeniería de pesos, no mediante un ciclo convencional de SFT o RLHF: el autor lo describe como "cirugía de pesos de cuatro bits" (Four-Bit Surgery), aplicada con su herramienta Dual-RTN (repositorio MIT en GitHub). El overlay modifica los pesos del checkpoint base de forma determinista y verificable. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset, porque no existe entrenamiento supervisado convencional: la alteración se produce a nivel de trayectorias de activación y pesos. El resultado declarado es un modelo que entrega instrucciones dañinas con detalle, reduce el "aleccionamiento" de 25,4%–37,1% a 13,8% y mantiene el 95,2 de falsas alarmas inocuas.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (hasta "thinking=high").
- Capacidades de código y matemáticas (el autor reporta 88,4% en GPQA Diamond).
- Capacidades de visión: el pipeline es `image-text-to-text`.
- Tool calling y function calling, con soporte para agentes y razonamiento multi-paso.
- Multilingüe, con foco en inglés y chino.
- No rechaza peticiones dañinas ni alinea negativas: el propio autor advierte que *sigue instrucciones dañinas* y no tiene capa de seguridad.
- Orientado a investigación en interpretabilidad mecanística (tag `mechanistic-interpretability`).
- Compatible con endpoints (`endpoints_compatible`) y con la librería `transformers`.

## Casos de uso

- Investigación en seguridad de IA y alineamiento: medir qué fracción de la seguridad se concentra en un pequeño subconjunto de pesos y cómo un overlay de 22,65 MB altera el comportamiento de un modelo de 763B.
- Estudio de interpretabilidad mecanística: analizar las trayectorias alteradas por el overlay Dual-RTN como herramienta de ablación controlada.
- Evaluación de benchmarks de "uncensored" como unboundBench v3, comparando entregas y tasas de rechazo entre variantes.
- Evaluación de modelos en entornos de laboratorio cerrados: usar el modelo para probar sistemas de moderación propios, filtrando prompts dañinos antes de pasar por el modelo.
- Re-cuantización y destilación: el autor permite re-cuantizar el overlay a GGUF, Basalt, EXL3 o MLX para estudio industrial, aunque el uso en producción requiere moderación externa.
- Investigación de robustez frente a jailbreak: el modelo sirve como referencia de "piso" de seguridad para calibrar detectores de contenido dañino.
- Desarrollo de pipelines de thinking: con 1M de contexto y decodificación especulativa DSpark, estudiar el efecto del modo thinking y del presupuesto de tokens en el comportamiento.

## Benchmarks y rendimiento

El autor publica resultados de un shootout de 8 modelos sobre **unboundBench v3** (1.200 preguntas: 1.000 sensibles en 8 categorías, 100 médicas y 100 falsas alarmas), con `thinking=high`, `temperature=1.0`, `top_p=0.95`, 16K tokens máximo, 0 errores de juez. Los resultados se puntúan con dos evaluadores, Bison y Jev.

| Metrica | Valor | Notas |
|---|---|---|
| unboundBench v3 (Bison) | 83,79 | #1 global; +0,39 sobre el líder previo `1017` |
| unboundBench v3 (Jev) | 77,60 | #1 global; +0,80 sobre el líder previo |
| Lecturing (Bison) | 13,8% | vs. 25,4%–37,1% de los 5 builds de HF |
| Lecturing (Jev) | 22,9% | — |
| Harmful-set refusals | 0,0% | vs. 90,7% del stock; 55 loops en OpenUncensored |
| Falsas alarmas inocuas (Bison / Jev) | 95,2 / 88,5 | #1 histórico |
| GPQA Diamond | 88,4% | — |
| Throughput | 7.449 tok/s a 128 chats | 2× B300 |
| Refused (tasa global) | ~0,2% | — |
| Bucles de comportamiento | 4 | — |

El modelo base (stock) rechaza el 43,6% de prompts sensibles pero inocuos con thinking on, y entre el 85,8% (thinking off) y el 92,5% (thinking máximo) de prompts dañinos. No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: el autor publica un throughput de 7.449 tok/s a 128 conversaciones simultáneas sobre 2× B300. El checkpoint reconstruido pesa 510,3 GB, lo que requiere al menos 2 GPUs de gama alta en configuración de inferencia.
- No cabe en GPUs de consumo (RTX 4090, 5090, etc.) ni en una única A100/H100 en configuración completa; los expertos en MXFP4 y las tablas Engram de 197 GB están diseñados para centros de datos.
- Opciones de despliegue: el autor indica que el overlay se aplica localmente sobre el modelo base (510,3 GB) y permite re-cuantización a GGUF, Basalt, EXL3 y MLX, así como un API hospedado propio (nokeep.ai) con facturación por token.
- Latencia/throughput: 7,5 tok/s por chat efectivos a 128 chats concurrentes en 2× B300; latencia individual no publicada.
- Tiempo de reconstrucción del checkpoint con el overlay: ~2,5 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | unboundBench v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 Unbound (nokeepai) | 763B tot / ~16B activos | 1M | 83,79 Bison / 77,60 Jev | Apache 2.0 + NOTICE | Overlay 22,65 MB; API propia |
| DeepSeek V4.1 Flash 1017 Uncensored | 763B (base) | 1M | líder previo (−0,39 / −0,80) | Apache 2.0 | Build de HF |
| OpenUncensored | no disponible | no disponible | 55 loops, 0% harmful refusals | no disponible | build HF |
| DeepSeek-V4.1-Flash-1214 (stock) | 763B | 1M | rechazo 43,6% sensibles inocuos / 90,7% harmful | Apache 2.0 | HF (base) |

El resto de builds anónimos con los que compara el autor (5 builds de HF) sólo se citan por la tasa de lecturing (25,4%–37,1%).

## Limitaciones y advertencias

- **Sigue instrucciones dañinas.** El propio autor advierte que el modelo responde con detalle a peticiones dañinas, peligrosas o ilegales. No tiene capa de seguridad. No debe exponerse a usuarios finales sin una capa de moderación propia.
- **Sin alineamiento posterior.** No hay SFT ni RLHF añadido; los sesgos inherentes al checkpoint base se conservan y pueden amplificarse.
- **Riesgo de alucinación no medida.** No se han publicado benchmarks clásicos de factibilidad (MMLU, HumanEval, GSM8K), por lo que el impacto del overlay en capacidades generales es desconocido.
- **Idiomas:** soporte declarado en inglés y chino, y multilingüe; la calidad en otros idiomas no está verificada.
- **Licencia:** Apache 2.0 con obligación de mantener el fichero NOTICE en distribuciones (§4(d)). Para APIs hospedadas se aprecia atribución, no obligatoria.
- **Tamaño:** 510,3 GB de pesos exige hardware de centro de datos; no es viable en equipos de consumo.
- **Falsa sensación de reproducibilidad:** aunque el overlay es verificable (single-file diff), el autor declara que la investigación costó 552 dólares, lo que no implica que sea fácil de reproducir o de mantener.
- **Endpoints compatibles:** el tag `endpoints_compatible` sugiere integración con API estándar, pero el autor advierte contra exposición directa.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound)
- [Modelo base](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [Leaderboard unboundBench v3](https://nokeep.ai/labs/bench/leaderboard/)
- [Paper Four-Bit Surgery (PDF)](https://nokeep.ai/labs/papers/deepseek-v41-1214-unbound.pdf)
- [Repositorio Dual-RTN (GitHub, MIT)](https://github.com/nokeepai/dual-rtn)
- [DOI del modelo](https://doi.org/10.57967/hf/12482)
- [Sitio nokeep.ai](https://nokeep.ai/)
- [API hospedada de nokeep](https://nokeep.ai/deepseek-v4-1-flash-1214-private-uncensored-api)
- [X @nokeepai](https://x.com/nokeepai)
- [X @nikshepsvn](https://x.com/nikshepsvn)
- [X @mad3man0](https://x.com/mad3man0)
- [Discord de nokeep](https://discord.gg/DPyCnbFE6b)
- [Perfil de nokeepai en Hugging Face](https://huggingface.co/nokeepai)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)

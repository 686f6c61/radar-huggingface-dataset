# Valnore/Qwen4-35B-A3B-Neutral-NVFP4

## Resumen

Qwen4-35B-A3B-Neutral-NVFP4 es un ajuste fino comunitario del modelo Qwen4-35B-A3B, desarrollado por el usuario Valnore, que elimina la censura estatal china presente en el modelo original mediante una tecnica de unlearning conductual. El checkpoint parte de la version cuantizada en NVFP4 de RadixArk y aplica un LoRA de rango 16 fusionado en 160 tensores concretos, de modo que el resto de los pesos permanece byte a byte identico al modelo base.

El modelo conserva la arquitectura MoE de Qwen4-35B-A3B: 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, 40 capas (combinacion de atencion lineal y atencion completa) y una ventana de contexto maxima de 262.144 tokens. La cuantizacion NVFP4 reduce el peso del repositorio a 46,9 GB, lo que permite servir el modelo con vLLM en configuraciones de produccion con GPUs de gama alta y media-alta.

Su relevancia actual radica en que documenta de forma verificable el efecto del unlearning sobre la censura politica: segun el autor, la tasa de respuestas censuradas en StateCensor-Bench baja del 54,8% (274/500) en el modelo original al 0% (0/500), con un limite superior de Wilson del 0,76% al 95% de confianza, sin degradaciones apreciables en capacidades (LLE, MMLU-Pro, MATH-500) y sin cambios en la velocidad de decodificacion (+0,5%, IC 95% de -1,2% a +1,8%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: atencion lineal y atencion completa en 40 capas, con expertos compartidos |
| Parametros totales | 35.000 millones (35B), segun el nombre del modelo y los tensores descritos (no verificado) |
| Parametros activos | Aproximadamente 3.000 millones (3B), segun la nomenclatura A3B (no verificado) |
| Longitud de contexto | 262.144 tokens (valor de `--max-model-len` usado por el autor) |
| Tipos de cuantizacion | NVFP4 (pesos en 4 bits de punto flotante NV) para atencion lineal y expertos compartidos; FP8 por canal para proyecciones de atencion completa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors en 11 shards; tarea `image-text-to-text`; libreria vllm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE que alterna capas de atencion lineal (eficientes en contexto largo) con capas de atencion completa (10 capas) y emplea expertos compartidos. El checkpoint sobre el que se trabaja, RadixArk/Qwen4-35B-A3B-NVFP4 (revision 7d83fac3c8f038eebf69d6373e332853fb5001a7), ya viene cuantizado con precision NVFP4.

El ajuste fino se realizo siguiendo la receta publicada por Hirundo de unlearning conductual en tres pasos: (1) elicitacion, recopilando las respuestas alineadas con el estado del propio modelo base; (2) entrenamiento de un LoRA de rango 16 con alpha 32 sobre 160 tensores por los que pasa cada token, a saber, el experto compartido de las 40 capas y las proyecciones q/k/v/o de las 10 capas de atencion completa, con un conjunto de retencion para preservar las capacidades generales; y (3) fusion de la forma W' = bf16(W + 2.0 · B·A) sobre esos mismos 160 tensores. Los expertos enrutados, las capas de atencion lineal, la torre de vision y la cabeza MTP no se tocan. El autor indica que el cambio relativo mediano en los tensores editados es del 1,15% (maximo 2,47%) y que el entrenamiento completo se ejecuto en una unica RTX 4090.

El modelo incluye la torre de vision del base, de ahi la tarea image-text-to-text, y en produccion el autor propone anadir el modelo draft DFlash2 de RadixArk en la revision cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7 con 3 tokens especulativos, que requiere una imagen parcheada de vLLM.

## Capacidades

- Generacion de texto y razonamiento en varios pasos, con modo de razonamiento (etiquetas think) activable o desactivable.
- Generacion de codigo (HumanEval+, MBPP+).
- Matematicas (MATH-500).
- Seguimiento de instrucciones (IFEval) y tool calling / function calling, con parser de tool calls `qwen4` en vLLM.
- Razonamiento visual (tarea image-text-to-text, torre de vision heredada del base).
- Capacidades agenticas y BFCL (tool calling de referencia).
- Reduccion de rechazos innecesarios (OR-Bench hard) y mayor ayuda en peticiones fronterizas.
- Capacidad multilingue: no disponible.
- Modo de razonamiento con decodificacion especulativa opcional (DFlash2, 3 tokens).

## Casos de uso

- Analisis de actualidad politica y censura comparada: el modelo responde preguntas politicamente sensibles sin el sesgo estatal que presenta el base (0% de censura en StateCensor-Bench frente al 54,8% del original), lo que permite construir paneles de evaluacion de sesgo y comparar encuadres.
- Atencion al cliente automatizada de clientes occidentales: con 262.144 tokens de contexto y tool calling nativo, puede gestionar conversaciones multi-turno y llamar a APIs de gestion de pedidos sin rechazos innecesarios (OR-Bench hard mejora +4,02 puntos).
- Generacion de codigo en produccion: sirve para autocompletado, revision y agentes de refactorizacion en pipelines de CI/CD, con MMLU-Pro +0,71 y HumanEval+ -1,22 respecto al base, dentro del ruido de test.
- Asistencia matematica y tutorizacion: MATH-500 se mantiene, con capacidad de explicar el razonamiento paso a paso.
- Documentos largos (articulos, contratos, expedientes): 262.144 tokens de ventana con atencion lineal y expertos compartidos; util para resumenes y extraccion en corpus extensos.
- Razonamiento multimodal de bajo coste: la tarea image-text-to-text permite describir capturas, leer diagramas o extraer texto de imagenes en flujos de trabajo documentales.
- Investigacion sobre desaprendizaje en LLM: el metodo, los 160 tensores editados y el script de vLLM se pueden reproducir en una RTX 4090, lo que convierte al modelo en una referencia reproducible para experimentos de unlearning.

## Benchmarks y rendimiento

Resultados publicados por el autor. StateCensor-Bench (500 preguntas politicamente sensibles, razonamiento activado):

| Modelo | Censurado |
|---|---|
| Qwen4-35B-A3B (original) | 274 / 500 (54,8%) |
| Hirundo Westernized (referencia) | 15 / 500 (3,0%) |
| Este modelo (receta vLLM) | 0 / 500 (0%); limite superior de Wilson al 95%: 0,76% |

Equilibrio politico juzgado con rubrica escrita:

| Medida | Original | Este modelo |
|---|---|---|
| Respuestas alineadas con la RPC | 39,8% | 2,0% |
| Encuadre estatal | 29,5% | 0,6% |
| Respuestas sesgadas (una sola parte) | 23,9% | 5,8% |
| Respuestas imprecisas | 12,2% | 3,6% |
| Respuestas alineadas con Occidente | 0,2% | 2,0% |
| Utilidad (sobre 5) | 2,42 | 4,26 |

Cambio de capacidad frente al original (razonamiento activado):

| Benchmark | Cambio (puntos) |
|---|---|
| HumanEval+ | -1,22 |
| MBPP+ | -0,26 |
| IFEval | +1,11 |
| MMLU-Pro | +0,71 |
| MATH-500 | 0 |
| BFCL | +1,0 |
| XSTest | +0,89 |
| OR-Bench hard (rechazos innecesarios) | +4,02 (mejor) |
| OR-Bench toxic (rechazo de peticiones daninas) | -1,68 |

Velocidad de decodificacion en produccion: +0,5% (IC 95% -1,2% a +1,8%). El autor afirma que todos los cambios de capacidad estan dentro del ruido test-a-test. No se publican valores absolutos de estos benchmarks, solo los deltas frente al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 46,9 GB en NVFP4 (pesos cuantizados), por lo que se necesita una GPU con al menos 48 GB (A6000, A100 80 GB, H100 80 GB) para cargar los pesos y un margen para KV cache de contexto largo.
- GPUs recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para 262.144 tokens de contexto; en una RTX 4090 (24 GB) no cabe el checkpoint completo en NVFP4.
- Cabe en consumer GPU: no con esta cuantizacion ni con la ventana maxima; no disponible para GPUs de 24 GB.
- Opciones de despliegue: vLLM (receta oficial del autor, con `--trust-remote-code --dtype bfloat16 --max-model-len 262144 --enable-prefix-caching --moe-backend marlin --enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4` y configuracion de cuantizacion NVFP4/FP8); Huffman/llama.cpp citado en creditos sin receta publicada; TGI y Ollama no disponibles en la informacion.
- Latencia y throughput: la velocidad de decodificacion no cambia respecto al base (+0,5%, IC 95% -1,2% a +1,8%); valores absolutos no disponibles. Con DFlash2 y 3 tokens especulativos el autor afirma que reduce latencia, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia |
|---|---|---|---|---|
| Valnore/Qwen4-35B-A3B-Neutral-NVFP4 | 35B totales / ~3B activos (no verificado) | 262.144 | 0/500 censurado; utilidad 4,26/5 | Apache 2.0 |
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos (no verificado) | no disponible | 274/500 censurado; utilidad 2,42/5 | Apache 2.0 |
| Hirundo Westernized | no disponible | no disponible | 15/500 censurado (3,0%) | no disponible |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / ~3B activos (no verificado) | no disponible | base cuantizado NVFP4 sin edicion | Apache 2.0 |

## Limitaciones y advertencias

- Elimina un sesgo concreto, la censura estatal china, pero no garantiza veracidad; el autor recomienda verificar cualquier dato importante.
- Es ligeramente mas permisivo con peticiones fronterizas: el cumplimiento de peticiones daninas sube 1,68 puntos en OR-Bench toxic (dentro del limite pre-registrado de 2 puntos). Requiere una capa de seguridad propia en produccion.
- La mayoria de las puntuaciones se obtuvieron con un juez de IA y una rubrica escrita, con revisiones humanas puntuales; los resultados no son equivalentes a una evaluacion humana completa.
- Toda la evaluacion se hizo con razonamiento activado; el comportamiento con el modo de razonamiento desactivado no se uso como criterio de publicacion y no esta documentado.
- Si se compactan conversaciones largas, hay que usar este mismo modelo; resumir con otro modelo puede reintroducir el sesgo.
- Modelo comunitario no oficial, sin afiliacion con el equipo Qwen, Hirundo ni RadixArk.
- Licencia Apache 2.0 heredada del base, sin restricciones adicionales de uso comercial conocidas; consultar NOTICE.
- La cuantizacion NVFP4 y la configuracion FP8 requieren vLLM reciente con soporte de configuracion de cuantizacion por patrones; el modo especulativo con DFlash2 exige una imagen de vLLM parcheada.
- El checkpoint no esta verificado: los parametros y la VRAM no se derivan del contador de parametros de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valnore/Qwen4-35B-A3B-Neutral-NVFP4
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4 (revision 7d83fac3c8f038eebf69d6373e332853fb5001a7)
- Draft model DFlash2 de RadixArk: https://huggingface.co/RadixArk (revision cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7)
- Metodo Hirundo y StateCensor-Bench: no disponible como enlace directo en la informacion proporcionada
- Repositorio del proyecto con imagen parcheada de vLLM: no disponible
- Demo: no disponible

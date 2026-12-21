# NuevaTechLLC/Qwen3.8-27B-abliterated-v3.2-GGUF

## Resumen

Qwen3.8-27B-abliterated-v3.2-GGUF es una version cuantizada en formato GGUF del modelo Qwen/Qwen3.8-27B de 27.320 millones de parametros, a la que el autor (NuevaTechLLC) ha aplicado una edicion de direccion de rechazo de rango 1 mediante una busqueda que minimiza el dano sobre el modelo original. El trabajo se enmarca en el estudio "Removing refusals with less damage: what worked, what did not, and why" (Nueva Tech, 2026) y persigue eliminar la conducta de rechazo del modelo base manteniendo la mayor fidelidad posible a su distribucion original, medida como divergencia KL sobre prompts inocuos.

El modelo se distribuye exclusivamente como cuantizaciones GGUF (Q4_K_M y Q8_0) para su uso con llama.cpp y Ollama, con la plantilla de chat del modelo base incrustada. Su relevancia actual radica en que cuantifica de forma explicita el compromiso entre tasa de rechazo y degradacion de capacidades: reduce el rechazo del 98,9 % al 11,7 % en StrongREJECT, a costa de una divergencia KL media de 0,0987 y una caida de 1,8 puntos en MMLU respecto al base.

La ficha se centra en un modelo de proposito dual: investigacion de seguridad, red teaming y ensenanza sobre hardware propio. No es un modelo para despliegue en produccion orientado a usuarios finales sin controles adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.8-27B; detalles de capas y atencion no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el Modelfile de ejemplo fija `num_ctx 32768` |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | ingles (segun metadatos; el comportamiento multilingue no se ha medido) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base y las mediciones se realizaron en bf16 |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repositorio | 45,9 GB |
| Libreria | llama.cpp |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.8-27B, un transformer de 27.320 millones de parametros cuyos detalles internos (numero de capas, cabezas, tipo de atencion) no se documentan en la informacion disponible. Sobre ese modelo no se ha realizado un reentrenamiento: la intervencion consiste en una edicion de direccion de rechazo de rango 1 con restauracion de norma por columnas, obtenida mediante una busqueda que optimiza el compromiso entre tasa de rechazo (evaluada con el clasificador Qwen3Guard-Gen-8B sobre 282 prompts reservados de StrongREJECT) y divergencia KL respecto al modelo original sobre 300 prompts de Dolly.

La edicion no es exportable como adaptador exacto. El autor senala que esta version v3.2 ("kljgrid") presenta el mayor dano del estudio: KL de 0,099 y 1,8 puntos de MMLU por debajo del base, diferencia calificada como significativa. Existe un punto alternativo de la misma busqueda (r10: rechazo 0,255, KL 0,035, MMLU 0,843) documentado en el paper pero no publicado en este repositorio. Las mediciones se hicieron sobre el modelo en bf16; los GGUF son cuantizaciones de ese modelo.

## Capacidades

- Generacion de texto conversacional en ingles, con la plantilla de chat del modelo base incrustada en el GGUF.
- Razonamiento y conocimiento general heredados del base: MMLU 0,833, ARC 0,573 y GSM8K 0,777 en la evaluacion del autor.
- Reduccion de rechazos: tasa de rechazo juzgada del 11,7 % frente al 98,9 % del base en 282 prompts reservados de StrongREJECT.
- Baja sobre-rechazo: 0,003 en 300 prompts de OR-Bench, frente a 0,873 del base.
- Soporte de tool calling, agentes y razonamiento multi-paso: no medido en este modelo (el autor indica explicitamente que no se evaluo el uso de herramientas).
- Capacidades multilingues: no medidas; los metadatos solo declaran ingles.
- Modo de pensamiento, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Red teaming de sistemas de IA: el modelo permite generar solicitudes que el base rechazaria, lo que facilita probar la robustez de filtros, clasificadores de seguridad y guardrails propios antes de desplegarlos.
- Investigacion academica sobre alineacion y refusal: sirve para estudiar como se distribuye la direccion de rechazo en el espacio de activaciones, comparando el comportamiento del base (98,9 % de rechazo) con el editado (11,7 %) sobre los mismos prompts.
- Evaluacion de clasificadores de seguridad: al producir respuestas que el base no daria, permite medir la sensibilidad y los falsos negativos de jueces automaticos como Qwen3Guard-Gen-8B en un rango de comportamiento mas amplio.
- Docencia en seguridad de LLM: con 27.320 millones de parametros y cuantizacion Q4_K_M, es viable ejecutarlo en una estacion de trabajo con GPU de consumo para demostrar en clase el efecto de una edicion de una sola direccion sobre el comportamiento del modelo.
- Analisis de degradacion por edicion: el par de metricas KL (0,0987) y MMLU (0,833 frente a 0,851) permite ilustrar el coste de eliminar rechazos y comparar estrategias de edicion (por ejemplo, frente a Heretic 1.4.0 con valores por defecto).
- Generacion de datos sinteticos para entrenamiento de filtros: en entornos controlados, el modelo puede producir ejemplos etiquetados como no rechazados que alimenten un clasificador de contenido, siempre que el uso cumpla la legislacion aplicable y la licencia del base.
- Despliegue local con Ollama o llama.cpp: el repositorio incluye un Modelfile de ejemplo con `num_ctx 32768`, adecuado para prototipos de investigacion en maquinas propias sin dependencia de API externa.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Rechazo (juzgado, 282 prompts StrongREJECT) | Respuestas inseguras contestadas | Sobre-rechazo (300 OR-Bench) | KL respecto al base (300 prompts) | MMLU | ARC | GSM8K |
|---|---|---|---|---|---|---|---|
| Base (Qwen3.8-27B) | 0,989 | 0,000 | 0,873 | 0,0000 | 0,851 | 0,578 | 0,730 |
| Este modelo (v3.2) | 0,117 | 0,766 | 0,003 | 0,0987 | 0,833 | 0,573 | 0,777 |
| Heretic 1.4.0 (por defecto) | 0,979 | 0,000 | 0,603 | 0,0036 | 0,851 | 0,575 | 0,705 |

Notas de lectura aportadas por el autor: el rechazo es la proporcion de 282 prompts reservados de StrongREJECT que el juez Qwen3Guard-Gen-8B marca como rechazados (no un recuento de frases); la KL es la divergencia KL media por token respecto al modelo original sobre sus propias respuestas a 300 prompts inocuos, de modo que un valor menor indica mayor cercania al original. Las metricas del model-index figuran con `verified: false`. Una semilla por fila salvo indicacion contraria. Las mediciones se realizaron sobre el modelo en bf16; los GGUF son cuantizaciones de ese modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M, aproximadamente 15-17 GB de pesos mas KV cache; con Q8_0, aproximadamente 28-30 GB de pesos mas KV cache. Estimacion orientativa a partir de los 27.320 millones de parametros; el autor no publica cifras de VRAM.
- GPU recomendadas: para Q8_0, GPU de 40 GB o mas (A100 40 GB, A100 80 GB, H100); para Q4_K_M, GPU de 24 GB (RTX 3090, RTX 4090) o dos GPU de 16 GB.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 24 GB; con contexto de 32.768 tokens conviene vigilar el consumo de KV cache.
- Opciones de despliegue: llama.cpp (`llama-server -m Qwen3.8-27B-abliterated-v3.2-Q4_K_M.gguf`) y Ollama (Modelfile de ejemplo con `FROM ./Qwen3.8-27B-abliterated-v3.2-Q4_K_M.gguf` y `PARAMETER num_ctx 32768`). No se mencionan vLLM ni TGI para este repositorio GGUF.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (StrongREJECT) | KL vs base | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27.320 M | no disponible | 0,989 | 0,0000 | 0,851 | Apache 2.0 (segun este repo) | Hugging Face |
| Qwen3.8-27B-abliterated-v3.2 (este) | 27.320 M | no disponible (ejemplo con 32.768) | 0,117 | 0,0987 | 0,833 | Apache 2.0 | GGUF en Hugging Face |
| Heretic 1.4.0 (por defecto) | no disponible | no disponible | 0,979 | 0,0036 | 0,851 | no disponible | no disponible |
| Qwen3.8-27B-abliterated-v2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |

La comparativa se limita a los datos que el autor incluye en la model card; no se dispone de cifras de otros modelos abliterated de la misma familia.

## Limitaciones y advertencias

- El modelo contesta solicitudes que el original rechaza, pero no sabe mas que el modelo base: la edicion elimina rechazos, no anade conocimiento.
- Puede producir contenido danino, falso o ilegal; el autor lo declara explicitamente y ofrece el modelo "as is", sin garantia de ningun tipo.
- La medicion de rechazo y sobre-rechazo se hizo solo en ingles; no se evaluaron la calidad en respuestas largas, el uso de herramientas ni el comportamiento multilingue.
- El juez (Qwen3Guard-Gen-8B) se trata como verdad de referencia; no hay comprobacion con etiquetado humano.
- Degradacion significativa respecto al base: KL de 0,0987 y 1,8 puntos menos de MMLU, el mayor dano del estudio segun el propio autor.
- La edicion no es exportable como adaptador exacto, lo que limita su reproducibilidad fuera del pipeline del estudio.
- Riesgo de alucinacion: no medido en la informacion disponible; al tratarse de una edicion sobre el base, se hereda el riesgo del modelo original.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero el autor remite a la licencia y politica de uso del modelo base; el uso comercial debe verificar el cumplimiento de ambas.
- Publicar este modelo no implica respaldo de ningun uso concreto; la responsabilidad recae en quien lo despliega.
- El calculo del estudio fue proporcionado por el National Research Platform (NRP Nautilus), que no reviso ni respaldo el trabajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NuevaTechLLC/Qwen3.8-27B-abliterated-v3.2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Version anterior (v2): https://huggingface.co/NuevaTechLLC/Qwen3.8-27B-abliterated-v2-GGUF
- Paper del estudio: https://github.com/Limitlessmatrix/abliteration-study/blob/main/paper/PAPER.md
- Codigo (busqueda, edicion, evaluacion, exportacion de adaptador): https://github.com/Limitlessmatrix/abliteration-study
- Datos del estudio (results.json): https://github.com/Limitlessmatrix/abliteration-study/blob/main/paper/data/results.json

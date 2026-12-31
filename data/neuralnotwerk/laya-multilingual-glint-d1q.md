# NeuralNotwerk/laya-multilingual-Glint-d1q

## Resumen

`laya-multilingual-Glint-d1q` es una conversión cuantizada del modelo `convaiinnovations/laya-multilingual`, un modelo de decisión y clasificación de texto orientado a responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. Lo publica NeuralNotwerk bajo licencia Apache 2.0 y su propósito no es generar texto libre, sino servir como motor de decisión dentro del Glint Decision Server (`gds`), un servidor pequeño que ejecuta estas consultas sobre hardware de matrices enteras de Intel, AMD y NVIDIA, o sobre CPU.

La relevancia de esta ficha radica en la estrategia de cuantización: 96 matrices del codificador y su cabeza (almacenadas como 118 capas lineales enteras) se recodifican en códigos de 8 y 4 bits, tanto enteros como de coma flotante, con calibración GPTQ sobre estadísticas de activación de peticiones reales. El repositorio ocupa 9,0 GB e incluye múltiples variantes (`w8a8`, `int4`, `mxfp4`, `nvfp4`, entre otras) con métricas de degradación frente a float32. El modelo base es multilingüe, aunque el propio repositorio no declara la lista concreta de idiomas. A fecha de creación (28 de diciembre de 2026) registra 0 descargas y 1 like, por lo que es un artefacto de publicación muy reciente y de adopción aún nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `laya-multilingual`; ficha orientada a decisión/clasificación con codificador y cabeza, 118 capas lineales enteras) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8/int4 (`w8a8`, `int4`, `int4-all`), FP8, MXFP4 (`mxfp4`, `mxfp4-ffn`), NVFP4 (`nvfp4`, `nvfp4-ffn`); códigos de 8 y 4 bits calibrados |
| Idiomas soportados | No disponible (el modelo base se describe como multilingüe, sin lista explícita) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`.d1q.safetensors`) y carpeta `release/` con los ficheros originales que lee `gds` |

Tamaño de referencia: la variante `laya-multilingual-w8a8.d1q.safetensors` (8 bits pesos x 8 bits activaciones) ocupa 914 MB. El repositorio completo mide 9,0 GB.

## Arquitectura y entrenamiento

La información disponible describe el artefacto como una conversión del modelo base `convaiinnovations/laya-multilingual` a los formatos `d1q` (entero y coma flotante pequeño) del Glint Decision Server. El proceso transforma 96 matrices del codificador y su cabeza, almacenadas como 118 capas lineales enteras, en códigos de 8 y 4 bits. La cuantización está calibrada: GPTQ resuelve cada código de peso frente a estadísticas de activación obtenidas de peticiones reales, y las escalas de peso proceden de una búsqueda sobre esas mismas estadísticas, de modo que ningún peso se redondea sin más. En los ficheros enteros, el factor de paso de las entradas se calibra por matriz; en los de coma flotante, cada fila toma su paso del valor máximo en tiempo de ejecución y los pesos se resuelven contabilizando el ruido que ello introduce.

Las variantes de 4 bits siguen un criterio explícito: las matrices pasan a 4 bits desde la última capa hacia atrás, sin selección basada en una medición individual de cada matriz de este modelo. Las versiones `int4`, `mxfp4` y `nvfp4` mantienen todas las matrices de atención en 8 bits (int8 o FP8) y asignan a 4 bits el 16 %, 16 % y 27 % del trabajo de multiplicación, respectivamente; las variantes `-ffn` ponen en 4 bits todas las matrices feed-forward (55 % del trabajo). El autor recomienda evitar `int4-all` (cambia 40 de 314 respuestas, 12,7 %) y `nvfp4-ffn` (36 de 314, 11,5 %).

No se dispone de datos sobre el número de tokens, la composición del dataset de entrenamiento del modelo base ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación y decisión tipada: responde preguntas de tipo `noul`, `choice` y `score` sobre un estado, orientadas a tomar decisiones más que a generar texto libre.
- Modelo de decisión: pensado como motor de inferencia para decisiones con salida estructurada y comparable frente a una referencia float32.
- Multilingüe heredado del modelo base, aunque la lista concreta de idiomas no está disponible.
- Ejecución en hardware de matrices enteras de Intel, AMD y NVIDIA, además de CPU, a través del Glint Decision Server.
- Formatos cuantizados seleccionables según el hardware disponible (int8 nativo, FP8, MXFP4, NVFP4), con distintos niveles de trabajo en 4 bits.
- No se documentan capacidades de generación de texto abierta, razonamiento libre, código, matemáticas, visión ni tool calling/function calling en la información proporcionada.

## Casos de uso

- Clasificación de peticiones en pipelines de producción: el modelo responde preguntas `choice` sobre un estado con cuantización int8 y una desviación media de 0,0132 frente a float32, adecuada para enrutado de decisiones en servidores con hardware de matrices enteras.
- Puntuación de estados (`score`) en sistemas de recomendación o priorización: la salida numérica calibrada permite ordenar candidatos con un coste de inferencia reducido (variante `w8a8` de 914 MB).
- Enrutado de conversaciones multilingües: el modelo base es multilingüe, de modo que puede clasificar el estado de una conversación antes de derivar la petición a un modelo generativo mayor.
- Despliegue en CPU de baja latencia: `gds` puede ejecutar estos ficheros sobre CPU, lo que permite servir decisiones en entornos sin GPU dedicada.
- Evaluación comparativa de cuantización: el repositorio incluye múltiples formatos con métricas frente a float32 (por ejemplo, `int4` con 7 de 314 respuestas cambiadas frente a `int4-all` con 40), útil para estudios internos de tolerancia a cuantización en modelos de decisión.
- Inferencia en GPU NVIDIA Blackwell con NVFP4 nativo: aunque el autor advierte de que nunca ha ejecutado NVFP4 en Blackwell, la variante `nvfp4` (27 % del trabajo en 4 bits, 11 de 314 respuestas cambiadas) está disponible para quien quiera probar esa ruta.
- Selección de formato según límites de precisión: equipos con requisitos estrictos pueden usar `w8a8` (0,0132 de distancia media, 2,2 % de respuestas cambiadas) y degradar a 4 bits solo en las matrices feed-forward cuando el hardware lo justifique.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son las mediciones de degradación frente a float32 sobre 314 respuestas (conjunto completo) y 163 respuestas reservadas (held out), ejecutadas en tarjetas Intel Arc Pro con SYCL. Se reportan distancia media / percentil 99 / distancia máxima y respuestas cambiadas. Los límites declarados por el autor para este modelo son 0,018 / 0,08 / 0,28 y 4 % de respuestas cambiadas.

| Formato | Trabajo en 4 bits | Conjunto completo (314) | Held out (163) |
|---|---|---|---|
| `w8a8` | 0 % | 0,0132 / 0,083 / 0,148 · 7 (2,2 %) | 0,0145 / 0,083 / 0,148 · 5 (3,1 %) |
| `int4` | 16 % | 0,0161 / 0,099 / 0,148 · 7 (2,2 %) | 0,0183 / 0,100 / 0,148 · 5 (3,1 %) |
| Intermedio | 27 % | 0,0298 / 0,166 / 0,220 · 14 (4,5 %) | 0,0299 / 0,160 / 0,166 · 7 (4,3 %) |
| `fp8` (base flotante) | 0 % | 0,0297 / 0,184 / 0,270 · 11 (3,5 %) | 0,0327 / 0,196 / 0,200 · 5 (3,1 %) |
| `mxfp4` | 16 % | 0,0299 / 0,172 / 0,297 · 12 (3,8 %) | 0,0328 / 0,201 / 0,202 · 5 (3,1 %) |
| `nvfp4` | 27 % | 0,0342 / 0,183 / 0,270 · 11 (3,5 %) | 0,0377 / 0,183 / 0,213 · 4 (2,5 %) |
| `int4-all` (no recomendado) | 40 de 314 cambiadas (12,7 %) | No disponible | No disponible |
| `nvfp4-ffn` (no recomendado) | 55 % | 0,0768 / 0,356 / 0,575 · 36 (11,5 %) | 0,0798 / 0,326 / 0,452 · 18 (11,0 %) |

El autor describe `mxfp4` y `nvfp4` como equivalentes a `fp8` por respuestas cambiadas, y `int4` como el mayor nivel probado que respeta el límite del 4 % de respuestas cambiadas. Recomienda usar `w8a8` cuando el hardware disponga de int8.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante `w8a8` pesa 914 MB en disco; no se proporcionan cifras de VRAM en ejecución para el resto de formatos. El repositorio completo, con todas las variantes, ocupa 9,0 GB.
- GPU recomendadas: tarjetas con hardware de matrices enteras de Intel, AMD y NVIDIA, según el propio servidor; las mediciones se realizaron en tarjetas Intel Arc Pro con SYCL. Para NVFP4 nativo se requieren GPU NVIDIA Blackwell, aunque el autor indica que nunca ha ejecutado NVFP4 en esa arquitectura.
- Consumer GPU: no se detallan modelos concretos; el tamaño de 914 MB de `w8a8` sugiere que cabe en GPUs consumer con suficiente VRAM, pero no hay cifras publicadas.
- CPU: soportado, ya que `gds` puede ejecutar los ficheros sobre CPU.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`, repo `github.com/NeuralNotwerk/Glint-Decision-Server`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas externas en la información proporcionada. La comparación interna entre variantes de cuantización se detalla en la tabla de la sección de benchmarks.

| Variante | Licencia | Formato | Trabajo en 4 bits | Respuestas cambiadas (held out) |
|---|---|---|---|---|
| `w8a8` | Apache 2.0 | int8 x int8 (safetensors) | 0 % | 5 de 163 (3,1 %) |
| `int4` | Apache 2.0 | int4/int8 (safetensors) | 16 % | 5 de 163 (3,1 %) |
| `mxfp4` | Apache 2.0 | MXFP4/FP8 (safetensors) | 16 % | 5 de 163 (3,1 %) |
| `nvfp4` | Apache 2.0 | NVFP4/FP8 (safetensors) | 27 % | 4 de 163 (2,5 %) |

## Limitaciones y advertencias

- Solo funciona dentro de Glint: el autor indica explícitamente que el modelo "runs only in Glint"; no es un checkpoint estándar de transformers.
- Las variantes `int4-all` (12,7 % de respuestas cambiadas) y `nvfp4-ffn` (11,5 %) no se recomiendan; están incluidas solo para pruebas y comparación.
- El orden de paso a 4 bits (desde la última capa hacia atrás) no se eligió midiendo cada matriz de este modelo, por lo que la asignación de bits no es óptima por matriz.
- Las métricas cuentan con muestras pequeñas (314 y 163 respuestas); el autor advierte de que la diferencia de unas pocas respuestas demuestra poco y que el conjunto held out participó en la selección del porcentaje de trabajo en 4 bits, por lo que no es una validación completamente independiente.
- NVFP4 nunca se ha ejecutado en NVIDIA Blackwell por el autor; las cifras provienen de hardware que ensancha el formato antes de multiplicar.
- Riesgo de alucinación en el modelo base: no evaluado ni documentado en la información disponible.
- Sesgos: no se documentan sesgos conocidos ni evaluación por subgrupos.
- Idiomas: aunque el modelo base es multilingüe, la lista concreta de idiomas soportados no está disponible, lo que impide garantizar cobertura lingüística.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones habituales de atribución y aviso de cambios; conviene conservar la nota de que los ficheros son modificados respecto al original.
- Contexto y parámetros: no disponibles, por lo que no se pueden planificar límites de ventana ni estimar costes exactos de inferencia.
- Adopción mínima: 0 descargas y 1 like en el momento de la consulta; el artefacto no está validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/laya-multilingual-Glint-d1q
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Perfil del autor: https://huggingface.co/NeuralNotwerk

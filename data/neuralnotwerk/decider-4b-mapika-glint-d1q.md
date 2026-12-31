# NeuralNotwerk/decider-4b-mapika-Glint-d1q

## Resumen

`decider-4b-mapika-Glint-d1q` es una conversión cuantizada del modelo `Mapika/decider-4b` (versión 4b-v2.1) publicada por NeuralNotwerk el 28 de diciembre de 2026. No es un modelo generativo de propósito general, sino un modelo de decisión entrenado para responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado, con pipeline `text-classification`. La conversión reencodifica 200 matrices del tronco (almacenadas como 208 capas lineales enteras) a códigos de 8 y 4 bits, en formato entero o de coma flotante reducida, mediante el formato propietario `d1q` del servidor Glint Decision Server (`gds`).

La relevancia de esta publicación es de infraestructura más que de investigación: el autor documenta, formato por formato, el tamaño del fichero, la deriva de respuestas frente al modelo en float32 (medida sobre 251 peticiones) y el soporte real de hardware en CPU, SYCL (Intel), HIP (AMD), CUDA (NVIDIA), Vulkan y, con reservas, NPU Rockchip RK3588. Buena parte de los ficheros queda fuera de los límites de tolerancia declarados por el propio autor, y dos formatos no se han probado en el hardware al que van dirigidos.

Conviene subrayar dos restricciones: estos pesos solo se ejecutan en Glint Decision Server, y la conversión es **solo de texto**, ya que se ha excluido la torre de visión del modelo original. El repositorio ocupa 46,5 GB en total, aunque cada fichero individual de pesos ronda entre 3 y 4,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas GDN (gated delta net) y atención; 200 matrices en el tronco (208 lineales enteras), capas 0-31 |
| Parametros totales | No disponible de forma explicita; el nombre del modelo indica 4b y los ficheros int8 pesan 4,85 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 x int8 (w8a8, w8a8e), int4 x int8 (w4a8), int4 x int4 mixto con secciones críticas en int8 (int4), int4 x int4 completo (int4-all), fp8, y formatos de coma flotante reducida con paso por fila. Calibrados con GPTQ |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `d1q.safetensors` (formato propietario de Glint Decision Server), mas `tokenizer.json`, `config.json` y `decider_config.json` en `release/` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de capas GDN (gates delta network) intercaladas con capas de atención: las secciones `gdn_in` y `gdn_out` aparecen en las capas 0-30 y las capas de atención en las posiciones 3, 7, 11, 15, 19, 23, 27 y 31, lo que sugiere un patrón de atención cada cuatro capas sobre un tronco recurrente. El tronco consta de 32 capas (L0-L31) y 208 matrices lineales, con proyecciones de entrada y salida del feed-forward y de la atención.

La cuantización se realizó con GPTQ: cada código de peso se resolvió frente a estadísticas de activación de peticiones reales y las escalas de peso salen de una búsqueda sobre esas mismas estadísticas, de modo que, según el autor, ningún peso se redondeó simplemente. Los ficheros enteros aplican un factor de paso calibrado por matriz en las entradas; los ficheros de coma flotante derivan el paso por fila de su valor máximo en tiempo de ejecución y resuelven los pesos contando con el ruido que ello introduce. Existen dos variantes int8: la estándar y una procedente de un modelo ecualizado (`w8a8e`). No hay información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si se emplearon RLHF o DPO. La variante `int4` usa int4 x int4 en el 19 % del trabajo de multiplicación (salida del feed-forward en L21-L30, entrada en L22-L30) y mantiene int8 x int8 en el 81 % restante.

## Capacidades

- Clasificación de texto con esquema de decisión: responde preguntas tipadas `noul`, `choice` y `score` sobre un estado dado, según la definición del servidor Glint.
- Modelo de decisión calibrado: cada fichero publica la tasa de cambio de respuesta frente al modelo en float32, lo que permite elegir formato conociendo la deriva esperada.
- Ejecución según el backend: multiplicación nativa de int8 en CPU, SYCL, HIP, CUDA (hasta Ada) y Vulkan; int4 nativo solo en algunos backends.
- Nota sobre multimodalidad: la torre de visión del modelo original se ha excluido, por lo que esta conversión **no** soporta visión.
- No hay información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Inferencia en CPU sobre el fichero `w8a8`: ejecución nativa de 8 bits a unos 70 tokens/s con 4 respuestas modificadas de 251 (2,0 %), adecuada para servidores sin GPU que necesiten clasificar estados en continuo.
- Despliegue en GPU AMD con HIP: el fichero `w8a8` da 7.097 tokens/s con una sola respuesta cambiada de 251, el resultado más fiel de todo el repositorio; válido para clasificación de alto volumen en nodos ROCm.
- Despliegue en GPU NVIDIA con CUDA hasta Ada: el `w8a8` alcanza 8.670 tokens/s con 3 cambios de 251, el mayor rendimiento medido; útil para pipelines que ya dispongan de CUDA y no requieran Blackwell.
- Despliegue en GPU Intel con SYCL: 4.984 tokens/s con 3 cambios de 251 en `w8a8`, o 4.972 tokens/s con 5 cambios en la variante ecualizada `w8a8e`, cuyo error medio y percentil 99 son menores (0,0072 y 0,055 frente a 0,0103 y 0,094).
- Orquestación con Vulkan en equipos heterogéneos: las variantes `w8a8` y `w8a8e` corren de forma nativa en Vulkan Intel (2.734 y 2.727 tokens/s), AMD (2.783 y 2.772 tokens/s) y NVIDIA (3.008 y 3.007 tokens/s), con 2 a 5 respuestas cambiadas de 251.
- Reducción de huella con `int4`: 4,52 GB con int8 en las secciones críticas y solo 2 respuestas cambiadas de 251, la segunda mejor fidelidad del repositorio, útil cuando el margen de memoria o de ancho de banda manda.
- Evaluación comparativa de formatos: los datos por fichero (deriva media, percentil 99, máximo y recuento de respuestas cambiadas) sirven para construir una matriz de decisión precisión/rendimiento antes de fijar un formato en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los únicos datos medidos son de fidelidad frente al float32 y de rendimiento del servidor Glint, sobre 251 peticiones de prueba:

| Fichero | Cuantizacion | Tamano | Deriva media / p99 / max | Respuestas cambiadas de 251 |
|---|---|---|---|---|
| `w8a8` | int8 x int8 | 4,85 GB | 0,0103 / 0,094 / 0,124 | 5 (2,0 %) |
| `w8a8e` | int8 x int8 igualado | 4,86 GB | 0,0072 / 0,055 / 0,084 | 5 (2,0 %) |
| `w4a8` | int4 x int8 | 3,07 GB | 0,0324 / 0,203 / 0,313 | 15 (6,0 %) |
| `int4` | int4 x int4 mixto + int8 | 4,52 GB | 0,0104 / 0,053 / 0,081 | 2 (0,8 %) |
| `int4-all` | int4 x int4 completo | 3,07 GB | 0,1047 / 0,603 / 0,728 | 40 (15,9 %) |

| Fichero | CPU | SYCL | HIP | CUDA (hasta Ada) | Vulkan Intel | Vulkan AMD | Vulkan NVIDIA |
|---|---|---|---|---|---|---|---|
| `w8a8` | 70 t/s | 4.984 t/s | 7.097 t/s | 8.670 t/s | 2.734 t/s | 2.783 t/s | 3.008 t/s |
| `w8a8e` | 71 t/s | 4.972 t/s | 7.061 t/s | 8.666 t/s | 2.727 t/s | 2.772 t/s | 3.007 t/s |
| `w4a8` | no evaluado | nativo, 15 cambios | sin probar | sin probar | sin probar | sin probar | sin probar |
| `int4` | no evaluado | nativo, 2 cambios | sin probar | sin probar | sin probar | sin probar | sin probar |

Todo el bloque de formatos queda marcado por el autor como «fuera de nuestros límites» de tolerancia.

## Requisitos de hardware

- VRAM mínima: entre 3,07 GB (`w4a8` e `int4-all`) y 4,86 GB (`w8a8e`) solo de pesos; hay que añadir los buffers de activación, no cuantificados en la documentación.
- Cabe en GPU de consumo: cualquier tarjeta con 6-8 GB o más puede alojar los ficheros de menos de 5 GB; los resultados publicados con CUDA se obtuvieron en arquitecturas hasta Ada (por ejemplo, RTX 40).
- GPU de datacenter probadas o mencionadas: no hay resultados para A100 ni H100 en la información disponible; se indica soporte nativo en CUDA hasta Ada y en Blackwell para NVFP4, aunque el autor declara no haberlo ejecutado nunca en Blackwell.
- Aceleradores calificados en SYCL (Intel), HIP (AMD) y Vulkan (Intel, AMD, NVIDIA); Metal en Apple sin probar (aritmética de shader); NPU Rockchip RK3588 sin probar, con int4 nativo como opción más lenta.
- CPU: viable para baja carga (70-71 tokens/s con int8); los formatos int4 se ensanchan a int8 en CPU y no se han evaluado.
- Opciones de despliegue: únicamente Glint Decision Server (`gds`); no hay soporte anunciado en vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `d1q`.
- Rendimiento observado: de 70 tokens/s en CPU a 8.670 tokens/s en CUDA (w8a8), pasando por 2.700-3.000 tokens/s en Vulkan y 4.972-4.984 tokens/s en SYCL. No se han publicado cifras de p50 de latencia.

## Comparativa con modelos similares

| Modelo | Relacion | Notas |
|---|---|---|
| `Mapika/decider-4b` (v4b-v2.1) | Modelo base en float32, referencia de fidelidad | Incluye la torre de visión en `vision/`; esta conversión es solo de texto |
| `decider-4b-mapika-int4` | Mismo repositorio, cuantización intermedia | Mejor fidelidad (2 cambios de 251) a cambio de un tamaño de 4,52 GB frente a 3,07 GB de `w4a8` |
| `decider-4b-mapika-int4-all` | Mismo repositorio, cuantización agresiva | Peor fidelidad (40 cambios de 251), desaconsejado por el autor |

No hay disponible información sobre modelos comparables de otro autor ni datos de benchmarks que permitan situar `decider-4b` frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio está pensado exclusivamente para Glint Decision Server: los pesos en `d1q.safetensors` no son cargables directamente por otros runtimes estándar.
- La conversión es solo de texto; quien necesite capacidad de visión debe usar el modelo base `Mapika/decider-4b`.
- Todos los formatos, incluidos los dos int8, quedan declarados como «fuera de nuestros límites» de tolerancia de deriva por el propio autor; los dos int8 son los más fieles en percentil 99, pero ninguno cumple el criterio de aceptación.
- `int4-all` está explícitamente desaconsejado: 40 de 251 respuestas cambiadas (15,9 %) y deriva máxima de 0,728.
- Parte de las combinaciones formato/hardware no se ha probado: int4 en HIP, CUDA (Ada y Blackwell), Vulkan y Metal; NVFP4 en Blackwell; Metal en Apple; NPU RK3588. El soporte Vulkan de formatos int4 depende de que algún driver lo ofrezca, y el autor indica que ninguno lo hace.
- En CPU, los formatos int4 e int4-all no se han evaluado, y en `int4-all` la variante CPU se ensancha a int8.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no hay evidencia de cobertura multilingüe ni del comportamiento fuera del dominio de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, con las obligaciones habituales de atribución y aviso de cambios; conviene verificar los términos del servidor Glint Decision Server, alojado en GitHub, para el despliegue.
- El método `d1q` es propietario y no tiene especificación pública en la información consultada, lo que supone dependencia de un único proveedor de runtime.
- No se han publicado resultados de benchmarks non-servidor, de modo que no es posible comparar la calidad del modelo base con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralNotwerk/decider-4b-mapika-Glint-d1q
- Modelo base: https://huggingface.co/Mapika/decider-4b
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- No se han encontrado papers, blogs, demos ni otros repositorios en la información disponible.

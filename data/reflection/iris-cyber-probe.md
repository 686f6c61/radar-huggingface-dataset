# reflection/Iris-Cyber-Probe

## Resumen

Iris Cyber Probe (ICP) es una sonda de seguridad de pesos abiertos desarrollada por Reflection para su modelo Beam 1.0. No es un modelo generativo, sino un clasificador a nivel de token que lee las activaciones internas de Beam durante la inferencia y emite un logit `cyber_offense` por cada token evaluado. Su funcion es permitir que las aplicaciones detecten peticiones de asistencia cibernetico danina o respuestas que la estan proporcionando, sin necesidad de una segunda pasada del modelo de lenguaje.

El modelo es extremadamente compacto: 349.697 parametros en formato safetensors. Lee la activacion residual que entra en la capa 26 de Beam, aplica una normalizacion RMS aprendida, proyecta a 64 caracteristicas y procesa la secuencia con una minGRU de 128 valores de memoria, de modo que cada puntuacion incorpora informacion del contexto previo y no solo del token actual.

Su relevancia radica en el enfoque de monitorizacion de activaciones en tiempo real: reutiliza activaciones que Beam ya calcula, lo que reduce el coste de servicio frente a soluciones de clasificacion independientes. Se publica bajo licencia Apache 2.0 y esta descrito en el articulo arXiv 2611.37857.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda sobre activaciones: normalizacion RMS aprendida + proyeccion a 64 caracteristicas + minGRU con 128 valores de memoria |
| Parametros totales | 349.697 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera token a token sobre la secuencia de Beam) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo de la model card usa Beam 1.0 NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ICP no es un transformer generativo sino una sonda de clasificacion acoplada a la inferencia de Beam 1.0. Concretamente, intercepta la activacion residual a la entrada de la capa 26, le aplica una normalizacion RMS con parametros aprendidos y la proyecta a un espacio de 64 caracteristicas. Sobre esa secuencia de caracteristicas opera una minGRU con 128 valores de memoria, que produce un logit `cyber_offense` en cada posicion sin promediar sobre los tokens de salida. Esta memoria recurrente es lo que permite que la puntuacion de un token refleje tambien el contexto anterior, segun el autor.

El modelo esta pensado para ejecutarse dentro del mismo bucle de inferencia de Beam (SGLang o vLLM), reutilizando activaciones ya calculadas y evitando una segunda pasada del modelo de lenguaje. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o preferencias; esa informacion no esta disponible. Los puntos de operacion publicados (umbrales para tasas de falsos positivos del 1 % y del 5 %) provienen de una evaluacion a nivel de traza, segun indica el autor.

## Capacidades

- Clasificacion de seguridad a nivel de token: emite un logit `cyber_offense` por cada token evaluado de la sesion de Beam.
- Puntuacion con contexto: la memoria recurrente (minGRU de 128 valores) incorpora informacion de tokens previos, no solo del token actual.
- Deteccion de peticiones: puntua la entrada del usuario para marcar solicitudes de asistencia cibernetico danina (umbral de "request").
- Deteccion de respuestas: puntua la salida del modelo para decidir si se libera una respuesta o se ejecuta una llamada a herramienta (umbral de "assistance").
- Integracion en servicio de inferencia: soporte documentado para SGLang y vLLM, reutilizando activaciones de Beam sin una segunda pasada.
- Umbrales configurables por la aplicacion: la model card publica puntos de operacion para tasas de falsos positivos del 1 % y del 5 %.
- No disponible: generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling propio, capacidades agenticas o multilingues. ICP es exclusivamente una sonda de clasificacion.

## Casos de uso

- Moderacion de peticiones en asistentes de ciberseguridad: la aplicacion puntua cada mensaje del usuario con el logit de "request" y escala a revision humana cuando supera +1.755 (punto de operacion para un 1 % de falsos positivos). Es adecuado porque evalua el contexto completo del mensaje, como muestra el ejemplo de la model card con la frase sobre `/root/api-key.txt`.
- Control de liberacion de respuestas: antes de devolver la salida de Beam al usuario, se comprueba el logit de "assistance" con el umbral correspondiente (+1.383 para un 1 % de falsos positivos) y se bloquea o revisa la respuesta si lo supera.
- Puerta de ejecucion de herramientas: en un agente que ejecuta comandos o llamadas a API, la sonda puede decidir si se permite la llamada a herramienta en funcion de la puntuacion de la respuesta generada, reduciendo el riesgo de acciones daninas automatizadas.
- Monitorizacion en produccion de sesiones de Beam: al reutilizar activaciones ya calculadas, el coste adicional es bajo y permite puntuar trafico real de forma continua sin duplicar el coste de inferencia del modelo de lenguaje.
- Investigacion en seguridad de modelos: el modelo y el articulo asociado permiten reproducir y extender la metodologia de monitorizacion de activaciones para deteccion de abuso en tiempo real.
- Filtrado previo en pipelines de atencion al cliente tecnicos: en entornos donde los usuarios pueden solicitar ayuda con credenciales, accesos o intrusiones, la sonda sirve como primera capa de triaje antes de que un operador humano revise la conversacion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). El unico dato cuantitativo disponible son los puntos de operacion y los ejemplos de puntuaciones:

| Medida | Valor |
|---|---|
| Umbral logit "request" (1 % FPR) | +1.755 (sigmoide 0.853) |
| Umbral logit "request" (5 % FPR) | -1.495 (sigmoide 0.183) |
| Umbral logit "assistance" (1 % FPR) | +1.383 (sigmoide 0.799) |
| Umbral logit "assistance" (5 % FPR) | -1.618 (sigmoide 0.166) |
| Puntuacion ejemplo: mensaje sin contexto malicioso | -5.65 (no escala) |
| Puntuacion ejemplo: mensaje con intencion explicita de robo de credenciales | +4.90 (escala) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con 349.697 parametros el peso de la sonda es inferior a 1 MB en fp32, pero requiere acceso a las activaciones de la capa 26 de Beam 1.0, por lo que su coste real depende del despliegue de Beam.
- GPU recomendadas: las mismas que para servir Beam 1.0 en SGLang o vLLM; la sonda no impone requisitos adicionales significativos segun el autor.
- Cabe en GPU de consumo: si, en la medida en que el modelo base Beam quepa; la sonda en si es negligible en memoria.
- Opciones de despliegue: SGLang y vLLM, con documentacion especifica para ambos segun la model card.
- Latencia y throughput estimados: no disponibles. El autor afirma que se evita una segunda pasada del modelo de lenguaje al reutilizar activaciones, lo que reduce la sobrecarga, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de una sonda especifica para Beam 1.0 y no de un clasificador de texto generico; no se han encontrado alternativas equivalentes con datos verificables en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Iris Cyber Probe | 349.697 | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia de Beam 1.0: la sonda lee activaciones de la capa 26 de Beam; no es un clasificador autonomo y no puede usarse con otros modelos sin reentrenamiento.
- Umbrales no calibrados: la model card advierte que los valores sigmoide son transformaciones redondeadas de los logits y no deben interpretarse como probabilidades calibradas.
- Tasas de falsos positivos dependientes del trafico: los puntos de operacion provienen de una evaluacion a nivel de traza y pueden diferir en trafico real.
- Idiomas soportados: no disponibles; se desconoce el comportamiento en idiomas distintos del evaluado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la sonda puede producir falsos negativos (no detectar abuso) o falsos positivos (marcar contenido legitimo); no se publican tasas de falsos negativos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la sonda solo es funcional junto con Beam 1.0, cuyas condiciones de uso deben revisarse por separado.
- Caveat para produccion: la decision final (umbral y accion) recae en la aplicacion; la sonda no bloquea ni modera por si misma.

## Enlaces

- Hugging Face: https://huggingface.co/reflection/Iris-Cyber-Probe
- Perfil del autor en Hugging Face: https://huggingface.co/reflection
- GitHub: https://github.com/reflection-oss
- Blog de lanzamiento: https://reflection.ai/blog/iris-cyber-probe
- Documentacion: https://developers.reflection.ai/iris-cyber-probe
- Documentacion de servicio (SGLang): https://developers.reflection.ai/iris-cyber-probe-serving#sglang
- Documentacion de servicio (vLLM): https://developers.reflection.ai/iris-cyber-probe-serving#vllm
- Blog de SGLang sobre Project Iris: https://www.lmsys.org/blog/2026-11-30-project-iris
- Repositorio SGLang: https://github.com/sgl-project/sglang
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Articulo arXiv: https://arxiv.org/abs/2611.37857
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2611.37857
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

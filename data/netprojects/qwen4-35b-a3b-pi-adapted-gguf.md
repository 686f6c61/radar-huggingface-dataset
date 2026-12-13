# netprojects/Qwen4-35B-A3B-pi-adapted-GGUF

## Resumen

Qwen4-35B-A3B-pi-adapted-GGUF es una compilacion en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mixture of experts (MoE) desarrollado por Alibaba Qwen, al que se le ha fusionado el adaptador "all-effort Pi" de Harness Hub. La publicacion corre a cargo del usuario netprojects, que distribuye los pesos cuantizados para su uso con llama.cpp y despliegue en Apple Silicon, entre otras plataformas. El modelo base declara 56.376.690.560 parametros totales en safetensors, aunque la nomenclatura comercial lo etiqueta como 35B-A3B, lo que sugiere aproximadamente 35.000 millones de parametros activos por token y una arquitectura con expertos dispersos.

El interes de esta ficha es doble: por un lado documenta una variante comunitaria de un modelo Qwen4 con un adaptador de terceros ya fusionado en BF16 antes de la cuantizacion, lo que elimina la necesidad de cargar un LoRA separado; por otro, ofrece builds GGUF desde Q2_K hasta Q8_0 con tamanos que van de 24,99 GB a 59,99 GB, pensados para ejecucion local. La model card advierte explicitamente de que solo se han realizado pruebas de humo (smoke tests) de texto y de una llamada a herramienta estructurada, sin benchmarks publicados ni validacion de vision, inferencia MTP o el cliente Pi.

La relevancia actual reside en la posibilidad de ejecutar un modelo de gran tamano con pesos cuantizados y soporte de tool calling en hardware de consumo o en estaciones Apple Silicon, aunque con las cautelas propias de una publicacion no oficial y sin datos de rendimiento verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (dato real en safetensors del modelo base) |
| Parametros activos | Aproximadamente 35.000 millones segun la nomenclatura comercial "35B-A3B"; no confirmado en la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto unicamente); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B mas alla de su naturaleza MoE y de la presencia de tensores NextN, mencionados en la model card como "updated NextN tensors" e indicativos de decodificacion especulativa con cabezas de prediccion multiple de tokens (MTP). El proceso de esta publicacion consiste en fusionar el adaptador "all-effort Pi" de Harness Hub sobre los pesos actualizados de Qwen4 con MTP, aplicando la fusion de las 40 proyecciones de atencion en BF16 antes de cuantizar. No se requiere cargar un LoRA por separado.

La model card no aporta datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales mas alla de la mencionada decodificacion especulativa MTP, que segun el autor no fue probada en esta release. Los builds GGUF incluyen ademas una tabla de n-gramas cuantizada, presumiblemente asociada al mecanismo de especulacion.

## Capacidades

- Generacion de texto conversacional en formato GGUF, con pipeline de text-generation.
- Soporte de tool calling estructurado: la model card confirma una prueba de humo de llamada a herramienta con continuacion del resultado.
- Compatibilidad con el modo `--jinja` de llama-server, lo que habilita plantillas de chat y formateo de herramientas.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Vision: la model card indica que no fue probada; el build es solo texto.
- Inferencia MTP y cliente Pi: no probados en esta release.
- Modo thinking: no se menciona en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama-server en una estacion de trabajo o Mac con Apple Silicon y gestionar dialogos multi-turno mediante la plantilla Jinja, sin depender de servicios en la nube.
- Automatizacion con tool calling: gracias al soporte confirmado de llamadas a herramientas estructuradas y continuacion de resultados, puede integrarse en flujos que consulten APIs, bases de datos o sistemas internos y devuelvan respuestas encadenadas.
- Prototipado de agentes en local: con los builds Q4_K_M (36,08 GB) o Q5_K_M (41,02 GB) se puede montar un entorno de pruebas de agentes multi-paso en hardware con suficiente memoria unificada o VRAM.
- Evaluacion de adaptadores comunitarios: util para investigadores que quieran comparar el efecto del adaptador Pi de Harness Hub frente al modelo Qwen4 original, ya que la fusion esta hecha y no requiere gestion de LoRA.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse localmente con licencia Apache 2.0, permite procesar datos sensibles sin salir del perimetro de la organizacion.
- Despliegue en Apple Silicon: la etiqueta apple-silicon y la disponibilidad de cuantizaciones Q2_K y Q3_K_M (24,99 GB y 28,93 GB) facilitan su ejecucion en equipos con memoria unificada de 32 GB o superior.
- Educacion y experimentacion: los builds de menor cuantizacion permiten estudiar el comportamiento de un MoE de gran tamano en laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Smoke tests only; no benchmarks or claims of improved Pi performance".

## Requisitos de hardware

- VRAM o memoria unificada estimada segun el build: Q2_K 24,99 GB, Q3_K_M 28,93 GB, Q4_K_M 36,08 GB, Q5_K_M 41,02 GB, Q6_K 51,31 GB, Q8_0 59,99 GB. Hay que anadir overhead de contexto y de la tabla de n-gramas.
- GPU recomendadas: no especificadas por el autor. Por tamano, los builds Q4_K_M y superiores requieren GPUs con 48 GB o mas (A6000, A100 80 GB, H100) o memoria unificada de Apple Silicon de gama alta.
- GPU de consumo: los builds Q2_K y Q3_K_M podrian caber en configuraciones con 32 GB de memoria unificada en Apple Silicon; en GPUs dedicadas de consumo (RTX 4090 con 24 GB) no caben completos y requeririan offload a CPU.
- Opciones de despliegue: llama.cpp con `llama-server -m <file.gguf> --lazy-mode on --jinja`, usando un build compatible con Qwen4. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-GGUF (esta ficha) | 56.376.690.560 | No disponible | Apache 2.0 | GGUF | Adaptador Pi fusionado, solo texto, smoke tests |
| Qwen4-35B-A3B (modelo base) | 56.376.690.560 | No disponible | No disponible en la informacion | Safetensors | Pesos originales con MTP actualizado |
| Adaptador Pi xhigh preview | No disponible | No disponible | No disponible | No disponible | Variante alternativa mencionada por el autor, no es esta release |
| Adaptador Pi AtomicChat | No disponible | No disponible | No disponible | No disponible | Variante alternativa mencionada por el autor, no es esta release |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Publicacion no oficial: se trata de una cuantizacion comunitaria de un adaptador de terceros, no de una release oficial de Qwen.
- Sin benchmarks: el autor solo ha realizado pruebas de humo de texto y de una llamada a herramienta; no hay evidencia de mejora de rendimiento frente al modelo base.
- Vision, inferencia MTP y cliente Pi no probados: no deben asumirse funcionales en produccion.
- Solo texto: el build GGUF no incluye capacidades multimodales.
- Idiomas no documentados: se desconoce el soporte multilingue real.
- Contexto no documentado: no se puede planificar el uso con ventanas largas sin verificacion previa.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados en la informacion disponible.
- Requisitos de memoria elevados: incluso el build mas pequeno (Q2_K) ocupa 24,99 GB, lo que excluye la mayoria de GPUs de consumo.
- Compatibilidad: requiere un build de llama.cpp compatible con Qwen4; otros runtimes no estan validados.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador de terceros y el modelo base deberian verificarse por separado antes de un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Modelo base (adaptador): https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted/tree/fc5d7b652f820183ebbefd03e344e5bfc17a3d53
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md

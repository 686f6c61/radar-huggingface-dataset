# NoMusic/LSLM-1-L

## Resumen

LSLM 1-L (L = language) es un modelo de lenguaje de 253 millones de parametros entrenado desde cero por NoMusic, un desarrollador individual, para probar una hipotesis concreta: si un modelo entrenado mayoritariamente con lenguaje ordinario y con la tecnica de "menos por menos" (seguir el pasaje aunque contradiga el mundo real) puede aprender a leer y razonar sin memorizar hechos. El resultado documentado por el autor es negativo: la puntuacion en tareas de lectura con knowledge packs y tool calling cae respecto a la version anterior, LSLM 1, mientras aumenta la dependencia de conocimiento memorizado en los pesos.

La ficha es relevante como registro de un resultado negativo en el diseno de modelos pequenos orientados a RAG y tool calling: la model card detalla el pipeline de entrenamiento (unos 10.100 millones de tokens en total: 7.920 millones en pre-entrenamiento con secuencia 1024, 200 millones de extension de contexto con YaRN de 1024 a 8192 y 2.000 millones de continuacion con secuencia 8192), el entorno de evaluacion (369 preguntas, decodificacion greedy, cuantizacion Q8_0) y las cifras obtenidas frente a la version previa y a modelos LFM.

Arquitectura: no disponible en la informacion proporcionada. El modelo se publica con licencia Apache 2.0, pesos en bf16 y QQ8_0, y esta pensado para experimentacion en lectura de pasajes, knowledge packs, ausencia de informacion y llamadas a herramienta de busqueda (`search_knowledge`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de 253M parametros segun los metadatos del Hub; la model card no detalla capas, dimensiones ni atencion) |
| Parametros totales | 253.010.944 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 8192 (extension con YaRN de 1024 a 8192, factor 8, orig-max 1024, mscale 1.208); entrenamiento inicial con seq 1024 |
| Tipos de cuantizacion | Q8_0 (GGUF); bf16 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, ~506 MB) y GGUF (Q8_0, ~270 MB) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del transformer. El proceso de entrenamiento consta de tres fases documentadas: pre-entrenamiento con 7.920 millones de tokens (6.400 millones de FineWeb-Edu, un 81% del total; 1.490 millones de datos sinteticos de lectura y herramientas; 22 millones de chat; 3,4 millones de contradicciones) con longitud de secuencia 1024; extension de contexto con YaRN de 1024 a 8192 (factor 8, mscale 1.208) con 200 millones de tokens; y continuacion con 2.000 millones de tokens con secuencia 8192, mezclando lenguaje y herramientas en proporcion 50/50. En total, unos 10.100 millones de tokens, aproximadamente 40 tokens por parametro, entrenados en 8 GPU RTX 5070 Ti.

La innovacion planteada es la tecnica de "menos por menos": el modelo debe seguir un pasaje aunque contradiga el mundo real, de forma que no se apoye en hechos memorizados. Las cifras publicadas indican que la hipotesis no se sostiene: el 81% de FineWeb elevó la puntuacion en modo cerrado (sin packs ni herramientas) del 0% al 13%, mientras la puntuacion de lectura de pasajes contradichos (`edited`) cayo del 90% al 50%. Ademas, el 51,6% de los documentos sinteticos superan los 1024 tokens (mediana 1036), por lo que mas de la mitad de los ejemplos de lectura se truncaron antes del final. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Lectura de pasajes y razonamiento sobre knowledge packs externos (RAG), con decision propia de usar o no la herramienta `search_knowledge`.
- Tool calling y llamadas a funcion para busqueda de conocimiento.
- Deteccion de informacion ausente (set `absent`: 73%) y de conflictos entre pasajes (set `conflict`: 0%).
- Razonamiento basico (set `reason`: 52%) e inferencia (set `infer`: 2%).
- Matematicas basicas (set `maths`: 10%).
- Capacidad multilingue: solo ingles.
- Modo de pensamiento o vision/audio: no disponible.

## Casos de uso

- Evaluacion y reproduccion de resultados de investigacion sobre RAG: el modelo permite replicar el entorno de 369 preguntas con conocimiento externo y la herramienta `search_knowledge`, y comparar los resultados publicados (43% env, 52% reason) frente a otros modelos pequenos.
- Estudio de "sabiduria vs. memoria" en modelos pequenos: sirve para analizar como el porcentaje de datos web afecta al conocimiento memorizado en los pesos (incremento de la puntuacion en modo cerrado de 0% a 13%).
- Generacion de respuestas sobre pasajes cuando la tarea exige seguir el contexto y no el conocimiento previo: util para experimentar con pasajes contradictorios (`edited`, 50%) y con deteccion de informacion ausente (`absent`, 73%).
- Prototipado de pipelines de tool calling en entornos de baja VRAM: con Q8_0 (~270 MB) cabe en cualquier GPU consumer y en CPU via llama.cpp, lo que lo hace adecuado para pruebas de integracion de llamadas a herramienta.
- Evaluacion de estrategias de extension de contexto: el caso YaRN 1024 a 8192 con continuacion de 2.000 millones de tokens documentado en la model card sirve como referencia para experimentos de ajuste de ventana.
- Base de comparacion en ablaciones de composicion de datos: su contraste con LSLM 1 (90% de datos sinteticos de lectura) permite medir el efecto de la proporcion de datos sinteticos frente a lenguaje web en modelos de menos de 300 millones de parametros.

## Benchmarks y rendimiento

Evaluacion publicada por el autor: entorno env = knowledge packs + herramienta `search_knowledge`, 369 preguntas por modelo, decodificacion greedy, cuantizacion Q8_0.

| Modelo | env | closed | edited | absent | reason | maths | tok/s |
|---|---|---|---|---|---|---|---|
| LSLM 1-L (este) | 43% | 13% | 50% | 73% | 52% | 10% | 815 |
| LSLM 1 | 57% | 0% | 90% | 87% | 56% | 0% | 803 |
| LFM3-1.7B | 89% | 44% | 98% | 100% | 73% | 60% | 226 |
| LFM2.5-1.2B | 38% | 39% | 48% | 50% | 56% | 0% | 473 |
| LFM2.5-230M | 29% | 33% | 35% | 57% | 35% | 40% | 956 |

Resultados por conjunto en modo env para LSLM 1-L: popular 68%, facts 64%, edited 50%, absent 73%, maths 10%, conflict 0%, reason 52%, infer 2%. `closed` = el modelo sin packs ni herramientas; `edited` = el pack contradice el mundo real.

## Requisitos de hardware

- VRAM estimada: ~270 MB para Q8_0 y ~506 MB para bf16 de pesos en solitario; hay que anadir el espacio de contexto y los tensores de cruce hasta 8192 tokens, por lo que la inferencia completa en secuencia larga supera con holgura el tamano de los pesos.
- GPU recomendadas: no disponible de forma explicita; el entrenamiento se realizo en 8 RTX 5070 Ti (RTX 5070 Ti).
- Cabe en GPU consumer de forma holgada: cualquier tarjeta con 2 GB o mas de VRAM puede cargar la cuantizacion Q8_0; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: disponible GGUF (compatible con llama.cpp y Ollama); el repo incluye safetensors en bf16 para frameworks que los soporten. vLLM y TGI: no disponible.
- Latencia y throughput medidos: 815 tokens por segundo en el entorno de evaluacion del autor (Q8_0, greedy); frente a 803 de LSLM 1, 226 de LFM3-1.7B, 473 de LFM2.5-1.2B y 956 de LFM2.5-230M. El hardware exacto de medida no se detalla en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | env | edited | closed | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| LSLM 1-L | 253M | 8192 | 43% | 50% | 13% | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| LSLM 1 | no disponible | 2048 (seq de entrenamiento) | 57% | 90% | 0% | no disponible | Hugging Face (NoMusic/LSLM-1) |
| LFM2.5-230M | 230M | no disponible | 29% | 35% | 33% | no disponible | no disponible |
| LFM2.5-1.2B | 1.2B | no disponible | 38% | 48% | 39% | no disponible | no disponible |
| LFM3-1.7B | 1.7B | no disponible | 89% | 98% | 44% | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor califica el resultado como negativo: la hipotesis de entrenamiento con "menos por menos" no funciono y el modelo se publica solo como registro. La puntuacion env (43%) es inferior a la de su predecesor LSLM 1 (57%).
- Riesgo de alucinacion y de mezcla con conocimiento memorizado: el 13% en modo cerrado refleja hechos aprendidos de FineWeb-Edu que el diseno pretendia evitar.
- Rendimiento muy bajo en conflictos (0%) e inferencia (2%), y solo 10% en matematicas, lo que limita su uso en tareas que requieran detectar contradicciones o encadenar inferencias.
- Solo soporta ingles; cualquier uso en otro idioma queda fuera de lo evaluado.
- El truncamiento del 51,6% de los documentos sinteticos por la secuencia de 1024 durante el pre-entrenamiento supone una limitacion estructural reconocida por el autor.
- La licencia Apache 2.0 permite uso comercial, pero las metricas publicadas no acreditan calidad suficiente para produccion.
- El repositorio incluye datos y registros de entrenamiento (`tokens/lslm_0_web_train.bin` con 1.140 millones de tokens de busqueda web) cuyo contenido y procedencia solo pueden verificarse a traves de la documentacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoMusic/LSLM-1-L
- Modelo anterior: https://huggingface.co/NoMusic/LSLM-1
- Coleccion LSLM 1: https://huggingface.co/collections/NoMusic/lslm-1
- Codigo: https://github.com/andrewtab4-commits/LSLM
- Apoyo y financiacion: https://lslm.netlify.app
- Contacto: andrei.no.music@proton.me

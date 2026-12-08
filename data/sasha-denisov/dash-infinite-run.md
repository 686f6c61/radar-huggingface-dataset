# sasha-denisov/dash-infinite-run

## Resumen

Dash: Infinite Run — the eyes es un fine-tune de EmbeddingGemma 2 (440M parametros, torres de texto y vision) publicado por sasha-denisov como parte del juego de ejemplo "Dash: Infinite Run". No es un modelo generativo: es un modelo de embeddings de imagen reentrenado para responder tres preguntas discretas sobre los fotogramas del juego (zona del escenario, proximidad de un obstaculo y direccion de giro), empaquetado en formato LiteRT-LM para inferencia on-device en CPU, GPU y NPU.

El modelo parte de `google/embeddinggemma-2` (revision 914f7f89) y congela la torre de vision, `embed_vision` y los embeddings de tokens; solo entrena una cabeza lineal por pregunta sobre el pooling medio compartido, con tres epochs. Se distribuye en dos variantes para CPU/GPU (int8 e int4) y un tercer fichero distinto compilado para la NPU de Intel Core Ultra Series 3 (Panther Lake).

Su relevancia es practica: demuestra un flujo completo de ajuste y conversion con LiteTune 0.9.1 sobre un modelo multimodal pequeno, con mediciones de degradacion por cuantizacion y latencia real en NPU (52 ms por fotograma). El caso de uso es muy acotado (un unico juego, un unico seed), pero el pipeline y las cifras de validacion son reproducibles y tecnicamente detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (EmbeddingGemma 2, torres de texto y vision) con cabezas lineales por pregunta sobre pooling medio |
| Parametros totales | 440M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 y int4 (ficheros LiteRT-LM); float32 solo como checkpoint intermedio de referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero especifico para NPU Intel Panther Lake |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de EmbeddingGemma 2: dos torres (texto y vision) que producen embeddings y un pooling medio compartido. Sobre ese pooling se anaden tres cabezas lineales, una por pregunta (`zones`, `near`, `steer`), entrenadas durante tres epochs mientras la torre de vision, `embed_vision` y los embeddings de tokens permanecen congelados. La pregunta `steer` incorpora un espejo horizontal (`"mirror": [["left", "right"]]`), de modo que cada fotograma de entrenamiento se usa tambien reflejado con las etiquetas izquierda/derecha intercambiadas.

Los datos son fotogramas privados del juego (no publicados): 28.722 filas para `zones`, 15.383 para `near` y 6.243 para `steer`, con la mitad retenida por grabacion. El entrenamiento se realizo con LiteTune 0.9.1 (`litetune tune` y `litetune convert`), fijando un presupuesto de 70 tokens de vision por imagen; el runtime debe configurarse explicitamente con `visionTokensPerImage: 70` porque el valor no se almacena en el fichero y el defecto es 140. El fichero para NPU es un fine-tune distinto, hecho a mano fuera de LiteTune y compilado con ai-edge-litert 2.3.0 y el plugin Intel OpenVINO.

## Capacidades

- Extraccion de embeddings de imagen (pipeline `image-feature-extraction`).
- Clasificacion discreta de fotogramas en tres tareas: zona (`trail`, `grass`, `rock`, `jump`), proximidad (`jump`, `run`) y direccion (`left`, `right`, `straight`).
- Decision por centroide: la aplicacion embebe un fotograma y elige la opcion cuyo centroide de ejemplos esta mas cerca (implementado en `EmbeddingModel.createDecider` de flutter_edge_ai).
- Inferencia on-device en CPU, GPU y NPU Intel Panther Lake.
- Integracion con Flutter mediante flutter_edge_ai.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un extractor de caracteristicas.

## Casos de uso

- Vision por computador en juegos moviles: el modelo clasifica cada fotograma de "Dash: Infinite Run" en zona, proximidad y direccion para alimentar la logica de un agente automatico, con 70 tokens de vision por imagen y latencia de 52 ms en NPU Panther Lake.
- Prototipado de agentes de juego on-device: sirve como ejemplo reproducible de como ajustar un modelo de embeddings multimodal pequeno (440M) y desplegarlo en Flutter sin depender de la nube.
- Clasificacion de escenas con pocos ejemplos: el decider por centroide con 10 fotogramas por opcion alcanza 0,926 en `zones` y 0,961 en `near`, lo que permite montar un clasificador con muy poco etiquetado.
- Deteccion de obstaculos en tiempo real: la pregunta `near` con recall de `jump` de 0,838 al 2 % de falsos positivos sobre `run` es adecuada para disparar una accion de salto en un bucle de juego.
- Navegacion lateral: la tarea `steer` (0,827 izquierda contra derecha) permite decidir giros a partir del embedding del fotograma sin un clasificador dedicado.
- Evaluacion de pipelines de cuantizacion: los ficheros int8 e int4 y las tablas de `litetune verify` sirven como referencia para medir cuanto degrada la cuantizacion en un modelo de embeddings concreto.
- Despliegue en hardware Intel Core Ultra: el fichero especifico para Panther Lake demuestra el flujo de compilacion para NPU con OpenVINO en un portatil de consumo.

## Benchmarks y rendimiento

Sondas lineales sobre los embeddings del fine-tune en float32, ajustadas en fotogramas de entrenamiento y evaluadas en fotogramas no vistos, frente al modelo base:

| Metrica | Base | Este fine-tune |
|---|---|---|
| zones, exactitud de regresion softmax | 0,708 | 0,931 |
| zones, exactitud de centroide 10-shot | 0,546 | 0,926 |
| near, recall de `jump` al 2 % de `run` etiquetados como `jump` | 0,466 | 0,838 |
| near, exactitud de centroide 10-shot | 0,715 | 0,961 |
| steer, izquierda contra derecha | 0,446 | 0,827 |
| steer, exactitud de centroide 10-shot | 0,549 | 0,900 |

Verificacion de conversion (`litetune verify`, LiteRT-LM 0.19.1, CPU x86) frente al fine-tune float32:

| Pregunta (fotogramas retenidos) | float32 | int8 | Veredicto int8 | int4 | Veredicto int4 |
|---|---|---|---|---|---|
| zones (13.185) | 0,9235 | 0,9148 | inconcluso (+0,87 ± 0,36) | 0,9079 | fallido (+1,56 ± 0,38) |
| near (7.687) | 0,9626 | 0,9560 | inconcluso (+0,66 ± 0,33) | 0,9536 | inconcluso (+0,90 ± 0,34) |
| steer (3.386) | 0,8719 | 0,8652 | inconcluso (+0,67 ± 0,74) | 0,8682 | inconcluso (+0,37 ± 0,75) |

Comparado con el fichero propio de Google de 440M, el fichero int8 mejora el decider en 38,5 puntos en `zones`, 30,9 en `near` y 35,1 en `steer`. En GPU NVIDIA A100, `steer` con el fichero int8 obtiene 0,8669 (inconcluso, +0,50). En NPU Panther Lake, `steer` izquierda contra derecha: 0,810 en float32 frente a 0,806 en el fichero NPU; recall izquierda/derecha/recto de 0,53/0,68/0,92 frente a 0,53/0,67/0,91; latencia de 52 ms por fotograma y coseno medio de 0,937 (mediana 0,998) entre vectores del fichero NPU y del float32.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero int8 ocupa 523.173.888 bytes (~499 MiB) y el int4 387.710.976 bytes (~370 MiB); el fichero NPU ocupa 1.065.831.092 bytes (~1 GiB).
- CPU: inferencia viable en x86 (verificado con LiteRT-LM 0.19.1 sobre CPU x86).
- GPU: verificado en NVIDIA A100; no se documentan requisitos minimos de GPU de consumo.
- NPU: el fichero `eg2-440m-steer-ft3ep_Intel_PTL.litertlm` esta compilado especificamente para la NPU de Intel Core Ultra Series 3 (Panther Lake) con ai-edge-litert 2.3.0 y el plugin Intel OpenVINO; no debe usarse en CPU ni GPU.
- Despliegue: runtime LiteRT-LM (biblioteca `litert-lm`); integracion en aplicaciones Flutter mediante flutter_edge_ai. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 52 ms por fotograma en NPU Panther Lake; no se publican cifras de throughput para CPU ni GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dash: Infinite Run — the eyes (este) | 440M | no disponible | Embeddings de imagen, 3 preguntas de juego | Apache 2.0 | Hugging Face, ficheros LiteRT-LM |
| google/embeddinggemma-2 (base) | 440M | no disponible | Embeddings de texto y vision | Apache 2.0 | Hugging Face |
| litert-community/embeddinggemma-2-text-vision-440m-litert-lm | 440M | no disponible | Embeddings de texto y vision en LiteRT-LM | no disponible | Hugging Face |

El fine-tune supera al modelo base y al fichero LiteRT de Google en las tres tareas medidas con el mismo decider de 10 fotogramas, a costa de especializarse en un unico dominio y perder las capacidades genericas de embeddings del modelo original.

## Limitaciones y advertencias

- Modelo altamente especializado: solo responde tres preguntas sobre fotogramas de un juego concreto; no es util como extractor de embeddings general.
- Entrenado con un unico run, un unico juego y un unico seed; los resultados no son necesariamente extrapolables.
- Los fotogramas de entrenamiento no se publican, por lo que no es posible reproducir el ajuste exacto.
- El presupuesto de 70 tokens de vision no se almacena en el fichero; usar el valor por defecto del runtime (140) degrada la calidad.
- El fichero int4 falla el criterio de 1 punto en `zones`; el autor recomienda usar el int8.
- El fichero para Panther Lake es un fine-tune distinto y solo funciona en esa NPU; usarlo en CPU o GPU no es valido.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificacion erronea fuera de la distribucion de fotogramas del juego.
- No se documentan sesgos, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sasha-denisov/dash-infinite-run
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Fichero LiteRT de Google: https://huggingface.co/litert-community/embeddinggemma-2-text-vision-440m-litert-lm
- LiteTune: https://github.com/DenisovAV/litetune
- Mediciones de LiteTune: https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md#embeddinggemma-2-on-images-several-questions
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

# WoojuLee24/noeun-vln-v1.0

## Resumen

noeun-vln-v1.0 es un modelo de navegacion vision-lenguaje (VLN) desarrollado por WoojuLee24 para un robot guia cuadrupedo en la estacion de metro de Noeun (Daejeon, Corea del Sur). Se trata del componente System 2 de la arquitectura DualVLN (InternVLA-N1), es decir, el planificador vision-lenguaje que interpreta la instruccion del usuario y las imagenes de camara para seleccionar el siguiente objetivo de navegacion. El modelo parte del checkpoint publico InternVLA-N1-System2 y se afina durante 3 epocas sobre 1.200 trayectorias simuladas de la estacion.

La relevancia del modelo es acotada pero concreta: demuestra que un ajuste fino de dominio sobre un VLM de proposito general (Qwen2.5-VL) puede multiplicar por mas de tres la tasa de exito en navegacion cerrada dentro de un entorno especifico, pasando de 0,150 a 0,475 de SR en objetivos no vistos. Con 8.292 millones de parametros y pesos en safetensors (16,6 GB de repositorio), es un modelo de escala 7B-8B que hereda la arquitectura Qwen2.5-VL.

El modelo tiene descargas y likes nulos en el momento de la consulta, no declara idiomas soportados y su licencia restringe el uso a investigacion no comercial. Es, por tanto, una contribucion de investigacion acotada a un caso de uso muy especifico (robotica de asistencia en interiores) mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer vision-lenguaje), rol System 2 de DualVLN / InternVLA-N1 |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other (base-model-terms); uso solo para investigacion no comercial |
| Formato de pesos | safetensors |
| Modelo base | InternRobotics/InternVLA-N1-System2 |
| Tamano del repositorio | 16,6 GB |
| Dataset de entrenamiento | WoojuLee24/noeun-vln-dataset |

## Arquitectura y entrenamiento

El modelo es el System 2 de DualVLN, un diseno de doble sistema en el que el S2 actua como planificador vision-lenguaje de alto nivel: recibe la instruccion en lenguaje natural y las imagenes de camara, y emite el siguiente objetivo de navegacion que el sistema de control (System 1) ejecuta sobre el cuadrupedo. La base arquitectonica es Qwen2.5-VL, heredada del checkpoint InternVLA-N1-System2 de InternRobotics, que a su vez deriva de Qwen2.5-VL-7B-Instruct.

El entrenamiento consistio en un ajuste fino de 3 epocas siguiendo la receta de entrenamiento del S2 de DualVLN, sobre 1.200 trayectorias simuladas de la estacion de Noeun. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia receta DualVLN.

## Capacidades

- Planificacion de navegacion vision-lenguaje: interpreta instrucciones en lenguaje natural y selecciona el siguiente objetivo a partir de imagenes de camara.
- Navegacion en interiores: especializado en la topologia de una estacion de metro concreta (Noeun, Daejeon).
- Integracion en bucle cerrado con un controlador fisico de locomocion (cuadrupedo RBQ-10 con locomocion basada en fisica).
- Razonamiento visual sobre escenas de interior para desambiguar destinos.
- Capacidades heredadas de Qwen2.5-VL (vision-lenguaje general) potencialmente presentes, aunque no documentadas explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no documentado; el rol S2 implica planificacion secuencial, pero no se detalla.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Robot guia para personas con discapacidad visual en estaciones de metro: el modelo traduce una instruccion como "llevame a la salida 3" en objetivos de navegacion sucesivos, usando las imagenes de camara del cuadrupedo. Es el caso de uso central del proyecto (financiado por el IITP coreano).
- Investigacion en VLN de interior: sirve como checkpoint de referencia afinado a dominio para comparar recetas de ajuste fino sobre InternVLA-N1-System2 en entornos simulados.
- Evaluacion de bucle cerrado con simuladores fisicos: util para medir SR, SPL y NE con un controlador de locomocion realista (RBQ-10), no solo con navegacion idealizada.
- Prototipado de asistentes de movilidad en edificios publicos: la receta (ajuste sobre 1.200 trayectorias) es replicable para otras estaciones o recintos con escaneo 3D disponible.
- Benchmark de robustez a cambios de punto de partida: el conjunto B (objetivos vistos, nuevos puntos de inicio) permite estudiar generalizacion espacial.
- Docencia y experimentacion con arquitecturas de doble sistema: el modelo ilustra la separacion planificador (S2) / controlador (S1) en robotica embodied.

## Benchmarks y rendimiento

Evaluacion en bucle cerrado VLN-PE con cuadrupedo RBQ-10 (locomocion fisica), 80 episodios por conjunto:

| Conjunto | Modelo | SR | SPL | NE (m) |
|---|---|---|---|---|
| A (objetivos no vistos) | InternVLA-N1-System2 publico | 0,150 | no disponible | no disponible |
| A (objetivos no vistos) | noeun-vln-v1.0 | 0,475 | 0,449 | 7,83 |
| B (objetivos vistos, nuevos inicios) | InternVLA-N1-System2 publico | 0,150 | no disponible | no disponible |
| B (objetivos vistos, nuevos inicios) | noeun-vln-v1.0 | 0,650 | 0,628 | 5,15 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 8.292 millones de parametros en safetensors (16,6 GB), la inferencia en fp16 requiere aproximadamente 16-17 GB de VRAM solo para pesos, mas overhead de activaciones y cache.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en A100 40/80 GB, H100 y, con cuantizacion, en RTX 4090 (24 GB) en fp16 ajustado.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en fp16; en GPUs de 16 GB requeriria cuantizacion, no documentada.
- Opciones de despliegue: no documentadas; al ser safetensors y arquitectura Qwen2.5-VL, seria compatible con vLLM, TGI o transformers, pero no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SR (conjunto A) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| noeun-vln-v1.0 | 8,29 B | no disponible | 0,475 | solo investigacion no comercial | Hugging Face |
| InternVLA-N1-System2 (base) | no disponible | no disponible | 0,150 | terminos del modelo base | Hugging Face |
| Qwen2.5-VL-7B-Instruct (origen arquitectonico) | ~7 B | no disponible | no aplica (no es VLN) | Apache-2.0 | Hugging Face |

La comparacion con Qwen2.5-VL-7B-Instruct no es directa: ese modelo es un VLM general sin modulo de navegacion, por lo que no produce objetivos de navegacion sin capa adicional. No se dispone de otros modelos VLN comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado y evaluado unicamente en la estacion de Noeun; no hay evidencia de generalizacion a otros entornos.
- Dataset pequeno: 1.200 trayectorias simuladas y 3 epocas, lo que limita la robustez frente a variaciones no vistas.
- SR absoluto moderado: 0,475 en objetivos no vistos implica que mas de la mitad de los episodios fallan; no es apto para despliegue autonomo sin supervision.
- Idiomas no declarados: no se especifica si comprende instrucciones en coreano, ingles u otros idiomas.
- Licencia restrictiva: solo investigacion no comercial; el uso comercial requiere revisar los terminos del modelo base InternVLA-N1-System2.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en VLN se manifiesta como seleccion de objetivos inexistentes o incorrectos.
- Sesgos: no documentados; el escaneo de la estacion tiene personas difuminadas, pero no se detallan sesgos demograficos o de escena.
- Sin datos de cuantizacion ni de contexto: dificulta planificar el despliegue en hardware limitado.
- Cero adopcion (0 descargas, 0 likes): sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WoojuLee24/noeun-vln-v1.0
- Dataset: https://huggingface.co/datasets/WoojuLee24/noeun-vln-dataset
- Modelo base InternVLA-N1-System2: https://huggingface.co/InternRobotics/InternVLA-N1-System2
- Modelo origen arquitectonico Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct

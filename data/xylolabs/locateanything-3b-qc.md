# Xylolabs/LocateAnything-3B-QC

## Resumen

LocateAnything-3B-QC es una distribucion precompilada para el acelerador Hexagon HTP v68 de Qualcomm del modelo de vision-lenguaje NVIDIA LocateAnything-3B, especializado en grounding visual (localizacion de objetos y elementos mediante cajas delimitadoras). El paquete lo publica Xylolabs y convierte los pesos originales en binarios de contexto QNN ejecutables con ONNX Runtime QNN sobre la plataforma QCS6490 DragonWing.

El modelo resuelve tareas de grounding de expresiones referenciales, deteccion densa de multiples objetos, localizacion de elementos de interfaz grafica (GUI) y localizacion de texto en imagenes, tareas propias de agentes multimodales en entornos de escritorio y robotica. Su innovacion principal es Parallel Box Decoding (PBD), que predice las coordenadas completas de una caja delimitadora en un unico paso paralelo en lugar de decodificar token a token.

La relevancia de esta variante concreta es que permite ejecutar un modelo de 3.000 millones de parametros en hardware Qualcomm de bajo consumo energetico: el encoder visual MoonViT + MLP1 opera en W8A16 y el decodificador de 36 capas se reparte en cuatro fragmentos W4A16, con un consumo de memoria residente medido de 390,8 MB y una temperatura maxima de 46,9 C en la placa QCS6490. La version disponible incorpora el script de ejecucion, los binarios compilados y benchmarks medidos en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer: encoder visual MoonViT + MLP1 y decodificador de 36 capas con Parallel Box Decoding |
| Parametros totales | 3.000 millones (modelo base LocateAnything-3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens en los fragmentos del decodificador |
| Tipos de cuantizacion | W8A16 (encoder y head) y W4A16 (decodificador, AR=64 y AR=1) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA License (uso no comercial, investigacion y evaluacion academicas) |
| Formato de pesos | Binarios de contexto QNN Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`), distribuidos en repo de 4,5 GB |

Detalles adicionales del despliegue: entrada visual de 336x336 que produce 144 tokens visuales; cuatro fragmentos del decodificador con `ctx=1024`; head LM en dos partes W8A16; ejecucion sobre dos dominios PD de FastRPC.

## Arquitectura y entrenamiento

LocateAnything es un modelo de vision-lenguaje de la familia Eagle VLM de NVIDIA. La entrada visual se procesa con un encoder MoonViT seguido de un adaptador MLP1 que comprime la imagen a 144 tokens visuales a resolucion 336x336. El decodificador es un transformer de 36 capas que genera las salidas de grounding; su componente diferenciador es Parallel Box Decoding (PBD), que sustituye la generacion autoregresiva de coordenadas por una prediccion paralela de la caja completa en un unico paso, manteniendo consistencia geometrica y ofreciendo hasta 2,5 veces mas throughput que enfoques previos.

El modelo base se entreno sobre un corpus multimodal a gran escala de 12 millones de imagenes, mas de 138 millones de consultas y 785 millones de cajas delimitadoras, cubriendo escenas naturales, robotica, conduccion, interaccion con GUI y comprension de documentos. La model card no detalla el uso de RLHF/DPO ni la composicion exacta del dataset por dominio. En esta distribucion concreta no se entrena ningun modelo nuevo: solo se cuantiza y compila el modelo base a formatos QNN para el acelerador Hexagon.

## Capacidades

- Generacion de texto condicionada a imagen (pipeline `image-text-to-text`).
- Grounding de expresiones referenciales: localizacion de un objeto descrito en lenguaje natural mediante cajas delimitadoras.
- Deteccion densa de multiples objetos en escenas complejas y con clutter.
- Grounding de elementos de interfaz grafica (GUI): botones, campos de texto y controles de aplicaciones y navegadores.
- Localizacion de texto en imagenes y documentos.
- Localizacion basada en puntos (point-based localization).
- Salidas con sintaxis de etiquetas de referencia y caja (`ref` y `box`), con gramatica validada en los benchmarks del autor.
- Modo conversacional (tag `conversational` en Hugging Face).
- Capacidades multilingues: no disponibles.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de agentes de escritorio: el modelo identifica la posicion de botones y campos en capturas de pantalla, lo que permite a un agente generar clics o entradas de texto en la interfaz; el grounding de elementos GUI y la salida con cajas delimitadoras lo hacen adecuado para pipelines de computer use.
- Robotica de bajo consumo en el borde: el despliegue sobre QCS6490 con 390,8 MB de RSS permite integrar deteccion de objetos en robots o drones con presupuesto de memoria y potencia limitados.
- Asistencia visual en movilidad: dada una imagen de camara y una instruccion del tipo "encuentra la salida", el modelo devuelve la caja del objeto objetivo para superponerla en una interfaz accesible.
- Extraccion de campos en documentos: la localizacion de texto y la deteccion densa permiten recuperar la caja de cada campo en facturas, formularios o recibos antes de aplicar OCR o una segunda fase de extraccion.
- Automatizacion de pruebas de interfaz: el modelo localiza elementos a partir de una descripcion en lenguaje natural, lo que sustituye selectores fragiles en pruebas end-to-end de aplicaciones moviles o web.
- Analisis de imagenes de conduccion: la deteccion de multiples objetos y su entrenamiento sobre datos de conduccion lo hacen util para localizar peatones, senales y vehiculos en flujos de inspeccion offline.
- Asistente de accesibilidad para personas con discapacidad visual: las consultas referenciales sobre una captura responden con la ubicacion concreta del objeto, lo que sirve para la navegacion asistida.

## Benchmarks y rendimiento

El autor de la distribucion publica mediciones en vivo sobre QCS6490 DragonWing (modo burst, ONNX Runtime 1.32.0 con `onnxruntime-qnn` 2.9.0 y QNN 2.53.0, 390,8 MB de RSS, pico termico de 46,9 C).

| Fase | Precision | Tamano del binario | QCS6490 DragonWing | Control de calidad |
|---|---|---:|---:|---|
| MoonViT + MLP1 (336x336, 144 tokens) | W8A16 | 617,8 MB | 994,0 ms mediana (carga 1.506,2 ms) | coseno 0,9723 frente a FP32 |
| Prefill del decodificador de 36 capas (pp128) | W4A16 (4 fragmentos) | 1.484,9 MB | 259,55 tok/s | VQA `pp` 215,18 tok/s |
| Decode del decodificador de 36 capas (tg32) | W4A16 + head W8 | 1.783,4 MB | 8,23 tok/s | Gramatica `ref`/`box` valida |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros de grounding) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el despliegue de referencia ocupa 390,8 MB de RSS y los binarios suman aproximadamente 617,8 MB (encoder) + 1.484,9 MB (prefill del decodificador) + 1.783,4 MB (decode con head), dentro de un repo de 4,5 GB que incluye todos los ficheros.
- GPU recomendadas: no aplica; el paquete esta compilado para el acelerador Hexagon HTP v68 de Qualcomm (`soc_model=93`, `vtcm_mb=2`) y usa ONNX Runtime QNN.
- Hardware objetivo: placa QCS6490 DragonWing con Hexagon, ejecutando el acelerador en dos dominios PD de FastRPC.
- Cabe en GPU de consumo: no procede; los binarios QNN no son portables a GPU NVIDIA/AMD ni al backend CUDA de ONNX Runtime.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`, mediante el script `run_locateanything_qcs6490.py` incluido en el repo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 994,0 ms de mediana en el encoder visual; 259,55 tok/s en prefill y 8,23 tok/s en decode del decodificador sobre QCS6490.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento de modelos comparables (por ejemplo, otros modelos de grounding como Molmo, Ferret o Qwen2-VL) en la informacion disponible, por lo que la comparativa numerica no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Encaje en hardware Qualcomm | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LocateAnything-3B-QC | 3.000 M | 1024 | NVIDIA License (no comercial) | Si, binarios QNN HTP v68 | Hugging Face, 59 descargas, 0 likes |
| nvidia/LocateAnything-3B | 3.000 M | No disponible | NVIDIA License (no comercial) | No sin exportacion previa a QNN | Hugging Face Spaces y NVIDIA |
| Otros modelos de grounding | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia restrictiva: los pesos y los binarios derivados se distribuyen con la NVIDIA License, que limita el uso a investigacion academica y sin animo de lucro; no esta permitido el uso comercial.
- Especificidad de hardware: los binarios QNN estan compilados para `soc_model=93` y HTP v68; no son portables a otros SoC Qualcomm ni a GPU o x86.
- Contexto corto: el decodificador compilado trabaja con `ctx=1024`, lo que limita el numero de tokens visuales y de texto combinados por peticion.
- Fase de decode muy limitada: 8,23 tok/s en el decodificador en QCS6490 restringe las tareas con salidas textuales largas; el uso previsto son cajas, no generacion extensa.
- Paridad de calidad con FP32: la cuantizacion W4A16 del decodificador no reporta coseno frente a FP32; solo el encoder visual reporta coseno 0,9723.
- Idiomas: no hay informacion sobre los idiomas cubiertos; las consultas referenciales fuera del ingles no estan validadas.
- Riesgo de alucinacion y localizaciones erroneas en escenas con clutter u objetos ocluidos: no se publican tasas de fallo ni metricas de recall.
- Sesgos: no se documentan analisis de sesgo del modelo base.
- Proyecto comunitario: Xylolabs indica que no esta afiliado a Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Tamano del repo de 4,5 GB y proceso de compilacion/benchmarks medido con versiones muy concretas de ONNX Runtime (1.32.0), onnxruntime-qnn (2.9.0) y QNN (2.53.0); otras versiones pueden comportarse de forma distinta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LocateAnything-3B-QC
- Modelo base: https://huggingface.co/nvidia/LocateAnything-3B
- Demo online: https://huggingface.co/spaces/nvidia/LocateAnything
- Codigo: https://github.com/NVlabs/Eagle/tree/main/Embodied
- Paper principal: https://arxiv.org/abs/2605.27365
- Papers referenciados en los tags: arXiv:2504.07491, arXiv:2109.10852, arXiv:2510.12798, arXiv:2303.05499, arXiv:1405.0312, arXiv:1908.03195, arXiv:2504.07981
- Familia Eagle VLM: https://github.com/NVlabs/EAGLE
- Repositorio de herramientas del autor (enlaces de assets y NOTICE): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/nvidia/LocateAnything-3B/blob/main/LICENSE
- Nemotron: https://www.nvidia.com/en-us/ai-data-science/foundation-models/nemotron/
- Cosmos: https://www.nvidia.com/en-us/ai/cosmos/

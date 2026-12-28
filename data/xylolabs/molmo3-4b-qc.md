# Xylolabs/Molmo3-4B-QC

## Resumen

Molmo3-4B-QC es una distribucion precompilada y cuantizada de Molmo3-4B, un modelo de vision-lenguaje (VLM) desarrollado por el Allen Institute for AI (Ai2). El paquete lo publica Xylolabs y su proposito no es otro que ejecutar el modelo sobre aceleradores NPU Hexagon HTP v68 de Qualcomm, concretamente en la placa QCS6490 DragonWing, mediante ONNX Runtime con el proveedor de ejecucion QNN.

El modelo base, Molmo3-4B, es un VLM de 4.000 millones de parametros orientado a comprension espacial y 3D: estimacion de profundidad metrica, normales de superficie, puntos de correspondencia entre vistas, grounding 2D y 3D y razonamiento embodied. Esta variante QC sustituye los pesos originales por binarios de contexto QNN ya compilados para `soc_model=93` y `vtcm_mb=2`, con el codificador visual en W8A16 y el decodificador en cuatro fragmentos W4A16.

Su relevancia practica es acotada pero clara: permite llevar un VLM de 4B a hardware de borde con NPU, sin GPU, con un consumo y una huella de memoria reducidos. La contrapartida es una ventana de contexto limitada a 1024 tokens y un throughput de decodificacion de 4,63 tok/s, lejos de lo que ofreceria el mismo modelo en una GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer con codificador visual y decodificador de 36 capas (base: Molmo3-4B) |
| Parametros totales | 4B (según el nombre del modelo base; desglose exacto no disponible) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens (configuracion de compilacion QNN: `ctx=1024`) |
| Tipos de cuantizacion | Codificador visual W8A16; decodificador W4A16 en 4 fragmentos; LM head W8A16 en 2 partes |
| Idiomas soportados | no disponible (las pruebas de calidad mencionan EN/KO/math) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN Hexagon HTP v68 (libreria: onnxruntime) |
| Tamano del repositorio | 6,0 GB |
| Hardware objetivo | QCS6490 DragonWing, `soc_model=93`, `vtcm_mb=2` |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Molmo3-4B combina un codificador visual con un decodificador de lenguaje de 36 capas. En esta distribucion QC, el codificador visual procesa recortes de 378x378 en una configuracion de 2 recortes (392 tokens) y se compila en W8A16, con un binario de 762,8 MB. El decodificador se reparte en cuatro fragmentos W4A16 con `AR=64` y `AR=1`, y la cabeza de lenguaje (LM head) se divide en dos partes W8A16 que se ejecutan sobre dos dominios FastRPC (`PD`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo base indica que Molmo3 se entreno con conjuntos publicos de terceros y con nuevos datasets que Ai2 planea publicar, pero no detalla cifras. Tampoco se documentan innovaciones tecnicas especificas del entrenamiento en la informacion proporcionada.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (VQA), con soporte de conversacion multi-turno.
- Comprension de video y de multiples imagenes en una misma consulta.
- Estimacion de propiedades 3D de bajo nivel: campo de vision de la camara, profundidad metrica en un punto, normales de superficie y puntos de correspondencia entre vistas.
- Grounding 2D y 3D mediante expresiones en lenguaje natural: puntos, mascaras de segmentacion, puntos con profundidad o normal, y cajas delimitadoras 3D.
- Razonamiento espacial y de acciones: senalizacion de affordances, instrucciones paso a paso ancladas en puntos y direcciones de movimiento (DoPoints), trayectorias y QA espacial y embodied.
- Conteo, captioning y seguimiento de puntos en video.
- La model card menciona pruebas de calidad con prompts en ingles, coreano y matematicas, lo que sugiere capacidad multilingue parcial, aunque no se publica la lista completa de idiomas.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Inspeccion visual en dispositivos de borde: el modelo puede ejecutarse en una placa QCS6490 sin GPU para responder preguntas sobre una fotografia capturada por el propio dispositivo, con un coste de unos 10 segundos por imagen segun la model card.
- Robotica y navegacion asistida: el grounding 2D/3D y la estimacion de profundidad metrica permiten generar puntos y cajas 3D a partir de instrucciones en lenguaje natural, utiles para manipular objetos o planificar trayectorias.
- Analisis de escenas con multiples camaras: la capacidad de correspondencia de puntos entre vistas facilita la reconstruccion o el seguimiento de objetos entre encuadres.
- Asistencia a personas con discapacidad visual: el modelo puede describir escenas, contar objetos y responder preguntas espaciales en tiempo casi real en un dispositivo portatil.
- Control de calidad industrial en linea de produccion: con la ventana de 1024 tokens y el throughput de 4,63 tok/s, es viable para inspecciones puntuales con respuestas cortas, no para streaming continuo.
- Prototipado de aplicaciones de vision-lenguaje en entornos sin GPU: sirve como banco de pruebas para validar prompts y flujos antes de migrar a una GPU o a una NPU de mayor capacidad.
- Analisis de video con preguntas concretas: el modelo base soporta video y pointing, aunque en esta variante QC la ventana de 1024 tokens limita el numero de fotogramas procesables por consulta.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (modo `burst`, ONNX Runtime 1.32.0 con `onnxruntime-qnn` 2.9.0 / QNN 2.53.0, pico de 48,1 C):

| Etapa | Precision | Tamano del binario | QCS6490 DragonWing | Comprobacion de calidad |
|---|---|---:|---:|---|
| Codificador visual (2 recortes 378x378) | W8A16 | 762,8 MB | 2.536,4 ms mediana (carga 1.669,5 ms) | cos 0,9009 frente a FP32 |
| Prefill del decodificador de texto (`pp128`) | W4A16 (4 fragmentos) | 2.006,8 MB | 91,56 tok/s | VQA + EN/KO/math exacto |
| Decode del decodificador de texto (`tg32`) | W4A16 + cabeza W8A16 | 2.384,8 MB | 4,63 tok/s (VQA 4,68 tok/s) | 4/4 prompts exactos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas son las de rendimiento y calidad de cuantizacion anteriores.

## Requisitos de hardware

- Hardware objetivo: QCS6490 DragonWing con NPU Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`). No esta pensado para GPU de escritorio.
- Huella de pesos: aproximadamente 6,0 GB en el repositorio; los binarios QNN suman unos 3,15 GB entre codificador, decodificador y cabeza LM.
- No cabe en GPU de consumo en su formato actual: los pesos son binarios QNN, no safetensors ni GGUF, por lo que no se pueden cargar directamente con llama.cpp, vLLM ni Ollama.
- Despliegue: ONNX Runtime con `onnxruntime-qnn` 2.9.0 y QNN 2.53.0. El runner incluido es `run_molmo3_qcs6490.py`.
- Dependencias del quickstart: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `pillow` y `huggingface-hub`.
- Latencia y throughput medidos: 91,56 tok/s en prefill (`pp128`) y 4,63 tok/s en decode (`tg32`); unos 10 segundos por imagen segun el changelog.
- Restriccion operativa: si la NPU rechaza un fichero de pesos, el runner actual termina con error; en versiones anteriores podia colgar la placa. Un paquete grande puede fallar por memoria y requiere reintento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-4B-QC (esta ficha) | 4B | 1024 tokens (compilacion QNN) | NPU Hexagon HTP v68, QCS6490 | Apache 2.0 | Hugging Face, 87 descargas |
| Molmo3-4B (base) | 4B | no disponible en la informacion | GPU (vLLM disponible) | Apache 2.0 | Hugging Face, coleccion Ai2 |
| Molmo3-8B (base) | 8B | no disponible en la informacion | GPU (vLLM disponible) | Apache 2.0 | Hugging Face, coleccion Ai2 |
| Molmo2 | no disponible | no disponible | GPU | Apache 2.0 (segun coleccion Ai2) | Hugging Face |

La comparativa se limita a la familia Molmo3 porque la informacion proporcionada no incluye datos de otros VLM de tamano similar. Frente a Molmo3-4B base, esta variante pierde ventana de contexto (1024 tokens) y flexibilidad de despliegue, pero gana la capacidad de ejecutarse en NPU de borde sin GPU.

## Limitaciones y advertencias

- Ventana de contexto de 1024 tokens: insuficiente para conversaciones largas, documentos extensos o video con muchos fotogramas.
- Throughput de decodificacion bajo (4,63 tok/s): las respuestas largas tardan decenas de segundos; apto para respuestas cortas, no para generacion extensa.
- Calidad de cuantizacion: el codificador visual presenta una similitud coseno de 0,9009 frente a FP32, lo que implica perdida apreciable de fidelidad en la representacion visual.
- Dependencia de hardware muy especifica: solo funciona en QCS6490 DragonWing con `soc_model=93` y `vtcm_mb=2`; no es portable a otras NPU ni a GPU sin recompilar.
- Formato propietario de facto: los binarios QNN no son compatibles con vLLM, llama.cpp, Ollama ni TGI.
- Riesgo de alucinacion: como cualquier VLM de 4B, puede inventar detalles en imagenes ambiguas o con texto pequeno; no se han publicado evaluaciones de hallucination en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada, pero el modelo base se entreno con datasets publicos de terceros cuya composicion no se detalla.
- Idiomas: la lista oficial de idiomas no esta disponible; las pruebas de calidad solo cubren ingles, coreano y matematicas.
- Licencia: Apache 2.0 permite uso comercial, pero el empaquetado, los scripts de exportacion y el runner son Copyright (c) 2026 Jiyong Youn (hletrd) y Xylolabs Inc.; revisar el fichero NOTICE.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated. Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Estabilidad del runner: la version actual termina con error si la NPU rechaza un peso; los paquetes grandes pueden fallar por memoria y necesitan reintento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Molmo3-4B-QC
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Variante 8B: https://huggingface.co/allenai/Molmo3-8B
- Coleccion Molmo3 en Hugging Face: https://huggingface.co/collections/allenai/molmo3
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/molmo3-4b-qc/
- Benchmarks NPU de Xylolabs: https://github.com/XylolabsInc/npu-benchmarks
- Paper de Molmo3: https://allenai.org/papers/molmo3
- Blog de Molmo3: https://allenai.org/blog/molmo3
- Codigo de Molmo3: https://github.com/allenai/molmo3
- Integracion vLLM de Molmo3: https://github.com/allenai/molmo3-vllm
- Demo en Ai2 Playground: https://playground.allenai.org/?model=molmo3-8b
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

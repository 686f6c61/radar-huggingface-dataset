# Xylolabs/Molmo3-4B-QC

## Resumen

Molmo3-4B-QC es una exportación precompilada de los binarios de contexto QNN para el Hexagon HTP v68 de Qualcomm, derivada del modelo de visión-lenguaje allenai/Molmo3-4B. El paquete lo publica Xylolabs (proyecto comunitario, sin afiliación con Qualcomm) y está pensado para ejecutar el modelo sobre el SoC QCS6490 DragonWing mediante ONNX Runtime con el ejecutor QNN. No es un modelo nuevo: es una cuantización y compilación específica de hardware del Molmo3-4B de Ai2, con 4.000 millones de parámetros y licencia Apache 2.0.

La relevancia de esta ficha es práctica: permite ejecutar un VLM de 4B en un SoC de borde con NPU Hexagon, algo que el checkpoint original en Transformers no cubre. El paquete reparte el modelo en un encoder de visión de 378x378 en W8A16, un decoder de 36 capas en W4A16 dividido en 4 shards y una LM head en W8A16 en dos particiones FastRPC. El repositorio ocupa 6,0 GB e incluye scripts de exportación y un runner autónomo en Python.

Conviene tener claro el alcance: la model card documenta el empaquetado, los benchmarks en dispositivo y el procedimiento de arranque, pero no reproduce la información de entrenamiento ni las evaluaciones del Molmo3-4B original, que se remiten a la ficha del modelo base en Ai2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (encoder de visión + decoder de 36 capas), exportado a ONNX/QNN |
| Parametros totales | 4B (según el modelo base allenai/Molmo3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en la compilación QNN (`ctx=1024`) |
| Tipos de cuantizacion | W8A16 (encoder de visión y LM head), W4A16 (decoder, 4 shards) |
| Idiomas soportados | no disponible en la ficha; los checks de calidad mencionan inglés, coreano y matemáticas |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (HTP v68, `soc_model=93`, `vtcm_mb=2`) sobre ONNX Runtime; repo de 6,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Molmo3-4B, un VLM de la familia Molmo3 del Allen Institute for AI, orientado a comprensión espacial y 3D, grounding 2D/3D y razonamiento encarnado, manteniendo las capacidades de imagen, vídeo y multi-imagen de Molmo2. La model card del paquete QNN no detalla la arquitectura interna más allá del reparto de componentes: encoder de visión que procesa 2 crops de 378x378 (392 tokens) en W8A16, decoder de 36 capas en W4A16 con `AR=64`/`AR=1` y contexto de 1024, y LM head en W8A16 partida en dos FastRPC PDs.

Sobre el entrenamiento, la información disponible solo indica que Molmo3 se entrenó con datasets públicos de terceros y con nuevos conjuntos que Ai2 publicará. No hay datos en la ficha sobre número de tokens, composición del dataset, ni si se usó RLHF o DPO. Tampoco se documenta ninguna innovación técnica de decodificación o atención en el paquete QNN; la aportación de este repositorio es la compilación para HTP y el pipeline de cuantización (referenciado como tensix-bfp-gptq en los assets del autor).

## Capacidades

- Generación de texto e image-text-to-text conversacional (pipeline `image-text-to-text`).
- Estimación de propiedades 3D de bajo nivel: campo de visión de cámara, profundidad métrica en un punto, normales de superficie y puntos correspondientes entre vistas.
- Grounding 2D y 3D: puntos, máscaras de segmentación, puntos con profundidad o normal, y cajas 3D a partir de expresiones libres.
- Razonamiento espacial y de acciones: affordance pointing, instrucciones paso a paso ancladas en puntos y direcciones de movimiento (DoPoints), trayectorias y QA espacial/encarnado.
- Comprensión de imágenes, vídeos y múltiples imágenes: QA, captioning, conteo, pointing y tracking en vídeo.
- Capacidades multilingües: la ficha solo verifica inglés, coreano y matemáticas en sus checks de calidad; no hay lista oficial de idiomas.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Robótica de borde sobre QCS6490: el modelo corre en la NPU Hexagon con 4,63 tok/s en decode, suficiente para consultas puntuales de grounding (señalar un objeto, estimar profundidad) en un robot o dron con presupuesto térmico y de potencia limitado.
- Inspección visual en dispositivo: el encoder procesa 2 crops de 378x378 en 2,5 s; encaja en cámaras industriales o de vigilancia que necesitan describir o contar objetos sin enviar imágenes a la nube.
- Asistencia a personas con discapacidad visual: grounding por expresión libre y estimación de profundidad métrica permiten responder "¿qué hay delante y a qué distancia?" con el modelo ejecutándose localmente.
- Análisis de vídeo con tracking y pointing: las capacidades de vídeo del Molmo3-4B permiten seguir objetos en secuencias cortas, útil en análisis de tráfico o deporte en dispositivos empotrados.
- Prototipado de agentes encarnados: DoPoints y trayectorias sirven para generar instrucciones paso a paso ancladas en la escena antes de transferirlas a un planificador de movimiento.
- Evaluación de pipelines de cuantización: el paquete incluye scripts de exportación y benchmarks por etapa, por lo que es un banco de pruebas reproducible para medir el impacto de W4A16/W8A16 en un VLM.
- Demos offline en hardware Qualcomm: el runner `run_molmo3_qcs6490.py` permite desplegar una demo de VQA sin conexión en placas DragonWing.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (`burst`, ONNX Runtime 1.32.0, `onnxruntime-qnn` 2.9.0 / QNN 2.53.0, pico de 48,1 C):

| Etapa | Precisión | Tamaño del binario | QCS6490 DragonWing | Check de calidad |
|---|---|---:|---:|---|
| Vision encoder (2 crops 378x378) | W8A16 | 762,8 MB | 2.536,4 ms mediana (carga 1.669,5 ms) | cos 0,9009 frente a FP32 |
| Text decoder prefill (`pp128`) | W4A16 (4 shards) | 2.006,8 MB | 91,56 tok/s | VQA + EN/KO/math exact |
| Text decoder decode (`tg32`) | W4A16 + head W8A16 | 2.384,8 MB | 4,63 tok/s (VQA 4,68 tok/s) | 4/4 prompts exact |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para Molmo3-4B ni para esta cuantización; las evaluaciones del modelo base están en la ficha de allenai/Molmo3-4B.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 (DragonWing) con Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`). Los binarios de contexto QNN son específicos de ese HTP; no son portables a otras NPU sin recompilar.
- VRAM/RAM: el repo ocupa 6,0 GB; los binarios activos por etapa suman 762,8 MB (encoder), 2.006,8 MB (decoder prefill) y 2.384,8 MB (decode con head). No se indica el consumo de memoria del sistema en ejecución.
- GPU: no aplica; el paquete está compilado para NPU Hexagon, no para CUDA. Para ejecutar el modelo base en GPU se requiere el checkpoint original allenai/Molmo3-4B.
- Consumer GPU: no disponible para esta compilación QNN.
- Despliegue: ONNX Runtime con `onnxruntime-qnn` (probado con ORT 1.32.0 y QNN 2.53.0), más `numpy`, `tokenizers<1` y `huggingface-hub`. El runner incluido es `run_molmo3_qcs6490.py`.
- Latencia y throughput: prefill 91,56 tok/s; decode 4,63 tok/s; encoder de visión 2,5 s por par de crops. El modelo base en Transformers o vLLM no tiene cifras en esta ficha.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Molmo3-4B-QC | 4B | 1024 (compilación QNN) | Binarios QNN para HTP v68 (QCS6490) | Apache 2.0 | Hugging Face, 55 descargas |
| allenai/Molmo3-4B | 4B | no disponible en la ficha | Transformers >= 5.26, vLLM | Apache 2.0 | Hugging Face (modelo base) |
| allenai/Molmo3-8B | 8B | no disponible en la ficha | Transformers, vLLM | Apache 2.0 | Hugging Face, demo en Ai2 Playground |
| Molmo2 (familia previa) | no disponible | no disponible | Transformers | Apache 2.0 | Colección en Hugging Face |

La comparación relevante es entre el paquete QNN y el checkpoint original: misma capacidad de modelo, pero el QNN sacrifica contexto (1024 tokens) y precisión (W4A16/W8A16, cos 0,9009 en el encoder) a cambio de ejecución en NPU de borde. No hay datos de benchmarks que permitan comparar calidad frente a Molmo3-8B u otros VLM de tamaño similar.

## Limitaciones y advertencias

- Específico de hardware: los binarios solo funcionan en Hexagon HTP v68 con `soc_model=93` y `vtcm_mb=2`; no se pueden usar en otras NPU, GPU o CPU sin recompilar.
- Contexto reducido: la compilación fija `ctx=1024`, muy por debajo de lo habitual en VLM; las conversaciones multi-turno y las imágenes con muchos tokens quedan limitadas.
- Precisión degradada: W4A16 en el decoder y W8A16 en encoder y head; la similitud coseno del encoder frente a FP32 es 0,9009, lo que implica pérdida medible en tareas visuales finas.
- Riesgo de alucinación: no hay evaluación de alucinación en la ficha; como todo VLM, puede inventar objetos o descripciones, especialmente con cuantización agresiva.
- Idiomas: solo se verifican inglés, coreano y matemáticas; el comportamiento en castellano no está documentado.
- Licencia: Apache 2.0 heredada de allenai/Molmo3-4B; el empaquetado, scripts de exportación y runner son Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc., con NOTICE propio que conviene revisar antes de uso comercial.
- Proyecto comunitario: no está afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Madurez: 55 descargas y 0 likes en el momento de la consulta; el paquete se actualizó tres días después de su creación, por lo que la estabilidad de la API del runner no está garantizada.
- El prompt de "quickstart with agents" de la model card está pensado para agentes de código; conviene revisar los scripts antes de ejecutarlos en entornos de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Molmo3-4B-QC
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Variante 8B: https://huggingface.co/allenai/Molmo3-8B
- Colección Molmo3: https://huggingface.co/collections/allenai/molmo3
- Paper: https://allenai.org/papers/molmo3
- Blog: https://allenai.org/blog/molmo3
- Código: https://github.com/allenai/molmo3
- Integración vLLM: https://github.com/allenai/molmo3-vllm
- Demo: https://playground.allenai.org/?model=molmo3-8b
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de cuantización referenciado en los assets: https://github.com/XylolabsInc/tensix-bfp-gptq

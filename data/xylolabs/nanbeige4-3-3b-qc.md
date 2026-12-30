# Xylolabs/Nanbeige4.3-3B-QC

## Resumen

Nanbeige4.3-3B-QC es una compilación cuantizada de Nanbeige/Nanbeige4.3-3B para su ejecución en las NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. El paquete lo publica Xylolabs, un proyecto comunitario independiente sin relación con Qualcomm, y se distribuye como binarios de contexto QNN (QNN context binaries) listos para desplegar en hardware Dragonwing.

El artefacto reutiliza un único conjunto de pesos de 22 capas a lo largo de dos bucles, lo que da un total efectivo de 44 capas. El formato de cálculo es W4A16 con cabeza de salida LM de 8 bits y caché KV en UINT8, con una longitud de contexto de 1024 tokens. El modelo base cubre inglés, chino y coreano y se distribuye bajo Apache-2.0.

Su relevancia es práctica: demuestra inferencia de un LLM de 3B parámetros directamente sobre la NPU Hexagon de un SoC QCS6490 (HTP v68), con 2.097 MB de binario en modo autorregresivo de paso 1 y 58,38 tokens/s de prefill, por lo que sirve de referencia para despliegue en el borde. El autor advierte explícitamente de que esta build es menos precisa que el original y será reemplazada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 22 capas reutilizadas en dos bucles (44 capas efectivas); compilado para Qualcomm Hexagon NPU vía ONNX Runtime QNN |
| Parámetros totales | 3B (modelo base Nanbeige4.3-3B); en esta build, reparto W4A16 + LM head de 8 bits |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024) |
| Tipos de cuantización | W4A16 (pesos 4 bits, activaciones 16 bits), LM head en 8 bits, caché KV UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (onnxruntime-qnn); librería `onnxruntime` |

## Arquitectura y entrenamiento

La build deriva del checkpoint `2840e39d4ab7` de Nanbeige/Nanbeige4.3-3B y no incluye entrenamiento propio: es una cuantización y compilación del modelo base. El esquema de compilación usa un único juego de pesos de 22 capas aplicado en dos pasadas consecutivas (44 capas efectivas), técnica que reduce el tamaño en disco y en memoria a costa de forzar el reutilizamiento de pesos entre bloques. La cuantización es W4A16 para el cuerpo del transformer, una cabeza LM de 8 bits y caché KV en UINT8, todo dentro de una ventana de 1024 tokens.

No hay información disponible sobre el conjunto de datos de preentrenamiento, el número de tokens, la composición del dataset ni sobre métodos de ajuste (RLHF, DPO). Tampoco se documentan innovaciones de atención o decodificación más allá de la compilación específica para Hexagon. El runner incluido, `run_qnn_llm.py`, es el componente de inferencia que orquesta la carga de binarios QNN y la ejecución en la NPU.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, chino y coreano (pipeline `text-generation`, etiqueta `conversational`).
- Inferencia cuantizada serverless sobre NPU Hexagon con ONNX Runtime QNN.
- Ejecución en modo autorregresivo por pasos (AR=1) o por lotes de 64 (AR=64), con los que el binario pasa de 2.097 MB a 1.598 MB.
- Razonamiento básico y preguntas cortas: en la prueba de 8 preguntas del autor, acierta 6 frente a 8 del modelo original.
- No hay soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso ni visión o audio.

## Casos de uso

- Inferencia local en dispositivos de borde: desplegar un LLM de 3B en un SoC QCS6490 (DragonWing) usando la NPU Hexagon, aprovechando el bajo consumo y la huella de memoria de 426 MB en RSS medida en la placa.
- Asistentes conversacionales offline en kioscos o dispositivos industriales: con 1024 tokens de contexto y respuesta en inglés, chino o coreano, sirve para consultas cortas sin conexión a la nube.
- Prototipado de pipelines QNN: el paquete incluye `run_qnn_llm.py` y binarios listos para usar, lo que permite validar cuantización W4A16 y caché KV UINT8 antes de compilar modelos propios.
- Evaluación de latencia en NPU para aplicaciones de voz o interfaz: el throughput medido (2,84 tokens/s en tg32 y 58,38 tokens/s en pp128 sobre QCS6490) da una referencia realista para dimensionar velocidades de respuesta.
- Investigación en cuantización de LLM: la técnica de reutilizar un juego de 22 capas en dos bucles ofrece un caso concreto para estudiar el impacto en precisión (la build acierta 6/8 frente a 8/8 del original).
- Enseñanza y demostraciones de inferencia en el borde: la instalación con `pip` y un único comando permite montar una demo reproducible de ejecución de LLM en NPU sin GPU ni servidor.

## Benchmarks y rendimiento

El autor publica una única fila de medición en hardware, sin comparativa frente a otros modelos cuantizados.

| Hardware | Precisión | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing (Hexagon HTP v68, burst) | W4A16 + UINT8 KV + W8 head | 2.097 MB / 1.598 MB | 58,38 | 2,84 | 426 MB / 58,3 °C |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de calidad es la prueba interna: 6 de 8 preguntas correctas frente a 8 de 8 del modelo base.

## Requisitos de hardware

- VRAM/RAM: no es un despliegue GPU; el tamaño de binario QNN es de 2.097 MB (AR=1) o 1.598 MB (AR=64), con un RSS en placa de 426 MB.
- GPU recomendadas: no aplica. El paquete está compilado para Qualcomm Hexagon HTP v68 (QCS6490 DragonWing); no está documentado en otras NPU.
- GPU de consumo: no aplica. Como alternativa en GPU, habría que acudir al modelo base Nanbeige/Nanbeige4.3-3B y cuantizarlo aparte.
- Despliegue: ONNX Runtime con el proveedor `onnxruntime-qnn`. El ejemplo del autor instala `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`, descarga el repo con `hf download` y ejecuta `python3 nanbeige-qc/run_qnn_llm.py --prompt "..."`. Con `fastrpc` 1.0.7 en la placa se añade `sudo apt install fastrpc-dev`.
- Latencia y throughput: medidos en QCS6490 DragonWing a `ctx_len=1024`: 58,38 tokens/s en prefill de 128 tokens (pp128) y 2,84 tokens/s en generación de 32 tokens (tg32).

## Comparativa con modelos similares

No se dispone de datos publicados de otros modelos cuantizados comparables en la información proporcionada. Como referencia directa, el propio modelo base Nanbeige/Nanbeige4.3-3B ofrece su rendimiento sin cuantizar:

| Modelo | Parámetros | Contexto | Precisión de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-QC (esta build) | 3B | 1024 | W4A16 + W8 LM head + UINT8 KV | Apache-2.0 | Hugging Face, ONNX Runtime QNN (NPU Hexagon) |
| Nanbeige/Nanbeige4.3-3B | 3B | No disponible | Pesos originales | Apache-2.0 | Hugging Face |
| Otras QNN builds de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Precisión degradada: el autor indica que esta build responde con menos exactitud que el original (6/8 frente a 8/8 en su prueba corta) y que será sustituida por una versión corregida.
- Restricción de contexto: la ventana está fijada a 1024 tokens; no sirve para tareas que requieran contexto largo.
- Restricción de hardware: los binarios QNN son específicos de Hexagon HTP v68; no son portables a GPU ni a otras NPU sin recompilar.
- Inestabilidad documentada: el changelog del 29 de diciembre de 2026 avisa de que esta build puede detenerse por un error de memoria y hay que reiniciarla; además, el runner sustituido evita el bloqueo de la placa que podía causar la versión anterior cuando la NPU rechazaba un fichero de pesos.
- Riesgo de alucinación: no se documenta ninguna evaluación de fiabilidad factual, y el modelo base es de 3B, con la tendencia habitual a inventar datos en tareas complejas.
- Idiomas: solo inglés, chino y coreano; no hay soporte declarado de español.
- Licencia: Apache-2.0 permite uso comercial con atribución; hay que revisar el fichero NOTICE por si incluye avisos adicionales del modelo base.
- Estado del proyecto: es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; los nombres Dragonwing, Hexagon y Qualcomm son marcas registradas de Qualcomm Incorporated.
- Cobertura funcional limitada: no hay tool calling, agentes ni visión documentados, por lo que no debe plantearse como sustituto de un modelo generalista en pipelines de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-QC
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md y NOTICE incluidos en el repositorio de Hugging Face

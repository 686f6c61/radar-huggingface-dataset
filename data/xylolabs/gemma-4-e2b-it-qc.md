# Xylolabs/gemma-4-E2B-it-QC

## Resumen

`Xylolabs/gemma-4-E2B-it-QC` es una distribucion cuantizada del modelo `google/gemma-4-E2B-it` empaquetada como context binaries de QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. El autor, Xylolabs, parte de la revision `4adf15748de9` del modelo base y genera binarios optimizados para el runtime `onnxruntime-qnn`, con el objetivo de habilitar inferencia de un modelo de lenguaje de 2B parametros en hardware movil y de borde con aceleracion NPU.

El modelo conserva la arquitectura del base: un decoder de 35 capas con atencion hibrida (sliding window y atencion completa) y Per-Layer Embeddings (PLE). La cuantizacion aplicada es W4A16 para los pesos lineales con PLE en INT8, y la longitud de contexto configurada en los binarios es de 1024 tokens. El repositorio ocupa 5,6 GB e incluye los binarios QNN junto con un script de inferencia (`run_gemma4_qc.py`).

Su relevancia radica en que demuestra un flujo de despliegue de LLMs en NPUs Hexagon con metricas medidas sobre un QCS6490 DragonWing, un SoC de gama media para dispositivos de borde, donde el modelo alcanza 218,46 tokens/s en prefill (`pp128`) y 7,52 tokens/s en generacion (`tg32`) con un consumo de memoria RSS de 488 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 35 capas con atencion hibrida sliding/full y Per-Layer Embeddings (PLE) |
| Parametros totales | 2B (serie E2B del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos lineales en 4 bits, activaciones en 16 bits) + INT8 para PLE |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | Apache-2.0 (heredada de google/gemma-4-E2B-it) |
| Formato de pesos | QNN context binaries (ONNX Runtime QNN EP), libreria `onnxruntime` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `google/gemma-4-E2B-it`: un decoder autoregresivo de 35 capas que combina atencion con ventana deslizante (sliding window attention) y atencion completa en capas seleccionadas, junto con Per-Layer Embeddings (PLE), una tecnica que introduce representaciones de embedding adicionales por capa para mejorar la capacidad efectiva del modelo sin incrementar proporcionalmente el coste de atencion. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La contribucion especifica de esta ficha es la cuantizacion y compilacion para NPU: los pesos lineales se cuantizan a W4A16 (4 bits con escalas en 16 bits), el modulo PLE se mantiene en INT8 y el modelo se compila a context binaries de QNN para el Hexagon Tensor Processor (HTP v68). El contexto queda fijado a 1024 tokens en los binarios. El repositorio incluye variantes de binario con distinto factor de autoregresion (`AR=1` y `AR=64`), lo que permite intercambiar latencia por throughput en generacion.

## Capacidades

- Generacion de texto autoregresiva en ingles, coreano, chino, japones y otros idiomas multilingues.
- Razonamiento y respuesta a instrucciones, al estar basado en la variante `-it` (instruction-tuned) del modelo base.
- Ejecucion en NPU Hexagon mediante `onnxruntime-qnn`, con soporte de los modos de ejecucion del HTP (incluido `burst`).
- Generacion con contexto de hasta 1024 tokens por peticion.
- Soporte de variantes de binario con `AR=1` (autoregresivo paso a paso) y `AR=64` (generacion en bloques de 64 tokens).
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes en dispositivos de borde: el modelo puede ejecutarse integramente en la NPU de un SoC Qualcomm como el QCS6490, lo que permite asistentes de voz o texto sin conexion a la nube, con un consumo de memoria de 488 MB y temperaturas de 53,6 °C medidas en el dispositivo.
- Chat local en terminales industriales o IoT: con 1024 tokens de contexto y licencia Apache-2.0, es adecuado para tareas de resumen de telemetria, clasificacion de incidencias o generacion de respuestas cortas en entornos sin conectividad.
- Procesamiento de texto en camaras y dispositivos de vision: al liberar la CPU y la GPU del SoC, la inferencia en NPU permite ejecutar el LLM en paralelo con pipelines de vision por computador.
- Prototipado de aplicaciones moviles con ONNX Runtime: el repositorio incluye `run_gemma4_qc.py` y un flujo de descarga via `huggingface-hub`, lo que facilita la integracion en aplicaciones Android o Linux embebido que ya usen `onnxruntime-qnn`.
- Generacion de texto multilingue en mercados asiaticos: el modelo base soporta ingles, coreano, chino y japones, lo que lo hace util para interfaces de usuario localizadas en dispositivos de borde.
- Evaluacion de rendimiento de NPUs Hexagon: los binarios y las metricas publicadas (`pp128` de 218,46 tokens/s y `tg32` de 7,52 tokens/s) sirven como referencia para comparar configuraciones de cuantizacion y modos del HTP en proyectos de despliegue.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + INT8 PLE | 1,38 GB / 984 MB | 218,46 | 7,52 | 488 MB / 53,6 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el binario ocupa 1,38 GB en la variante `AR=1` y 984 MB en la variante `AR=64`; el RSS medido durante la inferencia es de 488 MB.
- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm, probado sobre un QCS6490 DragonWing. No esta pensado para GPU de escritorio ni para CPU generica, ya que los pesos estan compilados como context binaries de QNN.
- GPU recomendadas: no aplica; el despliegue es sobre NPU Qualcomm. No se proporcionan requisitos para A100, H100 o RTX 4090.
- Cabe en hardware de borde (SoC QCS6490), no en GPU consumer convencional mediante este formato.
- Opciones de despliegue: `onnxruntime` con el execution provider `onnxruntime-qnn`, mas `numpy`, `tokenizers` y `huggingface-hub` para la descarga. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 218,46 tokens/s en prefill de 128 tokens (`pp128`) y 7,52 tokens/s en generacion de 32 tokens (`tg32`), medidos en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-QC | 2B | 1024 tokens | QNN context binaries (NPU Hexagon) | Apache-2.0 | Cuantizado W4A16 + INT8 PLE |
| google/gemma-4-E2B-it | 2B | no disponible | Pesos originales (safetensors, presumiblemente) | Apache-2.0 | Modelo base sin cuantizar |
| Alternativas de 2B para borde | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base `google/gemma-4-E2B-it`, del que este repositorio es una version cuantizada y compilada para NPU.

## Limitaciones y advertencias

- El contexto esta limitado a 1024 tokens en los binarios QNN, muy por debajo de lo habitual en modelos de su categoria; no es adecuado para tareas que requieran ventanas largas.
- Los binarios estan compilados especificamente para la NPU Hexagon HTP v68; no son portables a GPU, CPU generica ni a otras generaciones de NPU sin recompilacion.
- La cuantizacion W4A16 y el PLE en INT8 pueden degradar la calidad respecto al modelo base en tareas de razonamiento o generacion precisa; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- Riesgo de alucinacion inherente a un modelo de 2B parametros; no se han publicado tasas de alucinacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 heredada del modelo base, lo que permite uso comercial; debe consultarse el archivo `NOTICE` del repositorio para condiciones adicionales.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-QC
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Revision del modelo base referenciada: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Repositorio de assets y herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Aviso de licencia (referenciado en la model card): NOTICE dentro del repositorio de Hugging Face

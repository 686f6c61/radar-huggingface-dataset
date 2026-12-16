# Xylolabs/SmolVLM-500M-Instruct-QC

## Resumen

SmolVLM-500M-Instruct-QC es una version cuantizada del modelo multimodal SmolVLM-500M-Instruct de Hugging Face, empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. La publica Xylolabs como proyecto comunitario independiente, no afiliado a Qualcomm, y su objetivo es permitir la inferencia de un modelo vision-lenguaje de 500 millones de parametros directamente sobre aceleradores Hexagon HTP en dispositivos edge.

El paquete incluye dos componentes separados: un codificador visual cuantizado a W8A16 con resolucion de entrada de 512x512 y un decodificador de texto tambien en W8A16 con cache KV en UINT8 y longitud de contexto de 1024 tokens. Todo se distribuye como modelos ONNX ejecutables con el proveedor onnxruntime-qnn, lo que facilita el despliegue en placas con SoC Qualcomm sin necesidad de recompilar el grafo.

Su relevancia actual radica en que demuestra que un VLM de 500M puede ejecutarse en una NPU de bajo consumo (QCS6490) con latencias de cientos de milisegundos para la torre visual y decenas de tokens por segundo en generacion, abriendo la puerta a aplicaciones de vision por computador con descripcion en lenguaje natural en dispositivos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (encoder visual + decoder de texto transformer) |
| Parametros totales | 500M (modelo base SmolVLM-500M-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (decoder de texto) |
| Tipos de cuantizacion | W8A16 (encoder y decoder), KV cache UINT8 |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (QNN context binaries) |
| Resolucion de vision | 512x512 |
| Libreria de inferencia | onnxruntime / onnxruntime-qnn |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68 en benchmarks) |
| Tamano del repo | 0.9 GB |

## Arquitectura y entrenamiento

El modelo base SmolVLM-500M-Instruct sigue una arquitectura de vision-lenguaje compuesta por una torre visual que codifica imagenes de 512x512 y un decodificador de texto tipo transformer que consume las representaciones visuales junto con el prompt textual. La version QC no modifica la arquitectura: reempaqueta el modelo base en dos binarios QNN independientes, uno para el vision tower (154.7 MB en W8A16) y otro para el text decoder (366.9 MB con autoregresion AR=1, W8A16 y KV cache UINT8).

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO en el modelo base dentro de la informacion proporcionada. La innovacion tecnica destacable de esta variante es la cuantizacion especifica para Hexagon HTP con precision mixta W8A16 y cache KV en UINT8, orientada a minimizar el consumo de memoria (RSS de 120 MB reportado) y mantener temperaturas bajas (46.5 °C) en placas embebidas.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text).
- Descripcion de imagenes y respuesta a preguntas visuales en ingles.
- Razonamiento visual basico sobre escenas de 512x512.
- Ejecucion en NPU Hexagon mediante onnxruntime-qnn, sin GPU.
- Inferencia autoregresiva con contexto de 1024 tokens.
- Soporte de cuantizacion W8A16 y KV cache UINT8 para reducir huella de memoria.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Descripcion automatica de imagenes en dispositivos edge: el modelo puede recibir una imagen de 512x512 y generar una descripcion en ingles ejecutandose integramente en la NPU Hexagon, con 475.6 ms de latencia en la torre visual y 25.61 tokens/s en generacion, adecuado para camaras inteligentes o wearables.
- Asistencia visual para personas con discapacidad visual: integrado en gafas o dispositivos portatiles con SoC Qualcomm, el modelo responde a preguntas sobre el entorno en ingles con un consumo de memoria de 120 MB RSS.
- Inspeccion industrial en planta: clasificacion y descripcion de piezas o defectos en lineas de produccion donde no hay GPU disponible, aprovechando la NPU del SoC y el bajo consumo termico (46.5 °C).
- Analisis de documentos escaneados en kioscos o terminales de autoservicio: el modelo puede leer imagenes de formularios o etiquetas y generar respuestas textuales en ingles con contexto de 1024 tokens.
- Robotica movil de bajo coste: percepcion visual con descripcion en lenguaje natural para drones o robots con QCS6490, donde el peso del modelo (0.9 GB de repo) y la ejecucion en NPU permiten prescindir de GPU.
- Prototipado de aplicaciones VLM en Android/embedded: desarrolladores que quieran validar flujos image-text-to-text en hardware Qualcomm pueden usar el script run_smolvlm_qc.py incluido para pruebas rapidas con imagenes y prompts en ingles.
- Investigacion en cuantizacion para NPU: el paquete sirve como referencia reproducible de W8A16 + KV UINT8 sobre Hexagon HTP v68, con benchmarks publicados en BENCHMARKS.md.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, vision 512x512 + texto ctx_len=1024):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 154.7 MB | 475.6 ms | 120 MB / 46.5 °C |
| Text decoder | QCS6490 DragonWing | W8A16 + UINT8 KV | 366.9 MB (AR=1) | pp128 360.11 / tg32 25.61 tokens/s | 120 MB / 46.5 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; los datos anteriores son exclusivamente de rendimiento en hardware Qualcomm.

## Requisitos de hardware

- VRAM/RAM: no aplica GPU; el despliegue es sobre NPU Hexagon. El repo ocupa 0.9 GB y el RSS reportado en ejecucion es de 120 MB.
- Hardware objetivo: Qualcomm Hexagon NPU, con benchmarks validados en QCS6490 DragonWing (HTP v68).
- GPU recomendadas: no aplica; el modelo esta empaquetado para onnxruntime-qnn, no para CUDA ni ROCm.
- Cabe en consumer GPU: no procede; el formato QNN no es ejecutable en GPU de consumo.
- Opciones de despliegue: onnxruntime con proveedor onnxruntime-qnn; el repositorio incluye run_smolvlm_qc.py para inferencia directa.
- Latencia y throughput: vision tower 475.6 ms por imagen 512x512; text decoder pp128 360.11 tokens/s en prefill y tg32 25.61 tokens/s en generacion, en QCS6490 con modo burst.
- Dependencias: onnxruntime, onnxruntime-qnn, numpy, tokenizers, pillow, huggingface-hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLM-500M-Instruct-QC (este) | 500M | 1024 tokens | ONNX QNN / Hexagon NPU | Apache-2.0 | Hugging Face (Xylolabs) |
| SmolVLM-500M-Instruct (base) | 500M | no disponible en la informacion | PyTorch / safetensors, GPU o CPU | Apache-2.0 | Hugging Face (HuggingFaceTB) |
| SmolVLM-256M-Instruct | 256M | no disponible en la informacion | PyTorch / safetensors | Apache-2.0 | Hugging Face (HuggingFaceTB) |

La comparativa se limita a la familia SmolVLM porque no se dispone de datos de otros VLM cuantizados para Hexagon en la informacion proporcionada. Frente al modelo base, la variante QC sacrifica portabilidad (solo Hexagon) a cambio de ejecucion en NPU con cuantizacion W8A16 y KV UINT8; frente a SmolVLM-256M, duplica parametros manteniendo el mismo pipeline image-text-to-text.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- Contexto limitado a 1024 tokens, insuficiente para conversaciones largas o documentos extensos.
- Resolucion de vision fija a 512x512; imagenes de mayor resolucion deben redimensionarse.
- Exclusivo para NPU Qualcomm Hexagon (QNN); no ejecutable en GPU NVIDIA/AMD ni en CPU generica con este paquete.
- Riesgo de alucinacion inherente a un VLM de 500M; la calidad de descripcion sera inferior a modelos de mayor tamano.
- No se documenta soporte de tool calling, agentes ni function calling, lo que limita su uso en pipelines complejos.
- Licencia Apache-2.0 heredada del modelo base; el uso comercial esta permitido, pero debe revisarse NOTICE para atribuciones.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.
- Los benchmarks publicados son solo de rendimiento en un SoC concreto (QCS6490); no hay datos de calidad ni de otros SoC Hexagon.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolVLM-500M-Instruct-QC
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: referenciado en la model card dentro del repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible)
- NOTICE: referenciado en la model card dentro del repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible)

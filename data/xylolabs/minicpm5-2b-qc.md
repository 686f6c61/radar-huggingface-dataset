# Xylolabs/MiniCPM5-2B-QC

## Resumen

MiniCPM5-2B-QC es una version cuantizada del modelo openbmb/MiniCPM5-2B preparada por Xylolabs para ejecutarse en las NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor QNN. El repositorio no contiene pesos en safetensors ni GGUF, sino binarios de contexto QNN compilados para el acelerador HTP (Hexagon Tensor Processor), lo que permite inferencia local de un modelo de 2.000 millones de parametros en hardware movil y de borde.

La cuantizacion aplica W4A16 a los pesos, con una cabeza LM de 8 bits y una cache KV de 8 bits limitada a `ctx_len=1024`. El modelo base, MiniCPM5-2B, esta orientado a generacion de texto y cubre ingles, chino y coreano. Su relevancia actual radica en que demuestra que un transformer de 2B puede ejecutarse a velocidades utilizables (287 tokens/s de prefill y 10,54 tokens/s de generacion en un QCS6490) en una plataforma de bajo consumo.

El proyecto se distribuye bajo licencia Apache-2.0 heredada del modelo base y se presenta como un proyecto comunitario independiente, sin afiliacion con Qualcomm. El repositorio ocupa 2,8 GB y acumula 289 descargas desde su creacion el 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B; no se detalla en la informacion disponible si es denso o MoE) |
| Parametros totales | 2.000 millones (segun la denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los binarios QNN) |
| Tipos de cuantizacion | W4A16 en pesos, cabeza LM en 8 bits, cache KV en 8 bits (UINT8) |
| Idiomas soportados | Ingles, chino, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN); no se distribuyen safetensors ni GGUF |
| Libreria | onnxruntime (proveedor onnxruntime-qnn) |
| Hardware objetivo | NPU Qualcomm Hexagon (HTP), probado en QCS6490 DragonWing (HTP v68) |
| Tamano del repositorio | 2,8 GB |
| Binario medido | 1.288,2 MB (AR=1) / 1.025,2 MB (AR=64) |

## Arquitectura y entrenamiento

El modelo base es openbmb/MiniCPM5-2B, un transformer de 2.000 millones de parametros. La version QC no reentrena el modelo: parte de un checkpoint concreto del modelo base (revision `42433e90dad9`) y lo transforma en binarios de contexto QNN compatibles con el HTP de Qualcomm, con pesos cuantizados a 4 bits (W4A16), cabeza LM de 8 bits y cache KV en UINT8. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion principal de esta ficha es de despliegue, no de arquitectura: la compilacion a binarios QNN con dos variantes de atencion autoregresiva (`AR=1` para generacion token a token y `AR=64` para procesamiento en bloque) reduce el peso en memoria a entre 1.025 y 1.288 MB y permite ejecutar el modelo en modo `burst` sobre el Hexagon. La cache KV de 8 bits y la ventana de 1024 tokens son las concesiones necesarias para encajar en la memoria y el ancho de banda de una NPU de borde.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento y respuesta a preguntas de proposito general (el modelo card cita como ejemplo "What is the capital of France?").
- Ejecucion local en NPU Qualcomm mediante ONNX Runtime QNN, sin depender de GPU discreta.
- Inferencia con dos modos de atencion: `AR=1` (decodificacion token a token) y `AR=64` (bloques de 64 tokens).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- No se documenta comportamiento multilingue fuera de los tres idiomas listados.

## Casos de uso

- Asistentes conversacionales en dispositivos moviles y de borde: el modelo cabe en 1,0-1,3 GB y se ejecuta en la NPU Hexagon de un QCS6490 con un RSS de 181 MB, lo que permite asistentes locales sin conexion a la nube.
- Procesamiento de texto en tiempo real sobre streams de sensores o registros: con 287 tokens/s de prefill en `pp128`, es viable clasificar o resumir lotes cortos de texto conforme llegan.
- Generacion de respuestas en aplicaciones de automocion o robotica industrial basadas en QCS6490/Dragonwing: el consumo y la temperatura medidas (58,3 C) son compatibles con carcasas cerradas y presupuestos termicos ajustados.
- Prototipado de pipelines ONNX Runtime QNN: el repositorio incluye `run_qnn_llm.py` y un prompt de inicio rapido para agentes de codigo, lo que facilita validar el flujo QNN antes de portar modelos mayores.
- Traduccion y resumen de documentos breves entre ingles, chino y coreano en kioscos o terminales de atencion al publico, aprovechando los tres idiomas soportados y la ventana de 1024 tokens.
- Evaluacion comparativa de cuantizacion W4A16 + KV UINT8 en hardware Qualcomm: el repositorio `XylolabsInc/npu-benchmarks` y `BENCHMARKS.md` permiten reproducir metricas de precision y rendimiento frente a otras configuraciones.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 1.288,2 MB / 1.025,2 MB | 287,00 | 10,54 | 181 MB / 58,3 C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon (HTP) compatible con el runtime QNN; el unico dispositivo con metricas publicadas es el QCS6490 DragonWing (HTP v68).
- Memoria: el binario ocupa 1.288,2 MB en modo `AR=1` y 1.025,2 MB en modo `AR=64`; el RSS medido durante la ejecucion es de 181 MB.
- No cabe en GPU consumer ni en GPU de centro de datos: los pesos estan compilados como binarios de contexto QNN especificos de Hexagon y no se distribuyen en safetensors ni GGUF para vLLM, llama.cpp u Ollama.
- Opciones de despliegue: ONNX Runtime con el paquete `onnxruntime-qnn`, mas `numpy`, `tokenizers<1` y `huggingface-hub` para la descarga. El script `run_qnn_llm.py` del repositorio ejecuta la inferencia.
- Rendimiento medido: 287,00 tokens/s de prefill en `pp128` y 10,54 tokens/s de generacion en `tg32`; temperatura de 58,3 C en modo `burst`.
- No se documentan requisitos de sistemas operativos, versiones de firmware QNN ni latencias por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formato | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-QC | 2B | 1024 | W4A16 + KV UINT8, binarios QNN | NPU Qualcomm Hexagon | Apache-2.0 | Hugging Face (289 descargas) |
| openbmb/MiniCPM5-2B | 2B | no disponible | pesos originales del modelo base | GPU/CPU generica | Apache-2.0 | Hugging Face |
| Otros modelos de 2B para NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion disponible no incluye otros modelos cuantizados para QNN ni resultados de calidad que permitan contrastar rendimiento.

## Limitaciones y advertencias

- Ventana de contexto de solo 1024 tokens: insuficiente para conversaciones largas, resumen de documentos extensos o RAG con muchos fragmentos.
- Solo tres idiomas soportados (ingles, chino, coreano); no se documenta rendimiento en castellano.
- La cuantizacion W4A16 con cache KV de 8 bits puede degradar la calidad respecto al modelo base; no se publican metricas de perplexity ni de benchmarks de calidad para cuantificar la perdida.
- Riesgo de alucinacion propio de un modelo de 2B sin datos de evaluacion publicados en esta ficha.
- Los binarios QNN son especificos de la NPU Hexagon y de la version del runtime: no son portables a GPU, CPU ni a otras generaciones de HTP sin recompilacion.
- El repositorio no distribuye pesos en safetensors ni GGUF, por lo que no puede usarse directamente con vLLM, llama.cpp, Ollama o TGI.
- Licencia Apache-2.0 heredada del modelo base; se debe revisar el fichero NOTICE del repositorio para obligaciones de atribucion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se documentan politicas de seguridad, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Revision del modelo base usada: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-2b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion BFP-GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE (en el repositorio de Hugging Face)
- Aviso de marcas: NOTICE (en el repositorio de Hugging Face)

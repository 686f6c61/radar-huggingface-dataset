# Xylolabs/LFM2.5-VL-3B-QC

## Resumen

LFM2.5-VL-3B-QC es una cuantizacion del modelo multimodal LiquidAI/LFM2.5-VL-3B, publicada por Xylolabs el 16 de diciembre de 2026, orientada a la ejecucion sobre la NPU Hexagon de Qualcomm integrante de los SoC DragonWing. El modelo original es un modelo de 3.000 millones de parametros con capacidades de vision y lenguaje (pipeline image-text-to-text); esta version lo convierte en binarios de contexto QNN consumibles mediante onnxruntime-qnn.

El problema que resuelve es llevar un modelo vision-lenguaje de 3B a hardware de borde con una NPU dedicada (Hexagon HTP v68 en el caso reportado), sin GPU ni servidor, limitando el contexto a 1024 tokens y la resolucion de vision a 384x384. Es relevante ahora porque permite ejecutar inferencia multimodal en dispositivos integrados mediante cuantizacion heterogenea: el tower de vision en W8A16 y el decodificador de texto en W4A16 con KV cache UINT8, con un peso total de la biblioteca del orden de 3,9 GB.

El autor reporta despliegue funcional en un QCS6490 DragonWing con decodificacion de imagen en 776,7 ms y generacion de texto a 9,66 tokens/s en `tg32`, lo que lo situa en el rango de aplicaciones de borde y prototipado industrial, no de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card de la cuantizacion (modelo base LiquidAI/LFM2.5-VL-3B; tower de vision + decodificador de texto) |
| Parametros totales | 3.000 millones (segun denominacion del modelo base); no se desglosa la distribucion en la ficha |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 1024 tokens en esta version cuantizada (`ctx_len=1024`) |
| Tipos de cuantizacion | Vision tower: W8A16; text decoder: W4A16 con KV cache UINT8 |
| Idiomas soportados | ingles (`en`), coreano (`ko`), multilingue |
| Licencia | `lfm1.0` (LFM Open License v1.0) |
| Formato de pesos | binarios de contexto QNN sobre ONNX Runtime (libreria `onnxruntime`, backend `onnxruntime-qnn`); vision tower 601,7 MB, decodificador 1492,2 MB en `AR=1`; repo total 3,9 GB |

## Arquitectura y entrenamiento

La ficha describible corresponde a la cuantizacion de LiquidAI/LFM2.5-VL-3B (commit base `35a118d938ce`). Se conserva la estructura multimodal del modelo original: un tower de vision que codifica la imagen y un decodificador de texto autoregresivo que consume los embeddings visuales junto con el prompt textual. No se dispone en la informacion proporcionada de detalles del esquema de atencion (estandar, lineal o hibrido), del numero de capas ni del dimensionado de las cabezas del modelo base.

Sobre el proceso de entrenamiento del modelo original no hay detalles en la ficha: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o destilacion. La aportacion tecnica de esta publicacion es la cuantizacion especifica para la NPU: pesos y grafo compilados a binarios de contexto QNN, con cuantizacion diferenciada por modulo (W8A16 en vision, W4A16 con KV cache cuantizada UINT8 en texto) y un runner Python (`run_lfm2_vl_qc.py`) que gestiona la carga de ficheros y reporta los que omite si faltan en el directorio local.

## Capacidades

- Generacion de texto a partir de una imagen y un prompt (pipeline image-text-to-text).
- Descripcion de imagenes y respuesta a preguntas visuales en un unico turno o pocos turnos, limitado a 1024 tokens de contexto.
- Procesamiento de imagenes a resolucion 384x384.
- Soporte multilingue limitado a ingles, coreano y declaracion generica de `multilingual`.
- Ejecucion en NPU Hexagon mediante ONNX Runtime QNN, sin necesidad de GPU.
- Llamada a herramientas, agentes y razonamiento multi-paso: no disponible (no documentado en la informacion proporcionada).
- Modo de razonamiento explicito o etiquetas think: no disponible.

## Casos de uso

- Inspeccion visual en dispositivos industriales integrados: un SoC DragonWing con Hexagon puede ejecutar la codificacion de una imagen de 384x384 en 776,7 ms y responder a una solicitud de descripcion o clasificacion; es adecuado cuando no se dispone de GPU ni conectividad a la nube y el requisito de contexto cabe en 1024 tokens.
- Asistencia al operario en planta (mantenimiento, lectura de etiquetas): el modelo recibe una captura de camara y devuelve una respuesta textual breve; el limite de contexto obliga a formularios concisos y respuestas cortas, lo que encaja con consultas puntuales.
- Prototipado de funciones de accesibilidad (descripcion de escena para usuario, lectura de texto visible): la latencia de codificacion de la vision (~0,78 s) y de decodificacion (~10 tokens/s en `tg32`) permite respuestas de dos o tres frases en menos de un segundo adicional.
- Evaluacion de cuantizacion en NPU para equipos de plataforma: el paquete incluye runner y benchmarks publicados (`BENCHMARKS.md`, `XylolabsInc/npu-benchmarks`), y sirve de base reproducible para medir precision y throughput de W8A16/W4A16 en Hexagon HTP v68.
- Automatizacion de flujos documentales de bajo volumen (escaneo de documentos con pregunta-respuesta acotada): la ventana de 1024 tokens restringe el alcance, por lo que es apto para extraer un campo o una conclusion por imagen.
- Integracion en pipelines de borde con agentes de codigo: la propia model card propone un prompt para que un agente de codigo levante el entorno con `onnxruntime-qnn` y ejecute `run_lfm2_vl_qc.py`, util para entornos de evaluacion automatica y verificacion de compatibilidad.
- Difusion y revisión visual en ingles y coreano: el modelo declara esos dos idiomas, por lo que puede usarse en aplicaciones de etiquetado o asistencia en esos mercados, sin garantias documentadas para castellano.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / latencia | RSS / Temperatura |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 601,7 MB | 776,7 ms | 226 MB / 48,0 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 1492,2 MB (`AR=1`) | `pp128` 61,14 tokens/s; `tg32` 9,66 tokens/s | 226 MB / 48,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC con Qualcomm Hexagon NPU, probado en QCS6490 DragonWing (Hexagon HTP v68) en modo `burst`.
- Tamano de binarios: vision tower 601,7 MB (W8A16) y decodificador de texto 1492,2 MB (W4A16, `AR=1`); directorio de descarga completo 3,9 GB.
- Consumo de memoria: RSS de 226 MB reportado durante la ejecucion, temperatura de 48,0 °C.
- Cabida en GPU de consumo: no aplica como destino principal (el backend es QNN); no consta version GGUF ni ejecucion en GPU convencional en la informacion disponible.
- Despliegue: ONNX Runtime con el paquete `onnxruntime-qnn` (requiere `onnxruntime`, `numpy`, `tokenizers<1`, `pillow`, `huggingface-hub`); en la placa, `fastrpc` 1.0.7 y `fastrpc-dev`. vLLM, llama.cpp, Ollama y TGI no estan soportados para este backend QNN segun la informacion disponible.
- Throughput reportado: `pp128` 61,14 tokens/s y `tg32` 9,66 tokens/s en el QCS6490; latencia de vision de 776,7 ms por imagen de 384x384.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-VL-3B-QC (este) | 3B (modelo base) | 1024 | ONNX Runtime QNN, NPU Hexagon | `lfm1.0` | Hugging Face, repo de 3,9 GB |
| LiquidAI/LFM2.5-VL-3B | 3B | no disponible en esta ficha | ONNX/otro (modelo original) | `lfm1.0` | Hugging Face |
| Alternativas de otros fabricantes en la categoria vision-lenguaje 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto recortado a 1024 tokens en esta cuantizacion: no apta para razonamiento largo, RAG con documentos extensos ni conversaciones multi-turno amplias.
- Vision limitada a 384x384: las imagenes se reducen antes de la codificacion, lo que degrada tareas de OCR fino, lectura de texto pequeno y deteccion de objetos pequenos.
- Cuantizacion W4A16 en el decodificador y UINT8 en la KV cache: introduce perdida de precision frente al modelo original; no se han publicado medidas de degradacion en benchmarks de calidad.
- Riesgo de alucinacion en descripciones visuales no comprobado: no hay evaluaciones de fidelidad ni anti-alucinacion en la informacion disponible.
- Cobertura idiomatica limitada: se declaran ingles y coreano; el castellano no esta en la lista de idiomas, por lo que no se recomienda asumir calidad en espanol.
- Restricciones de licencia: LFM Open License v1.0; deben revisarse las condiciones de uso comercial y las obligaciones de atribucion en el fichero LICENSE/NOTICE antes de produccion. Es un proyecto comunitario independiente, sin afiliacion ni respaldo de Qualcomm.
- Advertencia tecnica del autor (changelog 2026-12-29): el runner sustituido (`run_lfm2_vl_qc.py`) podia colgar la placa si la NPU rechazaba un fichero de pesos; en la version actual termina con error e informa de los ficheros omitidos. Hay que verificar la version del runner.
- Requisito de ficheros completos: si falta un fichero en la descarga local, el runner lo omite y la ejecucion puede diferir de la configuracion de referencia.
- Dependencia de un stack muy especifico (`onnxruntime-qnn`, `fastrpc` 1.0.7, `tokenizers<1`): cualquier incompatibilidad de version bloquea el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-VL-3B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Commit del modelo base citado: https://huggingface.co/LiquidAI/LFM2.5-VL-3B/tree/35a118d938ce6d123ac2d371649f24a8efb69058
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/lfm2.5-vl-3b-qc/
- Benchmarks NPU del autor: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y referencia del toolchain: https://github.com/XylolabsInc/tensix-bfp-gptq

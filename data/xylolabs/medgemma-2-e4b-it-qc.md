# Xylolabs/medgemma-2-E4B-it-QC

## Resumen

medgemma-2-E4B-it-QC es una version cuantizada del modelo medico google/medgemma-2-E4B-it, publicada por Xylolabs el 17 de diciembre de 2026. Se distribuye como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN, no como pesos en safetensors o GGUF. El objetivo es llevar un modelo medico de 4B de parametros (denominacion "E4B") a hardware de borde con NPU, reduciendo el consumo de memoria a unos 2 GB.

El paquete contiene un decodificador de texto de 42 capas cuantizado en W4A16 con PLE (Per-Layer Embeddings) en INT8 y una longitud de contexto fijada en 1024 tokens. La cuantizacion permite ejecutar inferencia en un QCS6490 DragonWing con Hexagon HTP v68, con un rendimiento medido de 71,83 tokens/s en prefill (pp128) y 3,35 tokens/s en generacion (tg32).

Su relevancia actual radica en que es una de las pocas distribuciones de un modelo medico de Google adaptada especificamente a NPU de Qualcomm, un nicho creciente para dispositivos clinicos, wearables y equipos de diagnostico portatiles donde no hay GPU dedicada. La licencia Health AI Developer Foundations impone restricciones de uso que deben revisarse antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto transformer de 42 capas (derivado de google/medgemma-2-E4B-it) |
| Parametros totales | No disponible (la denominacion E4B del modelo base sugiere ~4B, pero no se confirma en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + INT8 PLE (Per-Layer Embeddings) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other", con restricciones en la seccion 3.2) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (no safetensors ni GGUF) |
| Libreria | onnxruntime / onnxruntime-qnn |
| Hardware objetivo | NPU Qualcomm Hexagon (HTP v68, modo burst) |
| Tamano del repositorio | 9,1 GB |
| Tamano de binarios | 2,72 GB (AR=1) / 2,08 GB (AR=64) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint google/medgemma-2-E4B-it (commit 394ee9f08c07), un modelo medico de la familia MedGemma de Google. La arquitectura subyacente es un decodificador transformer de 42 capas con PLE (Per-Layer Embeddings), una tecnica de Gemma que anade embeddings por capa para mejorar la calidad con un coste adicional de parametros reducido. En esta version, los embeddings PLE se mantienen en INT8 mientras que el resto de pesos se cuantizan a W4A16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base recibio RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas de la cuantizacion mas alla de la combinacion W4A16 + INT8 PLE y la compilacion a binarios de contexto QNN para Hexagon. El contexto queda limitado a 1024 tokens, lo que restringe tareas de razonamiento largo o conversaciones multi-turno extensas.

## Capacidades

- Generacion de texto en dominios medicos y de salud, heredada del modelo base MedGemma.
- Soporte de los idiomas ingles y coreano.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Inferencia en modo autoregresivo (AR=1) y con procesamiento por lotes (AR=64).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- No se documenta modo de pensamiento (etiquetas think) ni decodificacion especulativa.

## Casos de uso

- Asistente clinico en dispositivos de borde: el modelo puede responder preguntas medicas basicas en equipos con NPU Qualcomm (por ejemplo, QCS6490) sin conexion a la nube, gracias a su tamano de 2 GB y su ejecucion en Hexagon.
- Triaje preliminar en wearables y equipos portatiles: con un contexto de 1024 tokens, permite clasificar sintomas o responder consultas cortas en entornos con recursos limitados.
- Educacion medica en aplicaciones moviles: generacion de explicaciones y respuestas a preguntas de estudiantes en ingles o coreano, ejecutandose localmente en un smartphone o tableta con NPU Qualcomm.
- Integracion en sistemas de diagnostico asistido embebidos: el modelo puede actuar como componente de generacion de texto en pipelines de ONNX Runtime QNN dentro de un dispositivo medico certificado.
- Prototipado de aplicaciones de salud con privacidad por diseno: al ejecutarse en local, evita enviar datos de pacientes a servidores externos, lo que facilita el cumplimiento de normativas de proteccion de datos.
- Evaluacion de la cuantizacion W4A16 en NPU: investigadores pueden usar este paquete como referencia para medir el impacto de la cuantizacion de 4 bits en la calidad de un modelo medico frente al modelo base de Google.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la ejecucion en QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024).

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + INT8 PLE | 2,72 GB / 2,08 GB | 71,83 | 3,35 | 667 MB / 50,4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,08 a 2,72 GB de memoria para los binarios, con un RSS medido de 667 MB en ejecucion sobre QCS6490.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (por ejemplo, QCS6490 DragonWing). No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) porque los binarios son especificos de QNN.
- No cabe en consumer GPU convencional con este formato, ya que los pesos estan compilados para Hexagon; para GPU seria necesario usar el modelo base google/medgemma-2-E4B-it.
- Opciones de despliegue: ONNX Runtime con el proveedor de ejecucion onnxruntime-qnn, mediante el script run_gemma4_qc.py incluido en el repositorio.
- Latencia y throughput estimados: 71,83 tokens/s en prefill (pp128) y 3,35 tokens/s en generacion (tg32) en QCS6490, segun lo publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-E4B-it-QC | No disponible (~4B segun base) | 1024 | Binarios QNN para Hexagon | Health AI Developer Foundations | Hugging Face (158 descargas) |
| google/medgemma-2-E4B-it | No disponible (~4B segun base) | No disponible | Safetensors (modelo base) | Health AI Developer Foundations | Hugging Face (modelo base) |
| Otras cuantizaciones GGUF de MedGemma 2 E4B | No disponible | No disponible | GGUF | Health AI Developer Foundations | No confirmado en la informacion disponible |

La comparativa con alternativas de la misma categoria no se puede completar con datos verificados: la informacion proporcionada solo cubre el modelo base de Google y esta cuantizacion QNN.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para documentos clinicos largos o conversaciones multi-turno extensas.
- Solo soporta ingles y coreano; no se documenta castellano ni otros idiomas.
- El uso esta sujeto a la Health AI Developer Foundations Terms of Use, con restricciones de la seccion 3.2 y la Prohibited Use Policy; es obligatorio revisarlas antes de uso comercial o redistribucion.
- No es un dispositivo medico certificado ni sustituye el juicio clinico profesional; cualquier uso en salud debe pasar por validacion regulatoria.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente agravado por la cuantizacion W4A16; no se publican evaluaciones de calidad tras cuantizar.
- Dependencia estricta de hardware Qualcomm Hexagon; no es portable a GPU ni CPU sin recompilar desde el modelo base.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integracion en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-QC
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it/tree/394ee9f08c07a240872abc64a7b63e0bb8cbc13b
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia (Health AI Developer Foundations Terms of Use): https://developers.google.com/health-ai-developer-foundations/terms
- Archivo LICENSE del repositorio: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-QC/blob/main/LICENSE
- Archivo NOTICE: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-QC/blob/main/NOTICE
- BENCHMARKS.md: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-QC/blob/main/BENCHMARKS.md
- Prohibited Use Policy: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-QC/blob/main/PROHIBITED_USE_POLICY.md

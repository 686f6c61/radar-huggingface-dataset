# Xylolabs/Phi-4-mini-reasoning-QC

## Resumen

Phi-4-mini-reasoning-QC es una compilacion cuantizada en binarios de contexto QNN del modelo microsoft/Phi-4-mini-reasoning, orientada a la NPU Hexagon de Qualcomm. El modelo base es un decoder GQA de 32 capas y 3.8B parametros especializado en razonamiento; esta version lo convierte a ONNX Runtime con el backend QNN (onnxruntime-qnn) para ejecutarse sobre el HTP v68 de plataformas como el QCS6490 DragonWing. La cuantizacion aplicada es W8A16 con cache KV en UINT8 y una longitud de contexto de 1024 tokens.

El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, sin afiliacion con Qualcomm, y se distribuye bajo licencia MIT heredada del modelo base. Su relevancia practica esta en habilitar inferencia de un modelo de razonamiento de 3.8B en hardware de borde con NPU dedicada, algo poco habitual: la model card reporta 75.98 tokens/s en prefill (pp128) y 2.85 tokens/s en generacion (tg32) sobre el QCS6490, con un consumo de memoria RSS de 484 MB y 52.0 grados centigrados.

El repositorio ocupa 12.3 GB e incluye los binarios QNN, el script de ejecucion run_qnn_llm.py y documentacion de benchmarks. No esta pensado para servidores GPU, sino para despliegues en dispositivos con Hexagon NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA, 32 capas |
| Parametros totales | 3.8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W8A16 con cache KV en UINT8; compilado con 3-PD Multi-PD |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | ONNX Runtime con backend QNN (binarios de contexto QNN) |

## Arquitectura y entrenamiento

El modelo base es un decoder transformer de 32 capas con 3.8B parametros y atencion de consulta agrupada (GQA), disenado por Microsoft para tareas de razonamiento. Esta version no reentrena el modelo: lo cuantiza y lo compila a binarios de contexto QNN para ejecucion en la NPU Hexagon (HTP v68) mediante onnxruntime-qnn. La cuantizacion es W8A16 (pesos en 8 bits, activaciones en 16 bits) con cache KV en UINT8, y los binarios emplean un esquema 3-PD Multi-PD.

La model card no detalla los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos figuran como no disponibles. Tampoco se documentan innovaciones tecnicas especificas de la cuantizacion mas alla de los parametros W8A16, UINT8 KV y la configuracion Multi-PD.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base Phi-4-mini-reasoning.
- Razonamiento matematico y resolucion de ecuaciones (el ejemplo de uso de la model card es resolver `3x + 7 = 22`).
- Generacion de codigo y tareas de logica, segun las capacidades del modelo base.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos del repositorio.
- Inferencia en dispositivo con NPU Hexagon via ONNX Runtime y el backend QNN.
- Soporte de tool calling, agentes o modos de thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de razonamiento en dispositivos de borde: el modelo puede resolver problemas matematicos y logicos localmente en un QCS6490, sin conexion a la nube, gracias a su tamano de 3.8B y a los binarios QNN optimizados para la NPU.
- Aplicaciones industriales o IoT con requisitos de privacidad: al ejecutarse en el HTP v68 con 484 MB de RSS, es adecuado para entornos donde los datos no pueden salir del dispositivo.
- Prototipado de agentes de razonamiento en hardware Qualcomm: el script run_qnn_llm.py permite lanzar prompts directamente y validar flujos de razonamiento antes de portar a produccion.
- Educacion y tutoria interactiva en dispositivos embebidos: con 1024 tokens de contexto puede mantener sesiones cortas de resolucion de ejercicios paso a paso.
- Evaluacion de cuantizacion W8A16 frente al modelo base: util para investigadores que comparan calidad de razonamiento entre la version original y la compilada para NPU.
- Integracion en pipelines ONNX Runtime: al usar onnxruntime-qnn, puede encajarse en aplicaciones existentes que ya despliegan modelos ONNX en hardware Qualcomm.
- Generacion de texto en ingles y coreano en terminales de bajo consumo: los 2.85 tokens/s de generacion permiten respuestas breves en escenarios no interactivos o por lotes.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 3.85 GB / 3.24 GB | 75.98 | 2.85 | 484 MB / 52.0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a BENCHMARKS.md para el desglose completo de precision.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing); no esta pensado para GPU.
- Memoria: RSS medido de 484 MB en inferencia; los binarios ocupan 3.85 GB (AR=1) y 3.24 GB (AR=64).
- No cabe en GPU consumer en el sentido habitual: el formato es ONNX Runtime con backend QNN, no safetensors ni GGUF.
- Despliegue: onnxruntime y onnxruntime-qnn, con numpy, tokenizers y huggingface-hub para la descarga; ejecucion mediante run_qnn_llm.py.
- Latencia y throughput: 75.98 tokens/s en prefill (pp128) y 2.85 tokens/s en generacion (tg32) sobre QCS6490.
- Temperatura medida: 52.0 grados centigrados en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-QC | 3.8B | 1024 | ONNX/QNN | MIT | Compilado para NPU Hexagon |
| microsoft/Phi-4-mini-reasoning | 3.8B | no disponible | safetensors | MIT | Modelo base, sin cuantizar |
| Alternativas de 3-4B para razonamiento | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La unica comparacion directa disponible es con el modelo base microsoft/Phi-4-mini-reasoning, del que esta version hereda arquitectura, parametros y licencia, pero al que anade la compilacion QNN y la cuantizacion W8A16 con cache KV UINT8. No se proporcionan datos de otros modelos comparables.

## Limitaciones y advertencias

- Contexto reducido a 1024 tokens en los binarios QNN, muy inferior al que puede soportar el modelo base; limita conversaciones largas y documentos extensos.
- Solo ingles y coreano en los metadatos; no hay soporte declarado de castellano.
- La cuantizacion W8A16 puede degradar la precision del razonamiento frente al modelo base; no se publican benchmarks de calidad que lo cuantifiquen.
- Riesgo de alucinacion inherente a modelos de 3.8B, especialmente en tareas de razonamiento largo.
- Dependencia de hardware Qualcomm Hexagon HTP v68; no es portable a GPU o CPU sin reconvertir.
- Proyecto comunitario sin afiliacion con Qualcomm; el soporte y mantenimiento dependen de Xylolabs.
- Licencia MIT heredada del modelo base; revisar NOTICE y NOTICE.md para atribuciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-QC
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (dentro del repositorio de Hugging Face)
- Avisos legales: NOTICE y NOTICE.md (dentro del repositorio de Hugging Face)

# Xylolabs/Llama-3.1-8B-Instruct-QC

## Resumen

Llama-3.1-8B-Instruct-QC es una cuantizacion del modelo meta-llama/Llama-3.1-8B-Instruct empaquetada como binarios de contexto QNN para la NPU Qualcomm Hexagon. Lo publica Xylolabs, que mantiene una linea de herramientas propias ("tensix-bfp-gptq") y un repositorio de benchmarks de NPU; el artefacto se distribuye como repositorio de ONNX Runtime con la libreria `onnxruntime-qnn`.

El objetivo es ejecutar un decoder de 8B parametros en hardware movil y de borde con NPU Qualcomm, en lugar de en GPU o CPU: 32 capas con atencion GQA, cuantizacion W4A16, KV cache en UINT8 y ventana de contexto de 1024 tokens. Es relevante para desarrolladores que quieran inferencia local de un modelo de la familia Llama 3.1 sobre placas QCS6490 (Dragonwing) y similares, con la precaucion de que el contexto efectivo es muy corto frente a los 128k del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 32 capas con GQA (heredada de Llama-3.1-8B-Instruct) |
| Parametros totales | 8B (modelo base); peso del binario W4A16: 4,06 GB (AR=1) / 3,55 GB (AR=64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (limitada en el binario QNN; el modelo base soporta 128k) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + KV cache UINT8 |
| Idiomas soportados | en, ko, de, fr (segun etiquetas del repo) |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | Binarios de contexto QNN para Qualcomm Hexagon dentro de ONNX Runtime (`onnxruntime-qnn`); repo de 8,7 GB |

## Arquitectura y entrenamiento

La ficha es una conversión del checkpoint `meta-llama/Llama-3.1-8B-Instruct` (revision `0e9e39f249a1`). La arquitectura no cambia: decoder de 32 capas, GQA, prellenado y decodificacion autorregresiva estándar. Las modificaciones afectan solo al formato de ejecucion: los pesos se han cuantizado a W4A16 y la KV cache a UINT8, y se han compilado binarios de contexto QNN para la Hexagon NPU, con firma de ejecucion por lote de atencion (`AR=1` y `AR=64`).

No se detallan en la informacion disponible el metodo exacto de cuantizacion (menciona `tensix-bfp-gptq`, sin especificar calibracion ni algoritmo), la composicion del dataset de entrenamiento ni si hubo etapas adicionales de RLHF/DPO en esta conversión. El modelo base, Llama-3.1-Instruct, fue entrenado por Meta con ajuste instruccional, pero este artefacto no documenta un reentrenamiento proprio. Todas las mejoras de rendimiento del repo provienen de la compilacion para NPU: los graficos precompilados, la cuantizacion W4A16 y el uso de UINT8 en la KV cache.

## Capacidades

- Generacion de texto en modo chat/instrucciones, heredando el comportamiento del modelo base Llama-3.1-Instruct.
- Razonamiento y comprension de instrucciones en ingles, coreano, aleman y frances (idiomas declarados en el repo).
- Generacion y explicacion de codigo y resolucion de problemas matematicos basicos del modelo base.
- Tool calling / function calling segun la plantilla recibida; no hay documentacion ni ejemplos de tool calling en este repositorio.
- Ejecucion en NPU Qualcomm Hexagon (HTP) mediante `onnxruntime-qnn`, pensada para despliegue en borde.
- No se anuncia soporte multimodal (vision, audio) en la model card.
- No se declara un modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Asistente de texto en dispositivo en placa QCS6490: consultas de pocas decenas de tokens con prompt corto, donde la NPU puede atenderlos con una latencia de decenas de milisegundos a unos cientos, sin GPU ni servidor.
- Automatizacion industrial o robotica de borde con instrucciones cortas del operador (ordenes de maquina, resumenes de estado) que no requieren mas de 1024 tokens de contexto.
- Aplicaciones de accesibilidad y transcripcion en dispositivo: resumen o reformulacion de texto de entrada en movil con una ventana corta, aprovechando la cuantizacion W4A16 para mantener 4 GB de footprint.
- Chatbot de ayuda local sin conexion: el modelo responde en ingles, coreano, aleman y frances sobre intenciones sencillas tipo FAQ, donde la ventana de 1024 tokens es suficiente.
- Pruebas y validacion de pipelines de cuantizacion para NPU: comparar el comportamiento de W4A16 + KV UINT8 frente al modelo base en tareas de generacion corta antes de subir a produccion.
- Generacion de codigo o math de un solo turno en un IDE local: autocompletado o explicacion de fragmentos cortos con prompts inferiores al limite de contexto.
- Evaluacion comparativa de hardware: usar el script `run_qnn_llm.py` y los benchmarks del repo para medir latencia y temperatura (52,0 C) antes de decidir el despliegue en un modelo concreto de placa.

## Benchmarks y rendimiento

Datos del autor, medidos en QCS6490 Dragonwing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`, W4A16 + UINT8 KV, tamano de binario 4,06 GB para AR=1 y 3,55 GB para AR=64):

| Hardware | Precision | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|
| QCS6490 Dragonwing | W4A16 + UINT8 KV | 66,35 | 2,57 | 499 MB / 52,0 C |

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; los numeros anteriores son de rendimiento de inferencia, no de calidad.

## Requisitos de hardware

- Destinado a NPU Qualcomm Hexagon (HTP v68, QCS6490 Dragonwing). No se recomienda ejecutarlo fuera de `onnxruntime-qnn`.
- Pesos cuantizados: 4,06 GB (AR=1) y 3,55 GB (AR=64); el repositorio ocupa 8,7 GB, por lo que se requiere al menos ~10 GB de espacio libre para descargar y desplegar.
- Memoria RSS medida: 499 MB en ejecucion sobre la placa de referencia.
- No cabe en GPUs consumer en este formato: los binarios QNN y la arquitectura HTP son especificos de Qualcomm y no se pueden cargar en una RTXe o A100. Para usar Llama-3.1-8B-Instruct en GPU habria que emplear el modelo base o una cuantizacion GGUF/AWQ de terceros.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` + `numpy` + `tokenizers<1` + `huggingface-hub` segun el script `run_qnn_llm.py` del repositorio. No se menciona vLLM, llama.cpp, TGI ni Ollama.
- Throughput medido: 66,35 tokens/s en prefill de 128 tokens y 2,57 tokens/s en generacion de 32 tokens (AR=1). El autor remite a BENCHMARKS.md para el detalle de la variante AR=64.
- Latencia y throughput estimados fuera del hardware de referencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Objetivo |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-QC | 8B (base) | 1024 | QNN (Apr. + Hexagon) | Llama 3.1 Community | NPU Qualcomm |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | safetensors (BF16/FP16) | Llama 3.1 Community | GPU/CPU |
| Llama-3.1-8B-Instruct en GGUF (terceros) | 8B | 128k | GGUF (Q4/Q5/Q8) | Llama 3.1 Community (segun origen) | CPU/GPU consumer |
| Llama-3.1-8B-Instruct AWQ/GPTQ | 8B | 128k | safetensors cuantizados | Llama 3.1 Community (segun origen) | GPU de produccion |

Datos de rendimiento exactos para las alternativas: no disponibles. La diferencia clave frente a las demas opciones es el destino de ejecucion (NPU Hexagon frente a GPU/CPU) y la perdida de ventana de contexto (1024 frente a 128k).

## Limitaciones y advertencias

- Contexto reducido a 1024 tokens en el binario QNN; no es apto para RAG con documentos largos ni conversaciones multi-turno extensas.
- La cuantizacion W4A16 y la KV cache UINT8 introducen degradacion de calidad respecto al modelo base BF16; no se documenta una evaluacion de la perdida.
- El autor remite a un numero de idiomas limitado (en, ko, de, fr) frente al soporte multilingue amplio del modelo base; el comportamiento en espanol no esta verificado.
- Licencia Llama 3.1 Community: uso comercial permitido con restricciones (politica de uso aceptable, umbral de usuarios activos mensuales de 700 millones, atribucion y requisitos de aviso). Las modificaciones deben documentarse en NOTICE.
- Binarios ligados a Qualcomm Hexagon (HTP v68): no son portables a otras plataformas ni a versiones de NPU distintas sin regenerar los grafos.
- No es un proyecto oficial de Qualcomm: la propia model card declara que no esta afiliado ni respaldado por Qualcomm Incorporated.
- Riesgo de alucinacion inherente a un modelo de 8B instruccional, agravado por la cuantizacion; no hay datos de verificacion especificos para esta conversion.
- No se han publicado evaluaciones de seguridad ni filtros adicionales en el repositorio.
- Descargas moderadas (141) y 0 likes en el momento de la consulta: el uso en produccion es experimental y el soporte de la comunidad es escaso.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-QC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/0e9e39f249a16976918f6564b8830bc894c89659
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE y USE_POLICY.md en el propio repositorio de Hugging Face; NOTICE con los cambios

# Xylolabs/Llama-3.1-8B-Instruct-QC

## Resumen

Llama-3.1-8B-Instruct-QC es una cuantizacion del modelo meta-llama/Llama-3.1-8B-Instruct empaquetada como context binaries de QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y esta pensado para llevar un LLM de 8.000 millones de parametros a hardware movil y de borde con aceleracion NPU en lugar de GPU.

El paquete contiene un decoder de 32 capas con atencion GQA cuantizado en W4A16 (pesos de 4 bits, activaciones de 16 bits) y KV cache en UINT8, con una longitud de contexto fija de 1024 tokens. Se distribuye en formato ONNX/ONNX Runtime con el execution provider onnxruntime-qnn y un script de inferencia (`run_qnn_llm.py`), lo que permite desplegarlo en dispositivos con SoC Qualcomm sin recompilar el modelo.

Su relevancia radica en que demuestra inferencia LLM local en NPUs Hexagon de gama media (el benchmark publicado es sobre un QCS6490 DragonWing con HTP v68), un segmento donde las alternativas suelen ser modelos mucho mas pequenos o cuantizaciones GGUF ejecutadas en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 32 capas con GQA (derivada de Llama 3.1 8B Instruct) |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, ko, de, fr (segun metadatos del repo) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | QNN context binaries sobre ONNX Runtime (libreria `onnxruntime`, EP `onnxruntime-qnn`) |
| Tamano del repo | 8,7 GB |
| Binarios | 4,06 GB (AR=1) / 3,55 GB (AR=64) |
| Hardware objetivo | NPU Qualcomm Hexagon (HTP v68 en el benchmark publicado) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Llama 3.1 8B Instruct de Meta, no un entrenamiento nuevo. La arquitectura subyacente es un decoder transformer de 32 capas con Grouped Query Attention, tal como se describe en la model card. La cuantizacion aplicada es W4A16 para los pesos y UINT8 para la KV cache, y el artefacto resultante se compila a context binaries de QNN para el Hexagon Tensor Processor.

No se proporciona informacion sobre el proceso de calibracion, el dataset usado para cuantizar, ni sobre innovaciones tecnicas adicionales mas alla del propio pipeline de compilacion QNN. Tampoco se documentan detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible; esos datos corresponden a la model card original de Meta, no a esta ficha.

## Capacidades

- Generacion de texto en modo instruct, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a instrucciones conversacionales.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas en esta cuantizacion).
- Soporte multilingue limitado a los idiomas declarados: ingles, coreano, aleman y frances.
- Ejecucion local en NPU Hexagon mediante ONNX Runtime con el execution provider QNN.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Contexto corto: 1024 tokens, lo que restringe conversaciones multi-turno largas y tareas de retrieval.

## Casos de uso

- Asistentes locales en dispositivos moviles o embebidos con SoC Qualcomm: el modelo cabe en 3,55-4,06 GB de binario y se ejecuta sobre la NPU Hexagon, lo que permite inferencia offline sin depender de la nube en escenarios de privacidad.
- Clasificacion y resumen de textos cortos en el borde: con 1024 tokens de contexto, es adecuado para resumir notas, correos o mensajes de menos de ese limite en aplicaciones de campo o IoT industrial.
- Generacion de respuestas en aplicaciones de atencion al cliente embebidas: el modelo puede gestionar turnos cortos de conversacion en ingles, aleman o frances sobre hardware sin GPU.
- Prototipado de pipelines de IA en el borde: sirve como referencia para validar el flujo ONNX Runtime + QNN antes de portar modelos propios a NPUs Qualcomm, gracias al script `run_qnn_llm.py` incluido.
- Traduccion y asistencia linguistica de frases cortas entre los idiomas soportados (en, de, fr, ko) en dispositivos sin conectividad.
- Evaluacion de rendimiento de NPUs: el repo incluye benchmarks reproducibles sobre QCS6490 DragonWing, util para comparar configuraciones de precision y modos de ejecucion (`burst`).
- Generacion de codigo asistida en entornos de desarrollo embebidos: para autocompletado de fragmentos cortos, siempre que la tarea quepa en 1024 tokens.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 4,06 GB / 3,55 GB | 66,35 | 2,57 | 499 MB / 52,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos son de rendimiento de inferencia en el hardware citado.

## Requisitos de hardware

- VRAM/RAM: los binarios ocupan 4,06 GB (AR=1) o 3,55 GB (AR=64); el benchmark reporta un RSS de 499 MB en ejecucion sobre el dispositivo probado.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Qualcomm Hexagon (HTP v68 en el caso medido). No se documenta ejecucion en GPU NVIDIA/AMD.
- Cabe en consumer GPU: no disponible; el formato QNN no esta pensado para GPU de consumo.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`, script `run_qnn_llm.py` incluido en el repo; requiere `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 66,35 tokens/s en prefill de 128 tokens (`pp128`) y 2,57 tokens/s en generacion de 32 tokens (`tg32`) sobre QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-QC (este) | 8B | 1024 | QNN / NPU Hexagon | Llama 3.1 Community | Hugging Face (56 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (segun model card original) | safetensors / GPU | Llama 3.1 Community | Hugging Face (oficial) |
| Cuantizaciones GGUF de Llama 3.1 8B | 8B | variable segun runtime | GGUF / CPU y GPU | Llama 3.1 Community | Hugging Face (comunidad) |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de calidad para comparar con otros modelos de 8B en el mismo hardware. Frente al modelo original, esta version sacrifica contexto (1024 frente a 128K) y precision (W4A16) a cambio de ejecucion en NPU Hexagon.

## Limitaciones y advertencias

- Contexto muy reducido (1024 tokens): invalida casos de uso que requieran ventanas largas, RAG con muchos documentos o conversaciones extensas.
- Cuantizacion W4A16: es esperable cierta perdida de calidad frente al modelo en FP16/BF16, aunque no se publican evaluaciones que la cuantifiquen.
- Hardware especifico: los binarios QNN estan compilados para NPU Hexagon; no son portables a GPU ni a CPU generica sin recompilacion.
- Idiomas limitados a en, ko, de y fr segun los metadatos; el espanol no figura entre los idiomas declarados.
- Licencia Llama 3.1 Community: impone restricciones de uso comercial, requiere aceptar la Acceptable Use Policy y obliga a mantener la atribucion "Built with Llama".
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm ni por Meta; el soporte y mantenimiento dependen de Xylolabs.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas en esta cuantizacion.
- No se documenta soporte de tool calling, agentes ni modo thinking; no debe asumirse su disponibilidad.
- El repositorio tiene pocas descargas (56) y ningun like, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-QC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-QC/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-QC/blob/main/USE_POLICY.md
- Nota de cambios: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-QC/blob/main/NOTICE

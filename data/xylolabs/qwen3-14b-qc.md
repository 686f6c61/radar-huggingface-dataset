# Xylolabs/Qwen3-14B-QC

## Resumen

Xylolabs/Qwen3-14B-QC es una distribucion cuantizada de Qwen3-14B preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor de ejecucion QNN. El modelo esta pensado para despliegue en el borde (edge), no en GPU de servidor: se distribuyen binarios de contexto QNN junto con scripts de inferencia para ejecutar el modelo en hardware con Hexagon HTP, como la placa QCS6490 DragonWing.

El modelo base es Qwen3-14B, un decoder transformer de 40 capas con atencion de consultas agrupadas (GQA) y 14.8 mil millones de parametros. La version QC aplica cuantizacion de pesos W4A16 (pesos en 4 bits, activaciones en 16 bits) y KV cache en UINT8, con una longitud de contexto fija de 1024 tokens y un esquema de 6-PD Multi-PD. El repo ocupa 16.3 GB e incluye pesos y binarios de ejecucion, no solo los pesos.

Su relevancia actual es practica: permite probar un modelo de 14B en NPU integrada de Qualcomm con un flujo de instalacion corto, algo poco comun en el ecosistema, aunque las tasas de generacion medidas son bajas (1.55 tokens/s en tg32 sobre QCS6490) y el contexto de 1024 tokens es muy limitado frente al Qwen3-14B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA (40 capas) |
| Parametros totales | 14.8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len fijo) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-14B) |
| Formato de pesos | ONNX / binarios de contexto QNN (onnxruntime-qnn); tamano de repo 16.3 GB |

## Arquitectura y entrenamiento

Modelo base: Qwen3-14B de Qwen, un transformer decoder de 40 capas con atencion de consultas agrupadas (GQA) y 14.8B de parametros. Esta ficha corresponde a una cuantizacion y empaquetado hechos por Xylolabs sobre el checkpoint `40c069824f42` de Qwen/Qwen3-14B: no hay reentrenamiento ni fine-tuning propio documentado, sino compilacion a binarios de contexto QNN para Hexagon NPU con precision W4A16 y KV cache en UINT8.

La innovacion aqui es de despliegue, no de entrenamiento: el paquete usa el proveedor QNN de ONNX Runtime y un esquema Multi-PD de 6 particiones (6-PD) para repartir el trabajo de prefill y decodificacion en la NPU. Los scripts `run_qnn_llm.py` y `qnn_multipd.py` gestionan la carga de contexto y los archivos de peso, y en la version del 29 de diciembre de 2026 se anadio diagnostico explicito cuando falta un archivo. No se documentan en la model card datos de pretraining (tokens, composicion del dataset) ni metodos de alineacion del modelo base en este repo.

## Capacidades

- Generacion de texto autoregresiva con el checkpoint Qwen3-14B bajo cuantizacion W4A16.
- Idiomas: ingles, chino y coreano (etiquetas en, zh, ko del repo). El castellano no esta listado como idioma soportado.
- Inferencia en NPU Qualcomm Hexagon via ONNX Runtime QNN, con scripts de ejemplo incluidos (`run_qnn_llm.py`).
- Ejecucion en modo Multi-PD (6 particiones) para repartir carga de prefill y decode.
- Los tags del repo son de tipo text-generation con onnxruntime; no se documentan capacidades de vision, audio ni tool calling especificas en esta model card.
- El modelo base Qwen3-14B soporta razonamiento y etiquetas think, pero esta ficha no documenta que esas capacidades se hayan validado en la version QNN.

## Casos de uso

- Prototipado en NPU integrada: ejecutar un modelo de 14B en placas con Hexagon HTP (por ejemplo QCS6490 DragonWing) para validar pipelines de IA en el borde, usando el script `run_qnn_llm.py` y el flujo de descarga con `hf download`.
- Asistentes de texto corto en dispositivos con NPU: generacion de respuestas de una a pocas frases con contexto de hasta 1024 tokens, adecuado para conserjes de voz o resumen corto local sin GPU.
- Evaluacion de cuantizacion W4A16: comparar la calidad del modelo frente a Qwen3-14B en FP16 o GGUF para medir el impacto de la cuantizacion en aplicaciones concretas antes de pasar a produccion.
- Demos offline con baja fineza: experimentos academicos o pruebas de concepto donde el objetivo es demostrar inferencia local en NPU y no la calidad maxima del modelo.
- Validacion de toolchain ONNX Runtime QNN: usar este repo como caso de referencia para verificar compatibilidad de `onnxruntime-qnn`, `fastrpc` y el firmware de HTP en una placa concreta.
- Batch de inferencia corta con AR=64: con la variante `AR=64` y 6.97 GB de binario, procesar prompts cortos y medir throughput en un banco de pruebas de NPU.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing con Hexagon HTP v68 en modo `burst` y `ctx_len=1024`:

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 7.73 GB / 6.97 GB | 43.46 | 1.55 | 686 MB / 50.8 °C |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los numeros de la tabla anterior corresponden a rendimiento de ejecucion en NPU, no a calidad de modelo.

## Requisitos de hardware

- Requiere una NPU Qualcomm Hexagon (HTP v68 en el caso medido) con ONNX Runtime QNN; no es un paquete para GPU convencional.
- Binarios de contexto QNN: 7.73 GB (AR=1) y 6.97 GB (AR=64). El repo completo ocupa 16.3 GB.
- Memoria RSS medida en produccion: 686 MB en QCS6490 durante la inferencia.
- Entorno de ejecucion: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub`; en placa con `fastrpc` 1.0.7, hace falta ademas `fastrpc-dev`.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; el unico runtime documentado es ONNX Runtime QNN.
- Latencia y throughput: pp128 a 43.46 tokens/s y tg32 a 1.55 tokens/s en QCS6490 DragonWing; temperatura del componente a 50.8 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y target | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-14B-QC | 14.8B | 1024 | ONNX/QNN para Hexagon NPU, W4A16 + UINT8 KV | Apache-2.0 | 43.46 tok/s prefetch (pp128), 1.55 tok/s decode (tg32) en QCS6490 |
| Qwen/Qwen3-14B (original) | 14.8B | No disponible en esta ficha | Pesos safetensors para GPU | Apache-2.0 | No disponible en esta ficha |
| Otros despliegues Qwen3-14B en cuantizacion (GGUF, AWQ) | 14.8B | Depende del paquete | GGUF / AWQ, target GPU o CPU | Apache-2.0 | No disponible en esta ficha |

No se dispone de datos comparativos medidos en esta ficha para modelos alternativos de 14B en NPU. La diferencia principal frente al Qwen3-14B original es el objetivo de hardware (Hexagon NPU) y el contexto reducido a 1024 tokens, a cambio de un despliegue en placa con under 700 MB de RSS.

## Limitaciones y advertencias

- Contexto muy corto: `ctx_len=1024` frente a longitudes de contexto mayores del modelo base; no sirve para documentos largos, conversaciones multi-turno extensas ni pipelines con historial largo.
- Rendimiento de decode bajo: 1.55 tokens/s en tg32 sobre QCS6490, insuficiente para aplicaciones interactivas de texto en tiempo real.
- Idiomas limitados a en, zh y ko segun las etiquetas del repo; el castellano no esta declarado como idioma soportado y no se aportan metricas de calidad fuera de esos idiomas.
- Cuantizacion W4A16: el impacto en calidad frente a FP16 no se documenta con benchmarks en esta ficha; hay que medirlo en tareas concretas antes de usar en produccion.
- Sin fine-tuning documentado: el paquete hereda el comportamiento del checkpoint base Qwen/Qwen3-14B (`40c069824f42`), con el riesgo habitual de alucinacion de los modelos generativos.
- Requiere hardware Qualcomm con Hexagon HTP y el runtime `onnxruntime-qnn`; no funciona en GPU de servidor ni en CPU de escritorio sin adaptaciones, que no se documentan.
- Licencia Apache-2.0 heredada de Qwen/Qwen3-14B; conviene revisar el archivo NOTICE y las condiciones de uso comercial del modelo base.
- Proyecto comunitario independiente: la model card desmiente afiliacion o respaldo de Qualcomm.
- Correspondencia de la etiqueta `base_model_relation: quantized` y del enlace al repositorio `tensix-bfp-gptq` de Xylolabs; el repo no detalla el procedimiento exacto de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Checkpoint base usado: https://huggingface.co/Qwen/Qwen3-14B/tree/40c069824f4251a91eefaf281ebe4c544efd3e18
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-14b-qc/
- Repositorio de benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3-14B-QC/blob/main/BENCHMARKS.md
- NOTICE de licencia: https://huggingface.co/Xylolabs/Qwen3-14B-QC/blob/main/NOTICE

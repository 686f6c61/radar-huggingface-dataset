# Xylolabs/Qwen3-1.7B-QC

## Resumen

Qwen3-1.7B-QC es una version cuantizada del modelo Qwen/Qwen3-1.7B empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. La publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su objetivo es permitir la inferencia de un LLM de 1.700 millones de parametros directamente sobre la NPU Hexagon de plataformas con SoC Qualcomm, mediante ONNX Runtime con el execution provider QNN (`onnxruntime-qnn`).

El paquete mantiene la arquitectura original del base model (decoder de 28 capas con atencion GQA) pero la reexpresa en formato W4A16, con cache KV en UINT8 y una longitud de contexto de 1024 tokens. El repositorio ocupa 2,5 GB y contiene binarios listos para ejecutar con el script `run_qnn_llm.py` incluido, lo que reduce la puesta en marcha a instalar `onnxruntime-qnn`, descargar el repo y lanzar una prompt.

Su relevancia reside en el nicho de inferencia en el borde (edge AI) sobre hardware Qualcomm: permite ejecutar un modelo Qwen3 pequeno en dispositivos como la placa QCS6490 DragonWing, con throughput de generacion de 6,73 tokens/s y prefill de 190,69 tokens/s, sin depender de GPU ni de nube. Es una opcion de interes para desarrolladores que integran LLM en dispositivos IoT, automocion o movilidad con NPU Hexagon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer con atencion GQA, 28 capas (derivado de Qwen/Qwen3-1.7B) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); cache KV en UINT8 |
| Idiomas soportados | en, zh, ko, ja (segun metadatos del repo) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | Binarios de contexto QNN (ONNX/QNN), consumibles con `onnxruntime-qnn`; no es GGUF ni safetensors estandar |
| Tamano del repo | 2,5 GB |
| Biblioteca | onnxruntime (execution provider QNN) |
| Base model | Qwen/Qwen3-1.7B (commit `70d244cc86cc`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen/Qwen3-1.7B original, que emplea una arquitectura de decoder transformer con 28 capas y atencion por grupos de consulta (GQA). Xylolabs no reentrena el modelo: parte de los pesos publicos de Qwen3-1.7B (commit `70d244cc86cc`) y los transforma a un formato cuantizado W4A16 con cache KV en UINT8, optimizado para ejecutarse mediante binarios de contexto QNN sobre la NPU Hexagon de Qualcomm.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni sobre el proceso de alineacion (RLHF/DPO) del base model en la informacion proporcionada. La innovacion tecnica de este paquete es el empaquetado para el execution provider QNN de ONNX Runtime: ofrece dos variantes de binario optimizadas para distinto tamano de batch de decodificacion (`AR=1` y `AR=64`), con tamanos de 1,09 GB y 781,5 MB respectivamente, y modo de ejecucion `burst` en el Hexagon Tensor Processor (HTP v68).

## Capacidades

- Generacion de texto autoregresiva en ingles, chino, coreano y japones.
- Razonamiento y generacion de codigo heredados del base model Qwen3-1.7B.
- Soporte de cadena de pensamiento (el base model Qwen3 usa etiquetas think en su model card original; este paquete no documenta su comportamiento en ese aspecto).
- Inferencia local en NPU Hexagon sin GPU ni conexion a nube.
- Dos modos de binario segun el escenario: `AR=1` (decodificacion token a token) y `AR=64` (procesamiento en bloque, menor huella en memoria).
- No se documenta soporte de tool calling, function calling ni capacidades multimodales (vision, audio) en la informacion disponible.

## Casos de uso

- Asistente conversacional en dispositivos con SoC Qualcomm (movilidad, IoT industrial, automocion): el modelo corre sobre la NPU Hexagon con 1024 tokens de contexto, suficiente para dialogos de varios turnos cortos sin salir del dispositivo.
- Generacion de texto en el borde para resumenes o respuestas a formularios: con 190,69 tokens/s de prefill en la QCS6490, el modelo procesa prompts cortos con latencia baja y devuelve texto de forma local.
- Clasificacion y etiquetado de texto en ingles/chino/coreano/japones en aplicaciones embebidas: la ventana de 1024 tokens cubre descripciones, titulares o mensajes cortos.
- Prototipado de pipelines ONNX Runtime QNN: el repositorio incluye `run_qnn_llm.py` y una guia "Slowstart", lo que lo hace util para validar la integracion de LLM en el ejecutable QNN de un dispositivo concreto.
- Inferencia privada en dispositivos sin conexion: al ejecutarse en NPU local, los datos no salen del dispositivo, lo que encaja en escenarios con requisitos de privacidad.
- Evaluacion de rendimiento de compilaciones QNN: el repo enlaza a `XylolabsInc/npu-benchmarks`, pensado para comparar configuraciones de precision y de batch de decodificacion sobre el HTP.
- Integracion en aplicaciones Android/Windows on Snapdragon que ya usan ONNX Runtime: al cargar el execution provider QNN, se puede reutilizar la infraestructura existente para modelos de texto pequenos.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,09 GB / 781,5 MB | 190,69 | 6,73 | 207 MB / 50,4 °C |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. Los datos anteriores son de rendimiento (prefill a 128 tokens y generacion de 32 tokens) sobre la NPU Hexagon, no de calidad del modelo.

## Requisitos de hardware

- Plataforma objetivo: NPU Hexagon de Qualcomm (probado en QCS6490 DragonWing con HTP v68, modo `burst`).
- Huella de binario: 1,09 GB en modo `AR=1` y 781,5 MB en modo `AR=64`.
- Memoria residente observada: 207 MB (RSS) durante la inferencia, ademas del peso del binario.
- Temperatura medida: 50,4 °C en la QCS6490.
- No requiere GPU: el modelo esta preparado para el execution provider QNN; no se documenta soporte de ejecucion con vLLM, llama.cpp, Ollama o TGI. La unica via documentada es ONNX Runtime con `onnxruntime-qnn`.
- Latencia/throughput: 190,69 tokens/s en prefill de 128 tokens y 6,73 tokens/s en generacion autoregresiva de 32 tokens (AR=1 sobre QCS6490).

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos en la informacion proporcionada. Como referencia de la misma categoria (LLM pequeno cuantizado para ejecucion local), se pueden considerar Qwen3-1.7B en otras cuantizaciones o formatos (por ejemplo, GGUF para llama.cpp), pero no hay datos comparativos de rendimiento en la informacion disponible.

| Modelo | Formato | Objetivo | Licencia | Contexto | Datos comparativos |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-QC | Binarios QNN (W4A16) | NPU Hexagon Qualcomm | Apache-2.0 | 1024 | 190,69 tok/s prefill, 6,73 tok/s gen en QCS6490 |
| Qwen/Qwen3-1.7B | Safetensors/FP16/BF16 | GPU/CPU | Apache-2.0 | no disponible en esta informacion | no disponible |
| Otras cuantizaciones comunitarias de Qwen3-1.7B | GGUF, AWQ, GPTQ, etc. | CPU/GPU | depende del autor | no disponible | no disponible |

## Limitaciones y advertencias

- Contexto muy reducido (1024 tokens): no apto para documentos largos, conversaciones extensas ni pipelines de RAG con muchos fragmentos.
- El modelo esta atado a la NPU Hexagon de Qualcomm y a `onnxruntime-qnn`; no se describe una ruta de ejecucion en CPU/GPU generica en la informacion disponible.
- La cuantizacion W4A16 y la cache KV en UINT8 introducen degradacion de calidad frente al modelo base en FP16/BF16; no se publican metricas de calidad (MMLU, GSM8K, etc.) en el repo.
- El aviso del autor indica que es un proyecto comunitario independiente no afiliado ni respaldado por Qualcomm; "Qualcomm", "Dragonwing" y "Hexagon" son marcas registradas de Qualcomm Incorporated.
- El repo tiene solo 287 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-14), por lo que la madurez y el soporte comunitario son limitados.
- Se heredan del base model los sesgos y riesgos de alucinacion propios de un LLM de 1.700 millones de parametros; la cuantizacion puede acentuarlos.
- Idiomas documentados: ingles, chino, coreano y japones. El espanol no figura entre los idiomas declarados.
- Licencia Apache-2.0 heredada de Qwen/Qwen3-1.7B; consultar el archivo NOTICE del repo para obligaciones de atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-QC
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-1.7b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Organizacion GitHub de Xylolabs (referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (dentro del repo): https://huggingface.co/Xylolabs/Qwen3-1.7B-QC/blob/main/BENCHMARKS.md
- Script de ejecucion `run_qnn_llm.py`: https://huggingface.co/Xylolabs/Qwen3-1.7B-QC/blob/main/run_qnn_llm.py

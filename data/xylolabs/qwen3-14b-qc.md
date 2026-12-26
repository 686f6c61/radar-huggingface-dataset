# Xylolabs/Qwen3-14B-QC

## Resumen

Xylolabs/Qwen3-14B-QC es una cuantizacion del modelo Qwen/Qwen3-14B, publicada por Xylolabs y distribuida como binarios de contexto QNN (Qualcomm Neural Network) para su ejecucion en la NPU Hexagon de Qualcomm a traves de ONNX Runtime con el proveedor de ejecucion QNN. Se trata de un decoder de 40 capas y 14.800 millones de parametros con atencion GQA, cuantizado en formato W4A16 con KV cache en UINT8 y una longitud de contexto declarada de 1024 tokens. El modelo deriva del Qwen3-14B original y conserva su licencia Apache-2.0.

El problema que resuelve es la ejecucion local de un LLM de 14B en hardware edge de Qualcomm (SoC como el QCS6490 DragonWing con Hexagon HTP v68), donde no es viable cargar los pesos en precision original ni depender de acceso a GPU. El repositorio ofrece artefactos ya compilados en formato ONNX/QNN, evitando el paso de conversion y cuantizacion por parte del usuario.

Es relevante ahora porque la inferencia en NPU para modelos de lenguaje es un area activa en dispositivos moviles, automocion y edge computing, y este repositorio aplica una configuracion multi-PD (6-PD) que permite la ejecucion en memoria reducida (se reportan 256 MB de RSS en el benchmark publicado). El tamano del repositorio es de 16,3 GB, coherente con los binarios de contexto QNN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 40 capas con GQA (base Qwen3-14B), compilado como binarios de contexto QNN |
| Parametros totales | 14.800 millones (14,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024) |
| Tipos de cuantizacion | W4A16 con KV cache UINT8 |
| Idiomas soportados | Ingles, chino, coreano (en, zh, ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX Runtime QNN (binarios de contexto QNN), libreria onnxruntime |

## Arquitectura y entrenamiento

El modelo base es Qwen3-14B, un transformer decoder denso de 40 capas con 14,8B de parametros y atencion de tipo GQA. La variante publicada por Xylolabs mantiene la arquitectura original pero transforma los pesos en binarios de contexto compilados para la NPU Hexagon de Qualcomm, mediante ONNX Runtime con el ejecutor QNN. La cuantizacion aplicada es W4A16 (pesos en 4 bits, activaciones en 16 bits) junto con una KV cache cuantizada a UINT8, lo que permite reducir significativamente la huella de memoria.

La configuracion declarada emplea 6-PD (multi-PD) y una ventana de contexto de 1024 tokens, limitacion considerable frente al contexto nativo de Qwen3-14B. No se proporcionan en la informacion disponible detalles sobre el dataset de entrenamiento original, el proceso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de la propia cadena de cuantizacion y compilacion a QNN.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-14B.
- Ejecucion de inferencia sobre NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Soporte de decodificacion autoregresiva por pasos (AR=1) y en lote (AR=64) segun los binarios reportados en benchmarks.
- No se documenta en la informacion disponible soporte de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente.

## Casos de uso

- Inferencia local en dispositivos edge con SoC Qualcomm: ejecucion de un LLM de 14B en NPU Hexagon sin GPU dedicada, aprovechando los binarios QNN precompilados y el bajo consumo de memoria reportado (256 MB de RSS en el benchmark).
- Asistentes conversacionales en dispositivos moviles o industriales: generacion de respuestas de texto en ingles, chino o coreano con una ventana de 1024 tokens, adecuada para turnos breves.
- Pruebas de concepto de LLM on-device en automocion o IoT con plataformas basadas en QCS6490 y similares, donde la NPU Hexagon ofrece aceleracion frente a CPU.
- Evaluacion comparativa de rendimiento en NPU: uso del repositorio como punto de partida para medir throughput (33,51 tokens/s en prefill pp128 y 1,41 tokens/s en generacion tg32 sobre QCS6490) y replicar benchmarks en hardware propio.
- Generacion de texto con requisitos de memoria reducida: despliegues donde cargar los 14,8B en precision completa no es viable y se necesita una representacion W4A16 con KV cache UINT8.
- Integracion en pipelines con ONNX Runtime: al estar soportado por onnxruntime-qnn, se puede insertar en aplicaciones existentes basadas en esa libreria sin reescribir el codigo de inferencia.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 7,73 GB / 6,97 GB | 33,51 | 1,41 | 256 MB / 52,0 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores corresponden exclusivamente a metricas de rendimiento de inferencia en el hardware indicado.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon, en particular QCS6490 DragonWing (Hexagon HTP v68).
- Tamano de binario: 7,73 GB con AR=1 y 6,97 GB con AR=64.
- Memoria residente reportada: 256 MB de RSS en el benchmark publicado.
- Precision: W4A16 con KV cache UINT8.
- Opciones de despliegue: ONNX Runtime con proveedor QNN (paquete onnxruntime-qnn), segun el Quickstart de la model card.
- Dependencias indicadas: onnxruntime, onnxruntime-qnn, numpy, tokenizers<1 y huggingface-hub.
- No se dispone de datos sobre requisitos de VRAM en GPU convencionales ni compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Throughput reportado en QCS6490: 33,51 tokens/s en prefll pp128 y 1,41 tokens/s en generacion tg32.
- Temperatura medida: 52,0 °C en el benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-14B-QC | 14,8B | 1024 tokens | ONNX QNN (W4A16, UINT8 KV) | Apache-2.0 | Optimizado para NPU Hexagon de Qualcomm |
| Qwen/Qwen3-14B (base) | 14,8B | No disponible en la informacion | Pesos originales (safetensors, presumiblemente) | Apache-2.0 | Modelo de referencia sin cuantizar ni compilar para NPU |
| Otros modelos de 14B para NPU Qualcomm | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

La comparativa con alternativas fuera del ecosistema Qwen3/Qualcomm no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 1024 tokens, muy inferior a la del modelo base, lo que restringe tareas que requieran contexto largo.
- La cuantizacion W4A16 y la KV cache UINT8 pueden introducir degradacion de calidad respecto al modelo Qwen3-14B en precision original; no se publican evaluaciones de calidad que cuantifiquen esta perdida.
- Solo se declaran tres idiomas (ingles, chino, coreano); no hay evidencia de rendimiento en castellano.
- El modelo esta compilado para la NPU Hexagon de Qualcomm; no es portable directamente a GPU o CPU convencionales.
- La inferencia es lenta en generacion (1,41 tokens/s en tg32 sobre QCS6490), lo que limita su uso interactivo en ese hardware.
- Licencia Apache-2.0 heredada de Qwen3-14B; es necesario revisar el archivo NOTICE y las condiciones del modelo base para uso comercial.
- Proyecto de comunidad independiente, no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Riesgo de alucinacion inherente a los LLM; no se documentan mitigaciones especificas en la informacion disponible.
- No se documentan sesgos conocidos en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-QC
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-14b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base Qwen/Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B/tree/40c069824f4251a91eefaf281ebe4c544efd3e18
- Archivo BENCHMARKS.md: disponible en el repositorio de Hugging Face
- Archivo LICENSE: disponible en el repositorio de Hugging Face
- Archivo NOTICE: disponible en el repositorio de Hugging Face

# Xylolabs/gemma-4-E2B-it-QC

## Resumen

Xylolabs/gemma-4-E2B-it-QC es una version cuantizada y empaquetada en binarios de contexto QNN del modelo google/gemma-4-E2B-it, preparada especificamente para ejecutarse sobre la NPU Qualcomm Hexagon. La publica la organizacion Xylolabs como proyecto comunitario independiente (no afiliado a Qualcomm) y su repo ocupa 4,6 GB en ONNX Runtime con el backend `onnxruntime-qnn`.

El objetivo es claro: llevar un modelo generativo de 2B parametros a hardware de borde de Qualcomm (tipo QCS6490 DragonWing, HTP v68) con un flujo de despliegue reproducible en tres comandos. El modelo subyacente describe un decodificador de 35 capas con atencion hibrida deslizante/completa y Per-Layer Embeddings (PLE), empaquetado en W4A16 con PLE en INT8 y `ctx_len=1024`.

Su relevancia ahora es la ejecucion local en dispositivos siempre-conectados (edge AI) sin GPU dedicada: la ficha del autor declara 200,49 tokens/s de prefill y 7,69 tokens/s de decodificacion sobre QCS6490 en modo `burst`. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial, lo que lo convierte en un candidato serio para desarrolladores que integren generacion de texto en SoCs de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador Transformer hibrido de 35 capas con atencion deslizante/completa y Per-Layer Embeddings (PLE) |
| Parametros totales | 2B (según nomenclatura `E2B` del modelo base; numero exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en el paquete QC) |
| Tipos de cuantizacion | W4A16 con PLE en INT8 |
| Idiomas soportados | en, ko, zh, ja y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX + binarios de contexto QNN (backend `onnxruntime-qnn`); repo de 4,6 GB |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B-it` es un decodificador autoregresivo de 35 capas con atencion hibrida (mezcla de ventanas deslizantes y atencion completa) y Per-Layer Embeddings (PLE), una tecnica que reduce el coste de las embeddings por capa en modelos pequenos. La model card de esta variante QC no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, por lo que esos datos deben consultarse en la ficha del modelo original de Google.

La contribucion de esta variante es la cuantizacion y el empaquetado para NPU: pesos en W4A16, PLE en INT8 y compilacion a binarios de contexto QNN para Hexagon HTP (v68 en la placa de referencia QCS6490). Segun el changelog del 30 de diciembre de 2026, el script `run_gemma4_qc.py` carga las tablas de posicion una sola vez, lo que eleva el prefill de 191,89 a 200,49 tokens/s y la decodificacion de 6,95 a 7,69 tokens/s sin cambiar las respuestas generadas.

## Capacidades

- Generacion de texto en modo instruct (`-it`) para en, ko, zh y ja, con soporte declarado como multilingue.
- Ejecucion completamente local sobre NPU Qualcomm Hexagon, sin necesidad de GPU dedicada.
- Inferencia autoregresiva en modo decodificacion (AR=1) o por lotes hasta AR=64 con el mismo binario.
- Soporte de prefill en bloque (`pp128` = prefill de 128 tokens) y generacion de 32 tokens (`tg32`) como metricas de referencia.
- Integracion via `onnxruntime` + `onnxruntime-qnn` y script `run_gemma4_qc.py`.
- Capacidades de tool calling, agentes, razonamiento multi-paso o vision: no disponibles en la informacion proporcionada (tratar como no verificadas).

## Casos de uso

- Inferencia en dispositivos de borde con NPU Qualcomm: el paquete se carga directamente en QCS6490 DragonWing con HTP v68. Adecuado por el diseno de binarios QNN y la huella de memoria (532 MB RSS en la ficha del autor).
- Asistentes en kioscos o terminales industriales habilitados con Hexagon: el modelo corre en 1024 tokens de contexto y ~7,7 tokens/s de generacion, suficiente para interacciones cortas multi-turno en local sin conexion a la nube.
- Traduccion y resumen rapido local en en/ko/zh/ja: el multilingue del base model permite tareas cortas en dispositivos sin conectividad.
- Prototipado de aplicaciones edge en CI: la instalacion reproducible (`pip install ...` + `hf download` + script) permite fijar la version del modelo y ejecutar tests automaticos contra un SoC de referencia.
- Investigacion en cuantizacion de bajo bit: la combinacion W4A16 + PLE INT8 documentada con metricas de calidad (94 de 96 respuestas correctas frente a 96 de 96 del original) sirve como caso de estudio reproducible.
- Benchmarking comparativo de NPUs: el repo XylolabsInc/npu-benchmarks expone mediciones que permiten contrastar HTP v68 con otros backends sobre la misma carga.
- Despliegue en movilidad o robots autonomos con SoC de Qualcomm: 532 MB RSS y ~50,8 C de temperatura dejan margen termico y de memoria para coexistir con otras cargas del sistema.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, sobre QCS6490 DragonWing (Hexagon HTP v68, `burst`, `ctx_len=1024`):

| Metrica | Valor |
|---|---|
| Tamano del binario | 1.392,9 MB (un archivo para AR=1 y AR=64) |
| Prefill `pp128` | 200,49 tokens/s |
| Generacion `tg32` | 7,69 tokens/s |
| Memoria RSS | 532 MB |
| Temperatura | 50,8 C |
| Aciertos / original | 94 de 96 (modelo) frente a 96 de 96 (original) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Solo se documenta la comparacion de respuestas correctas frente al modelo original de Google (94/96 versus 96/96).

## Requisitos de hardware

- VRAM/VRAM equivalente: no aplica GPU; consumo en NPU con 532 MB de RSS segun la ficha del autor.
- Hardware de referencia: QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`.
- Consumer GPU: no es la orientacion de este paquete. No esta cuantizado para CUDA ni para `llama.cpp`/`gguf`.
- Despliegue: ONNX Runtime con backend `onnxruntime-qnn`; script de ejecucion `run_gemma4_qc.py`; requisito adicional en la placa `sudo apt install fastrpc-dev` con `fastrpc` 1.0.7.
- Latencia y throughput: 200,49 tokens/s de prefill y 7,69 tokens/s de decodificacion en la configuracion medida.
- Otras opciones (vLLM, TGI, Ollama): no disponibles para este paquete QNN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-QC | 2B (E2B) | 1024 | QNN / Hexagon NPU | Apache-2.0 | Hugging Face (390 descargas) |
| google/gemma-4-E2B-it (original) | 2B (E2B) | no disponible aqui | ONNX/PyTorch/etc. | Apache-2.0 | Hugging Face |
| Otros modelos edge 2B (no identificados en la ficha) | no disponible | no disponible | no disponible | no disponible | no disponible |

El paquete QC conserva la licencia Apache-2.0 del base model pero restringe el acceso practico a plataformas con QNN. El modelo original es mas portable (no depende de Hexagon) pero carece de las optimizaciones de memoria y los binarios precompilados disponibles aqui.

## Limitaciones y advertencias

- Contexto corto (1024 tokens): insuficiente para tareas de documentos largos o conversaciones extensas; el modelo original puede soportar mas contexto segun su ficha, pero este paquete esta acotado.
- Idiomas: ingles, coreano, chino y japones. El espanol no esta listado; el uso en castellano puede degradar la calidad.
- Riesgo de alucinacion: no mitigado de forma especifica en la ficha; la perdida de calidad por cuantizacion reduce la fiabilidad (94/96 frente a 96/96).
- Portabilidad: solo funciona sobre QNN/Hexagon en el flujo documentado. No se describen rutas CUDA, CPU o `llama.cpp` para este paquete.
- Licencia: Apache-2.0 heredada del base model; revisar `NOTICE` para cualquier obligacion adicional.
- Marcas: Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm; el proyecto es comunitario y no esta respaldado por Qualcomm.
- Dependencia de versiones: `fastrpc` 1.0.7 en la placa es requisito documentado; variantes de firmware o kernel pueden romper la carga de binarios QNN.
- Rendimiento en produccion: 7,69 tokens/s de decodificacion limita el uso a tareas interactivas cortas o por lotes; no apto para generacion larga en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-QC
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Reivision citada del base model: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Run guide: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-qc/
- Benchmarks del autor: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la herramienta de cuantizacion (imagenes y referencias): https://github.com/XylolabsInc/tensix-bfp-gptq

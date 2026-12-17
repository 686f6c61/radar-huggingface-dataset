# Xylolabs/Qwen3-4B-QC

## Resumen

Qwen3-4B-QC es una version cuantizada de Qwen/Qwen3-4B (commit `1cfa9a720891`) publicada por Xylolabs, empaquetada como context binaries de QNN para su ejecucion en la NPU Hexagon de Qualcomm. El repositorio no contiene pesos en safetensors ni GGUF, sino artefactos ONNX/QNN listos para `onnxruntime-qnn` sobre aceleradores Hexagon HTP (v68 en el caso medido), con un decoder GQA de 36 capas en precision W4A16 y KV cache en UINT8.

El objetivo es ejecutar un modelo de 4.000 millones de parametros en hardware de borde con NPU Qualcomm (plataformas DragonWing como QCS6490) con un consumo de memoria muy contenido: los binarios ocupan entre 1,89 GB y 2,27 GB segun el modo autorregresivo, con un RSS de 379 MB en la medicion publicada. Es relevante porque demuestra la viabilidad de LLMs de rango 4B en dispositivos IoT/edge con aceleracion dedicada, aunque con una ventana de contexto muy limitada (`ctx_len=1024`) y un throughput de decodificacion bajo (4,25 tokens/s en `tg32`).

La ficha se centra en los datos publicados en la model card; no se dispone de informacion adicional sobre el proceso de cuantizacion, calibracion o composicion del dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, 36 capas (base Qwen3-4B) |
| Parametros totales | No disponible en la model card (el modelo base Qwen3-4B tiene ~4B; el repo pesa 5,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); KV cache en UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-4B) |
| Formato de pesos | Context binaries QNN / ONNX (libreria `onnxruntime`, backend `onnxruntime-qnn`) |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68 medido en QCS6490 DragonWing) |
| Tamano del repo | 5,0 GB |
| Modos de ejecucion | `AR=1` (2,27 GB) y `AR=64` (1,89 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-4B, un decoder transformer de 36 capas con Grouped Query Attention. Sobre esa base, Xylolabs ha generado context binaries QNN especificos para la NPU Hexagon de Qualcomm, fijando una ventana de contexto de 1024 tokens y cuantizando pesos a 4 bits con activaciones en 16 bits (W4A16) y cache KV en UINT8. El repositorio incluye dos variantes de binario segun el tamano de bloque autorregresivo (`AR=1` y `AR=64`), con tamanos de 2,27 GB y 1,89 GB respectivamente.

No se proporciona informacion sobre el dataset de entrenamiento, el proceso de RLHF/DPO del modelo base ni la metodologia de calibracion usada para la cuantizacion W4A16. Tampoco se detalla si se aplicaron tecnicas de decodificacion especulativa, attention lineal u otras optimizaciones mas alla del empaquetado QNN. La model card indica que el proyecto es una iniciativa comunitaria independiente, no afiliada a Qualcomm.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano (idiomas declarados en la model card).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-4B (no se detallan capacidades especificas en la model card).
- Ejecucion en NPU Hexagon mediante `onnxruntime-qnn`, con dos modos de bloque autorregresivo (`AR=1` y `AR=64`).
- Soporte de prompt processing (`pp128`) y token generation (`tg32`) medidos en hardware QCS6490.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada a los tres idiomas declarados; no se especifica cobertura adicional.

## Casos de uso

- Inferencia en dispositivos de borde con NPU Qualcomm: el modelo esta empaquetado como context binaries QNN para Hexagon HTP, lo que permite ejecutar un LLM de rango 4B en plataformas DragonWing como QCS6490 sin GPU dedicada, con un RSS de 379 MB medido.
- Asistentes locales en ingles, chino o coreano: para aplicaciones de generacion de texto en dispositivo (resumenes cortos, respuestas a preguntas, reescritura) donde la ventana de 1024 tokens es suficiente y se prioriza la privacidad y la ausencia de conectividad.
- Prototipado de pipelines edge con `onnxruntime-qnn`: el script `run_qnn_llm.py` incluido permite validar rapidamente la ejecucion del modelo en hardware Qualcomm antes de integrarlo en una aplicacion mayor.
- Evaluacion de cuantizacion W4A16 + KV UINT8 en NPU: util para investigadores que quieran medir el impacto de la cuantizacion en calidad y throughput sobre hardware Hexagon, comparando los modos `AR=1` y `AR=64`.
- Despliegue en entornos con restricciones termicas y de memoria: con 51,2 °C de temperatura y 379 MB de RSS en la medicion publicada, el modelo es adecuado para dispositivos embebidos con presupuesto termico ajustado.
- Generacion de texto en aplicaciones industriales o de automocion con SoC Qualcomm: siempre que las tareas se limiten a contextos cortos (<=1024 tokens) y no requieran tool calling ni agentes multi-paso.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 2,27 GB / 1,89 GB | 79,00 | 4,25 | 379 MB / 51,2 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a un archivo `BENCHMARKS.md` del repositorio para el desglose completo de precision y detalles, pero su contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM: los binarios QNN ocupan 2,27 GB (`AR=1`) o 1,89 GB (`AR=64`); el RSS medido en ejecucion es de 379 MB sobre QCS6490.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (medido en QCS6490 DragonWing). No se documenta compatibilidad con otras NPU Hexagon ni con GPU NVIDIA/AMD.
- No cabe en GPU consumer en el sentido habitual: el formato es QNN/ONNX para Hexagon, no safetensors ni GGUF, por lo que no es directamente desplegable en RTX 4090 u otras GPU consumer sin conversion.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con el script `run_qnn_llm.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: `pp128` = 79,00 tokens/s y `tg32` = 4,25 tokens/s en QCS6490 DragonWing con `ctx_len=1024`. La decodificacion es lenta (4,25 tokens/s), adecuada solo para aplicaciones no interactivas o de baja exigencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-4B-QC (este) | ~4B (base Qwen3-4B) | 1024 | QNN / ONNX | Apache-2.0 | NPU Hexagon Qualcomm |
| Qwen/Qwen3-4B | ~4B | No disponible en esta ficha | safetensors | Apache-2.0 | GPU / CPU generica |
| Otras cuantizaciones W4A16 de Qwen3-4B | ~4B | Depende de la variante | GGUF / ONNX | Apache-2.0 | GPU consumer / CPU |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de otros modelos empaquetados especificamente para NPU Hexagon en la informacion proporcionada. Frente a Qwen/Qwen3-4B en safetensors, la ventaja de esta variante es el despliegue directo en NPU Qualcomm con un consumo de memoria muy reducido; la desventaja es la ventana de contexto fijada en 1024 tokens y la dependencia exclusiva de hardware Hexagon.

## Limitaciones y advertencias

- Ventana de contexto muy limitada (1024 tokens): no apta para conversaciones multi-turno largas, RAG con muchos documentos ni tareas que requieran contexto extendido.
- Throughput de decodificacion bajo (4,25 tokens/s en `tg32`): la experiencia de usuario en aplicaciones interactivas puede ser deficiente.
- Dependencia exclusiva de hardware Qualcomm Hexagon HTP: no es desplegable en GPU consumer ni en CPU generica sin conversion adicional no documentada.
- Solo tres idiomas declarados (en, zh, ko); no se garantiza calidad en castellano ni en otros idiomas.
- No se documenta soporte de tool calling, agentes, vision ni modo thinking; no asumir estas capacidades.
- La cuantizacion W4A16 + KV UINT8 puede degradar la calidad respecto al modelo base; no se publican benchmarks de calidad que cuantifiquen esta perdida.
- Riesgo de alucinacion inherente a modelos de 4B, agravado por la cuantizacion agresiva de pesos.
- Licencia Apache-2.0 heredada de Qwen/Qwen3-4B: permite uso comercial, pero deben respetarse las condiciones de la licencia y el archivo NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Repositorio de assets y herramientas (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks referenciado (no incluido en la informacion): BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE y NOTICE dentro del repositorio de Hugging Face

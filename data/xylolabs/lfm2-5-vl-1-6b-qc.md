# Xylolabs/LFM2.5-VL-1.6B-QC

## Resumen

LFM2.5-VL-1.6B-QC es una cuantizacion especializada del modelo multimodal LiquidAI/LFM2.5-VL-1.6B, preparada por Xylolabs para su ejecucion en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el backend QNN. El modelo original es un modelo de vision-lenguaje de 1.600 millones de parametros que acepta imagenes y texto como entrada y genera texto como salida (pipeline image-text-to-text).

El paquete distribuye binarios de contexto QNN listos para ejecutarse en el Hexagon NPU (HTP), con un codificador de vision cuantizado en W8A16 a resolucion 384x384 y un decodificador de texto en W4A16 con longitud de contexto de 1024 tokens. Es relevante porque permite desplegar un modelo multimodal en hardware de borde (edge) de Qualcomm, como los SoC DragonWing, sin necesidad de GPU ni de recompilar el modelo.

La cuantizacion procede del checkpoint de LiquidAI (commit `919fde3d022e`) y conserva la licencia LFM Open License v1.0. El repositorio ocupa 2,1 GB e incluye un script de ejecucion (`run_lfm2_vl_qc.py`) y binarios de pesos para la NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de vision-lenguaje del tipo image-text-to-text (LFM2.5-VL); arquitectura interna de la variante original no detallada en la model card |
| Parametros totales | 1.600 millones (1.6B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (configuracion QNN del decodificador de texto) |
| Tipos de cuantizacion | Vision encoder: W8A16 (pesos 8 bits, activaciones 16 bits); decodificador de texto: W4A16 con KV cache UINT8 |
| Idiomas soportados | Ingles (en), coreano (ko), multilingue |
| Licencia | LFM Open License v1.0 (etiquetada como `other`, `lfm1.0`) |
| Formato de pesos | Binarios QNN / ONNX (ONNX Runtime QNN), con `onnx` y `onnxruntime` en los tags |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe en detalle la arquitectura interna ni el proceso de entrenamiento del modelo original. Se sabe que LFM2.5-VL-1.6B es un modelo multimodal de vision y texto de LiquidAI, con un codificador de vision y un decodificador de lenguaje, del cual Xylolabs ha exportado y cuantizado por separado ambos componentes para su ejecucion en la NPU Hexagon.

La cuantizacion se compone de una torre de vision cuantizada en W8A16 a entrada de 384x384 (con un binario de 596,6 MB) y un decodificador de texto en W4A16 con KV cache en UINT8 (binario de 658,2 MB con `AR=1`). Los pesos originales proceden del commit `919fde3d022e` de LiquidAI/LFM2.5-VL-1.6B. No se han publicado en esta informacion detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto a partir de imagenes (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogo multimodal.
- Entrada multimodal: una imagen a 384x384 mas una secuencia de texto.
- Soporte multilingue, con enfasis en ingles y coreano.
- Ejecucion optimizada para NPU Hexagon de Qualcomm via ONNX Runtime QNN (perfiles `burst` de HTP).
- Inferencia local en hardware de borde sin GPU.
- No se especifican en la model card capacidades de tool calling, agentes, razonamiento multi-paso, audio o modo de pensamiento.

## Casos de uso

- Descripcion de imagenes en dispositivos de borde: el modelo acepta una imagen 384x384 y un prompt en texto, y devuelve una descripcion en ingles; es adecuado para aplicaciones moviles o industriales sin GPU.
- Asistentes visuales en tiempo real en hardware con NPU Hexagon: la torre de vision procesa una imagen en 761,9 ms en un QCS6490, lo que permite interaccion near-real-time en dispositivos con SoC DragonWing.
- Verificacion visual en automatizacion industrial: inspeccion simple de imagenes con prompts cortos, aprovechando los 1024 tokens de contexto del decodificador.
- Accesibilidad en dispositivos: transcripcion de escenas o lectura de paneles para usuarios con discapacidad visual, ejecutada localmente y sin conexion.
- Clasificacion y etiquetado de imagenes con instrucciones en texto: uso como componente en pipelines de procesamiento de imagenes en el dispositivo.
- Prototipado de aplicaciones multimodales: el paquete incluye un script de arranque (`run_lfm2_vl_qc.py`) y un flujo de ejecucion sencillo con `hf download` y ONNX Runtime QNN, adecuado para pruebas en placas Qualcomm.

## Benchmarks y rendimiento

Resultados medidos en un QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y texto con ctx_len=1024):

| Componente | Hardware | Precision | Binario | Velocidad / latencia | RSS / temperatura |
|---|---|---|---|---|---|
| Torre de vision | QCS6490 DragonWing | W8A16 | 596,6 MB | 761,9 ms | 121 MB / 47,7 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + KV UINT8 | 658,2 MB (`AR=1`) | `pp128` 121,32 tokens/s; `tg32` 20,70 tokens/s | 121 MB / 47,7 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon (HTP) de Qualcomm en SoC como QCS6490 DragonWing; requiere ONNX Runtime con backend QNN (`onnxruntime-qnn`) y `fastrpc` 1.0.7 en la placa (con `fastrpc-dev`).
- Memoria: los binarios del modelo suman aproximadamente 1,25 GB en disco (596,6 MB de vision + 658,2 MB de texto); el consumo reportado (RSS) es de 121 MB en el caso medido.
- No esta pensado para GPU convencional (A100, H100, RTX 4090) ni para GPU de consumidor: el formato es QNN, no GGUF ni safetensors.
- Opciones de despliegue: ONNX Runtime QNN en la NPU Hexagon; el runner incluido es `run_lfm2_vl_qc.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: vision 761,9 ms por imagen; texto `pp128` 121,32 tokens/s y `tg32` 20,70 tokens/s en QCS6490 DragonWing (modo `burst`, `AR=1`).
- Requisitos de software: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `pillow`, `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-VL-1.6B-QC | 1,6B | 1024 (config. QNN) | W8A16 vision / W4A16 texto, QNN/ONNX Runtime QNN | LFM Open License v1.0 | Hugging Face, ejecucion en NPU Qualcomm |
| LiquidAI/LFM2.5-VL-1.6B | 1,6B | No disponible en esta informacion | Pesos originales del modelo base | LFM Open License v1.0 | Hugging Face (modelo base) |
| Otros modelos de vision-lenguaje de ~1-2B para borde | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable directo con datos en esta informacion es el modelo base de LiquidAI, del que esta cuantizacion es una derivacion (relacion `quantized`). No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens en la configuracion QNN del decodificador, lo que restringe conversaciones largas y prompts extensos.
- La entrada de vision esta fijada a 384x384; imagenes de mayor resolucion deben redimensionarse, con posible perdida de detalle en tareas de lectura de texto pequeno u OCR fino.
- Idiomas: el modelo base se orienta a ingles y coreano; el soporte de otros idiomas, incluido el espanol, no esta garantizado.
- Riesgo de alucinacion: como todo modelo de lenguaje multimodal, puede generar descripciones incorrectas o inventadas de imagenes; no se documentan evaluaciones de fiabilidad.
- Licencia LFM Open License v1.0 (etiquetada como `other`): es necesario revisar los terminos del fichero LICENSE y NOTICE antes de cualquier uso comercial.
- Dependencia de hardware y software especificos: requiere NPU Hexagon de Qualcomm, `onnxruntime-qnn` y `fastrpc` 1.0.7; no es portable directamente a GPU ni CPU sin reconversion.
- Cambio en el runner (2026-12-29): si la NPU rechaza un fichero de pesos, la version actual finaliza con error (la anterior podia colgar la placa); los pesos no han cambiado.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, etc.) ni evaluaciones de sesgos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-VL-1.6B-QC
- Modelo base LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B/tree/919fde3d022e3f90a4716006f993938ee8c2eb97
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/lfm2.5-vl-1.6b-qc/
- Benchmarks de NPU (repositorio): https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets / proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq

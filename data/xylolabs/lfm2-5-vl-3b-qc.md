# Xylolabs/LFM2.5-VL-3B-QC

## Resumen

LFM2.5-VL-3B-QC es una cuantizacion del modelo multimodal LiquidAI/LFM2.5-VL-3B (3.000 millones de parametros) preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN. El paquete incluye binarios de contexto QNN del codificador visual (384x384, W8A16) y del decodificador de texto (W4A16 con KV en UINT8 y longitud de contexto de 1024 tokens), lo que permite inferencia de imagen-a-texto en hardware embebido sin GPU.

El modelo resuelve el problema de desplegar un VLM de 3B en dispositivos con NPU Hexagon (por ejemplo, la placa QCS6490 DragonWing), donde no hay soporte practico para pesos en precision completa. La cuantizacion reduce el peso total del repositorio a 3,9 GB y los binarios individuales a 601,7 MB (vision) y 1492,2 MB (texto).

Su relevancia actual reside en que demuestra un flujo de despliegue reproducible con `onnxruntime-qnn` y `tokenizers<1`, con cifras medidas en hardware real: 776,7 ms de latencia para el codificador visual y 61,14 tokens/s en prefill (`pp128`) frente a 9,66 tokens/s en generacion (`tg32`) sobre QCS6490. No es un modelo nuevo entrenado, sino una distribucion cuantizada del modelo base de LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada |
| Parametros totales | 3.000 millones (derivado del nombre LFM2.5-VL-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len del decodificador de texto cuantizado) |
| Tipos de cuantizacion | W8A16 (codificador visual), W4A16 + KV UINT8 (decodificador de texto) |
| Idiomas soportados | en, ko, multilingue |
| Licencia | lfm1.0 (LFM Open License v1.0, heredada de LiquidAI/LFM2.5-VL-3B) |
| Formato de pesos | binarios de contexto QNN (pipeline onnxruntime-qnn); repositorio en ONNX Runtime |
| Tamano del repositorio | 3,9 GB |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68 verificado en QCS6490 DragonWing) |
| Resolucion de vision | 384x384 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM2.5-VL-3B (tipo de backbone, mecanismo de atencion, numero de capas o dimensiones). Lo que si se documenta es la estructura de despliegue: dos componentes separados, un codificador visual de 384x384 cuantizado en W8A16 y un decodificador de texto cuantizado en W4A16 con cache KV en UINT8 y ventana de 1024 tokens. Los binarios se ejecutan sobre ONNX Runtime con el proveedor QNN, orientado a la NPU Hexagon.

No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base mas alla de la propia cuantizacion, que emplea un esquema de pesos de 4 bits con activaciones de 16 bits en el decodificador y 8 bits en el codificador visual, manteniendo la cache KV en precision de 8 bits.

## Capacidades

- Generacion de texto a partir de imagenes (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de fotografias.
- Comprension de imagen a 384x384 mediante el codificador visual cuantizado en W8A16.
- Generacion de texto autoregresiva con ventana de contexto de 1024 tokens en la configuracion cuantizada.
- Soporte multilingue limitado a los idiomas declarados: ingles, coreano y otros idiomas multilingues del modelo base.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN, sin necesidad de GPU.
- No se documenta soporte de tool calling, function calling, modo agente, modo thinking, vision a mayor resolucion ni audio en la informacion disponible.

## Casos de uso

- Clasificacion y descripcion de imagenes en dispositivos embebidos: el runner `run_lfm2_vl_qc.py` acepta una imagen y un prompt; con 776,7 ms de latencia del codificador visual y 9,66 tokens/s de generacion en QCS6490, es adecuado para tareas de descripcion puntual en placas con NPU Hexagon sin GPU.
- Asistencia visual en robots o drones de bajo consumo: el modelo cabe en memoria de un SoC Qualcomm (RSS de 226 MB en el benchmark) y permite interpretar la escena con prompts cortos gracias a la ventana de 1024 tokens.
- Preprocesado de imagenes en camaras industriales: generar subtitulos o etiquetas textuales de capturas a 384x384 como paso previo a un pipeline de inspeccion, ejecutando el codificador visual una vez por imagen.
- Prototipado de aplicaciones OCR ligero: formular prompts de lectura de texto sobre imagenes y obtener transcripciones en ingles o coreano, con coste energético bajo al ejecutarse en NPU.
- Evaluacion comparativa de NPUs: el repositorio forma parte de XylolabsInc/npu-benchmarks, por lo que sirve para medir throughput (`pp128` 61,14 y `tg32` 9,66 tokens/s) y temperatura (48,0 °C) en placas Hexagon.
- Validacion de despliegues ONNX Runtime QNN en CI: descargar el paquete con `hf download` y ejecutar el script de prueba para verificar que la NPU acepta los binarios de pesos, un caso de regresion util tras cambios de firmware.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a mediciones de ejecucion en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y `ctx_len=1024`).

| Componente | Hardware | Precision | Binario | Velocidad / latencia | RSS / temperatura |
|---|---|---|---|---|---|
| Torre de vision | QCS6490 DragonWing | W8A16 | 601,7 MB | 776,7 ms | 226 MB / 48,0 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + KV UINT8 | 1492,2 MB (AR=1) | pp128: 61,14 tokens/s; tg32: 9,66 tokens/s | 226 MB / 48,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon con soporte QNN; verificado en QCS6490 DragonWing (HTP v68).
- Memoria: RSS de 226 MB durante la ejecucion segun los benchmarks; el repositorio completo ocupa 3,9 GB en disco.
- Binarios: 601,7 MB para la torre de vision y 1492,2 MB para el decodificador de texto (AR=1).
- No cabe en GPU consumer porque no esta empaquetado para CUDA; los pesos son binarios de contexto QNN para ONNX Runtime.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn`, con las dependencias `numpy`, `tokenizers<1`, `pillow` y `huggingface-hub`.
- Latencia y throughput medidos: 776,7 ms por imagen en vision, 61,14 tokens/s en prefill (`pp128`) y 9,66 tokens/s en generacion (`tg32`) sobre QCS6490; temperatura de 48,0 °C.
- No se documentan estimaciones para otras GPU, vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-VL-3B-QC | 3B (segun nombre) | 1024 tokens | W8A16 / W4A16, binarios QNN | lfm1.0 | Hugging Face, 63 descargas |
| LiquidAI/LFM2.5-VL-3B | no disponible | no disponible | no disponible | lfm1.0 | Hugging Face (modelo base oficial) |

No se dispone de datos sobre otros modelos comparables en la informacion proporcionada. El unico punto de comparacion directo es el modelo base LiquidAI/LFM2.5-VL-3B, del que esta entrega es la version cuantizada para QNN; las diferencias de calidad frente al base no estan documentadas.

## Limitaciones y advertencias

- La ventana de contexto esta recortada a 1024 tokens en el decodificador cuantizado, muy por debajo de lo habitual en tareas multiturno o documentos largos.
- La resolucion de vision es fija a 384x384; imagenes detalladas o texto pequeno pueden perder informacion antes de la inferencia.
- No hay resultados de calidad publicados: las cifras disponibles son de latencia y throughput en hardware concreto, no de acierto en tareas.
- La ejecucion esta limitada a NPU Qualcomm Hexagon con `onnxruntime-qnn`; no es portable a GPU sin reconvertir los pesos.
- La licencia lfm1.0 (LFM Open License v1.0) tiene condiciones propias; conviene revisar `LICENSE` y `NOTICE` antes de uso comercial, ya que no es una licencia permisiva estandar (MIT, Apache 2.0).
- Advertencia del autor: el script `run_lfm2_vl_qc.py` fue reemplazado el 2026-12-29; la version anterior podia colgar la placa si la NPU rechazaba un archivo de pesos. Los pesos no cambiaron.
- El proyecto es comunitario e independiente; no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated, cuyas marcas (Qualcomm, Dragonwing, Hexagon) aparecen solo como referencia.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un VLM generativo, la descripcion de imagenes puede contener contenido inventado y debe validarse en produccion.
- Los idiomas declarados son en, ko y multilingue; no se confirma un rendimiento solido en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-VL-3B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B (revision `35a118d938ce6d123ac2d371649f24a8efb69058`)
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/lfm2.5-vl-3b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq

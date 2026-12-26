# Xylolabs/LFM2.5-VL-3B-QC

## Resumen

LFM2.5-VL-3B-QC es una cuantizacion del modelo multimodal LiquidAI/LFM2.5-VL-3B, publicada por Xylolabs en formato ONNX Runtime QNN para su ejecucion en la NPU Hexagon de Qualcomm. No es un modelo nuevo, sino un artefacto de despliegue: el repo contiene context binaries QNN listos para el runtime `onnxruntime-qnn`, con un codificador de vision a 384x384 en W8A16 y un decodificador de texto en W4A16 con longitud de contexto de 1024 tokens.

El modelo base, LFM2.5-VL-3B de LiquidAI, es un modelo de 3B parametros de tipo image-text-to-text segun el pipeline declarado. Esta publicacion se creo el 16 de diciembre de 2026 y se actualizo el 24 de diciembre de 2026; el repositorio ocupa 3.9 GB y tiene 51 descargas.

Su relevancia es practica: permite ejecutar inferencia multimodal sobre NPU Hexagon (por ejemplo, en plataformas como QCS6490 DragonWing) sin GPU dedicada, con benchmarks publicados de latencia y throughput. Está sujeta a la LFM Open License v1.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal image-text-to-text del base LFM2.5-VL-3B; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 3B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens en el decodificador de texto (ctx_len=1024 en esta cuantizacion) |
| Tipos de cuantizacion | W8A16 en el codificador de vision; W4A16 en el decodificador de texto; KV cache UINT8 |
| Idiomas soportados | en, ko, multilingual |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

La ficha del repositorio no describe los detalles de arquitectura del modelo base ni su proceso de entrenamiento. Lo que si se detalla es la ruptura en componentes del artefacto QNN: un vision tower de 601.7 MB en W8A16, con entrada de imagen a 384x384, y un text decoder de 1492.2 MB en W4A16 con KV cache en UINT8 y ventana de contexto de 1024 tokens.

Segun la model card, los binarios procedurales (context binaries) proceden de LiquidAI/LFM2.5-VL-3B en el commit `35a118d938ce`. No hay informacion sobre volumen de datos de entrenamiento, composicion del dataset, tecnicas de post-entrenamiento (RLHF, DPO) ni innovaciones tecnicas del base.

## Capacidades

- Entrada conjunta de imagen y texto, con salida de texto (pipeline image-text-to-text).
- Vision: procesamiento de imagenes a resolucion fija de entrada 384x384 en el codificador cuantizado.
- Generacion de texto a partir de la imagen y el prompt, con ventana de contexto de 1024 tokens.
- Multilingue, con etiquetas explicitas para ingles, coreano y categorias multilingues.
- No se documenta soporte de tool calling, function calling, modo agente, audio o thinking mode en la informacion disponible.

## Casos de uso

- Descripcion de imagenes en dispositivos embebidos: el modelo procesa una imagen de 384x384 y genera una descripcion textual en entorno NPU, lo que permite aplicaciones de accesibilidad o etiquetado en hardware sin GPU.
- Inspeccion visual en el edge industrial: sobre una plataforma QCS6490 o similar se puede consultar un frame fijo para detectar anomalias descritas en el prompt, con la latencia medida de 776.7 ms en el codificador de vision.
- Asistente de lectura de capturas o documentos cortos: con 1024 tokens de contexto y entrada de imagen, encaja en tareas de extraccion breve de informacion de una pantalla o un documento escaneado.
- Clasificacion y etiquetado de imagenes asistido por lenguaje natural: en lugar de fijar etiquetas cerradas, se pregunta en texto libre que se observa en la imagen.
- Prototipado de aplicaciones multimodales en coreano e ingles: las etiquetas de idioma permiten filtrar despliegues para esos mercados.
- Evaluacion de despliegue NPU: el repo incluye un script de arranque (`run_lfm2_vl_qc.py`) y benchmarks publicados, por lo que sirve para medir rendimiento y memoria de un pipeline multimodal en Qualcomm antes de pasar a produccion.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y texto con `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 601.7 MB | 776.7 ms | 226 MB / 48.0 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 1492.2 MB (AR=1) | pp128 61.14 tokens/s, tg32 9.66 tokens/s | 226 MB / 48.0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon: el artefacto esta compilado para QNN y depende de `onnxruntime-qnn`; no es un modelo GGUF para GPU o CPU convencional.
- Memoria: los binarios ocupan 601.7 MB (vision) y 1492.2 MB (texto); el repositorio completo son 3.9 GB. El RSS reportado en la prueba es de 226 MB.
- Hardware de referencia: QCS6490 DragonWing con Hexagon HTP v68; no hay datos de otros SoC.
- GPU consumer: no disponible; el formato QNN no esta pensado para RTX 4090 u otras GPU NVIDIA.
- Despliegue: ONNX Runtime con backend QNN (`onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `pillow`, `huggingface-hub`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 776.7 ms para el vision tower y 61.14 tokens/s de prefill (pp128) frente a 9.66 tokens/s de generacion (tg32) con AR=1, a 48.0 °C en la prueba de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-VL-3B-QC | 3B | 1024 | ONNX/QNN (Hexagon NPU) | lfm1.0 | Hugging Face, 51 descargas |
| LiquidAI/LFM2.5-VL-3B (base) | 3B | no disponible | safetensors (probable, no confirmado) | lfm1.0 | Hugging Face, repo oficial |
| Alternativas de 3B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La ventana de contexto se limita a 1024 tokens en esta cuantizacion, muy por debajo de los modelos multimodales de uso general.
- La resolucion de imagen es fija a 384x384, lo que limita el detalle en escenas densas o texto pequeno.
- Es una cuantizacion W4A16 en el decodificador: puede producir degradacion de calidad frente al modelo base en tareas de razonamiento o generacion larga. No hay evaluacion de calidad publicada.
- El formato QNN es exclusivo de NPU Qualcomm Hexagon; no es portable a GPU o CPU sin volver a exportar desde el modelo base.
- No se documenta soporte de tool calling, agentes ni vision de video.
- Licencia LFM Open License v1.0: revisar los terminos para uso comercial antes de produccion; el repo incluye un fichero NOTICE.
- Proyecto comunitario independiente: no esta afiliado ni patrocinado por Qualcomm. Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-VL-3B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B/tree/35a118d938ce6d123ac2d371649f24a8efb69058
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/lfm2.5-vl-3b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Fichero de benchmarks del repo: BENCHMARKS.md
- Fichero de licencia: LICENSE y NOTICE en el repositorio

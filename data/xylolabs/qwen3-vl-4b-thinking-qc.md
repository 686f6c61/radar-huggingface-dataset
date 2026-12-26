# Xylolabs/Qwen3-VL-4B-Thinking-QC

## Resumen

Qwen3-VL-4B-Thinking-QC es una distribucion cuantizada del modelo multimodal Qwen3-VL-4B-Thinking de Qwen (Alibaba), empaquetada por Xylolabs como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo original resuelve tareas de imagen-a-texto con razonamiento en cadena de pensamiento: recibe una imagen y un prompt y genera una respuesta textual tras un proceso interno de "thinking". Esta version convierte ese comportamiento en ejecutables ONNX Runtime QNN listos para desplegar en hardware Qualcomm.

El paquete incluye dos componentes: un codificador de vision de 384x384 en precision W8A16 (560,7 MB) y un decodificador de texto W4A16 con KV cache en UINT8 (2.272,3 MB), con una longitud de contexto fijada en 1024 tokens. El repositorio ocupa 5,5 GB. La cuantizacion reduce drasticamente el requisito de memoria frente al modelo base, permitiendo ejecutar un VLM de 4B en SoCs como el QCS6490 DragonWing sin GPU dedicada.

Es relevante ahora porque empuja la inferencia multimodal hacia dispositivos de borde (edge) con NPUs integradas, un segmento en crecimiento en portatiles ARM, embarcados industriales y dispositivos IoT con vision. La licencia Apache-2.0 heredada del modelo base facilita el uso comercial, sujeto a las advertencias de marca y a las limitaciones de la cuantizacion W4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder + text decoder (Qwen3-VL, transformer multimodal con modo thinking); empaquetado como binarios QNN de ONNX Runtime |
| Parametros totales | 4B (heredados del modelo base Qwen3-VL-4B-Thinking) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en el paquete) |
| Tipos de cuantizacion | Vision: W8A16; texto: W4A16 con KV cache UINT8 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios QNN context (ONNX Runtime QNN); libreria onnxruntime |

## Arquitectura y entrenamiento

El modelo original Qwen3-VL-4B-Thinking es un modelo de vision-lenguaje de 4 mil millones de parametros con un codificador visual acoplado a un decodificador de texto autorregresivo. Incorpora un modo de razonamiento explicito (etiquetas think) que separa el proceso interno de deliberacion de la respuesta final. El paquete de Xylolabs no reentrena el modelo, sino que cuantiza y compila ambos componentes para la NPU Hexagon: el codificador de vision funciona en W8A16 a resolucion 384x384 y el decodificador de texto en W4A16 (pesos de 4 bits, activaciones de 16 bits) con la KV cache almacenada en UINT8. No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens, ni el uso de RLHF o DPO en el modelo base.

La innovacion principal de esta publicacion es el empaquetado para ejecucion en NPU Qualcomm via el backend onnxruntime-qnn, con una receta reproducible (script `run_qwen3_vl_qc.py`) y binarios precompilados para el Hexagon HTP v68 en modo `burst`. La cuantizacion W4A16 del decodificador permite mantener la inferencia en un presupuesto de memoria reducido (RSS de 430 MB medido durante la generacion de texto).

## Capacidades

- Generacion de texto a partir de imagenes (image-text-to-text): descripcion de imagenes, extraccion de informacion visual y respuesta a preguntas sobre el contenido de la imagen.
- Modo de razonamiento con etiquetas think, heredado del modelo base Qwen3-VL-4B-Thinking.
- Conversacion multimodal en ingles, chino y coreano.
- Comprension de imagenes a resolucion 384x384 con el encoder empaquetado.
- Generacion de texto a una ventana de contexto de 1024 tokens.
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- No se documenta soporte de tool calling ni de agentes en la model card proporcionada.
- No se documenta soporte de audio en la model card proporcionada.
- Script de ejecucion incluido (`run_qwen3_vl_qc.py`) con CLI para imagenes y prompts.

## Casos de uso

- Inspeccion visual en dispositivos embebidos: el codificador W8A16 a 384x384 se ejecuta en la NPU Hexagon con 706,6 ms de latencia, adecuado para clasificacion y descripcion de imagenes en equipos sin GPU dedicada como el QCS6490 DragonWing.
- Asistencia a personas con discapacidad visual: el modelo puede describir escenas capturadas por una camara integrada y responder preguntas por voz mediante una capa TTS, aprovechando el modo thinking para respuestas mas razonadas.
- Verificacion de calidad en lineas de produccion: analisis de imagenes de piezas para detectar defectos, con un decodificador W4A16 que reduce el consumo de memoria en un nodo industrial.
- Atencion al cliente en kioscos o terminals de borde: respuestas sobre capturas o documentos fotografiados, con contexto de 1024 tokens suficiente para conversaciones cortas de un solo turno relevante.
- Ambitos con restriccion de conectividad: despliegue en dispositivos sin acceso a la nube donde la inferencia multimodal debe ocurrir localmente en el propio aparato.
- Prototipado de aplicaciones VLM en SoCs Qualcomm: el script `run_qwen3_vl_qc.py` permite integrar la inferencia en un pipeline Python existente, y el repositorio npu-benchmarks ofrece mediciones de referencia para comparar configuraciones.
- Extraccion de texto y descripcion de documentos fotografiados: para indexacion o autocompletado en aplicaciones de campo (logistica, inspeccion), siempre que el contenido quede dentro de la ventana de 1024 tokens.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384, texto con `ctx_len=1024`):

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 560,7 MB | 706,6 ms | 461 MB / 45,3 grados C |
| Text decoder | QCS6490 DragonWing | W4A16 + KV UINT8 | 2.272,3 MB (`AR=1`) | `pp128` 84,82 tok/s / `tg32` 4,25 tok/s | 430 MB / 45,3 grados C |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) del modelo cuantizado en la informacion disponible. Solo se han publicado mediciones de velocidad de inferencia en el hardware Qualcomm citado.

## Requisitos de hardware

- VRAM/RAM: no aplica GPU; requiere ejecucion en NPU Hexagon. El texto reporta alrededor de 461 MB de RSS para el codificador de vision y 430 MB para el decodificador de texto. Los binarios ocupan 560,7 MB (vision) y 2.272,3 MB (texto).
- GPU recomendadas: no se indican; el paquete esta orientado a NPU Qualcomm Hexagon (por ejemplo, QCS6490 DragonWing, HTP v68). No es ejecutable en A100, H100, RTX 4090 ni GPU NVIDIA con el formato QNN incluido.
- Consumer GPU: no; requiere hardware con NPU Hexagon y soporte onnxruntime-qnn.
- Opciones de despliegue: onnxruntime + onnxruntime-qnn, con script `run_qwen3_vl_qc.py`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput medidos: vision 706,6 ms por imagen; texto con `pp128` a 84,82 tok/s y generacion `tg32` a 4,25 tok/s en QCS6490 DragonWing.
- Temp/RSS: 45,3 grados C en operacion, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Thinking-QC | 4B | 1024 | QNN (W8A16 / W4A16) | Apache-2.0 | Hugging Face, 56 descargas | 706,6 ms vision, 84,82 tok/s pp128, 4,25 tok/s tg32 en QCS6490 |
| Qwen/Qwen3-VL-4B-Thinking (base) | 4B | no disponible en la informacion | pesos safetensors (no especificado en esta ficha) | Apache-2.0 | Hugging Face | no disponible en la informacion |
| Qwen2.5-VL-3B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

No se dispone en la informacion proporcionada de otros modelos QNN equivalentes para NPU Hexagon con los que comparar directamente. La comparativa mas directa es contra el modelo base Qwen3-VL-4B-Thinking sin cuantizar, que ofrece mayor precision pero requiere hardware MUCHO mas potente y no esta compilado para NPU Hexagon.

## Limitaciones y advertencias

- La cuantizacion W4A16 del decodificador y W8A16 del codificador degrada la calidad frente al modelo base en FP16/BF16; no se reportan metricas de calidad en la informacion.
- La ventana de contexto del paquete esta limitada a 1024 tokens, menos que el modelo original, lo que restringe conversaciones largas y prompts extensos.
- El codificador de vision trabaja a 384x384; imagenes de mayor resolucion se reducen o requieren recorte previo.
- El modelo base esta entrenado principalmente en ingles, chino y coreano; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion inherente a los modelos generativos y al modo de razonamiento (thinking) que puede producir respuestas elaboradas pero incorrectas.
- Riesgo de sesgos heredados del preentrenamiento del modelo base.
- Aviso de marca: proyecto comunitario independiente; no afiliado, respaldado ni patrocinado por Qualcomm Incorporated. Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- La ejecucion requiere hardware NPU Hexagon de Qualcomm; no es portable a GPU o CPU sin conversiones adicionales no incluidas en el repositorio.
- Licencia Apache-2.0 heredada del modelo base; verificar el fichero NOTICE del repositorio para condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Thinking-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-thinking-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

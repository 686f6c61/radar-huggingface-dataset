# Xylolabs/Qwen3-VL-2B-Instruct-QCS6490

## Resumen

Xylolabs/Qwen3-VL-2B-Instruct-QCS6490 es una distribucion cuantizada y compilada para NPU Hexagon de Qualcomm del modelo multimodal Qwen/Qwen3-VL-2B-Instruct, publicado por Xylolabs. No es un modelo entrenado desde cero: es un port optimizado a ONNX Runtime con backend QNN (Qualcomm Neural Network) que empaqueta el codificador de vision en W8A16 y el decodificador de texto en W4A16 con KV cache en UINT8, orientado a ejecucion local en el SoC QCS6490 (Hexagon HTP v68).

El modelo resuelve el problema de desplegar un VLM de 2B parametros en hardware embebido de Qualcomm sin GPU dedicada, con un consumo de memoria del orden de 245-265 MB por componente y latencias de cientos de milisegundos para la torre de vision. Su relevancia actual esta en el creciente interes por inferencia en el borde (edge AI) sobre NPUs de movil, IoT industrial y dispositivos DragonWing.

El contexto de texto compilado esta limitado a 1024 tokens y la entrada de vision a 384x384, lo que restringe su uso a tareas de vision-lenguaje de corta duracion. El autor advierte de un problema conocido de repeticion en descripciones de imagenes con la build actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-lenguaje); empaquetado como binarios de contexto QNN para Hexagon NPU |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en el decodificador de texto) |
| Tipos de cuantizacion | Vision encoder W8A16; text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime + onnxruntime-qnn); repo de 3.0 GB |
| Resolucion de vision | 384x384 |
| Tamano de binarios | Vision tower 551.7 MB; text decoder 1,076.4 MB (AR=1) |
| Libreria | onnxruntime (backend onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-2B-Instruct, un transformer multimodal de 2B parametros con torre de vision y decodificador de texto. Xylolabs no entrena el modelo: toma el checkpoint base (commit `89644892e4d8`), lo cuantiza y lo compila a binarios de contexto QNN especificos para el Hexagon HTP v68 del QCS6490. El codificador de vision se cuantiza a W8A16 y el decodificador de texto a W4A16 con KV cache en UINT8, buscando minimizar el footprint de memoria en el NPU.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF/DPO en esta ficha: esos datos pertenecen al modelo base Qwen3-VL-2B-Instruct y no se detallan en la model card proporcionada. La innovacion tecnica destacable de esta distribucion es el empaquetado QNN con backend onnxruntime-qnn, que permite ejecutar inferencia multimodal sobre la NPU Hexagon en modo `burst`, con metricas de latencia y consumo de memoria publicadas por componente.

## Capacidades

- Generacion de texto y descripcion de imagenes (image-text-to-text) en ingles, chino y coreano.
- Razonamiento visual de corta duracion: descripcion de fotos, respuestas factuales sobre imagenes.
- Conversacion multi-turno limitada a 1024 tokens de contexto.
- Inferencia en NPU Hexagon (QCS6490, HTP v68) mediante ONNX Runtime con backend QNN.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking, audio ni vision de alta resolucion (la entrada esta fijada en 384x384).

## Casos de uso

- Descripcion de imagenes en dispositivos embebidos: el modelo procesa una imagen 384x384 y genera una descripcion textual en la NPU Hexagon, adecuado para camaras IoT o terminales industriales sin GPU dedicada.
- Respuestas factuales sobre imagenes en campo: identificacion de objetos, lectura de etiquetas o comprobaciones visuales cortas, aprovechando que las respuestas factuales breves fueron correctas en la verificacion del autor.
- Asistentes de accesibilidad en movil: generacion de descripciones de escenas para usuarios con discapacidad visual en dispositivos Qualcomm, con latencia de ~710 ms para la torre de vision.
- Clasificacion y anotacion visual en el borde: etiquetado automatico de imagenes en pipelines de inspeccion o inventario, con respuestas cortas para evitar el problema de repeticion conocido.
- Prototipado de VLM en hardware DragonWing: validacion de pipelines multimodales sobre QCS6490 antes de portar a SoCs mayores, usando los binarios QNN ya compilados.
- Investigacion en cuantizacion W4A16/W8A16: banco de pruebas para estudiar el impacto de la cuantizacion en un VLM de 2B sobre NPU, con metricas de RSS y temperatura publicadas.

## Benchmarks y rendimiento

Medidos por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 + texto ctx_len=1024):

| Componente | Hardware | Precision | Binario | Latencia / Throughput | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 551.7 MB | 710.2 ms | 245 MB / 48.4 °C |
| Text decoder | QCS6490 DragonWing | W4A16 + UINT8 KV | 1,076.4 MB (AR=1) | pp128: 186.58 tok/s; tg32: 7.19 tok/s | 265 MB / 48.4 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68 (plataforma DragonWing). No se documenta soporte para GPU ni CPU generica.
- Memoria: ~245 MB RSS para la torre de vision y ~265 MB RSS para el decodificador de texto; binarios de 551.7 MB y 1,076.4 MB respectivamente.
- No cabe en GPU consumer en el sentido habitual: esta compilado exclusivamente para el backend QNN de Hexagon, no para CUDA ni ROCm.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`, `tokenizers<1`, `numpy`, `pillow` y `huggingface-hub`. Script de ejecucion `run_qwen3_vl_qc.py`.
- Latencia y throughput: vision tower 710.2 ms por imagen; decodificador de texto 186.58 tok/s en prefill (pp128) y 7.19 tok/s en generacion (tg32) con AR=1.
- Temperatura medida en ejecucion: 48.4 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-QCS6490 | 2B | 1024 tokens | QCS6490 Hexagon NPU | Apache-2.0 | Hugging Face (118 descargas) |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | no disponible en esta ficha | GPU/CPU generica | Apache-2.0 | Hugging Face |
| Otros VLM 2B para edge (p. ej. ports QNN de Qwen2-VL) | ~2B | variable | NPU Qualcomm | variable | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la ausencia de datos sobre alternativas QNN en la informacion disponible; no se dispone de cifras de rendimiento de terceros para comparar de forma rigurosa.

## Limitaciones y advertencias

- Problema conocido (2026-12-23): las descripciones de fotos en QCS6490 pueden repetir las mismas frases hasta el limite de tokens; las respuestas de texto largas tambien pueden repetirse o degradarse. El autor indica que hay una build corregida en progreso.
- Contexto muy limitado (1024 tokens): no apto para conversaciones largas ni documentos extensos.
- Entrada de vision fijada en 384x384: pierde detalle en imagenes de alta resolucion.
- Solo ingles, chino y coreano; sin soporte documentado de espanol.
- Dependencia exclusiva de hardware Qualcomm Hexagon HTP v68 (QCS6490): no ejecutable en GPU consumer ni en otros SoC sin recompilacion.
- Riesgo de alucinacion inherente a un VLM de 2B, agravado por la cuantizacion W4A16 del decodificador.
- Licencia Apache-2.0 heredada del modelo base; el proyecto es independiente y no esta afiliado ni respaldado por Qualcomm.
- No se documentan capacidades de tool calling ni agentes; no asumir su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-QCS6490
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-instruct-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq

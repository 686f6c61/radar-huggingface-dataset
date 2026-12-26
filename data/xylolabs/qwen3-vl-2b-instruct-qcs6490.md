# Xylolabs/Qwen3-VL-2B-Instruct-QCS6490

## Resumen

Qwen3-VL-2B-Instruct-QCS6490 es una cuantizacion y conversion a binarios de contexto QNN del modelo multimodal Qwen/Qwen3-VL-2B-Instruct, publicada por Xylolabs el 14 de diciembre de 2026 y pensada para ejecutarse en la NPU Hexagon de la plataforma Qualcomm QCS6490 (HTP v68) mediante ONNX Runtime con el execution provider QNN. El paquete incluye un codificador visual a 384x384 en W8A16 y un decodificador de texto en W4A16 con KV cache en UINT8 y longitud de contexto de 1024 tokens, con un tamano de repositorio de 3,0 GB.

El modelo resuelve el problema de llevar un modelo vision-lenguaje de 2.000 millones de parametros a un SoC de bajo consumo, permitiendo inferencia local de imagen-texto sin GPU dedicada. Es relevante porque demuestra la viabilidad de VLMs en NPUs integradas de 2026 y porque su model card documenta una incidencia conocida (repeticion de frases en descripciones largas hasta agotar el limite de tokens) que conviene tener en cuenta antes de llevarlo a produccion. La arquitectura base es un transformer multimodal de Qwen3-VL; el contexto efectivo en esta build es de 1024 tokens, no el contexto nativo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), codificador visual + decodificador de texto, convertido a binarios QNN para Hexagon NPU |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | Vision encoder W8A16 (384x384); text decoder W4A16 con KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (`.onnx` / QNN context binaries), cargables con onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen/Qwen3-VL-2B-Instruct oficial (commit `89644892e4d8`), no un modelo entrenado desde cero. Xylolabs convierte la arquitectura vision-lenguaje en dos componentes desplegables en la NPU Hexagon HTP v68: una torre de vision de 384x384 cuantizada a W8A16 y un decodificador de texto cuantizado a W4A16 (con `AR=1` en la build medida), usando KV cache en UINT8. El binario de la torre de vision ocupa 551,7 MB y el del decodificador 1.076,4 MB.

No se proporciona informacion sobre los datos de entrenamiento originales de Qwen3-VL-2B-Instruct, numero de tokens, composicion del dataset ni si el modelo base empleo RLHF, DPO u otro metodo de alineamiento; esos detalles deben consultarse en la model card del modelo original de Qwen. La principal innovacion de esta publicacion es el pipeline de cuantizacion y empaquetado QNN para una NPU concreta (QCS6490 DragonWing, HTP v68, modo `burst`), con evaluacion de latencia y huella de memoria (RSS de 245 MB para la torre de vision y 265 MB para el decodificador, temperatura de 48,4 °C en ambos).

## Capacidades

- Generacion de texto a partir de imagenes y prompts textuales (pipeline `image-text-to-text`), con respuestas cortas y factuales correctas segun la verificacion del autor.
- Descripcion de imagen y respuesta visual a preguntas en conversaciones de un turno o multi-turno limitadas al contexto de 1024 tokens.
- Soporte multilingue limitado a ingles, chino y coreano segun los metadatos del modelo.
- Inferencia local en NPU Hexagon de Qualcomm, con ejecucion en el SoC QCS6490.
- Capacidades de tool calling, agentes, razonamiento multi-paso, modo thinking/vision/audio y function calling: no disponible como funcionalidad documentada en la model card; al ser una conversion del modelo base Qwen3-VL, su presencia dependeria del modelo original y de la integracion en el runner, pero no se confirma.

## Casos de uso

- Preguntas y respuestas sobre imagenes en dispositivos de borde: el modelo procesa una imagen de 384x384 y un prompt de hasta 1024 tokens localmente en la NPU, adecuado para etiquetado de fotos, lectura de paneles o identificacion de objetos en equipos sin GPU.
- Sistemas de inspeccion industrial embebidos: se puede integrar en la placa QCS6490 de una camara o gateway para describir defectos y responder preguntas factuales en tiempo real con la torre de vision a 710,2 ms por imagen.
- Asistencia a personas con discapacidad visual en dispositivos portatiles: la inferencia local en NPU con un RSS total inferior a 512 MB permite ejecutar descripciones de escena sin enviar imagenes a la nube.
- Prototipado de asistentes de accesibilidad o atencion en kioscos: 1.076,4 MB de decodificador y 551,7 MB de vision permiten desplegar en hardware compacto con memoria limitada, usando respuestas cortas para evitar la incidencia de repeticiones documentada.
- Investigacion en cuantizacion de VLMs para NPU: la publicacion expone latencias de prefilling (186,58 tok/s con pp128) y de generacion (7,19 tok/s con tg32), util para comparar estrategias W4A16 frente a W8A16 en Hexagon.
- Clasificacion y enrutado de imagenes en ingestiones documentales: para respuestas de tipo si/no o etiquetas breves, el modelo es usable con el prompt adecuado, pero no es aconsejable para OCR extenso o resumenes largos.
- Validacion en pipelines de agentes: el propio autor ofrece un prompt para que un agente de codigo ejecute el modelo en ONNX Runtime QNN, util para configurar demos internas.

## Benchmarks y rendimiento

El autor publica mediciones de ejecucion sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, vision 384x384 y contexto 1024):

| Componente | Hardware | Precision | Binario | Latencia / Throughput | RSS / Temperatura |
|---|---|---|---|---|---|
| Torre de vision | QCS6490 DragonWing | W8A16 | 551,7 MB | 710,2 ms | 245 MB / 48,4 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + KV UINT8 | 1.076,4 MB (`AR=1`) | `pp128` 186,58 tok/s; `tg32` 7,19 tok/s | 265 MB / 48,4 °C |

No se publican resultados de benchmarks de calidad del tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: plataforma Qualcomm QCS6490 con NPU Hexagon HTP v68; la model card cita la variante QCS6490 DragonWing.
- VRAM/RAM estimada: los binarios suman 1.628,1 MB (551,7 MB de vision + 1.076,4 MB de decodificador); las mediciones de RSS del proceso son 245 MB para la vision y 265 MB para el texto, aunque el empaquetado completo del repositorio ocupa 3,0 GB en disco.
- GPU: no aplica; el modelo esta empaquetado para la NPU Hexagon y ONNX Runtime QNN, no para CUDA.
- Compatibilidad con GPU de consumo: no disponible; no es un paquete GGUF ni un modelo pensado para A100, H100 o RTX 4090 en este formato.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn` y el script `run_qwen3_vl_qc.py` incluido en el repositorio; no se documenta vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: 710,2 ms por imagen en la torre de vision y 7,19 tok/s de generacion en el decodificador con `tg32`; el prefilling alcanza 186,58 tok/s con `pp128`. Temperatura medida de 48,4 °C en ambos componentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / formato | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-QCS6490 | 2B | 1024 tokens | W8A16 / W4A16, binarios QNN | Apache-2.0 | NPU Hexagon QCS6490 |
| Qwen/Qwen3-VL-2B-Instruct | 2B | Contexto nativo del modelo original (no detallado aqui) | Pesos originales | Apache-2.0 | GPU o CPU con frameworks habituales |
| Otros paquetes para QCS6490 | no disponible | no disponible | no disponible | no disponible | NPU Hexagon |

La comparativa con modelos de la misma categoria es limitada porque el valor diferencial de esta publicacion es el empaquetado para una NPU concreta, no el modelo en si. Frente al Qwen3-VL-2B-Instruct original, esta build sacrifica longitud de contexto (1024 tokens) y precision de pesos a cambio de ejecucion local en NPU con consumo reducido y mediciones de latencia publicadas. No hay en la informacion disponible datos de calidad comparada frente a otros 2B multimodales.

## Limitaciones y advertencias

- Incidencia conocida publicada el 2026-12-23: las descripciones de fotos en QCS6490 pueden repetir las mismas frases hasta el limite de tokens, y las respuestas de texto largas tambien pueden repetirse o degradarse. Las respuestas factuales cortas se verificaron correctas; el autor indica que hay una build corregida en curso.
- Contexto de solo 1024 tokens, muy inferior al contexto nativo del modelo base, lo que limita conversaciones largas, documentos extensos y prompts complejos.
- Idiomas soportados limitados a en, zh y ko; el castellano no aparece entre los idiomas declarados y no hay evaluacion de calidad en espanol.
- Al ser una cuantizacion W4A16 del decodificador y W8A16 de la vision, cabe esperar degradacion en tareas finas (no documentada en la model card, pero asociada al cuanto; no disponible como medicion especifica).
- Riesgo de alucinacion y de descripcion inventada propia de los VLMs, agravado por el defecto de repeticion; para uso en produccion conviene validar con pruebas humanas y limitar la longitud de generacion.
- Disponibilidad restringida al SoC QCS6490 / Hexagon HTP v68; el paquete no funciona en otros aceleradores sin reconversion.
- Licencia Apache-2.0 heredada de Qwen/Qwen3-VL-2B-Instruct; no se han identificado restricciones adicionales de uso comercial en la model card, pero debe revisarse el fichero NOTICE del repositorio.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Validar en el dispositivo final el consumo de memoria y la temperatura, dado que las mediciones corresponden a la placa DragonWing en modo `burst` y a una build concreta (`AR=1`).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-QCS6490
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Commit del modelo base citado: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/tree/89644892e4d85e24eaac8bacfd4f463576704203
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-instruct-qc/
- Repositorio de benchmarks en NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets referenciado: https://github.com/XylolabsInc/tensix-bfp-gptq

# Xylolabs/SmolVLM2-256M-Video-Instruct-QC

## Resumen

SmolVLM2-256M-Video-Instruct-QC es una version cuantizada del modelo multimodal SmolVLM2-256M-Video-Instruct de Hugging Face, empaquetada como context binaries QNN para la NPU Hexagon de Qualcomm. El modelo original es un modelo vision-language de 256 millones de parametros disenado para procesar imagenes y video, con una ventana de contexto de 1024 tokens en esta configuracion cuantizada. La version QC ha sido producida por Xylolabs y esta orientada a la inferencia en dispositivos con NPU Hexagon (por ejemplo, la plataforma QCS6490 DragonWing con HTP v68).

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de vision y lenguaje en hardware de bajo consumo (edge computing) mediante cuantizacion W8A16 y binarios ONNX Runtime con el backend QNN. El repositorio ocupa 0.5 GB e incluye el encoder de vision (149.9 MB) y el decoder de texto (138.1 MB), ambos en precision W8A16, con KV cache en UINT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base: SmolVLM2-256M-Video-Instruct) |
| Parametros totales | 256M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en esta cuantizacion) |
| Tipos de cuantizacion | W8A16 (vision encoder y text decoder), KV cache UINT8 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base SmolVLM2-256M-Video-Instruct es un modelo vision-language de 256 millones de parametros que combina un encoder de vision con un decoder de texto tipo transformer. La version QC mantiene esa arquitectura pero sustituye los pesos originales por binarios QNN compilados para la NPU Hexagon, con cuantizacion W8A16 en ambos componentes y KV cache en UINT8. El encoder de vision opera a resolucion 512x512 y el decoder de texto con una longitud de contexto de 1024 tokens.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens utilizados ni sobre tecnicas de alineacion como RLHF o DPO en la informacion proporcionada. La cuantizacion W8A16 y la compilacion a QNN son las innovaciones tecnicas destacables de esta version, orientadas a reducir el consumo de memoria y acelerar la inferencia en NPU.

## Capacidades

- Generacion de texto condicionada a imagenes (image-text-to-text).
- Procesamiento de video (el modelo base esta disenado para video, aunque la configuracion QC especifica 512x512 de vision y ctx_len=1024).
- Comprension de imagenes y descripcion de contenido visual.
- Inferencia en NPU Hexagon mediante ONNX Runtime con backend QNN.
- Soporte de cuantizacion W8A16 para reducir huella de memoria.
- Idioma: ingles unicamente.
- No se ha documentado soporte de tool calling, function calling, agentes o modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Descripcion de imagenes en dispositivos edge: el modelo puede generar descripciones textuales de imagenes capturadas por camaras en dispositivos con NPU Hexagon, con un encoder de vision de 149.9 MB y latencia de 471.6 ms en QCS6490.
- Asistentes visuales embebidos: integracion en dispositivos IoT o industriales para interpretar imagenes de sensores y generar respuestas en ingles, aprovechando la inferencia en NPU con bajo consumo (116 MB RSS, 52.0 °C).
- Analisis de video en tiempo real en edge: el modelo base soporta video y la configuracion QC permite procesar frames a 512x512 con contexto de 1024 tokens, adecuado para vigilancia o monitorizacion en dispositivos con recursos limitados.
- Clasificacion y etiquetado visual automatizado: generacion de texto descriptivo para imagenes en pipelines de anotacion, ejecutandose localmente sin depender de la nube.
- Prototipado de aplicaciones multimodales en Qualcomm: uso del modelo como referencia para desarrolladores que quieran validar flujos image-text-to-text en plataformas DragonWing antes de escalar a modelos mayores.
- Inferencia offline en dispositivos moviles: despliegue en equipos con NPU Hexagon donde no hay conectividad, con throughput de 48.14 tokens/s en generacion (tg32) y 511.28 tokens/s en prefill (pp128).

## Benchmarks y rendimiento

| Componente | Hardware | Precision | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing (Hexagon HTP v68, burst) | W8A16 | 149.9 MB | 471.6 ms | 116 MB / 52.0 °C |
| Text decoder | QCS6490 DragonWing (Hexagon HTP v68, burst) | W8A16 + UINT8 KV | 138.1 MB (AR=1) | pp128 511.28 tokens/s / tg32 48.14 tokens/s | 116 MB / 52.0 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores son mediciones de rendimiento en hardware especifico.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0.5 GB; el encoder de vision pesa 149.9 MB y el decoder de texto 138.1 MB en W8A16. El RSS medido en QCS6490 es de 116 MB.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing). No se ha documentado soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta version QC.
- Cabe en hardware consumer: si, en dispositivos con NPU Hexagon; no se especifica compatibilidad con GPU consumer convencionales.
- Opciones de despliegue: ONNX Runtime con backend onnxruntime-qnn; el script de uso incluido es run_smolvlm_qc.py.
- Latencia y throughput: 471.6 ms para el vision tower; 511.28 tokens/s en prefill (pp128) y 48.14 tokens/s en generacion (tg32) en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolVLM2-256M-Video-Instruct-QC | 256M | 1024 | apache-2.0 | Hugging Face (ONNX/QNN) |
| SmolVLM2-256M-Video-Instruct (base) | 256M | no disponible en la informacion | apache-2.0 | Hugging Face |
| Otros modelos vision-language de ~256M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles; no se ha documentado soporte multilingue.
- Contexto limitado a 1024 tokens en esta configuracion, lo que restringe conversaciones largas y videos extensos.
- Riesgo de alucinacion inherente a modelos de 256M de parametros; la cuantizacion W8A16 puede degradar la precision respecto al modelo original.
- Hardware especifico: los binarios QNN estan compilados para NPU Hexagon (HTP v68); no son portables a otras arquitecturas sin recompilacion.
- Licencia apache-2.0 permite uso comercial, pero se debe consultar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- No se ha documentado soporte de tool calling, agentes ni modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolVLM2-256M-Video-Instruct-QC
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-256M-Video-Instruct
- Repositorio de assets Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Licencia NOTICE: NOTICE (referenciado en la model card, sin URL directa disponible)

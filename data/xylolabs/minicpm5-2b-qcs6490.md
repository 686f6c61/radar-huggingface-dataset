# Xylolabs/MiniCPM5-2B-QCS6490

## Resumen

MiniCPM5-2B-QCS6490 es una cuantizacion del modelo openbmb/MiniCPM5-2B, un transformer de 2.000 millones de parametros para generacion de texto, preparada por Xylolabs para ejecutarse en la NPU Hexagon HTP v68 del SoC Qualcomm QCS6490 (plataforma DragonWing). El paquete se distribuye como binarios de contexto QNN (QNN context binaries) consumibles mediante `onnxruntime-qnn`, con pesos en W4A16, cabeza LM en 8 bits y cache KV en UINT8 con `ctx_len=1024`.

El modelo resuelve el despliegue de LLM en dispositivos edge con recursos muy limitados: el binario ocupa entre 1.025 y 1.288 MB segun el modo de ejecucion, con un RSS medido de 181 MB y una temperatura de 58,3 grados centigrados en la placa QCS6490. Es relevante porque demuestra inferencia de un modelo de 2B en hardware movil de gama media-baja con throughput de prefill de 287 tokens/s y generacion de 10,54 tokens/s, sin GPU dedicada.

La ficha corresponde a un artefacto de cuantizacion especifico para NPU, no al modelo original: cualquier evaluacion de calidad debe remitirse a la model card de openbmb/MiniCPM5-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-2B; detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 2B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los binarios QNN) |
| Tipos de cuantizacion | W4A16 en pesos, cabeza LM en 8 bits, cache KV en UINT8 |
| Idiomas soportados | ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN para Hexagon HTP v68 (repo de 2,8 GB) |
| Libreria | onnxruntime, onnxruntime-qnn |
| Hardware objetivo | Qualcomm QCS6490 (Hexagon HTP v68, modo `burst`) |
| Tamano en dispositivo | 1.288,2 MB (`AR=1`) / 1.025,2 MB (`AR=64`) |

## Arquitectura y entrenamiento

La informacion disponible solo describe el artefacto de cuantizacion, no el entrenamiento del modelo base. El modelo original openbmb/MiniCPM5-2B es un transformer de 2B parametros; los detalles de numero de capas, dimension oculta, mecanismo de atencion y datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta ficha es el pipeline de despliegue: exportacion a ONNX y compilacion a binarios de contexto QNN para ejecucion en la NPU Hexagon del QCS6490, con cuantizacion W4A16 (pesos de 4 bits, activaciones de 16 bits), cabeza LM en 8 bits y cache KV en UINT8. El contexto se limita a 1024 tokens, coherente con las restricciones de memoria del SoC. Se ofrecen dos variantes de binario segun el factor de auto-regresion (`AR=1` y `AR=64`), lo que permite intercambiar tamano en memoria por estrategia de decodificacion.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento y respuesta a preguntas de proposito general (heredados del modelo base MiniCPM5-2B; no se detallan capacidades especificas en la informacion disponible).
- Ejecucion en NPU Hexagon mediante `onnxruntime-qnn`, con soporte de modo `burst` en HTP v68.
- Inferencia con contexto de hasta 1024 tokens.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Asistentes embebidos en dispositivos QCS6490: el modelo cabe en 1,0-1,3 GB de memoria con 181 MB de RSS, lo que permite integrarlo en equipos con RAM limitada (camaras IP, terminales industriales, gateways IoT) para generar respuestas locales sin conexion a la nube.
- Clasificacion y resumen de texto corto en el borde: con 1024 tokens de contexto y 287 tokens/s de prefill, es adecuado para procesar mensajes, titulares o transcripciones breves y devolver resumenes o etiquetas en tiempo real.
- Generacion de respuestas en ingles, chino o coreano para interfaces multilingues de producto en mercados asiaticos, aprovechando el soporte nativo de los tres idiomas.
- Prototipado de pipelines de inferencia en NPU: el repositorio incluye `run_qnn_llm.py` y benchmarks publicos en XylolabsInc/npu-benchmarks, por lo que sirve como referencia para medir latencia y consumo en QCS6490 antes de portar modelos mayores.
- Automatizacion de tareas de texto en robots o drones con QCS6490: la generacion a 10,54 tokens/s permite producir respuestas de pocas decenas de tokens dentro de presupuestos de tiempo de control.
- Evaluacion comparativa de cuantizacion W4A16 frente a alternativas en NPU: el desglose de precision y los binarios `AR=1`/`AR=64` permiten estudiar el compromiso entre tamano, throughput y calidad en hardware Hexagon.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 1.288,2 MB / 1.025,2 MB | 287,00 | 10,54 | 181 MB / 58,3 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El repositorio remite a BENCHMARKS.md para el desglose completo de precisiones.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68 (plataforma DragonWing); no esta pensado para GPU ni CPU generica.
- Memoria en dispositivo: binario de 1.288,2 MB (`AR=1`) o 1.025,2 MB (`AR=64`), con RSS medido de 181 MB durante la inferencia.
- No cabe en GPU consumer: el formato es ONNX/QNN especifico de Hexagon, no GGUF ni safetensors.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers<1` y `huggingface-hub`; script de ejecucion `run_qnn_llm.py`.
- Throughput medido: 287,00 tokens/s en prefill (`pp128`) y 10,54 tokens/s en generacion (`tg32`) en modo `burst`.
- Temperatura medida: 58,3 °C en la placa QCS6490 durante la prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-QCS6490 | 2B | 1024 | NPU Hexagon HTP v68 (QCS6490) | Apache-2.0 | Hugging Face, 219 descargas |
| openbmb/MiniCPM5-2B | 2B | no disponible | GPU/CPU generica | Apache-2.0 | Hugging Face (modelo base) |
| Otros modelos de 2B cuantizados para edge | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque no se dispone de datos de otros artefactos QNN equivalentes en la informacion proporcionada. Frente al modelo base, esta version sacrifica contexto (1024 tokens) y precision (W4A16) a cambio de ejecucion en NPU con un consumo de memoria de 1,0-1,3 GB.

## Limitaciones y advertencias

- Contexto muy reducido (1024 tokens): no apto para tareas que requieran ventanas largas, recuperacion sobre documentos extensos ni conversaciones multi-turno prolongadas.
- Cuantizacion agresiva (W4A16, cabeza LM en 8 bits, cache KV en UINT8): puede degradar la calidad respecto al modelo base; no se publican evaluaciones de calidad en la informacion disponible.
- Restriccion de hardware: solo ejecuta en NPU Hexagon HTP v68 (QCS6490); no es portable a GPU, CPU ni otras NPU sin recompilacion.
- Cobertura idiomatica limitada a ingles, chino y coreano; no se declara soporte de castellano.
- Riesgo de alucinacion inherente a modelos de 2B, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el aviso de marcas indica que es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- El artefacto es una cuantizacion de terceros (Xylolabs) sobre un commit concreto del modelo base (`42433e90dad9`); conviene fijar esa revision en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-QCS6490
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/minicpm5-2b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq

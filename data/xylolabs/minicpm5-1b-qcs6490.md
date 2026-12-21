# Xylolabs/MiniCPM5-1B-QCS6490

## Resumen

MiniCPM5-1B-QCS6490 es una cuantización del modelo base openbmb/MiniCPM5-1B publicada por Xylolabs, empaquetada como context binaries de QNN para la NPU Hexagon de Qualcomm. El modelo está pensado para ejecutar inferencia de generación de texto en hardware Qualcomm QCS6490 DragonWing (Hexagon HTP v68), no para servidores con GPU. La cuantización emplea pesos W4A16, cabeza LM de 8 bits y caché KV de 8 bits con una longitud de contexto de 1024 tokens.

El repo contiene los binarios QNN ya compilados (1,3 GB en total, con binarios de 549,6 MB y 350,4 MB según el modo de ejecución) y un script `run_qnn_llm.py` que usa `onnxruntime-qnn`. La relevancia actual está en el despliegue en el borde: permite ejecutar un modelo de 1B en una NPU de bajo consumo con 176 MB de RSS y alrededor de 60 °C, lo que abre la puerta a asistentes locales en dispositivos embebidos.

La licencia es Apache-2.0, heredada del modelo base, y los idiomas declarados son inglés, chino y coreano. No es un modelo entrenado desde cero por Xylolabs, sino una conversión y cuantización del checkpoint MiniCPM5-1B (commit `ac83f813ba7d`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-1B), convertido a ONNX/QNN |
| Parametros totales | 1B (según el identificador del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 en pesos, cabeza LM de 8 bits, caché KV UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios QNN (context binaries) para Hexagon NPU, con wrapper ONNX Runtime (`onnxruntime-qnn`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base openbmb/MiniCPM5-1B, un transformer de aproximadamente 1B de parámetros. Xylolabs no ha entrenado el modelo: ha partido del checkpoint `ac83f813ba7d` y lo ha cuantizado y compilado para la NPU Hexagon HTP v68 de Qualcomm. La cuantización es W4A16 (pesos de 4 bits, activaciones de 16 bits), con cabeza LM en 8 bits y caché KV en UINT8, lo que reduce el tamaño de los binarios a 549,6 MB (modo `AR=1`) o 350,4 MB (modo `AR=64`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá de la conversión a QNN y el empaquetado para el runtime `onnxruntime-qnn`.

## Capacidades

- Generación de texto en inglés, chino y coreano.
- Razonamiento básico y respuesta a preguntas, limitado por el tamaño de 1B de parámetros.
- Ejecución en NPU Hexagon mediante `onnxruntime-qnn`, con modos de ejecución `AR=1` y `AR=64`.
- Caché KV cuantizada en UINT8 para reducir huella de memoria.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento (etiquetas think) en la información disponible.

## Casos de uso

- Asistentes locales en dispositivos embebidos: el modelo cabe en 176 MB de RSS y se ejecuta en la NPU de un QCS6490, por lo que es adecuado para asistentes de voz o texto en dispositivos de bajo consumo sin conexión a la nube.
- Clasificación y etiquetado de texto en el borde: con 1024 tokens de contexto y generación a 22 tokens/s, sirve para tareas de resumen corto o categorización en tiempo real en hardware Qualcomm.
- Prototipado de aplicaciones con `onnxruntime-qnn`: el repo incluye `run_qnn_llm.py`, lo que facilita integrar el modelo en pipelines de inferencia locales para pruebas de concepto.
- Procesamiento de texto multilingüe (en, zh, ko) en dispositivos: útil para aplicaciones que necesitan atender consultas en esos tres idiomas sin depender de servicios externos.
- Evaluación de rendimiento en NPU: el repo publica benchmarks en QCS6490 DragonWing, por lo que sirve como referencia para medir latencia y throughput en hardware similar.
- Despliegue en entornos con restricciones térmicas y de memoria: el consumo de 176 MB y 59,8 °C permite integrarlo en dispositivos con presupuesto térmico ajustado.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binary (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV + W8 head | 549.6 MB / 350.4 MB | 611.27 | 22.04 | 176 MB / 59.8 °C |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Qualcomm QCS6490 DragonWing con Hexagon HTP v68; no está pensado para GPU convencional.
- VRAM estimada: no aplica; el modelo se ejecuta en NPU con 176 MB de RSS.
- GPU recomendadas: no disponible (el repo está orientado a NPU Qualcomm).
- Cabe en consumer GPU: no disponible; el formato QNN no es directamente ejecutable en GPU estándar.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repo.
- Latencia y throughput: 611,27 tokens/s en prefill (`pp128`) y 22,04 tokens/s en generación (`tg32`) en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-QCS6490 | 1B | 1024 | QNN (Hexagon NPU) | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-1B | 1B | no disponible | safetensors (modelo base) | Apache-2.0 | Hugging Face |
| Otros modelos de 1B para NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se han encontrado en la información proporcionada otras cuantizaciones QNN comparables de la misma categoría.

## Limitaciones y advertencias

- El contexto está limitado a 1024 tokens, insuficiente para tareas que requieran ventanas largas.
- El modelo base tiene 1B de parámetros, por lo que su capacidad de razonamiento y conocimiento factual es limitada y el riesgo de alucinación es alto en preguntas abiertas.
- Solo se declaran inglés, chino y coreano; no hay soporte documentado de español.
- Los binarios QNN son específicos de la NPU Hexagon HTP v68 (QCS6490); no son portables a otros aceleradores sin recompilación.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines complejos.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repo.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-QCS6490
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Guía de ejecución: https://modelzoo.xylolabs.com/m/minicpm5-1b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq

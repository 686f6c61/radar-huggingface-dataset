# Xylolabs/MiniCPM5-1B-QC

## Resumen
MiniCPM5-1B-QC es una cuantizacion del modelo MiniCPM5-1B de OpenBMB, empaquetada por Xylolabs como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo original es un transformer de 1.000 millones de parametros orientado a generacion de texto, y esta variante lo exporta a ONNX Runtime con el backend QNN para ejecutarse sobre aceleradores HTP v68 (por ejemplo, QCS6490 DragonWing).

La relevancia de esta publicacion reside en que habilita inferencia de un LLM de 1B en hardware de borde con NPU dedicada, usando cuantizacion W8A16 con LM head de 8 bits y cache KV UINT8, sin necesidad de GPU. El paquete incluye un script de ejecucion (`run_qnn_llm.py`) y benchmarks medidos en placa, lo que facilita su evaluacion en escenarios de dispositivos embebidos.

La ventana de contexto configurada en los binarios es de 1024 tokens (`ctx_len=1024`). El modelo esta publicado bajo licencia Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de openbmb/MiniCPM5-1B) |
| Parametros totales | Aproximadamente 1.000 millones (1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W8A16, LM head de 8 bits, KV cache UINT8 |
| Idiomas soportados | Ingles, chino, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN), un archivo de 890,6 MB para AR=1 y AR=64; capa de salida repartida en dos archivos |

## Arquitectura y entrenamiento
MiniCPM5-1B-QC no es un modelo entrenado desde cero, sino una cuantizacion post-entrenamiento del checkpoint `ac83f813ba7d` de OpenBMB/MiniCPM5-1B. La arquitectura subyacente es un transformer de aproximadamente 1B de parametros, y la cuantizacion se ha realizado en formato W8A16 (pesos de 8 bits, activaciones de 16 bits) con cabezal LM de 8 bits y cache KV en UINT8.

Segun el changelog del autor (2026-12-29), la version actual reemplaza una cuantizacion previa de 4 bits por una de 8 bits, calibrada con mas texto y con las propias respuestas del modelo. Este cambio mejora la precision en la bateria de prueba interna (de 70 a 77 aciertos en 96 preguntas) a costa de mayor tamano y menor velocidad de decodificacion (14,61 frente a 22,04 tokens por segundo). No se dispone de informacion sobre datos de entrenamiento, RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades
- Generacion de texto en ingles, chino y coreano.
- Razonamiento basico y respuesta a preguntas de conocimiento general (a validar mediante la bateria de prueba del autor).
- Ejecucion en NPU Qualcomm Hexagon mediante ONNX Runtime con backend QNN.
- Soporte de prompts multiples en una sola ejecucion (parametro `--prompt` repetible en `run_qnn_llm.py`).
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, vision o audio en la documentacion disponible.

## Casos de uso
- Asistentes de texto en dispositivos de borde: el modelo cabe en 890,6 MB de binarios y 184 MB de RSS, lo que permite integrarlo en placas con NPU Hexagon (QCS6490 y similares) para tareas de generacion de texto sin GPU.
- Preguntas y respuestas cortas en ingles, chino o coreano: con 1024 tokens de contexto y 14,61 tokens/s de decodificacion, es adecuado para dialogos breves o consultas puntuales en lenguas de esos idiomas.
- Prototipado de pipelines QNN: el repositorio incluye un script de ejecucion y guia de instalacion, lo que lo convierte en una referencia para desarrolladores que quieran medir latencia y precision en sus propias placas.
- Validacion de cuantizacion: los autores publican una bateria de 96 preguntas con aciertos por version (77 en la actual, 70 en la anterior), util como benchmark de regresion al re-cuantizar modelos.
- Inferencia en entornos con restricciones de memoria: el RSS de 184 MB y la ejecucion sobre NPU lo hacen apto para sistemas embebidos con poca RAM y sin GPU.
- Evaluacion comparativa de NPUs: el repositorio `XylolabsInc/npu-benchmarks` permite contrastar el rendimiento entre plataformas usando este modelo como carga representativa.

## Benchmarks y rendimiento
Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp | Aciertos / original |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV + W8 head | 890,6 MB, un archivo para ambos | 515,60 | 14,61 | 184 MB / 49,6 °C | 77 de 96 / 78 de 96 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM: no aplica directamente, al ejecutarse sobre NPU Hexagon; el RSS medido es de 184 MB y el binario ocupa 890,6 MB.
- Hardware soportado: NPU Qualcomm Hexagon HTP v68 (por ejemplo, QCS6490 DragonWing). No se indican otras plataformas en la informacion disponible.
- Requiere `fastrpc` 1.0.7 en la placa y el paquete `fastrpc-dev` para compilar/ejecutar.
- No esta orientado a GPU de consumo; la ejecucion se realiza mediante ONNX Runtime con el backend QNN.
- Opciones de despliegue: script `run_qnn_llm.py` con dependencias `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`.
- Rendimiento medido en QCS6490: 515,60 tokens/s de prefill (pp128) y 14,61 tokens/s de generacion (tg32).

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. En terminos de categoria, la alternativa natural seria el propio `openbmb/MiniCPM5-1B` en precision completa, pero no hay benchmarks comparativos publicados en la documentacion disponible.

## Limitaciones y advertencias
- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran ventanas largas.
- Solo soporta ingles, chino y coreano; no hay indicacion de soporte de castellano.
- Riesgo de alucinacion propio de un modelo de 1B; la precision en la bateria interna es del 80,2 % (77/96), inferior a la del modelo original (78/96), por lo que hay perdida respecto a la version sin cuantizar.
- La cuantizacion W8A16 y el cache KV UINT8 introducen degradacion adicional respecto al modelo base.
- Dependencia de hardware Qualcomm Hexagon; no es ejecutable en GPU convencional sin re-conversion.
- Restricciones de marca: proyecto comunitario no afiliado a Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion del modelo base y el archivo NOTICE.
- El tamano y la velocidad han empeorado respecto a la version anterior (4 bits): 14,61 frente a 22,04 tokens/s, a cambio de mayor precision.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-1b-qc/
- Repositorio de cuantizacion (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq

# Xylolabs/Mistral-7B-Instruct-v0.3-QC

## Resumen

Mistral-7B-Instruct-v0.3-QC es una cuantización de Mistral-7B-Instruct-v0.3 (desarrollado originalmente por Mistral AI) publicada por Xylolabs y empaquetada como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El objetivo es ejecutar un modelo de 7.000 millones de parámetros en dispositivos con acelerador Hexagon (plataforma QCS6490 DragonWing) mediante ONNX Runtime QNN, con pesos en precisión W4A16 y caché KV en UINT8.

El modelo conserva la arquitectura del original: un decoder transformer de 32 capas con Grouped Query Attention (GQA), cuantizado a 4 bits los pesos y 16 bits las activaciones. La ventana de contexto queda fijada en 1.024 tokens, una cifra notablemente inferior a los 32.768 tokens del modelo base, por las restricciones del runtime QNN y del hardware objetivo.

Su relevancia radica en que permite inferencia local en hardware de borde con NPU Qualcomm sin GPUs dedicadas, con un consumo de memoria de aproximadamente 452 MB en ejecución y una temperatura de 57,4 °C sobre el dispositivo de referencia. El repositorio ocupa 4,2 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 32 capas con Grouped Query Attention (GQA) |
| Parametros totales | 7.240 millones (heredados de Mistral-7B-Instruct-v0.3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), cache KV en UINT8 |
| Idiomas soportados | ingles, frances, aleman, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN / ONNX Runtime (`onnxruntime-qnn`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Mistral-7B-Instruct-v0.3, un transformer decoder de 32 capas con GQA, entrenado por Mistral AI y posteriormente ajustado para instrucciones. Xylolabs no ha reentrenado el modelo: ha realizado una cuantización y conversión a binarios de contexto QNN optimizados para el Hexagon Tensor Processor (HTP v68) de la plataforma QCS6490 DragonWing.

La cuantización aplicada es W4A16, es decir, pesos en 4 bits y activaciones en 16 bits, con una caché KV de tipo UINT8 que reduce el consumo de memoria. El runtime esperado es ONNX Runtime con el backend `onnxruntime-qnn`. No se dispone de información sobre el dataset de cuantización, el proceso de calibración, ni sobre si se aplicaron técnicas de ajuste adicionales. El modelo base de Mistral integra atención con ventana deslizante y decodificación estándar autoregresiva; el paquete QC no documenta innovaciones adicionales propias.

## Capacidades

- Generación de texto autoregresiva en ingles, frances, aleman y coreano.
- Instrucciones conversacionales multi-turno, heredadas del ajuste instructivo del modelo base.
- Razonamiento básico, síntesis de texto, resumen y respuesta a preguntas dentro de la ventana de 1.024 tokens.
- Soporte de tool calling y function calling según las capacidades del modelo base, aunque no está documentado específicamente en la model card de la cuantización.
- Ejecución en NPU Hexagon mediante ONNX Runtime QNN, con dos modos de decodificación especulativa (AR=1 y AR=64) reflejados en los benchmarks.
- No se documentan capacidades de visión, audio, modo thinking extendido ni agentes multietapa específicas de esta cuantización.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo puede ejecutarse localmente en una NPU Hexagon (QCS6490 DragonWing) con aproximadamente 452 MB de memoria residente, lo que permite asistencia en tiempo real sin conexión a la nube.
- Automatización industrial y robótica embebida: la ventana de 1.024 tokens resulta adecuada para comandos cortos y contexto acotado, lo que encaja en tareas de control por voz o texto en entornos con recursos limitados.
- Clasificación y enriquecimiento de textos cortos en dispositivos IoT: con 2,63 tokens/s de generación y 77,56 tokens/s en prefill de 128 tokens, permite procesar consultas breves de forma sostenida en hardware de borde.
- Prototipado de aplicaciones con NPU Qualcomm: el quickstart en `run_qnn_llm.py` y el runner `onnxruntime-qnn` facilitan la integración en pipelines de desarrollo para Android, Linux embebido o sistemas basados en DragonWing.
- Evaluación comparativa de cuantizaciones en hardware Qualcomm: disponible como referencia reproducible en el repositorio `XylolabsInc/npu-benchmarks` para medir latencia, throughput y temperatura con W4A16 y KV UINT8.
- Inferencia en vehículos o dispositivos sanitarios con requisitos de privacidad: al ejecutarse enteramente en el dispositivo y sin llamadas a red, permite tratar datos sensibles cumpliendo requisitos de soberanía de datos.
- Tareas multilingües concretas en ingles, frances y aleman en contextos de borde, siempre que la entrada y la salida quepa en 1.024 tokens y se acepte la calidad de una cuantización W4A16.

## Benchmarks y rendimiento

Medidas en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 3,88 GB / 3,75 GB | 77,56 | 2,63 | 452 MB / 57,4 °C |

No se han publicado resultados de benchmarks como MMLU, HumanEval o GSM8K en la información disponible. Tampoco se ofrecen comparativas numéricas frente a otras cuantizaciones del mismo modelo.

## Requisitos de hardware

- VRAM equivalente: no aplica en GPUs; el modelo está pensado para NPU Hexagon integrada en SoC Qualcomm (QCS6490 DragonWing). El ejecutable pesa 3,88 GB (AR=1) o 3,75 GB (AR=64).
- Memoria residente: 452 MB (RSS) durante la inferencia según la medición oficial.
- GPU recomendadas: no se documentan; no es un modelo destinado a GPU. Alternativas en GPU exigirían reconversión fuera del runtime QNN.
- Compatibilidad con GPU de consumo: no aplica; el paquete se distribuye como binarios QNN para Hexagon HTP v68.
- Opciones de despliegue: ONNX Runtime con backend `onnxruntime-qnn`; script `run_qnn_llm.py`; dependencias `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub`, además de `fastrpc` 1.0.7 (y `fastrpc-dev` en la placa).
- Latencia y throughput medidos: 77,56 tokens/s en prefill de 128 tokens y 2,63 tokens/s en generación de 32 tokens, con 57,4 °C de temperatura.
- Licencia: no se exige ningún otro runtime, pero la ejecución está atada a la NPU Hexagon y a la versión del stack Qualcomm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peruano / Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-QC (este) | 7,24 B (W4A16) | 1.024 tokens | Apache-2.0 | Hugging Face + runner ONNX Runtime QNN |
| mistralai/Mistral-7B-Instruct-v0.3 (original) | 7,24 B | 32.768 tokens | Apache-2.0 | Hugging Face, safetensors |
| Mistral-7B-Instruct-v0.3 en GGUF (comunitaria) | 7,24 B (4 bits) | segun runtime (hasta 32.768) | Apache-2.0 | llama.cpp, Ollama, etc. |
| Otras cuantizaciones QNN para Hexagon | no disponible | no disponible | no disponible | no disponible |

El elemento diferenciador de esta ficha es el empaquetado específico para NPU Qualcomm Hexagon. Frente al modelo original, reduce el contexto de 32.768 a 1.024 tokens y cambia el formato de pesos de safetensors a binarios QNN. Frente a cuantizaciones GGUF para CPU/GPU, ofrece aceleración NPU a cambio de una portabilidad mucho más restringida.

## Limitaciones y advertencias

- Contexto reducido: la ventana de 1.024 tokens es muy inferior a los 32.768 del modelo base, lo que invalida tareas de razonamiento sobre documentos largos, RAG con muchos fragmentos o conversaciones extensas.
- Dependencia del hardware: los binarios QNN solo se ejecutan en NPU Hexagon compatibles (referencia: HTP v68 en QCS6490 DragonWing). No hay ruta documentada para GPU o CPU genéricas.
- Riesgo de alucinación: heredado del modelo base Mistral-7B-Instruct-v0.3; se agrava potencialmente en generación larga (2,63 tokens/s) y con cuantización 4 bits.
- Idiomas: la model card lista ingles, frances, aleman y coreano; el castellano no está declarado entre los idiomas soportados, por lo que el rendimiento en español no está garantizado.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar `NOTICE` y los términos de Mistral AI para el modelo base.
- Estado del proyecto: proyecto comunitario (Xylolabs) no afiliado a Qualcomm; no se garantiza soporte a largo plazo ni mantenimiento continuo más allá del changelog del 31 de diciembre de 2026.
- Falta de benchmarks de calidad: no hay resultados de MMLU, HumanEval, GSM8K ni comparativas frente a otras cuantizaciones; la evaluación numérica se limita a throughput y temperatura.
- Temperatura medida de 57,4 °C en condiciones de uso sostenido; entornos industriales con poca ventilación pueden requerir disipación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-QC
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del proyecto tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- `BENCHMARKS.md` (referenciado en la model card): ruta relativa dentro del repositorio del modelo
- `NOTICE` y `LICENSE`: archivos incluidos en el repositorio del modelo

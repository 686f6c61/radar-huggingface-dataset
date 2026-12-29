# Xylolabs/LFM2.5-1.2B-Thinking-QC

## Resumen
LFM2.5-1.2B-Thinking-QC es una cuantizacion de contexto QNN (Qualcomm Neural Network) del modelo LiquidAI/LFM2.5-1.2B-Thinking, publicada por Xylolabs. El resultado no es un modelo en pesos safetensors de proposito general, sino un paquete de binarios de contexto QNN listos para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor de ejecucion QNN. La arquitectura subyacente es un decodificador hibrido de razonamiento de 16 capas con aproximadamente 1.200 millones de parametros.

El paquete esta pensado para despliegue en dispositivos con hardware Qualcomm (por ejemplo, SoC como el QCS6490 DragonWing, NPU Hexagon HTP v68). Usa cuantizacion W4A16 para pesos y KV en UINT8, con una longitud de contexto fija de 1024 tokens. En la placa de referencia se reportan 456,47 tokens/s en prefill (`pp128`) y 19,33 tokens/s en generacion (`tg32`), con un consumo de memoria residente de 126 MB y una temperatura de 51,9 grados.

Su relevancia radica en que demuestra la ejecucion local de un modelo de razonamiento pequeno en hardware embebido optimizado para IA, sin depender de GPU ni de la nube. Sin embargo, al ser una cuantizacion derivada, sus capacidades y licencia estan sujetas al modelo base: la licencia LFM Open License v1.0, con las obligaciones que arrastra.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido decodificador de razonamiento de 16 capas (modelo base) |
| Parametros totales | 1.2B (según el nombre del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en esta cuantizacion) |
| Tipos de cuantizacion | W4A16 (pesos 4-bit, activaciones 16-bit) y KV en UINT8 |
| Idiomas soportados | ingles, coreano, chino, japones y multilingue |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | Binarios de contexto QNN empaquetados sobre ONNX Runtime QNN; tamano del repo 1.5 GB |
| Modelo base | LiquidAI/LFM2.5-1.2B-Thinking (relacion: quantized) |

## Arquitectura y entrenamiento
El modelo subyacente LFM2.5-1.2B-Thinking presenta una arquitectura de decodificador hibrido de razonamiento con 16 capas y 1.200 millones de parametros. Esta cuantizacion, realizada por Xylolabs, convierte el modelo base en binarios de contexto QNN optimizados para la NPU Hexagon de Qualcomm, aplicando cuantizacion W4A16 para pesos y UINT8 para la cache KV. El rol de Xylolabs es de cuantizacion y empaquetado para inferencia en hardware especifico, no de entrenamiento.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, si hubo RLHF/DPO ni innovaciones tecnicas concretas del modelo original mas alla de la denominacion "Thinking" (etiquetas think). La cuantizacion fija el contexto en 1024 tokens y esta orientada a dispositivos Qualcomm.

## Capacidades
- Generacion de texto en ingles, coreano, chino y japones, con soporte multilingue segun la model card.
- Modo de razonamiento ("Thinking"), indicado por el nombre del modelo y la referencia a etiquetas think en el modelo base.
- Cuantizada para ejecucion en NPU Hexagon via ONNX Runtime con proveedor QNN.
- Contexto de 1024 tokens, adecuado para prompts cortos y solicitudes de un solo turno o conversaciones breves.
- El soporte de tool calling, function calling, agentes o multi-step reasoning no esta documentado en la informacion disponible.
- Vision no disponible segun la informacion proporcionada.

## Casos de uso
- Inferencia local en dispositivos embebidos Qualcomm: ejecutar generacion de texto directamente en la NPU Hexagon de placas como la QCS6490 DragonWing, aprovechando el bajo consumo de memoria (126 MB RSS) y las temperaturas moderadas.
- Aplicaciones IoT con interfaz de texto: responder consultas sencillas en ingles o chino en entornos de recursos limitados donde no hay GPU ni conexion a la nube.
- Prototipado rapido de pipelines ONNX Runtime QNN: usar el modelo como prueba de concepto para validar el flujo de descarga, carga y ejecucion descrito en el quickstart.
- Asistentes de razonamiento breve: aprovechar el modo "Thinking" para preguntas logicas o de razonamiento en ventanas de hasta 1024 tokens, ideales para tareas acotadas.
- Evaluacion comparativa de rendimiento en NPU: emplear el ejemplo de benchmark (pp128 456,47 tokens/s; tg32 19,33 tokens/s) como referencia en placas con Hexagon HTP v68.
- Despliegue educativo y de investigacion: estudiar como se cuantizan modelos de 1.2B a W4A16 con KV UINT8 para NPU y medir el impacto en latencia y memoria.
- Demos de generacion multilingue en dispositivo: generar respuestas en ingles, coreano, chino y japones dentro de la ventana de contexto fija.

## Benchmarks y rendimiento
Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temperatura |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 658 MB / 526 MB | 456,47 | 19,33 | 126 MB / 51,9 °C |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/NPU: requiere una NPU Qualcomm Hexagon (proveedor QNN). El paquete pesa aproximadamente 658 MB (AR=1) y 526 MB (AR=64) en binarios de contexto.
- GPU recomendadas: no aplica; este paquete esta destinado a NPU Hexagon, no a GPU.
- Cabe en GPU consumer: no es su objetivo; depende de hardware Qualcomm con soporte QNN.
- Opciones de despliegue: ONNX Runtime con onnxruntime-qnn, junto con tokenizers (<1), numpy y huggingface-hub. No esta documentado vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 456,47 tokens/s de prefill y 19,33 tokens/s de generacion en QCS6490 DragonWing, con 126 MB RSS y 51,9 °C.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-Thinking-QC | 1.2B (cuantizado W4A16) | 1024 | pp128 456,47 tk/s; tg32 19,33 tk/s (QCS6490) | lfm1.0 | Hugging Face, 87 descargas |
| LiquidAI/LFM2.5-1.2B-Thinking (base) | 1.2B | No disponible | No disponible en la informacion | lfm1.0 | Hugging Face |
| Otros modelos de ~1.2B en NPU | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Contexto muy corto: 1024 tokens fijos en esta cuantizacion, insuficiente para documentos largos o conversaciones extensas.
- Dependencia de hardware: solo funciona en NPU Qualcomm Hexagon con ONNX Runtime QNN; no es desplegable en GPU generalista.
- Es una cuantizacion derivada: los sesgos, alucinaciones y limitaciones del modelo base se heredan y pueden amplificarse por la cuantizacion W4A16.
- Licencia LFM Open License v1.0: revisar las condiciones de la licencia del modelo base antes de uso comercial.
- El proyecto es comunitario e independiente; no cuenta con el respaldo ni patrocinio de Qualcomm.
- La model card advierte de que el runner ha sido actualizado: una version antigua podia colgar la placa si la NPU rechazaba un archivo de pesos. Usar la ultima version de run_lfm25_qc.py.
- No hay documentacion sobre tool calling, agentes ni capacidades de vision en la informacion disponible.
- Riesgo de alucinacion y sesgos: no cuantificado en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking/tree/fa4681e33c27d2861d1eacc9d29ccb68840344a0
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-thinking-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg

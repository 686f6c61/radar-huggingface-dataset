# Xylolabs/Qwen2.5-Coder-1.5B-Instruct-QC

## Resumen

Qwen2.5-Coder-1.5B-Instruct-QC es una cuantizacion del modelo Qwen/Qwen2.5-Coder-1.5B-Instruct preparada por Xylolabs para su ejecucion en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor de ejecucion QNN. El paquete incluye binarios de contexto QNN compilados para el SoC QCS6490 DragonWing (HTP v68) y un script de inferencia (`run_qnn_llm.py`) que permite lanzar el modelo desde linea de comandos.

El modelo base es un decodificador de 28 capas con atencion GQA orientado a generacion de codigo, con 1.500 millones de parametros y ventana de contexto nativa de 32.768 tokens en su version original; esta version cuantizada limita el contexto a 1.024 tokens. La cuantizacion emplea pesos W4A16 (4 bits) y cache KV en UINT8, con un tamano de binario de entre 708 MB y 932 MB segun la configuracion de auto-regresion.

Su relevancia radica en que demuestra la ejecucion de un modelo de codigo de 1,5B parametros directamente en hardware edge de Qualcomm sin GPU dedicada, con un throughput medido de 315 tokens/s en prefilling (`pp128`) y 14,92 tokens/s en generacion (`tg32`), lo que lo hace interesante para escenarios de IA en el dispositivo (on-device) en entornos industriales, automocion o IoT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA, 28 capas (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en esta version cuantizada (32.768 tokens en el modelo base) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + cache KV UINT8 |
| Idiomas soportados | Ingles, coreano, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP) |
| Libreria | onnxruntime / onnxruntime-qnn |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68, QCS6490 DragonWing) |
| Tamano del repositorio | 2,1 GB |
| Tamano del binario | 932 MB (AR=1) / 708 MB (AR=64) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-1.5B-Instruct es un transformer decoder de 28 capas con atencion de consulta agrupada (GQA), entrenado por Alibaba Qwen para tareas de generacion de codigo. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La aportacion de Xylolabs es exclusivamente de cuantizacion y empaquetado para hardware Qualcomm. Se generan binarios de contexto QNN compilados para la Hexagon Tensor Processor (HTP v68) del QCS6490, con pesos cuantizados a 4 bits (W4A16) y cache KV en UINT8. El paquete incluye dos variantes de binario segun el factor de auto-regresion (`AR=1` y `AR=64`), lo que permite intercambiar tamano en memoria por rendimiento. No se documentan innovaciones de arquitectura propias; se trata de un proceso de compilacion y cuantizacion especifico para el acelerador.

## Capacidades

- Generacion de texto y codigo en ingles, coreano y chino, con soporte multilingue.
- Razonamiento y resolucion de problemas de programacion (capacidades heredadas del modelo base Qwen2.5-Coder-1.5B-Instruct).
- Generacion de codigo en multiples lenguajes de programacion (capacidad del modelo base).
- Instrucciones en formato chat (version Instruct del modelo base).
- Ejecucion en NPU Hexagon de Qualcomm mediante ONNX Runtime QNN EP.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en esta ficha.

## Casos de uso

- Asistente de codigo en dispositivos edge: el modelo puede ejecutarse en un SoC QCS6490 sin GPU, ofreciendo autocompletado y generacion de fragmentos de codigo en entornos embebidos, industriales o de automocion donde no hay acceso a la nube.
- Autocompletado en IDE local para entornos con requisitos de privacidad: al ejecutarse en la NPU del dispositivo, el codigo del usuario no sale del equipo, lo que resulta adecuado para entornos regulados.
- Generacion de scripts y automatizacion en dispositivos IoT: con 1.024 tokens de contexto y 14,92 tokens/s de generacion, es viable para tareas cortas como generar scripts de shell, consultas SQL o configuraciones.
- Educacion y prototipado en hardware Qualcomm: sirve como referencia para desarrolladores que quieran integrar LLM en NPU Hexagon usando ONNX Runtime QNN, con un script de inferencia listo para usar.
- Traduccion y asistencia multilingue en dispositivo: el soporte de ingles, coreano y chino permite tareas de traduccion o resumen de textos cortos en entornos sin conectividad.
- Evaluacion de rendimiento en edge AI: el binario y los benchmarks publicados (315 tokens/s en pp128, 14,92 tokens/s en tg32) permiten comparar configuraciones de cuantizacion y modos de ejecucion (`burst`) en hardware Qualcomm.
- Procesamiento de consultas cortas en kioscos o terminales industriales: con 1.024 tokens de contexto, es adecuado para preguntas y respuestas breves en pantallas interactivas.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 932 MB / 708 MB | 315,00 | 14,92 | 167 MB / 51,9 °C |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a un archivo `BENCHMARKS.md` para el desglose completo de precision y detalles.

## Requisitos de hardware

- VRAM/RAM: el binario ocupa 932 MB (AR=1) o 708 MB (AR=64); el RSS medido durante la ejecucion es de 167 MB.
- GPU recomendadas: no aplica; el modelo esta compilado para NPU Qualcomm Hexagon HTP v68 (SoC QCS6490 DragonWing).
- No cabe en GPU consumer convencional como formato QNN; para GPUs NVIDIA/AMD habria que usar el modelo base en otro formato (no incluido en este repositorio).
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn`, script `run_qnn_llm.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 315,00 tokens/s en prefilling (`pp128`) y 14,92 tokens/s en generacion (`tg32`) en QCS6490 con modo `burst` y contexto de 1.024 tokens.
- Temperatura medida: 51,9 °C durante la ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct-QC (este) | 1,5B | 1.024 tokens (cuantizado) | QNN / ONNX Runtime | Apache-2.0 | NPU Hexagon QCS6490 |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | 32.768 tokens | safetensors | Apache-2.0 | GPU / CPU |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens | safetensors | Apache-2.0 | GPU |
| Modelos GGUF equivalentes de 1,5B | 1,5B | variable | GGUF | segun modelo base | CPU / GPU consumer |

La comparativa con modelos edge especificos para NPU Hexagon no esta disponible en la informacion proporcionada. Frente al modelo base, la version QC sacrifica ventana de contexto (de 32.768 a 1.024 tokens) a cambio de ejecucion en NPU con huella de memoria reducida.

## Limitaciones y advertencias

- La ventana de contexto se reduce a 1.024 tokens en esta version cuantizada, lo que limita tareas que requieran contexto largo.
- La cuantizacion W4A16 puede degradar la calidad de generacion respecto al modelo base en precision completa; no se documentan metricas de degradacion.
- El modelo esta compilado especificamente para QCS6490 DragonWing (HTP v68); no es portable a otras NPU o GPU sin recompilacion.
- Riesgo de alucinacion inherente a modelos de 1,5B parametros, especialmente en tareas de razonamiento complejo o codigo de dominio especifico.
- Sesgos conocidos: no se documentan en la informacion disponible; hereda los sesgos del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Licencia Apache-2.0 permite uso comercial, pero se debe consultar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se documenta soporte de tool calling ni capacidades de agente, lo que limita su uso en pipelines autonomicos complejos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-1.5B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card, dentro del repositorio de Hugging Face)
- Licencia y avisos: NOTICE (referenciado en la model card, dentro del repositorio de Hugging Face)

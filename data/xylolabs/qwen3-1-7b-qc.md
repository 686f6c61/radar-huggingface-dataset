# Xylolabs/Qwen3-1.7B-QC

## Resumen

Qwen3-1.7B-QC es una version cuantizada del modelo Qwen/Qwen3-1.7B preparada por Xylolabs para ejecutarse sobre aceleradores NPU Hexagon de Qualcomm mediante binarios de contexto QNN y el backend `onnxruntime-qnn`. No es un modelo nuevo: es una redistribucion del modelo base en formato ONNX/QNN, con pesos cuantizados a W4A16 (4 bits de peso, 16 bits de activacion) y KV cache en UINT8, pensada para inferencia en dispositivos con NPU Hexagon (por ejemplo, el SoC QCS6490 DragonWing con HTP v68).

El modelo base Qwen3-1.7B es un decoder transformer de 28 capas con atencion GQA, 1.700 millones de parametros, orientado a generacion de texto, razonamiento, codigo y capacidades multilingues (en, zh, ko y ja). La variante QC reduce el peso en disco a aproximadamente 1,09 GB (o 781,5 MB en la variante AR=64) y limita la longitud de contexto a 1024 tokens, lo que la hace adecuada para despliegues en edge con memoria muy restringida.

Su relevancia actual radica en que permite ejecutar un LLM de 1.7B en hardware movil/edge con NPU Qualcomm, algo poco habitual en el ecosistema open source, a cambio de una ventana de contexto reducida y un rendimiento de generacion limitado (6,73 tokens/s en `tg32`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 28 capas, atencion GQA (modelo base Qwen3-1.7B) |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + KV cache UINT8 |
| Idiomas soportados | Ingles, chino, coreano, japones (segun tags; la model card declara en, zh, ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (libreria `onnxruntime`) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base Qwen/Qwen3-1.7B: un decoder transformer de 28 capas con atencion de tipo grouped-query attention (GQA). No se ha reentrenado ni ajustado el modelo; el trabajo de Xylolabs consiste en la conversion y cuantizacion del checkpoint original (commit `70d244cc86cc`) a binarios de contexto QNN compilados para el Hexagon Tensor Processor (HTP) v68 de Qualcomm.

La cuantizacion aplicada es W4A16 con KV cache en UINT8, lo que reduce drasticamente el espacio de memoria necesario para los pesos y la cache de atencion, a costa de una posible perdida de precision en tareas sensibles. No se dispone de informacion sobre el proceso de calibracion de la cuantizacion, el dataset utilizado para ello ni sobre tecnicas adicionales como decodificacion especulativa o atencion lineal. Tampoco se documenta si el modelo conserva el modo de razonamiento (etiquetas think) del Qwen3 original en esta conversion.

## Capacidades

- Generacion de texto en ingles, chino, coreano y japones.
- Razonamiento y resolucion de problemas de complejidad media, heredados del modelo base Qwen3-1.7B.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas especificamente en la version cuantizada).
- Ejecucion en NPU Qualcomm Hexagon mediante `onnxruntime-qnn`, con soporte de modo `burst`.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en esta conversion.
- No se documenta soporte de vision, audio ni modo thinking en la model card de la version QC.
- Ventana de contexto limitada a 1024 tokens, lo que restringe conversaciones multi-turno largas.

## Casos de uso

- Asistentes locales en dispositivos edge con NPU Qualcomm: el modelo cabe en aproximadamente 1 GB de pesos y 207 MB de RSS en QCS6490, permitiendo generar respuestas en dispositivo sin conexion a la nube para consultas cortas (menos de 1024 tokens de contexto).
- Clasificacion y extraccion de informacion en movil: para tareas de etiquetado de texto, resumen de mensajes cortos o extraccion de entidades en aplicaciones Android/embebidas con SoC DragonWing, aprovechando la latencia de prefill de 190,69 tokens/s.
- Autocompletado y generacion de texto en aplicaciones de productividad offline: con 6,73 tokens/s de generacion, es viable para sugerencias breves o respuestas de pocas frases en editores, notas o formularios.
- Prototipado de pipelines de IA en edge: sirve como banco de pruebas para desarrolladores que quieran integrar LLMs en dispositivos con Hexagon NPU antes de escalar a modelos mayores o a la nube.
- Traduccion y asistencia multilingue basica entre ingles, chino, coreano y japones en contextos de menos de 1024 tokens, por ejemplo traduccion de frases o parrafos cortos en interfaces de usuario.
- Investigacion en cuantizacion y despliegue en NPU: el repositorio incluye benchmarks y scripts (`run_qnn_llm.py`) utiles para estudiar el impacto de W4A16 y KV UINT8 en calidad y rendimiento sobre hardware Qualcomm.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a la medicion en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.09 GB / 781.5 MB | 190.69 | 6.73 | 207 MB / 50.4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,09 GB para el binario AR=1 y 781,5 MB para AR=64, con un RSS medido de 207 MB en ejecucion sobre QCS6490.
- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing); no se documenta compatibilidad con otras versiones de HTP.
- No esta pensado para GPU consumer (RTX 4090, etc.) ni para A100/H100: el formato es ONNX/QNN especifico de Hexagon.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: prefill `pp128` de 190,69 tokens/s y generacion `tg32` de 6,73 tokens/s en QCS6490; temperatura de 50,4 °C.
- Latencia: no disponible de forma explicita; puede inferirse a partir de `tg32` (aproximadamente 148 ms por token generado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-QC | 1.7B | 1024 | ONNX/QNN, Hexagon NPU | Apache-2.0 | Hugging Face (170 descargas) |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en esta ficha (modelo base) | Safetensors, GPU/CPU | Apache-2.0 | Hugging Face |
| Otros modelos 1-2B en ONNX para edge | No disponible | No disponible | ONNX Runtime | Variable | No disponible |

La comparativa con alternativas cuantizadas para NPU Qualcomm no esta disponible en la informacion proporcionada; la referencia mas directa es el propio modelo base Qwen3-1.7B, del que esta version hereda capacidades pero con contexto reducido a 1024 tokens y precision W4A16.

## Limitaciones y advertencias

- La cuantizacion W4A16 y el KV cache UINT8 pueden degradar la calidad respecto al modelo base; no se publican evaluaciones de calidad que cuantifiquen esta perdida.
- Ventana de contexto de solo 1024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- El modelo esta compilado especificamente para Hexagon HTP v68 (QCS6490); no es portable a otras NPU o GPUs sin reconversion.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Riesgo de alucinacion inherente a modelos de 1.7B, especialmente en tareas de conocimiento factual.
- Sesgos conocidos del modelo base Qwen3-1.7B no documentados en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE y las condiciones del modelo base Qwen3-1.7B.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El repositorio tiene un tamano de 4,4 GB, muy superior al tamano de los binarios individuales, por lo que la descarga completa puede ser costosa en entornos con ancho de banda limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE y NOTICE dentro del repositorio de Hugging Face

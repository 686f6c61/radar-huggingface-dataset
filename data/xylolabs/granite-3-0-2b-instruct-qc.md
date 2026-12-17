# Xylolabs/granite-3.0-2b-instruct-QC

## Resumen

`Xylolabs/granite-3.0-2b-instruct-QC` es una compilación de binarios de contexto QNN (Qualcomm Neural Network) del modelo `ibm-granite/granite-3.0-2b-instruct` de IBM, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. No es un modelo nuevo: es una redistribución cuantizada y empaquetada del Granite 3.0 de 2.000 millones de parámetros en formato ONNX Runtime con el proveedor de ejecución `onnxruntime-qnn`, pensada para inferencia local en hardware Snapdragon/Dragonwing.

La relevancia de esta ficha radica en que permite ejecutar un LLM de 2B en dispositivos con NPU Hexagon (por ejemplo, el SoC QCS6490) con un consumo de memoria de 141 MB en RSS y una ventana de contexto de 1024 tokens, algo útil para despliegues en el borde (edge) donde no hay GPU dedicada. Los pesos se cuantizan a W4A16 con caché KV en UINT8.

Al estar basado en Granite 3.0-2B Instruct, hereda las capacidades del modelo original (generación de texto, instrucciones, multilingüe limitado) y la licencia Apache-2.0. El proyecto es una iniciativa comunitaria independiente, no afiliada a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Granite 3.0-2B Instruct) |
| Parametros totales | 2B (modelo base); binarios QNN de 1,28-1,37 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los binarios QNN) |
| Tipos de cuantizacion | W4A16 + UINT8 KV cache |
| Idiomas soportados | en, ko, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN EP); repo de 2,9 GB |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-3.0-2b-instruct`, un transformer decoder-only de 2.000 millones de parámetros entrenado por IBM. Esta ficha no aporta detalles adicionales sobre el dataset, el número de tokens de entrenamiento ni si hubo RLHF/DPO; esa información pertenece a la model card del modelo base y no está incluida en la información proporcionada.

La innovación técnica de esta variante concreta es el empaquetado para NPU Hexagon: los pesos se han convertido a binarios de contexto QNN con cuantización W4A16 y caché KV en UINT8, con dos variantes de atención (`AR=1` con head y `AR=64`) optimizadas para el modo `burst` del HTP v68. El repositorio incluye un script `run_qnn_llm.py` para ejecutar la inferencia.

## Capacidades

- Generación de texto e instrucciones (pipeline `text-generation`).
- Razonamiento y respuesta a preguntas en inglés y coreano, con soporte multilingüe declarado.
- Ejecución en NPU Hexagon mediante `onnxruntime-qnn`, sin GPU dedicada.
- Ventana de contexto de 1024 tokens, adecuada para prompts cortos y conversaciones de pocos turnos.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes locales en dispositivos Snapdragon/Dragonwing: el modelo se ejecuta en la NPU Hexagon con 141 MB de RSS, lo que permite integrar un chatbot de instrucciones en equipos de borde sin GPU.
- Clasificación y etiquetado de texto en el dispositivo: con 1024 tokens de contexto se pueden procesar reseñas, tickets o mensajes cortos y generar etiquetas o resúmenes localmente.
- Automatización de atención al cliente en kioscos o terminales: respuestas multi-turno breves en inglés o coreano con latencia de generación de 8,50 tokens/s en QCS6490.
- Generación de borradores y plantillas de texto en aplicaciones móviles o industriales donde la privacidad exige no enviar datos a la nube.
- Prototipado de pipelines de inferencia en NPU: el repo incluye `run_qnn_llm.py` y `BENCHMARKS.md`, útil para validar el rendimiento de QNN antes de portar modelos mayores.
- Evaluación de cuantización W4A16 + UINT8 KV: sirve como referencia para medir el impacto de la cuantización en calidad frente al modelo base FP16.
- Despliegue en entornos con restricciones de memoria: los binarios de 1,28-1,37 GB y el bajo RSS lo hacen viable en dispositivos con RAM limitada.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,37 GB (`AR=1` + head) / 1,28 GB (`AR=64`) | 126,55 | 8,50 | 141 MB / 50,4 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing; otras variantes no verificadas en la información disponible).
- VRAM/RAM: 141 MB de RSS en el benchmark; binarios de 1,28-1,37 GB en disco.
- No cabe en GPU consumer estándar (RTX 4090, etc.) porque los binarios son específicos de QNN/Hexagon; para GPU convencional habría que usar el modelo base en formato safetensors o GGUF.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repo.
- Throughput medido: 126,55 tokens/s en prefill (`pp128`) y 8,50 tokens/s en generación (`tg32`) sobre QCS6490.
- No se dispone de datos de latencia para otros SoC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-2b-instruct-QC | 2B | 1024 | QNN (ONNX Runtime) | Apache-2.0 | Solo NPU Hexagon; W4A16 + UINT8 KV |
| ibm-granite/granite-3.0-2b-instruct | 2B | No disponible en esta ficha | safetensors | Apache-2.0 | Modelo base, ejecutable en GPU/CPU |
| Modelos 2B en GGUF (p. ej. variantes de Llama/Qwen 2B) | ~2B | Variable | GGUF | Variable | Ejecutables en CPU/GPU; no específicos de NPU |

La comparativa con alternativas de la misma categoría (2B para edge) no está disponible con datos verificados en la información proporcionada; la única comparación directa posible es con el modelo base del que deriva.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo se ejecuta en NPU Hexagon con `onnxruntime-qnn`; no es portable a GPU o CPU sin reconvertir.
- La cuantización W4A16 + UINT8 KV puede degradar la calidad respecto al modelo base FP16; no hay benchmarks de calidad publicados.
- Idiomas declarados: en, ko y multilingüe; el soporte de español no está garantizado explícitamente.
- Riesgo de alucinación inherente a un modelo de 2B, agravado por la cuantización.
- Proyecto comunitario independiente, no afiliado a Qualcomm ni a IBM; el soporte y mantenimiento no están garantizados.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` del repo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y adopción no verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-2b-instruct-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-2b-instruct
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Licencia y avisos: `NOTICE` dentro del repositorio de Hugging Face

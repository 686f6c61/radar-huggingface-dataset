# Xylolabs/Qwen3-1.7B-QCS6490

## Resumen

Qwen3-1.7B-QCS6490 es una distribucion cuantizada de Qwen/Qwen3-1.7B preparada por Xylolabs en forma de context binaries QNN para la NPU Hexagon de Qualcomm, dirigida especificamente al SoC QCS6490 (DragonWing, Hexagon HTP v68). El modelo base es un decoder de 28 capas con atencion GQA, y esta version mantiene la licencia Apache-2.0 original.

La relevancia de esta ficha radica en que no es un checkpoint generico de Hugging Face, sino un artefacto de despliegue para inferencia en el propio SoC: los pesos se empaquetan en binarios QNN (W4A16 con KV cache en UINT8) que se ejecutan mediante onnxruntime-qnn, con una ventana de contexto limitada a 1024 tokens. El repositorio ocupa 2,5 GB y el binario principal de inferencia es de aproximadamente 1,09 GB (AR=1) o 781,5 MB (AR=64).

El modelo resuelve el problema de ejecutar un LLM de 1,7B parametros en hardware Qualcomm de gama embebida sin GPU dedicada, con un consumo de memoria residente medido de 207 MB y una temperatura de 50,4 C. Es util para desarrolladores que integran generacion de texto en dispositivos con NPU Hexagon y necesitan un pipeline reproducible con onnxruntime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 28 capas, atencion GQA (Grouped Query Attention) |
| Parametros totales | 1,7B (heredados del modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, zh, ko, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN), ejecutables con onnxruntime-qnn |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3-1.7B: un transformer decoder de 28 capas con atencion GQA, cuantizado por Xylolabs a W4A16 con KV cache en UINT8 y compilado a binarios de contexto QNN para la NPU Hexagon HTP v68. No se proporciona informacion sobre el proceso de calibracion, el algoritmo de cuantizacion exacto ni la composicion del dataset de entrenamiento del modelo base en la informacion disponible.

No se dispone de datos sobre fases de RLHF, DPO, SFT ni de innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la model card proporcionada. La innovacion principal documentada es el propio empaquetado QNN con dos variantes de binario (AR=1 y AR=64) orientadas a distintos regimenes de autoregresion.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino, coreano y japones.
- Razonamiento y respuesta a preguntas de proposito general, heredados del modelo base Qwen3-1.7B.
- Ejecucion en NPU Hexagon mediante onnxruntime-qnn, sin requerir GPU.
- Soporte de dos configuraciones de binario (AR=1 y AR=64) para balancear memoria y rendimiento.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- No se documenta capacidad multimodal ni de generacion de codigo especifica en la model card.

## Casos de uso

- Asistentes de voz o texto en dispositivos embebidos con SoC QCS6490: el modelo cabe en 207 MB de RSS y opera a 6,73 tokens/s en generacion, lo que permite respuestas cortas en tiempo real sobre hardware sin GPU.
- Clasificacion y enrutado de intenciones en el borde: con 1024 tokens de contexto y latencia de prefill de 190,69 tokens/s, es adecuado para procesar prompts cortos y devolver etiquetas o respuestas breves.
- Generacion de resumenes de texto corto en aplicaciones industriales o de IoT: el bajo consumo de memoria y la temperatura contenida (50,4 C) facilitan su integracion en equipos con restricciones termicas.
- Prototipado de pipelines de inferencia QNN: sirve como referencia reproducible para validar la cadena onnxruntime-qnn, tokenizers y huggingface-hub en el SoC objetivo.
- Traduccion y generacion multilingue limitada (en, zh, ko, ja) en menus, avisos o interfaces de dispositivo.
- Benchmarking de NPU Hexagon: el repositorio XylolabsInc/npu-benchmarks y los binarios AR=1/AR=64 permiten comparar configuraciones de precision y memoria en el mismo hardware.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ctx_len=1024):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,09 GB / 781,5 MB | 190,69 | 6,73 | 207 MB / 50,4 C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68 (DragonWing).
- VRAM/GPU: no aplica; la inferencia se ejecuta en la NPU Hexagon, no en GPU dedicada.
- Memoria: binario de 1,09 GB (AR=1) o 781,5 MB (AR=64); RSS medido de 207 MB durante la inferencia.
- No cabe en GPU consumer porque no esta disenado para CUDA; es un artefacto QNN especifico de Hexagon.
- Despliegue: onnxruntime + onnxruntime-qnn + numpy + tokenizers<1 + huggingface-hub, mediante el script `run_qnn_llm.py` incluido en el repositorio.
- Latencia y throughput estimados: pp128 = 190,69 tokens/s, tg32 = 6,73 tokens/s en QCS6490 en modo burst.
- Temperatura medida: 50,4 C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-QCS6490 | 1,7B | 1024 | QNN (W4A16, UINT8 KV) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en esta ficha | Safetensors (formato original) | Apache-2.0 | Hugging Face |
| Otros modelos QNN para Hexagon | No disponible | No disponible | QNN | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otras distribuciones QNN comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: 1024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Solo cuatro idiomas documentados (en, zh, ko, ja); no se garantiza calidad en castellano ni en otros idiomas.
- Es un artefacto especifico para QCS6490/Hexagon HTP v68; no es portable a otras NPU, GPU o CPU sin reconversion.
- La cuantizacion W4A16 puede degradar la calidad respecto al modelo base en tareas de razonamiento o generacion precisa; no se publican metricas de calidad que lo cuantifiquen.
- Riesgo de alucinacion inherente a un modelo de 1,7B, agravado por la cuantizacion a 4 bits.
- Licencia Apache-2.0 heredada de Qwen/Qwen3-1.7B; se debe revisar el archivo NOTICE del repositorio para obligaciones de atribucion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se documentan mecanismos de tool calling, agentes ni modo de razonamiento extendido, por lo que no es adecuado para flujos agenticos complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-QCS6490
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-1.7b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq

# Xylolabs/Qwen3-1.7B-QC

## Resumen

Qwen3-1.7B-QC es una distribución cuantizada del modelo Qwen/Qwen3-1.7B preparada por Xylolabs para su ejecución en las NPU Hexagon de Qualcomm. No se trata de un modelo nuevo, sino de un paquete de binarios de contexto QNN (Qualcomm Neural Network) generados a partir del checkpoint `70d244cc86cc` del modelo base, con cuantización W4A16 y caché KV en UINT8, pensado para el runtime `onnxruntime-qnn`.

El modelo base es un decoder de 28 capas con atención GQA (Grouped Query Attention) y aproximadamente 1.700 millones de parámetros, orientado a generación de texto y razonamiento en inglés, chino, coreano y japonés. La versión QC reduce el peso a 1,09 GB (o 781,5 MB con `AR=64`) y limita la longitud de contexto a 1024 tokens, lo que la hace viable en dispositivos con NPU integrada como el QCS6490 DragonWing.

Su relevancia radica en que permite desplegar un LLM de 1.7B en hardware de borde con aceleración NPU, algo poco habitual en el ecosistema open source, donde la mayoría de distribuciones cuantizadas se centran en GPU o CPU. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 28 capas con GQA (según model card) |
| Parametros totales | 1.7B (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV en UINT8 |
| Idiomas soportados | en, zh, ko, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX/QNN), librería `onnxruntime` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3-1.7B: un transformer decoder de 28 capas con atención de consultas agrupadas (GQA), tal como indica la model card. Xylolabs no ha reentrenado el modelo; ha generado binarios de contexto QNN optimizados para la Hexagon Tensor Processor (HTP) de Qualcomm, con cuantización W4A16 para los pesos y UINT8 para la caché KV.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens vistos, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas propias de esta distribución más allá de la cuantización y el empaquetado para QNN.

## Capacidades

- Generación de texto autoregresiva en inglés, chino, coreano y japonés.
- Razonamiento y respuesta a preguntas de propósito general heredados del modelo base Qwen3-1.7B.
- Generación de código y matemáticas básicas (capacidades del modelo base, no verificadas en esta distribución).
- Ejecución en NPU Hexagon mediante `onnxruntime-qnn`, con modos `AR=1` y `AR=64`.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la model card.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de visión o audio en esta distribución.
- Capacidades multilingües limitadas a los cuatro idiomas listados.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo cabe en 781,5 MB con `AR=64` y se ejecuta en la NPU Hexagon del QCS6490, lo que permite asistentes conversacionales sin conexión en equipos con 207 MB de RSS.
- Clasificación y resumen de texto en inglés o chino en entornos industriales: con 1024 tokens de contexto y 190,69 tokens/s de prefill (`pp128`), es adecuado para procesar documentos cortos en tiempo real.
- Generación de respuestas en coreano y japonés para aplicaciones de atención al cliente en dispositivos embebidos, aprovechando el soporte multilingüe del modelo base.
- Prototipado de pipelines de IA en NPU: el repositorio `XylolabsInc/npu-benchmarks` y el script `run_qnn_llm.py` permiten validar latencia y throughput antes de integrar el modelo en producto.
- Automatización de tareas de texto en equipos con NPU Qualcomm donde no hay GPU disponible, como terminales industriales o vehículos.
- Evaluación comparativa de cuantización W4A16 frente a otras precisiones, usando el desglose de benchmarks incluido en `BENCHMARKS.md`.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.09 GB / 781.5 MB | 190.69 | 6.73 | 207 MB / 50.4 °C |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: 1,09 GB de peso con `AR=1` o 781,5 MB con `AR=64`; RSS medido de 207 MB en ejecución.
- Hardware objetivo: NPU Hexagon HTP v68 (Qualcomm QCS6490 DragonWing). No se documenta compatibilidad con otras NPU.
- No cabe en GPU consumer en este formato: los binarios QNN están empaquetados para Hexagon, no para CUDA ni ROCm.
- Despliegue: `onnxruntime` + `onnxruntime-qnn` + `numpy` + `tokenizers<1` + `huggingface-hub`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 190,69 tokens/s en prefill (`pp128`) y 6,73 tokens/s en generación (`tg32`) sobre QCS6490.
- Latencia no documentada de forma explícita; puede inferirse a partir del throughput de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-1.7B-QC (este) | 1.7B | 1024 | QNN/ONNX | Apache-2.0 | NPU Hexagon |
| Qwen/Qwen3-1.7B | 1.7B | no disponible en esta ficha | safetensors | Apache-2.0 | GPU/CPU |
| Otras cuantizaciones GGUF de Qwen3-1.7B | 1.7B | depende de la distribución | GGUF | Apache-2.0 | CPU/GPU |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada para comparar throughput ni calidad.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, muy por debajo de la ventana habitual de Qwen3-1.7B; no apto para documentos largos ni conversaciones multi-turno extensas.
- Solo se ejecuta en NPU Hexagon con `onnxruntime-qnn`; no es portable a GPU o CPU sin reconvertir.
- Idiomas soportados limitados a en, zh, ko y ja; no se documenta español.
- No se documentan capacidades de tool calling ni agentes, lo que restringe su uso en pipelines automatizados complejos.
- Riesgo de alucinación inherente a un modelo de 1.7B; no hay evaluación de calidad publicada en esta distribución.
- La model card declara que es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el fichero `NOTICE` por posibles atribuciones adicionales.
- El repositorio tiene 259 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-1.7b-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq

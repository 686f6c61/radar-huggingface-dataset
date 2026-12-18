# Xylolabs/Qwen2.5-Math-7B-Instruct-QC

## Resumen

Qwen2.5-Math-7B-Instruct-QC es una versión cuantizada del modelo Qwen2.5-Math-7B-Instruct de Alibaba Qwen, empaquetada por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo mantiene la arquitectura original de 7.000 millones de parámetros con atención GQA de 28 capas, pero se distribuye en formato ONNX Runtime con el backend onnxruntime-qnn, cuantizado en W4A16 (pesos de 4 bits, activaciones de 16 bits) con caché KV en UINT8 y una longitud de contexto de 1024 tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo especializado en razonamiento matemático sobre hardware Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing con Hexagon HTP v68), un escenario tradicionalmente dominado por GPUs. El repositorio ocupa 8,6 GB e incluye scripts de ejecución para inferencia local en dispositivos con NPU Hexagon, lo que abre la puerta a despliegues en edge computing con consumo energético reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA (28 capas), basado en Qwen2.5-Math-7B-Instruct |
| Parámetros totales | 7.000 millones (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (configurado en los binarios QNN) |
| Tipos de cuantización | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Math-7B-Instruct, un transformer decoder de 28 capas con atención de consultas agrupadas (GQA) y 7.000 millones de parámetros, especializado en razonamiento matemático mediante entrenamiento con datos matemáticos y ajuste por instrucciones. La versión QC no modifica la arquitectura: aplica cuantización de pesos a 4 bits (W4A16) y compila los grafos a binarios de contexto QNN para la NPU Hexagon, con caché KV en UINT8 y una ventana de contexto limitada a 1024 tokens.

Los binarios están organizados en un esquema "3-PD Multi-PD" (tres particiones de prompt/decode) que permite ejecutar la fase de prefill y la de generación en el acelerador Hexagon. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base dentro de la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso (el modelo base está especializado en problemas de matemáticas).
- Resolución de ecuaciones, problemas aritméticos y de álgebra (el ejemplo de la model card es "Solve 3x + 7 = 22 for x").
- Generación de código y razonamiento estructurado (heredado del modelo base Qwen2.5-Math-7B-Instruct).
- Soporte multilingüe limitado a inglés y chino.
- Ejecución en NPU Hexagon de Qualcomm mediante ONNX Runtime con el execution provider QNN.
- Inferencia local en dispositivos edge con consumo de memoria reducido (RSS de 410 MB medido en QCS6490).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Tutoría matemática en dispositivos edge: el modelo puede resolver ecuaciones y explicar pasos intermedios ejecutándose íntegramente en la NPU Hexagon de un dispositivo Qualcomm, sin conexión a la nube, gracias a su cuantización W4A16 y a un consumo de memoria de 410 MB.
- Asistencia educativa en tabletas y equipos industriales con QCS6490: integración en aplicaciones de aula o formación técnica donde se requiere privacidad de datos y latencia baja, aprovechando el throughput de 72,89 tokens/s en prefill y 2,84 tokens/s en generación.
- Validación de pipelines de cuantización QNN: el repositorio sirve como referencia para desarrolladores que necesitan compilar modelos Qwen a binarios QNN con cuantización W4A16 y caché KV UINT8, y medir el rendimiento en Hexagon HTP v68.
- Prototipado de asistentes de cálculo en robótica o automatización industrial: el modelo puede procesar consultas matemáticas cortas (hasta 1024 tokens) en el propio dispositivo, evitando dependencias de red.
- Investigación en inferencia de bajo consumo: útil para estudiar el compromiso entre precisión de cuantización (W4A16) y calidad de razonamiento matemático en aceleradores NPU.
- Evaluación comparativa de backends ONNX Runtime: permite comparar el rendimiento de onnxruntime-qnn frente a otras rutas de ejecución (CPU, GPU) en el mismo modelo base.

## Benchmarks y rendimiento

| Hardware | Precisión | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing (Hexagon HTP v68, modo burst, ctx_len=1024) | W4A16 + UINT8 KV | 4,00 GB / 3,48 GB | 72,89 | 2,84 | 410 MB / 51,2 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K, HumanEval) en la información disponible. Los únicos datos son de rendimiento de inferencia en hardware Qualcomm.

## Requisitos de hardware

- VRAM/RAM: los binarios QNN ocupan 4,00 GB (AR=1) o 3,48 GB (AR=64); el RSS medido en inferencia es de 410 MB.
- GPU/NPU recomendadas: NPU Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing). No se documenta soporte para GPUs NVIDIA, AMD ni Apple Silicon.
- No cabe en GPU consumer convencional porque el formato de pesos es específico de QNN/Hexagon; para ejecución en GPU habría que usar el modelo base Qwen2.5-Math-7B-Instruct en otro formato.
- Opciones de despliegue: onnxruntime con execution provider onnxruntime-qnn; el repositorio incluye `run_qnn_llm.py` para inferencia local.
- Latencia y throughput: 72,89 tokens/s en prefill (pp128) y 2,84 tokens/s en generación (tg32) sobre QCS6490 en modo burst; temperatura de 51,2 °C.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Math-7B-Instruct-QC (este) | 7B | 1024 | ONNX/QNN (Hexagon) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-Math-7B-Instruct | 7B | 4096 (modelo base) | safetensors | Apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | 4096 | safetensors | Apache-2.0 | Hugging Face |
| DeepSeek-Math-7B-Instruct | 7B | 4096 | safetensors | MIT | Hugging Face |

La ventaja diferencial de la versión QC es la ejecución en NPU Hexagon con cuantización W4A16; su desventaja es la ventana de contexto reducida a 1024 tokens y la ausencia de soporte para GPUs convencionales.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para problemas matemáticos largos o conversaciones multi-turno extensas.
- Solo soporta inglés y chino; no hay soporte documentado de español.
- La cuantización W4A16 puede degradar la precisión en razonamiento matemático complejo respecto al modelo base en FP16/BF16; no se han publicado evaluaciones de calidad.
- Riesgo de alucinación inherente a modelos de 7B, especialmente en problemas matemáticos fuera de distribución.
- Restricción de hardware: los binarios QNN solo se ejecutan en NPU Qualcomm Hexagon; no son portables a GPU o CPU sin reconversión.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria no afiliada a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- No se documenta soporte de tool calling ni de agentes, lo que restringe su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Math-7B-Instruct-QC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE y NOTICE dentro del repositorio de Hugging Face

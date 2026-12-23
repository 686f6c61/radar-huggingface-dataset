# Xylolabs/Qwen3-VL-2B-Thinking-QC

## Resumen

Qwen3-VL-2B-Thinking-QC es una versión cuantizada del modelo multimodal Qwen/Qwen3-VL-2B-Thinking, distribuida por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de Qualcomm. El paquete incluye un codificador visual de 384x384 en W8A16 y un decodificador de texto en W4A16 con caché KV en UINT8, con una longitud de contexto de 1024 tokens. El modelo base sigue la arquitectura Qwen3-VL en su variante "Thinking", orientada a razonamiento previo a la respuesta mediante etiquetas think.

La relevancia de esta ficha radica en que permite ejecutar un modelo visión-lenguaje de 2B parámetros en hardware móvil y de borde con aceleración NPU, algo poco habitual en modelos multimodales. El repositorio ocupa 4,6 GB y se distribuye en formato ONNX con la librería onnxruntime-qnn, lo que lo hace adecuado para dispositivos con SoC Snapdragon o Dragonwing (QCS6490 y similares) en lugar de GPUs de centro de datos.

Se trata de un proyecto comunitario independiente, no afiliado a Qualcomm, con licencia Apache-2.0 heredada del modelo base. La model card documenta un problema conocido con repeticiones en respuestas largas en coreano y errores ocasionales al leer dígitos en imágenes, con una revisión en curso que emplea pesos de decodificador de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con variante Thinking; cuantizada para NPU Hexagon |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Thinking) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en el binario QNN) |
| Tipos de cuantizacion | W8A16 (codificador visual), W4A16 + UINT8 KV (decodificador de texto) |
| Idiomas soportados | en, zh, ko, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-2B-Thinking es un transformer multimodal que combina un codificador visual con un decodificador de lenguaje. La variante "Thinking" incorpora etiquetas think para generar un razonamiento intermedio antes de la respuesta final. En esta distribución, el codificador visual se cuantiza a W8A16 con entrada de 384x384 píxeles y el decodificador de texto a W4A16 con caché KV en UINT8, lo que reduce el tamaño del binario del decodificador a 1076 MB con factor de atención AR=1.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card de esta versión cuantizada no los detalla. La innovación técnica destacable de esta distribución es la compilación a binarios de contexto QNN para la NPU Hexagon (HTP v68), con un runner de Python que mantiene la cabeza de salida cargada entre pasos para reducir latencia.

## Capacidades

- Generación de texto multimodal: descripción de imágenes, respuesta a preguntas visuales y conversación imagen-texto.
- Razonamiento previo a la respuesta mediante etiquetas think (modo Thinking del modelo base).
- Comprensión de imágenes en resolución 384x384 con el codificador visual W8A16.
- Capacidades multilingües limitadas a inglés, chino, coreano y soporte multilingüe genérico según los metadatos.
- Ejecución en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente visual en dispositivos móviles: el modelo puede describir imágenes capturadas por la cámara y responder preguntas sobre ellas directamente en la NPU del dispositivo, sin conexión a la nube, gracias a los binarios QNN de 551,7 MB (visión) y 1076 MB (texto).
- Accesibilidad para personas con discapacidad visual: integrado en aplicaciones de lectura de escenas, el modelo genera descripciones de imágenes en tiempo real con una latencia de 719,4 ms para el codificador visual en QCS6490.
- Procesamiento de documentos en el borde: extracción de información de capturas o fotos de documentos en inglés o chino, aunque con la advertencia de que puede leer mal algunos dígitos.
- Sistemas de inspección visual embebidos: clasificación y descripción de imágenes en dispositivos industriales o IoT con SoC Qualcomm, aprovechando el bajo consumo (63,7 °C en QCS6490).
- Prototipado de aplicaciones multimodal en robótica de bajo coste: el modelo cabe en 4,6 GB de almacenamiento y se ejecuta con onnxruntime-qnn, adecuado para drones o robots con NPU Hexagon.
- Chat multimodal en coreano o chino para mercados asiáticos: el modelo soporta estos idiomas, aunque las respuestas largas en coreano presentan repeticiones conocidas que deben mitigarse con límites de tokens.
- Evaluación de modelos cuantizados en NPU: el repositorio incluye benchmarks y un runner que sirve como referencia para medir rendimiento de modelos VL en Hexagon HTP v68.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst, visión 384x384 y texto ctx_len=1024):

| Componente | Hardware | Precisión | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Torre de visión | QCS6490 DragonWing | W8A16 | 551,7 MB | 719,4 ms | 268 MB / 63,7 °C |
| Decodificador de texto | QCS6490 DragonWing | W4A16 + UINT8 KV | 1076 MB (AR=1) | pp128 197,03 tokens/s / tg32 8,79 tokens/s | 261 MB / 63,7 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card menciona una comparación de respuestas frente a FP32 en BENCHMARKS.md, pero no se incluyen las cifras en el extracto proporcionado.

## Requisitos de hardware

- VRAM/RAM estimada: no aplica VRAM de GPU; el modelo se ejecuta en NPU Hexagon con un consumo de memoria RSS de 268 MB (visión) y 261 MB (texto) en QCS6490.
- GPU recomendadas: no aplica; el formato QNN está orientado a NPU Hexagon de Qualcomm (HTP v68 y compatibles). No se indica soporte para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible para GPU; el despliegue objetivo es en SoC Qualcomm como QCS6490 DragonWing.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn, runner Python incluido (run_qwen3_vl_qc.py), descarga con huggingface-hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 719,4 ms por imagen en el codificador visual; 197,03 tokens/s en prefill (pp128) y 8,79 tokens/s en generación (tg32) con el decodificador de texto en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Thinking-QC | 2B | 1024 | ONNX/QNN para NPU Hexagon | Apache-2.0 | Cuantizado W4A16/W8A16, orientado a borde |
| Qwen/Qwen3-VL-2B-Thinking (base) | 2B | no disponible en esta ficha | safetensors (presumible) | Apache-2.0 | Modelo original sin cuantizar para NPU |
| Otros modelos VL de 2B para borde | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La única comparación directa disponible es con el modelo base Qwen3-VL-2B-Thinking, del que esta versión deriva por cuantización para QNN. No se han proporcionado datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Problema conocido (2026-12-23): las respuestas largas en coreano pueden repetir las mismas frases hasta alcanzar el límite de tokens.
- Problema conocido: ocasionalmente se lee mal un dígito en una imagen; hay una build con pesos de decodificador de 8 bits en progreso.
- La longitud de contexto está limitada a 1024 tokens en el binario QNN, lo que restringe conversaciones multi-turno largas y documentos extensos.
- El modelo está cuantizado a W4A16 en el decodificador, lo que puede degradar la calidad respecto al modelo base en FP32/BF16.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada, aunque el modelo base Qwen3-VL puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo Thinking puede aumentar la longitud de las respuestas y, con contexto de 1024 tokens, agotar el presupuesto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe consultar el archivo NOTICE del repositorio.
- El proyecto es comunitario e independiente; no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated.
- El despliegue está atado a hardware Qualcomm con NPU Hexagon; no es portable a GPU sin reconversión del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Thinking-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking/tree/33e0ad94c327808ebc7d3bbc97e78e600f1eeecd
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-2b-thinking-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): no disponible como URL directa en la información proporcionada

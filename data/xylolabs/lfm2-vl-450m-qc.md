# Xylolabs/LFM2-VL-450M-QC

## Resumen
LFM2-VL-450M-QC es una versión cuantizada del modelo multimodal LiquidAI/LFM2-VL-450M, preparada por Xylolabs para ejecutarse en las NPU Hexagon de Qualcomm mediante ONNX Runtime con el backend QNN. Se distribuye como binarios de contexto QNN listos para el acelerador HTP v68, con el codificador de visión y el decodificador de texto cuantizados a W8A16. El modelo base combina un codificador SigLIP2 Base de 86 millones de parámetros con el backbone de texto LFM2-350M, lo que da un total de aproximadamente 450 millones de parámetros y una ventana de contexto de 1024 tokens en esta compilación.

Su relevancia práctica radica en que permite desplegar un modelo de visión y lenguaje de forma totalmente local en hardware Qualcomm de bajo consumo (por ejemplo, QCS6490 DragonWing), sin GPU y con latencias de inferencia medidas en cientos de milisegundos por imagen. Es un proyecto comunitario independiente, no afiliado a Qualcomm, orientado a casos de borde donde el consumo energético y el espacio en memoria son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo visión-lenguaje: codificador visual SigLIP2 Base (86M) + backbone de texto LFM2-350M (arquitectura híbrida de LiquidAI, según el informe técnico LFM2) |
| Parametros totales | Aproximadamente 450M (modelo base) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en esta compilación QNN) |
| Tipos de cuantizacion | W8A16 para el codificador de visión y el decodificador de texto; KV cache en UINT8 |
| Idiomas soportados | Inglés y multilingüe (según etiquetas del modelo) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime QNN (no se distribuyen safetensors ni GGUF en este repositorio) |

## Arquitectura y entrenamiento
El modelo base LFM2-VL-450M une un codificador visual SigLIP2 Base de 86 millones de parámetros con el backbone de texto LFM2-350M. Según el informe técnico LFM2, el backbone de LiquidAI emplea una arquitectura híbrida optimizada para inferencia eficiente, aunque la model card no detalla la composición exacta de capas. La versión QC de Xylolabs no reentrena el modelo, sino que lo cuantiza y compila para la NPU Hexagon: el codificador de visión se compila a 512x512 en W8A16 y el decodificador de texto en W8A16 con KV cache UINT8 y contexto de 1024 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales en esta compilación más allá de la cuantización W8A16 y la exportación a binarios QNN para HTP v68.

## Capacidades
- Generación de texto a partir de imágenes (pipeline image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y diálogo multimodal.
- Comprensión visual: el codificador SigLIP2 procesa imágenes a 512x512 en esta compilación.
- Conversación multiturno dentro de la ventana de contexto de 1024 tokens.
- Capacidades multilingües según las etiquetas del modelo base (inglés y multilingüe).
- Ejecución en NPU Qualcomm Hexagon mediante ONNX Runtime QNN, sin necesidad de GPU.
- No se documentan soporte de tool calling, function calling, modo de razonamiento extendido ni capacidades de audio en la información disponible.

## Casos de uso
- Asistencia visual en dispositivos de borde: integración en dispositivos con SoC Qualcomm (por ejemplo, QCS6490) para describir imágenes o responder preguntas sobre ellas en local, con latencias de 489,8 ms para el codificador visual y 35,27 tokens/s en generación de texto.
- Accesibilidad para personas con discapacidad visual: un asistente embebido que describe escenas capturadas por la cámara del dispositivo, aprovechando el bajo consumo de la NPU Hexagon.
- Inspección visual en entornos industriales: clasificación y descripción de imágenes de cámaras en el borde en plantas o almacenes, donde no hay conectividad o se exige privacidad de datos.
- Automatización de atención al cliente con imágenes: un chatbot que recibe capturas o fotos de productos y responde con texto generado localmente, con contexto de 1024 tokens suficiente para conversaciones breves.
- Prototipado de aplicaciones multimodales en robótica o drones: procesamiento de visión y lenguaje a bordo con presupuesto energético reducido, usando el modelo como componente de percepción y descripción.
- Investigación en cuantización y despliegue en NPU: el repositorio incluye benchmarks y scripts de ejecución (run_lfm2_vl_qc.py) que sirven como referencia para medir rendimiento W8A16 en HTP v68.

## Benchmarks y rendimiento
Mediciones publicadas por el autor en QCS6490 DragonWing (Hexagon HTP v68, modo burst, visión 512x512 y texto con ctx_len=1024):

| Componente | Hardware | Precisión | Binario | Velocidad / Latencia | RSS / Temp |
|---|---|---|---|---|---|
| Vision tower | QCS6490 DragonWing | W8A16 | 164,8 MB | 489,8 ms | 120 MB / 50,0 °C |
| Text decoder | QCS6490 DragonWing | W8A16 + UINT8 KV | 358,3 MB (AR=1) | pp128 911,42 / tg32 35,27 tokens/s | 120 MB / 50,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El informe técnico LFM2 se enlaza en la búsqueda web, pero no se aportan cifras concretas en la información proporcionada.

## Requisitos de hardware
- NPU Qualcomm Hexagon HTP v68 (medido en QCS6490 DragonWing); no se documenta soporte para otras plataformas en este repositorio.
- Memoria: los binarios QNN ocupan 164,8 MB (codificador visual) y 358,3 MB (decodificador de texto); el RSS medido durante la inferencia es de 120 MB.
- No requiere GPU; el despliegue está orientado a SoC con NPU Qualcomm.
- Opciones de despliegue: ONNX Runtime con backend QNN (paquetes onnxruntime y onnxruntime-qnn), más numpy, tokenizers, pillow y huggingface-hub para el script de ejemplo.
- Latencia y throughput medidos: 489,8 ms por imagen en el codificador visual; 911,42 tokens/s en prefill (pp128) y 35,27 tokens/s en generación (tg32) en el decodificador de texto, con temperatura de 50,0 °C.
- No se dispone de datos de despliegue en GPU de consumo (RTX 4090, etc.) ni en vLLM, llama.cpp, Ollama o TGI para este formato QNN.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-VL-450M-QC (este) | ~450M | 1024 tokens | Binarios QNN para NPU Hexagon | LFM Open License v1.0 | Hugging Face (Xylolabs) |
| LiquidAI/LFM2-VL-450M | ~450M | No disponible en la información | Pesos originales del modelo base | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Otros modelos visión-lenguaje de ~500M | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con el modelo base sin cuantizar de LiquidAI, del que esta versión hereda arquitectura y licencia pero cambia el formato de despliegue y reduce la precisión a W8A16. No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría.

## Limitaciones y advertencias
- La cuantización W8A16 y la KV cache UINT8 pueden degradar la calidad de las respuestas frente al modelo base en FP16/BF16; no se publican evaluaciones de calidad que cuantifiquen esta pérdida.
- La ventana de contexto está limitada a 1024 tokens en esta compilación, lo que restringe conversaciones largas y documentos extensos.
- El modelo está compilado específicamente para la NPU Hexagon HTP v68 de Qualcomm; no es portable a otras plataformas sin recompilación.
- Riesgo de alucinación inherente a modelos de lenguaje de tamaño reducido (~350M en el backbone de texto); conviene validar las salidas en producción.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Restricciones de licencia: LFM Open License v1.0; deben revisarse los términos de uso comercial en el archivo LICENSE y NOTICE del repositorio antes de desplegar en producción.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- El repositorio no incluye pesos en safetensors ni GGUF, por lo que no puede cargarse directamente en frameworks estándar como transformers o llama.cpp.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2-VL-450M-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2-VL-450M
- Informe técnico LFM2 (enlace de la búsqueda web): http://go/v1/AYMWwE1LFnYfayMDFAEYDB15yI5TAPGqMzny34R7geC7qQBFmabXq7sAVQEQcSDHQDo5KA9bRT9rW9COVoeUy2BigSSRa473VSl6qJK_dfW-RRjZ-e0tHEIh1HTcNfAIh1hPUZpguWveoiBF_hG4Evk65hkrEK7uRzHoJDPwmvIksR8lfAgsXuIe_LwzXnERLIQIhNsM
- Repositorio de Xylolabs (activos y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face

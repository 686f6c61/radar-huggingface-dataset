# sc420/Qwen2.5-3B-smasher-onnx

## Resumen

Qwen2.5-3B-smasher-onnx es una exportación a ONNX cuantizada a 4 bits del modelo Qwen2.5-3B-Instruct, realizada por el usuario sc420. Está orientada a ejecución en navegador mediante WebGPU y la librería onnxruntime-genai, con un grafo modificado ("smasher") que exponen entradas empaquetadas para escalas por capa, omisiones de RMSNorm y desconexiones residuales. El modelo base es un transformer decoder-only de 3.000 millones de parámetros con licencia qwen-research.

Su relevancia es operativa: permite desplegar un modelo de 3B con cuantización 4-bit directamente en clientes web mediante WebGPU, evitando backend de servidor y reduciendo la huella de memoria a unos 1,9 GB de repo. No obstante, se trata de una conversión comunitaria con 0 descargas y 0 likes, sin model card detallada sobre datos de entrenamiento ni evaluación.

La arquitectura subyacente (Qwen2.5) está pensada para generación de texto conversacional y sigue el formato chat de Qwen2.5-Instruct. Los idiomas soportados, contexto y parámetros de cuantización finos no están documentados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), exportado a grafo ONNX con entradas "smasher" empaquetadas |
| Parámetros totales | 3.000 millones (modelo base Qwen2.5-3B-Instruct) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (WebGPU ONNX) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (licencia "other", enlazada a Qwen/Qwen2.5-3B-Instruct) |
| Formato de pesos | ONNX (model.onnx + pesos externos model.onnx.data) |

## Arquitectura y entrenamiento

El modelo proviene de Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parámetros con atención completa y RoPE, entrenado por el equipo Qwen. La conversión de sc420 mantiene el grafo de inferencia en ONNX con dos archivos inseparables: `onnxruntime-genai/model.onnx` y `onnxruntime-genai/model.onnx.data` (pesos externos que el grafo referencia por nombre exacto). La particularidad de esta exportación es la inclusión de "packed smash inputs" para escalas por capa (per-layer scales), omisiones de RMSNorm (RMSNorm skips) y desconexiones residuales (residual disconnects), orientadas a optimizar la inferencia en WebGPU con cuantización 4-bit.

No hay información en la model card sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base. Sí se incluye `chat_template.jinja` y `tokenizer_config.json` con la plantilla de chat, lo que indica que conserva el formato conversacional de Qwen2.5-Instruct. No se documenta decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional en formato chat (heredado de Qwen2.5-3B-Instruct).
- Inferencia en navegador mediante WebGPU y onnxruntime-genai.
- Cuantización 4-bit con escalas por capa, omisión de RMSNorm y desconexión residual.
- Soporte de tokenizer en navegador (`tokenizer.json`).
- No hay evidencia documentada de tool calling, function calling, agentes, visión, audio o modo de razonamiento explícito en esta exportación.
- Idiomas soportados no documentados.

## Casos de uso

- Asistente conversacional embebido en una aplicación web: el modelo puede ejecutarse en el cliente vía WebGPU sin envío de datos a servidor, aprovechando `tokenizer.json` y `chat_template.jinja` para mantener el formato de chat.
- Generación de texto offline en enlaces con poca conectividad: al ser ONNX 4-bit, puede desplegarse en entornos sin backend y servirse desde un CDN o almacenamiento estático.
- Prototipos de chat en notebooks y demos interactivas de Hugging Face Spaces con runtime ONNX.
- Procesamiento de texto local en dispositivos con GPU integrada: la cuantización 4-bit reduce la memoria necesaria y evita servicios de nube para datos sensibles.
- Aplicaciones educativas de IA en navegador: el bajo coste de despliegue permite habilitar playgrounds de prompting en demos públicas.
- Procesamiento por lotes en CPU/GPU con onnxruntime: el formato ONNX permite integrarse en pipelines existentes con `onnxruntime-genai` en lugar de usar PyTorch.
- Evaluación de técnicas de optimización WebGPU: los smash inputs documentados (per-layer scales, RMSNorm skips, residual disconnects) sirven como material de estudio de cómo afecta la compresión a la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1,9 GB de repo en disco; con 4 bits, la inferencia requiere aproximadamente 2 GB de memoria residente (los archivos `model.onnx` + `model.onnx.data` suman ~1,9 GB).
- GPU recomendadas: cualquiera con soporte WebGPU disponible en navegador (Chrome/Edge basados en Chromium); en servidor, cualquier GPU compatible con onnxruntime.
- Consumer GPU: el tamaño (4 bits, 3B) lo sitúa dentro de tarjetas de 4-8 GB; en navegador depende del espacio de GPU asignado a WebGPU.
- Despliegue: onnxruntime-genai (librería indicada en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-smasher-onnx (este) | 3B | no disponible | ONNX 4-bit | qwen-research | repatriado en HF |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | no disponible | safetensors | qwen-research | HF oficial |
| Otros ONNX Qwen2.5 3B | 3B | no disponible | ONNX | qwen-research | no disponible |

La comparación se limita al modelo base, ya que no se han proporcionado datos de otras exportaciones o modelos rivales.

## Limitaciones y advertencias

- Licencia qwen-research (etiquetada como "other"): restricciones de uso comercial, revisar el enlace de licencia del modelo base antes de uso en producción.
- La cuantización 4-bit y las modificaciones "smasher" (RMSNorm skips, residual disconnects) pueden degradar la calidad de la salida frente al modelo base en safetensors; no hay evaluación publicada.
- 0 descargas y 0 likes; es una conversión comunitaria sin evidencia de validación reproducible.
- Los archivos `model.onnx` y `model.onnx.data` deben mantenerse juntos y no renombrarse (advertencia explícita de la card).
- Riesgo de alucinación heredado del modelo base; no hay datos para cuantificarlo.
- Sin documentación de idiomas soportados, contexto efectivo ni latencia en WebGPU.
- No hay mención de tool calling ni de agentes; no asumir esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/sc420/Qwen2.5-3B-smasher-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE

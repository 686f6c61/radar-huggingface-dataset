# zigzago-litote/functiongemma-270m-it-ONNX

## Resumen

functiongemma-270m-it-ONNX es una exportación a ONNX del modelo FunctionGemma 270M instruction-tuned, publicada por el usuario zigzago-litote y derivada directamente de la versión de onnx-community. Se trata de un modelo de la familia Gemma 3 (etiqueta `gemma3_text`) especializado en tool calling y conversación, con 270 millones de parámetros, pensado para ejecutarse en el navegador mediante Transformers.js.

La particularidad técnica de esta exportación es que los grafos ONNX (`model.onnx` y `model_fp16.onnx`) calculan los logits únicamente de la última posición mediante un Slice previo a `lm_head`, en lugar de devolver los logits de todas las posiciones del prompt. Con el vocabulario de 262 000 tokens de Gemma, el cálculo completo suponía unos 1,7 GB en fp32 para una secuencia de 1600 tokens, lo que resultaba lento y provocaba agotamiento de memoria en el navegador.

El modelo está orientado a la evaluación de modelos pequeños en el navegador que invocan servidores MCP, concretamente el servidor de motis-mcp-app. Su relevancia radica en demostrar que un modelo de 270M puede gestionar function calling de forma local y ligera, aunque el número de descargas (49) y la ausencia de benchmarks publicados indican que es un artefacto experimental más que un modelo de producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 270 millones (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 y FP16 (grafos `model.onnx` y `model_fp16.onnx`); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | ONNX (compatible con Transformers.js) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Gemma 3, con el tag `gemma3_text` que indica que se trata de la torre de texto. El modelo es una versión instruction-tuned (sufijo `-it`) de FunctionGemma, especializada en tool calling y conversación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La innovación técnica de esta exportación concreta es la optimización del grafo ONNX: se inserta un Slice antes de `lm_head` para calcular solo los logits de la última posición. Los pesos son los mismos ficheros que la exportación original; únicamente cambia el grafo de cómputo, de modo que la generación produce los mismos tokens que el modelo de referencia. El repositorio ocupa 1,7 GB, coherente con el peso en fp32 del modelo y sus dos variantes de grafo.

## Capacidades

- Generación de texto conversacional multi-turno.
- Tool calling / function calling: capacidad principal del modelo, según su nombre y los tags.
- Integración con servidores MCP para evaluación en navegador.
- Ejecución en el navegador mediante Transformers.js y ONNX Runtime Web.
- Razonamiento y código: no disponible (no documentado en la información proporcionada).
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de function calling en el navegador: el modelo está diseñado para probar la capacidad de modelos pequeños de invocar herramientas de un servidor MCP (motis-mcp-app) directamente en el cliente, sin backend.
- Prototipado de asistentes con tool calling en aplicaciones web: al ejecutarse vía Transformers.js, permite integrar un asistente que llama funciones en una página sin infraestructura de servidor.
- Demos educativas de modelos Gemma: sirve para mostrar el comportamiento de un modelo de 270M instruction-tuned en un entorno accesible.
- Pruebas de latencia y memoria en navegador: útil para medir el rendimiento de ONNX Runtime Web con un vocabulario grande (262k tokens) y la optimización de logits de última posición.
- Clasificación o extracción ligera de intenciones: un modelo de 270M puede emplearse para tareas acotadas de enrutamiento de consultas hacia herramientas.
- Validación de pipelines de exportación ONNX: el repositorio documenta el script `onnx_last_logits.py`, útil como referencia para exportar otros modelos con la misma optimización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB en FP32 para el grafo completo; el modelo en FP16 reduce el peso a la mitad (no se especifica cifra exacta).
- GPU recomendadas: no disponible. El modelo está pensado para ejecución en navegador con WebGPU o WebGL mediante ONNX Runtime Web.
- Cabe en GPU de consumo: sí, por tamaño (270M parámetros) es apto para GPUs de consumo, aunque la información no detalla modelos concretos.
- Opciones de despliegue: Transformers.js (principal), ONNX Runtime Web; otros runners ONNX no documentados.
- Latencia y throughput: no disponibles. La model card menciona que el cálculo de logits de todas las posiciones era "lento" y agotaba la memoria de la GPU en el navegador, motivo de la optimización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| functiongemma-270m-it-ONNX (este) | 270M | no disponible | Gemma | ONNX | Tool calling, optimizado para navegador |
| onnx-community/functiongemma-270m-it-ONNX | 270M | no disponible | Gemma | ONNX | Modelo base del que deriva esta exportación |
| Gemma 3 270M (original) | 270M | no disponible | Gemma | safetensors | Modelo de referencia de Google, sin especialización en tool calling documentada |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de 270M parámetros: capacidad de razonamiento y conocimiento limitada en comparación con modelos de mayor tamaño; riesgo elevado de alucinación en tareas abiertas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en tool calling ni en otras tareas.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento correcto fuera del inglés.
- Licencia Gemma Terms of Use: impone restricciones y obligaciones específicas para uso comercial; es necesario revisar los términos en ai.google.dev/gemma/terms.
- Artefacto experimental: pocas descargas (49) y ningún "like", sin mantenimiento documentado más allá de la fecha de creación.
- Optimización específica: el grafo calcula solo los logits de la última posición, lo que lo hace adecuado para generación pero no para tareas que requieran logits de todas las posiciones (por ejemplo, scoring token a token).
- Ejecución en navegador sujeta a limitaciones de memoria y compatibilidad de WebGPU/WebGL del cliente.

## Enlaces

- Hugging Face: https://huggingface.co/zigzago-litote/functiongemma-270m-it-ONNX
- Modelo base: https://huggingface.co/onnx-community/functiongemma-270m-it-ONNX
- Transformers.js: https://github.com/huggingface/transformers.js
- Script de exportación: https://github.com/Litote/fine-tuning
- Servidor MCP de evaluación: https://github.com/Litote/motis-mcp-app
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms

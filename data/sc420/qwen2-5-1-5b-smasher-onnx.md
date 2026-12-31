# sc420/Qwen2.5-1.5B-smasher-onnx

## Resumen

Qwen2.5-1.5B-smasher-onnx es una exportación cuantizada a 4 bits en formato ONNX del modelo Qwen/Qwen2.5-1.5B-Instruct, publicada por el usuario sc420. Está pensada para ejecutarse en navegador mediante WebGPU y onnxruntime-genai, con entrada empaquetada ("packed smash inputs") para escalas por capa, omisiones de RMSNorm y desconexiones de residuales. El peso total del repositorio es de 1,0 GB, lo que facilita el despliegue en entornos cliente sin servidor.

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de 1.500 millones de parámetros de la familia Qwen2.5 de Alibaba, afinado para instrucciones y conversación. Esta variante conserva la licencia Apache 2.0 y el pipeline de text-generation, pero sustituye los pesos originales por un grafo ONNX cuantizado optimizado para inferencia en el navegador.

Su relevancia actual radica en que permite ejecutar un LLM de 1,5B con cuantización de 4 bits directamente en WebGPU, sin infraestructura de servidor, algo útil para aplicaciones web interactivas, demos privadas y prototipos de asistentes que requieren procesamiento local en el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) exportado a ONNX |
| Parametros totales | 1,5 mil millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (WebGPU ONNX), segun la model card |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data` externo) |

## Arquitectura y entrenamiento

El modelo es una exportación a ONNX del Qwen2.5-1.5B-Instruct original. La arquitectura subyacente es un transformer decoder-only con atención causal estándar, propio de la familia Qwen2.5. La conversión emplea onnxruntime-genai y añade entradas empaquetadas específicas ("smashed inputs") que agrupan escalas por capa, omisiones de RMSNorm y desconexiones de residuales en un único tensor, reduciendo el número de operaciones y copias de memoria en el grafo ONNX.

No se dispone de información sobre el proceso de entrenamiento del modelo base en la documentación proporcionada: no constan el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización a 4 bits se realizó sobre los pesos del modelo instruct ya afinado, y el grafo está orientado a ejecución con WebGPU y onnxruntime-genai en entornos de navegador.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas de Qwen2.5-1.5B-Instruct.
- Razonamiento básico, matemáticas y generación de código según las capacidades del modelo base.
- Soporte de chat template (`tokenizer_config.json` y `chat_template.jinja`).
- Ejecución en navegador mediante WebGPU y onnxruntime-genai.
- Inferencia local en cliente sin servidor, con tokenizador incluido (`tokenizer.json`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y modos especiales (thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional en navegador: el modelo puede cargarse con WebGPU y onnxruntime-genai para ofrecer chat local en una aplicación web sin backend, usando el tokenizador y el chat template incluidos en el repositorio.
- Demos interactivas de LLM en el cliente: útil para prototipos y pruebas de concepto donde se quiere evitar latencia de red y costes de servidor, aprovechando el tamaño de 1,0 GB del repositorio.
- Aplicaciones de privacidad por diseño: al ejecutarse en el navegador del usuario, los datos de conversación no salen del dispositivo, lo que encaja con casos de asistencia sobre documentos sensibles.
- Generación de texto en entornos sin GPU dedicada: un modelo de 1,5B cuantizado a 4 bits puede ejecutarse en GPUs integradas compatibles con WebGPU, reduciendo la barrera de despliegue.
- Educación y experimentación: permite estudiar el proceso de exportación ONNX con entradas empaquetadas y cuantización de 4 bits sobre un modelo instruct conocido.
- Integración en extensiones o aplicaciones de escritorio basadas en web: el formato ONNX con onnxruntime-genai facilita empaquetar el modelo junto con la aplicación y ejecutarlo offline.
- Prototipos de asistentes de código o redacción: el modelo base Qwen2.5-1.5B-Instruct ofrece generación de texto y código suficiente para tareas ligeras en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB para los pesos cuantizados a 4 bits, más memoria para el grafo ONNX y el contexto; no se especifican cifras exactas en la documentación.
- GPU recomendadas: no disponibles; el objetivo declarado es WebGPU, por lo que se orienta a GPUs compatibles con WebGPU en navegador.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 1,5B en 4 bits, aunque no se confirman modelos concretos en la información proporcionada.
- Opciones de despliegue: onnxruntime-genai con WebGPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-smasher-onnx | 1,5B | no disponible | ONNX 4 bits | Apache 2.0 | Hugging Face (repo de 1,0 GB) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la informacion proporcionada | safetensors (original) | Apache 2.0 | Hugging Face |
| Otras exportaciones ONNX de Qwen2.5-1.5B | no disponible | no disponible | ONNX | Apache 2.0 (segun base) | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al heredar el modelo base, pueden persistir los sesgos de Qwen2.5-1.5B-Instruct.
- Riesgo de alucinación: propio de un modelo de 1,5B; no se aportan evaluaciones específicas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la documentación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y las condiciones de redistribución de los pesos cuantizados.
- Caveats de producción: el modelo está orientado a WebGPU y onnxruntime-genai; no se han publicado datos de latencia, throughput ni precisión tras la cuantización a 4 bits.
- Integridad de archivos: `model.onnx` y `model.onnx.data` deben mantenerse juntos y no renombrar `.data` a `.onnx_data`, según la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sc420/Qwen2.5-1.5B-smasher-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.

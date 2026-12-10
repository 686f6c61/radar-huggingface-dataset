# Ruurd/Qwen3.5-9B-ONNX-WebGPU-INT4

## Resumen

Qwen3.5-9B-ONNX-WebGPU-INT4 es una conversión comunitaria del modelo de texto Qwen/Qwen3.5-9B, publicada por Ruurd Kuiper, orientada a la ejecución local de generación de texto directamente en el navegador mediante ONNX Runtime Web y WebGPU. El objetivo no es ofrecer un checkpoint nuevo, sino empaquetar los pesos del decodificador en formato ONNX con cuantización INT4 para que todos los operadores se ejecuten en la GPU del cliente, sin fallback al proveedor de ejecución de CPU. La tokenización, la gestión de metadatos de secuencia y el muestreo se realizan en JavaScript.

El modelo base es un transformer decoder-only de 9B parámetros con 32 capas, de las cuales 8 son de atención completa con caché KV convencional y 24 son capas de atención lineal con mecanismo gated-delta que mantienen estados convolucionales y recurrentes. Esta arquitectura híbrida obliga a un loader específico que enlace los 64 tensores de estado en GPU (16 de KV, 24 de convolución y 24 recurrentes). La conversión usa cuantización weight-only simétrica de bloque 32 sobre operadores MatMul y Gather, incluidos los embeddings no atados y la cabeza de salida.

La relevancia actual reside en que demuestra la viabilidad de ejecutar un modelo de 9B cuantizado a INT4 (~5,1 GB) íntegramente en WebGPU dentro de Chrome o Edge, con requisitos de WebAssembly JSPI y `shader-f16`. Es una pieza pensada para aplicaciones web que necesitan privacidad por diseño (los datos no salen del dispositivo) y despliegue sin infraestructura de servidor. La validación publicada es limitada: pruebas puntuales en un Mac con Apple Silicon y Chrome, sin evaluación completa de calidad ni de contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only híbrido: 8 capas de atención completa + 24 capas de atención lineal gated-delta |
| Parametros totales | 9B (modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no validada en esta conversión) |
| Tipos de cuantizacion | INT4 weight-only, simétrica, block size 32, sobre MatMul/Gather |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con datos externos en 5 shards (≤1 GiB cada uno); `model.onnx`, `model.browser.onnx`, `genai_config.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer decoder-only con 32 capas que combina atención completa y atención lineal. Ocho capas mantienen una caché KV ordinaria y veinticuatro capas usan gated-delta linear attention con estados de convolución y recurrentes. La conversión conserva esta topología sin modificaciones: la atención lineal es no paginada, con `state_window=0`, `exclude_mtp=true` y sin visión, MTP ni decodificación especulativa. El loader debe mantener 64 tensores de estado en GPU (16 KV, 24 de convolución, 24 recurrentes) y soporta únicamente batch size uno con texto contiguo sin padding, usando los position IDs de tres ejes de Qwen.

La conversión se realizó con el builder oficial `onnxruntime-genai` 0.17.1, ONNX Runtime Python 1.30.0, ONNX 1.23.2, Transformers 5.18.0 y Torch 2.14.1, sobre la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a` del checkpoint original. Un serializador con límite de memoria invoca el cuantizador oficial por peso y escribe cinco shards de datos externos. El archivo `model.browser.onnx` sustituye seis nodos de metadatos de máscara de atención por entradas de host `seqlens_k` y `total_sequence_length`, sin alterar los pesos numéricos ni el cómputo del decodificador. No se documentan en la información disponible detalles sobre el dataset de entrenamiento, número de tokens, RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en el navegador, con muestreo gestionado en JavaScript.
- Razonamiento y respuesta a preguntas factuales básicas (validado con "The capital of France is Paris").
- Aritmética simple (validado con `12 * 13 = 156`).
- Extracción guiada por esquema: en Clinstruct se probó la extracción de estado de tabaquismo, IMC y diagnóstico sobre notas SOAP en inglés.
- Ejecución local íntegra en GPU del cliente mediante WebGPU, sin fallback a CPU.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y razonamiento agéntico multi-paso: no documentados en esta conversión.
- Modo thinking, visión y audio: no disponibles (la conversión excluye visión y MTP).

## Casos de uso

- Asistentes de escritorio web con privacidad por diseño: al ejecutarse íntegramente en WebGPU del cliente, los datos del usuario no abandonan el dispositivo, lo que encaja en aplicaciones sanitarias, legales o financieras con requisitos de confidencialidad.
- Extracción de información estructurada en formularios: el modelo puede rellenar esquemas JSON a partir de texto libre, como se validó en Clinstruct con notas clínicas SOAP, usando el mismo patrón de prompts guiados.
- Herramientas de productividad offline-first: editores de texto, correos o notas que incorporan generación y reescritura sin conexión ni backend, aprovechando la descarga única de ~5,1 GB.
- Demos y prototipos de aplicaciones LLM sin servidor: permite publicar un chatbot funcional en una página estática, reduciendo costes de infraestructura y latencia de red.
- Educación e investigación en el navegador: cuadernos o aplicaciones didácticas que muestran generación de texto y atención lineal en vivo sobre hardware del usuario.
- Validación de pipelines ONNX Runtime Web: sirve como referencia para ingenieros que convierten modelos grandes a INT4 y necesitan un ejemplo funcional de gestión de estados KV y recurrentes en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta validaciones puntuales: respuesta correcta a la capital de Francia y a `12 * 13`, y una coincidencia del replay AttnLRP con la pasada forward registrada en todos los niveles dentro del 0,7%. No hay datos de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- Descarga del repositorio: aproximadamente 5,14 GB (5 shards de datos externos de ≤1 GiB cada uno).
- VRAM estimada para inferencia: no disponible de forma explícita; el peso cuantizado INT4 ronda los 5 GB, más los 64 tensores de estado en GPU, por lo que se recomienda un mínimo práctico de 8 GB de memoria gráfica unificada o dedicada.
- GPU validadas: Apple Silicon con Metal WebGPU y Chrome. Otras GPU no han sido validadas según el autor.
- Cabe en GPU de consumo: previsiblemente en equipos con 8-16 GB de memoria gráfica, aunque solo Apple Silicon está confirmado; no hay validación publicada en RTX 4090, A100 ni H100.
- Requisitos de navegador: Chrome o Edge actuales, origen seguro (localhost es suficiente), WebGPU por hardware con `shader-f16` y WebAssembly JSPI.
- Runtime: `onnxruntime-web@1.31.0-dev.20260914-8d85527a0`; Transformers.js 4.3.0 solo para tokenización.
- Opciones de despliegue: ONNX Runtime Web + WebGPU en navegador; también se conserva `model.onnx` y `genai_config.json` para validación con runtime GenAI nativo (probado en CPU).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| Ruurd/Qwen3.5-9B-ONNX-WebGPU-INT4 | 9B | no disponible | ONNX INT4 | Apache 2.0 | Sí, WebGPU validado en Apple Silicon |
| Ruurd/Qwen3.8-27B-ONNX-WebGPU-INT4 | 27B | no disponible | ONNX INT4 | no disponible | Sí, misma interfaz de grafo; ejemplo de loader documentado |
| Qwen/Qwen3.5-9B (original) | 9B | no disponible | safetensors | Apache 2.0 | No (requiere servidor o runtime local) |

La comparación con el checkpoint original es la más directa: misma arquitectura y licencia, pero distinto formato y destino de ejecución. El modelo de 27B del mismo autor comparte interfaz de grafo y sirve como referencia de carga, aunque no se ha probado con este modelo. No hay datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Validación muy limitada: solo se probó en un Mac con Apple Silicon y Chrome; otras GPU, contextos largos y paridad de calidad con el checkpoint original no han sido validadas.
- El loader debe enlazar todos los tensores de caché y estado; cargar solo `input_ids → logits` es insuficiente y no es un export de pipeline de Transformers.js.
- Soporte restringido a batch size uno y texto contiguo sin padding.
- Requiere WebAssembly JSPI y WebGPU con `shader-f16`; navegadores sin estos requisitos no podrán ejecutarlo.
- Sin visión, MTP ni decodificación especulativa; no hay soporte documentado de tool calling ni agentes.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta conversión.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; la validación se hizo en inglés.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución a Alibaba Cloud (modelo y tokenizador) y a Ruurd Kuiper (conversión), según `LICENSE` y `NOTICE`.
- Es una conversión comunitaria y no implica respaldo de Alibaba ni de Microsoft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ruurd/Qwen3.5-9B-ONNX-WebGPU-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Conversión de referencia con ejemplo de loader: https://huggingface.co/Ruurd/Qwen3.8-27B-ONNX-WebGPU-INT4
- Repositorio de ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Transformers.js: https://github.com/huggingface/transformers.js

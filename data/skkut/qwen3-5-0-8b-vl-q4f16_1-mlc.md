# skkut/Qwen3.5-0.8B-VL-q4f16_1-MLC

## Resumen

Qwen3.5-0.8B-VL-q4f16_1-MLC es una conversion comunitaria del modelo multimodal Qwen3.5-0.8B-VL de Qwen (Alibaba) al formato MLC-LLM y WebLLM, realizada por el usuario skkut. El paquete permite ejecutar inferencia con entrada de imagen directamente en el navegador mediante WebGPU, sin servidor ni backend, lo que lo convierte en una opcion interesante para aplicaciones web con vision por computador en cliente.

El modelo combina un backbone de lenguaje de 0,8 mil millones de parametros con un codificador visual ViT y fusion de parches 2x2, procesando imagenes RGB de 448x448 que se traducen en 196 embeddings visuales. La cuantizacion q4f16_1 reduce el peso del repositorio a 0,6 GB, con una ventana de contexto de 4096 tokens y chunk de prefill de 512.

Su relevancia actual radica en que demuestra el flujo completo de despliegue de un VLM pequeno en el navegador via WebGPU, con un manifiesto de paquete MLC y un binario wasm generado con la version v0_2_87 del compilador de MLC-LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de lenguaje Qwen3.5 + codificador visual ViT con fusion de parches 2x2) |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B-VL) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (prefill chunk de 512) |
| Tipos de cuantizacion | q4f16_1 (4 bits de peso, activaciones FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (segun el modelo base Qwen/Qwen3.5-0.8B) |
| Formato de pesos | Paquete MLC-LLM para WebLLM (mlc-model-manifest.json, mlc-chat-config.json, tensor-cache.json, shards de pesos, tokenizer y wasm WebGPU) |

## Arquitectura y entrenamiento

La arquitectura es un VLM basado en transformer: un backbone de lenguaje Qwen3.5 de 0,8B parametros acoplado a un codificador visual ViT que procesa imagenes RGB de 448x448. La salida visual se reduce mediante fusion de parches 2x2 hasta obtener 196 embeddings de imagen, que se inyectan en la secuencia de tokens del modelo de lenguaje. La cuantizacion q4f16_1 aplica pesos de 4 bits y activaciones en FP16, lo que reduce el tamano del paquete a 0,6 GB y permite ejecucion en GPUs integradas o moviles via WebGPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion se realizo desde el codigo stock de MLC-LLM (`qwen3_5_vision`) mediante el pipeline de manifiesto de paquete de modelo, con compilador wasm v0_2_87. Una limitacion tecnica destacada por el autor es que esta implementacion de MLC-LLM no implementa el manejo de posiciones M-RoPE para imagenes: usa posiciones 1-D para todos los tokens, lo que puede degradar la precision en tareas dependientes de la posicion espacial respecto a la referencia en PyTorch.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de conversacion `qwen3_5_nothink` (sin etiquetas think).
- Comprension de imagenes: entrada visual RGB 448x448 procesada como 196 embeddings, orientada a descripcion de imagenes y tareas VQA basicas.
- Razonamiento y generacion de codigo heredados del backbone Qwen3.5.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Ejecucion en navegador via WebGPU con requisito de feature `shader-f16`.

## Casos de uso

- Descripcion de imagenes en el navegador: el modelo procesa imagenes 448x448 y genera descripciones textuales; es adecuado para aplicaciones web donde el usuario sube una foto y no se quiere enviar la imagen a un servidor por privacidad.
- Accesibilidad web: integracion en extensiones o paginas que generan texto alternativo a partir de imagenes, con la ventaja de que el calculo ocurre en el cliente y el coste de servidor es cero.
- Clasificacion y etiquetado visual en cliente: para catalogos de productos o galerias, el modelo puede generar etiquetas o descripciones ligeras sin infraestructura backend.
- Asistentes conversacionales con contexto visual: con 4096 tokens de ventana, soporta conversaciones cortas con una o varias imagenes intercaladas, util en demos interactivas y prototipos.
- Procesamiento offline en dispositivos: al ejecutarse en WebGPU, funciona en entornos con conectividad intermitente una vez descargado el paquete de 0,6 GB.
- Educacion y demos de IA en navegador: sirve como ejemplo reproducible de despliegue de un VLM cuantizado con WebLLM, util para talleres y articulos tecnicos.
- Moderacion o filtrado visual preliminar: para precribar imagenes en el cliente antes de enviarlas a un modelo mayor en servidor, reduciendo coste y latencia percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete ocupa 0,6 GB en disco y el manifiesto declara `buffer_size_required_bytes` de 127.139.840 bytes (unos 121 MB) como buffer minimo de ejecucion; el consumo real de VRAM depende de la implementacion WebGPU y del driver.
- GPU recomendadas: cualquier GPU con soporte WebGPU y extension `shader-f16` (integrada o dedicada). No hay datos especificos para A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, al ser un modelo de 0,8B cuantizado a 4 bits y ejecutarse en WebGPU, es apto para GPUs integradas y moviles compatibles con `shader-f16`.
- Opciones de despliegue: WebLLM 0.2.87-0.2.89 con el binario wasm `Qwen3.5-0.8B-VL-q4f16_1_cs512-webgpu.wasm`; no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-VL-q4f16_1-MLC (este) | 0,8B | 4096 | Si (448x448, 196 embeddings) | Paquete MLC/WebLLM | Apache-2.0 (base) | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | No (solo texto) | safetensors (original) | Apache-2.0 | Hugging Face (oficial) |
| Otros VLM pequenos en WebLLM | no disponible | no disponible | no disponible | Paquete MLC/WebLLM | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (VLM pequenos desplegables en navegador) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La implementacion MLC-LLM v0_2_87 de `qwen3_5_vision` no implementa M-RoPE para imagenes: usa posiciones 1-D para todos los tokens, por lo que las tareas sensibles a la posicion espacial pueden ser menos precisas que la referencia en PyTorch.
- Requiere WebLLM 0.2.87-0.2.89 y la feature WebGPU `shader-f16`; no funciona en navegadores o GPUs sin ese soporte.
- Ventana de contexto limitada a 4096 tokens, insuficiente para conversaciones largas o documentos extensos.
- El paquete es una conversion comunitaria con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion ni benchmarks.
- Riesgo de alucinacion inherente a un modelo de 0,8B parametros; no se han publicado evaluaciones de fidelidad en tareas visuales.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Restricciones de licencia: el modelo base declara Apache-2.0, pero la licencia del paquete de conversion no se indica explicitamente; conviene verificar antes de uso comercial.
- El uso de la plantilla `qwen3_5_nothink` desactiva el modo de razonamiento extendido; si se necesita, habria que usar otra configuracion no incluida en este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/skkut/Qwen3.5-0.8B-VL-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio WebLLM: https://github.com/mlc-ai/web-llm

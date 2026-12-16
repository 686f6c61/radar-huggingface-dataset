# skkut/Qwen3.5-2B-VL-q4f16_1-MLC

## Resumen

Qwen3.5-2B-VL-q4f16_1-MLC es una conversion comunitaria del modelo multimodal Qwen3.5-2B de Qwen (Alibaba), empaquetada para su ejecucion en navegador mediante WebLLM (MLC-LLM) con aceleracion WebGPU. El paquete incluye los pesos cuantizados en q4f16_1, el manifiesto de modelo, el tokenizador y el modulo wasm compilado con la generacion v0_2_87 del compilador de MLC-LLM.

El modelo combina un backbone de lenguaje de 2.000 millones de parametros con un codificador de vision ViT que procesa imagenes RGB de 448x448 y las proyecta en 196 embeddings mediante patch merging 2x2. La ventana de contexto configurada es de 4096 tokens con chunk de prefill de 512, y la plantilla de conversacion es qwen3_5_nothink (sin modo de razonamiento explicito). Su relevancia radica en que permite inferencia multimodal local en el navegador sin servidor, con un buffer de memoria de aproximadamente 254 MB.

El repositorio ocupa 1,7 GB, no registra descargas ni likes en el momento de la consulta y fue creado en diciembre de 2026. La licencia del paquete no esta declarada en la informacion disponible, aunque el modelo base Qwen/Qwen3.5-2B se publica bajo Apache-2.0 segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de lenguaje + ViT con patch merging 2x2) |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4096 tokens (prefill chunk de 512) |
| Tipos de cuantizacion | q4f16_1 (4 bits con activaciones en fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el paquete; el modelo base es Apache-2.0 |
| Formato de pesos | MLC (shards de pesos + tensor-cache.json + mlc-model-manifest.json + wasm WebGPU) |

## Arquitectura y entrenamiento

La arquitectura es un modelo multimodal de tipo transformer: un modelo de lenguaje de 2B parametros acoplado a un codificador de vision ViT que acepta imagenes RGB de 448x448 y produce 196 embeddings tras aplicar patch merging 2x2. La conversion se ha realizado con MLC-LLM (implementacion `qwen3_5_vision`) y se distribuye como paquete WebLLM con manifiesto, configuracion de chat, cache de tensores, shards de pesos, tokenizador y binario wasm para WebGPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la implementacion v0_2_87 de MLC-LLM no implementa aun el manejo de posiciones de imagen con M-RoPE, empleando posiciones 1-D para todos los tokens, lo que puede reducir la precision en tareas espaciales respecto a la referencia en PyTorch. La plantilla de conversacion es qwen3_5_nothink, sin modo de razonamiento explicito.

## Capacidades

- Generacion de texto y conversacion multi-turno en el navegador mediante WebLLM y WebGPU.
- Comprension de imagenes: entrada RGB de 448x448 procesada por ViT, con descripcion de imagenes funcional segun la model card.
- Capacidad multimodal texto + imagen en un unico flujo de inferencia.
- Ejecucion local en cliente sin backend, gracias al binario wasm con shader-f16.
- Contexto de 4096 tokens con chunk de prefill de 512 para gestionar la memoria.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito: no disponible (la plantilla es nothink).

## Casos de uso

- Asistentes web con analisis de imagenes sin servidor: el modelo puede integrarse en una aplicacion web para describir capturas, fotos o diagramas introducidos por el usuario, procesando 196 embeddings por imagen y manteniendo el contexto en 4096 tokens.
- Clasificacion y etiquetado visual en el cliente: util para herramientas de accesibilidad que describan imagenes a usuarios, o para formularios donde se adjunte una foto y se pida una descripcion textual.
- Prototipado rapido de demos multimodales: al ejecutarse con WebLLM y un buffer de 254 MB, permite publicar demos de vision-lenguaje en paginas estaticas sin infraestructura GPU.
- Educacion y experimentacion: adecuado para cursos o talleres sobre inferencia en navegador con WebGPU, donde el coste de despliegue es nulo y no requiere backend.
- Procesamiento de documentos escaneados o capturas: el modelo puede recibir una imagen y generar un resumen o extraer texto descriptivo, siempre que la tarea no dependa de posiciones espaciales finas.
- Filtrado o moderacion visual preliminar: como primera capa en el cliente para detectar contenido sensible en imagenes antes de enviarlas a un servidor, reduciendo coste y latencia.
- Chat multimodal de bajo coste en dispositivos de escritorio con GPU integrada: para usuarios que necesitan privacidad y no quieren enviar imagenes a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete declara `buffer_size_required_bytes` de 254.279.680 bytes (aproximadamente 242 MiB) para el buffer de inferencia en WebGPU.
- GPU recomendadas: cualquier GPU compatible con WebGPU y la feature `shader-f16` (la model card exige `required_features: ["shader-f16"]`). No se especifican modelos concretos.
- Compatibilidad con GPU de consumo: si, siempre que el navegador y el controlador expongan WebGPU con shader-f16; no se detallan modelos verificados.
- Opciones de despliegue: WebLLM (version 0.2.87 a 0.2.89, segun la model card), con el wasm `Qwen3.5-2B-VL-q4f16_1_cs512-webgpu.wasm`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-2B-VL-q4f16_1-MLC (este) | 2B | 4096 | no disponible en el paquete (base Apache-2.0) | Hugging Face, formato MLC/WebLLM |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos 2B multimodales para navegador | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- La implementacion v0_2_87 de MLC-LLM no aplica M-RoPE a las posiciones de imagen (usa posiciones 1-D para todos los tokens), por lo que las tareas sensibles a la posicion espacial pueden ser menos precisas que la referencia en PyTorch.
- El paquete solo es compatible con WebLLM 0.2.87 a 0.2.89; versiones fuera de ese rango pueden no cargar el wasm.
- Requiere WebGPU con la feature `shader-f16`; navegadores o GPU sin ese soporte no podran ejecutarlo.
- La licencia del paquete no esta declarada en la informacion disponible; aunque el modelo base es Apache-2.0, conviene verificar los terminos antes de uso comercial.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad en tareas de vision o texto.
- Riesgo de alucinacion en descripciones de imagenes: no disponible como dato explicito, pero es un riesgo inherente a modelos de este tamano y no se documenta mitigacion.
- Idiomas soportados y sesgos conocidos: no disponible.
- El contexto maximo es de 4096 tokens, lo que limita conversaciones largas o imagenes con muchas descripciones acumuladas.
- El repositorio no registra descargas ni likes, lo que indica que es una conversion comunitaria sin validacion extensa por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/skkut/Qwen3.5-2B-VL-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Proyecto WebLLM: https://github.com/mlc-ai/web-llm

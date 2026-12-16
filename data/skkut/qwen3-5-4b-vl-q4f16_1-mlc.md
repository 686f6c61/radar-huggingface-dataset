# skkut/Qwen3.5-4B-VL-q4f16_1-MLC

## Resumen

Qwen3.5-4B-VL-q4f16_1-MLC es una conversion comunitaria del modelo multimodal Qwen3.5-4B (base Apache-2.0) empaquetada para su ejecucion en navegador mediante WebLLM de MLC-LLM. El paquete, publicado por el usuario skkut, incluye el manifiesto de modelo, la configuracion de chat, los shards de pesos cuantizados en q4f16_1, el tokenizador y el modulo WebGPU compilado con la generacion wasm v0_2_87. El repositorio ocupa 3,1 GB y esta disenado para cargarse directamente en una pagina web a traves de la API `CreateMLCEngine`.

El modelo combina un backbone de lenguaje de 4.000 millones de parametros con un codificador visual ViT que acepta imagenes RGB de 448x448 y las proyecta en 196 embeddings mediante patch merging 2x2. La ventana de contexto configurada es de 4096 tokens con prefill en bloques de 512. Su relevancia radica en que permite inferencia multimodal completamente local en el navegador sin servidor, lo que habilita aplicaciones de privacidad por diseno y despliegues sin coste de backend.

Al tratarse de una conversion comunitaria, no hay model card oficial del autor original en este repositorio y la informacion disponible procede unicamente del README del conversor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM Qwen3.5 + ViT con patch merging 2x2) |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4096 tokens (prefill chunk 512) |
| Tipos de cuantizacion | q4f16_1 (4 bits de pesos, 16 bits de activaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base Qwen/Qwen3.5-4B) |
| Formato de pesos | MLC-LLM (shards + tensor-cache.json + manifest) y modulo WebGPU wasm |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de Qwen3.5-4B: un transformer decoder de 4.000 millones de parametros al que se anade una torre de vision. El codificador visual procesa imagenes RGB de 448x448 y genera 196 embeddings tras un ViT con patch merging 2x2. El paquete se construye con el pipeline `qwen3_5_vision` de MLC-LLM y se compila a WebGPU con la generacion wasm `v0_2_87`, compatible con web-llm 0.2.87 a 0.2.89. La plantilla de conversacion es `qwen3_5_nothink`, es decir, sin modo de razonamiento extendido.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO; esos datos corresponderian a la model card oficial de Qwen/Qwen3.5-4B, no incluida en este repositorio. La innovacion tecnica principal de esta conversion es el empaquetado para WebLLM: manifiesto de modelo, configuracion de chat y shards cuantizados que permiten ejecutar el modelo en un navegador con WebGPU y shader-f16.

## Capacidades

- Generacion de texto y comprension de imagenes (entrada visual RGB 448x448).
- Descripcion de imagenes y respuesta a preguntas visuales (VQA) en tareas no sensibles a la posicion espacial.
- Conversacion multi-turno con plantilla `qwen3_5_nothink` y contexto de 4096 tokens.
- Ejecucion local en navegador mediante WebGPU, sin envio de datos a servidores.
- Capacidades de codigo, matematicas y razonamiento heredadas del modelo base Qwen3.5-4B (no verificadas en esta conversion).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente visual en el navegador: una aplicacion web puede cargar el paquete con `CreateMLCEngine` y responder preguntas sobre imagenes que el usuario sube localmente, sin que la imagen salga del dispositivo.
- Descripcion automatica de imagenes para accesibilidad: el modelo puede generar texto alternativo para imagenes en un editor web o CMS, aprovechando los 196 embeddings visuales y el contexto de 4096 tokens para incluir instrucciones de estilo.
- Clasificacion y moderacion de contenido visual en cliente: integrado en un formulario o red social, permite filtrar imagenes antes de subirlas al servidor, reduciendo coste y latencia de backend.
- Prototipado rapido de aplicaciones multimodales: al no requerir GPU ni servidor, es adecuado para demos y pruebas de concepto en entornos sin infraestructura de inferencia.
- Educacion y tutoria visual: un asistente embebido en una plataforma educativa puede explicar diagramas o fotografias de ejercicios manteniendo la conversacion en contexto de 4096 tokens.
- Analisis de capturas de pantalla en herramientas de soporte: el modelo puede leer una captura y sugerir pasos de resolucion, con la ventaja de que el dato sensible no abandona el navegador del usuario.
- Extraccion de informacion de documentos escaneados simples: para tareas de lectura de texto en imagenes donde la posicion espacial no es critica, el modelo puede resumir o responder preguntas sobre el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 3,1 GB en disco; con cuantizacion q4f16_1 y `buffer_size_required_bytes` de 317.849.600 bytes (aproximadamente 303 MB) para buffers intermedios, el consumo en GPU se situa en torno a 3-4 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU y `shader-f16` (por ejemplo, Apple M1/M2/M3, GPUs AMD RDNA2+ y NVIDIA RTX serie 30/40 en navegadores compatibles).
- Cabe en GPU consumer: si, siempre que el navegador exponga WebGPU y la GPU soporte shader-f16; no requiere CUDA ni drivers propietarios.
- Opciones de despliegue: WebLLM (web-llm 0.2.87 a 0.2.89) en navegador; el paquete MLC-LLM tambien puede ejecutarse con el runtime nativo de MLC-LLM en plataformas compatibles.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.5-4B-VL-q4f16_1-MLC (este) | 4B | 4096 | Si (448x448, 196 embeddings) | Apache-2.0 | Navegador (WebLLM/WebGPU) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | No (solo texto) | Apache-2.0 | Servidor GPU (vLLM, TGI, llama.cpp) |
| Qwen2-VL-2B-Instruct | 2B | no disponible | Si | Apache-2.0 | Servidor GPU y llama.cpp |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible | Si | Apache-2.0 | Servidor GPU y llama.cpp |

La ventaja diferencial de esta conversion es la ejecucion en navegador sin backend; frente a las alternativas de servidor, pierde en contexto (4096 frente a ventanas mayores) y en precision espacial por la ausencia de M-RoPE.

## Limitaciones y advertencias

- La implementacion `qwen3_5_vision` de MLC-LLM v0_2_87 no implementa M-RoPE para posiciones de imagen: usa posiciones 1-D para todos los tokens, por lo que las tareas sensibles a la posicion o al espacio pueden ser menos precisas que la referencia en PyTorch.
- La cuantizacion q4f16_1 introduce perdida de precision frente a pesos en bf16/fp16, especialmente en tareas de razonamiento y matematicas.
- La ventana de contexto de 4096 tokens limita conversaciones largas y documentos extensos.
- El paquete depende de una generacion concreta de wasm (v0_2_87) y de web-llm 0.2.87 a 0.2.89; versiones fuera de ese rango pueden no cargarlo.
- Requiere un navegador con WebGPU y shader-f16; no funciona en navegadores o GPUs sin esas capacidades.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.
- Al ser una conversion comunitaria sin model card oficial, no hay garantias de mantenimiento ni de reproducibilidad del proceso de conversion.
- Riesgo de alucinacion inherente a los modelos de 4B, agravado por la cuantizacion; se recomienda validacion humana en usos sensibles.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero conviene verificar los terminos de Qwen/Qwen3.5-4B antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/skkut/Qwen3.5-4B-VL-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Proyecto WebLLM: https://github.com/mlc-ai/web-llm
- Proyecto MLC-LLM: https://github.com/mlc-ai/mlc-llm

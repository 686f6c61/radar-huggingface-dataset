# Xylolabs/gemma-4-E4B-it-NVFP4

## Resumen

Xylolabs/gemma-4-E4B-it-NVFP4 es una cuantización en formato NVFP4 del modelo instructivo multimodal Gemma 4 E4B de Google DeepMind, publicada por Xylolabs como proyecto comunitario independiente. El modelo original es un any-to-any que acepta texto, imagen y audio como entrada y genera texto, con una ventana de contexto de 128K tokens ("small models" en la familia Gemma 4) y soporte de más de 140 idiomas.

La relevancia de esta versión concreta está en el empaquetado: los pesos en NVFP4 ocupan 8,5 GB, están preparados para servirse con vLLM (la model card indica vLLM 0.35.0) y permiten, según el autor, ejecutar prompts de 20.000 tokens en una única GPU NVIDIA H200 con un presupuesto total de 16 GB de VRAM incluyendo buffers. Esto abre la inferencia local de un modelo multimodal de 128K de contexto a GPUs de gama de consumo y estaciones de trabajo.

El repositorio utiliza `transformers` con safetensors y `compressed-tensors`, licencia Apache 2.0 (la misma que el modelo base), y la model card documenta métricas de fidelidad frente a BF16 (KL de 0,0091 en respuestas y 97,2 % de acuerdo Top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base Gemma 4 E4B (tipo de arquitectura exacta no disponible) |
| Parametros totales | No disponible (el repositorio no verifica el recuento de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens en el modelo base; la model card muestra un ejemplo con `--max-model-len 32768` (vLLM); cache estimada de 0,6 GB para 32K |
| Tipos de cuantizacion | NVFP4 (pesos); tambien existen versiones GGUF, MLX de 8, 6, 4 y 3 bits, y Tenstorrent-Tensix en repositorios separados del mismo autor |
| Idiomas soportados | Mas de 140 idiomas segun la documentacion del modelo base; la model card de la cuantizacion no lista idiomas individuales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (dos shards, 8,51 GB) |

## Arquitectura y entrenamiento

Esta publicación es exclusivamente una cuantización: no incluye entrenamiento adicional del modelo base, sino una compresión de los pesos de google/gemma-4-E4B-it a NVFP4 (FP4 con factores de escala) realizada con la herramienta tensix-bfp-gptq de Xylolabs. El resultado se distribuye en dos shards safetensors con el formato `compressed-tensors` que vLLM interpreta de forma nativa (la model card indica no configurar `--quantization`).

El modelo base Gemma 4 E4B pertenece a la familia Gemma 4 de Google DeepMind, que combina variantes densas y de mezcla de expertos, con modos de razonamiento configurables ("thinking"), soporte de entrada de imagen con relación de aspecto y resolución variables, vídeo y audio nativo en las variantes pequeñas como E4B. No se ha publicado en la información disponible el tamaño del dataset de entrenamiento ni si hubo fases de RLHF o DPO para E4B.

## Capacidades

- Generación de texto multicanal a partir de instrucciones, con soporte nativo del rol `system`.
- Comprensión de imagen con soporte de relación de aspecto y resolución variables, y compresión de vídeo.
- Entrada nativa de audio en las variantes E4B (incluida esta), además de texto e imagen; salida únicamente de texto.
- Modos de razonamiento configurables ("thinking"), con etiquetas think cuando el modo de razonamiento está activado.
- Llamada a funciones (function calling) nativa y capacidades agénticas mejoradas respecto a la generación anterior de Gemma.
- Capacidades de programación y resolución de tareas de razonamiento matemático y lógico.
- Multilingüismo en más de 140 idiomas según la documentación del modelo base.
- Inferencia optimizada para vLLM con pesos NVFP4; en la model card se documenta el uso de 20.000 tokens de prompt en una sola H200.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla, fotos de productos o mensajes de audio y responder en texto dentro de una ventana de 128K tokens, suficiente para mantener conversaciones largas con historial extenso sin recortar contexto.
- Agente de automatización con tool calling: gracias al soporte nativo de function calling y del rol `system`, se puede conectar a APIs internas (calendario, tickets, bases de datos) en flujos de varios pasos.
- Transcripción y resumen de reuniones locales: la entrada de audio nativa de E4B permite procesar grabaciones y generar actas estructuradas sin depender de un servicio externo, con licencia Apache 2.0.
- Análisis de documentos técnicos con imágenes: recibir manuales, diagramas o capturas de archivos de configuración y extraer texto estructurado (JSON) en inglés o coreano, idiomas para los que el autor publica métricas de fidelidad.
- Code review asistido y generación de código: el modelo puede integrarse en pipelines de CI/CD mediante vLLM (API compatible con OpenAI) para sugerir parches o describir errores a partir de logs y capturas.
- Traducción y atención multilingüe: con más de 140 idiomas y un contexto de 128K, es viable traducir lotes de documentos o atender consultas en idiomas minoritarios desde una única instancia.
- Prototipado en portátil con GPU de 16 GB: al ocupar 8,5 GB de pesos más 0,6 GB de caché para 32K, permite demos locales de un modelo multimodal sin depender de la nube.

## Benchmarks y rendimiento

La model card únicamente publica métricas de fidelidad de la cuantización frente a BF16 (no benchmarks de capacidad como MMLU, HumanEval o GSM8K).

| Metrica (Xylolabs NVFP4, 8.509 GB) | Valor |
|---|---|
| KL en respuestas propias | 0,0091 |
| KL en WikiText-2 | 0,0192 |
| KL en texto retenido (coreano y codigo) | 0,0197 |
| Acuerdo Top-1 en respuestas | 97,2 % |

Estas métricas se miden sobre respuestas en inglés y coreano, WikiText-2 y texto retenido en coreano y código. No se han publicado resultados de benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- Los pesos ocupan 8,51 GB y la caché de un contexto de 32K, 0,6 GB; con los buffers de vLLM, la model card recomienda planificar una GPU de 16 GB.
- En la model card se muestra un ejemplo con una NVIDIA H200 sirviendo prompts de 20.000 tokens con vLLM 0.35.0.
- Caben en GPU de consumo de 16 GB en adelante (por capacidad de VRAM; no se especifican modelos concretos de la gama RTX).
- Despliegue principal con vLLM (`vllm serve Xylolabs/gemma-4-E4B-it-NVFP4 --max-model-len 32768`, sin especificar `--quantization`); para LLM/llama.cpp o Ollama están disponibles las versiones GGUF y MLX del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-NVFP4 | 8,51 GB | 128K (32K en ejemplo vLLM) | NVFP4 / safetensors | Apache 2.0 | Cuantizacion para vLLM con entrada de imagen y audio |
| google/gemma-4-E4B-it | No disponible | 128K | BF16 (modelo base) | Apache 2.0 | Referencia de fidelidad; requiere mas VRAM |
| Xylolabs/gemma-4-E4B-it-GGUF | No disponible | 128K | GGUF | Apache 2.0 | Alternativa para llama.cpp y Ollama |
| Xylolabs/gemma-4-E4B-it-MLX (8/6/4/3 bits) | No disponible | 128K | MLX | Apache 2.0 | Alternativa para Apple Silicon |

No se dispone de comparativas con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión frente a BF16 (KL de 0,0091 en respuestas, 97,2 % de acuerdo Top-1); puede afectar a tareas sensibles como razonamiento matemático fino o generación de código complejo.
- NVFP4 está pensada para GPUs Blackwell/NVIDIA con vLLM; fuera de ese entorno será necesario recurrir a las versiones GGUF o MLX del autor.
- El modelo base puede alucinar, como cualquier modelo generativo; la model card no documenta sesgos conocidos.
- La model card lista el modelo como "any-to-any" pero las salidas son únicamente de texto; no debe entenderse como generación de imagen o audio.
- No hay información publicada sobre el dataset de entrenamiento ni sesgos documentados del modelo base en la documentación citada.
- La model card incluye una nota de marcas: el proyecto es comunitario y no está afiliado a Tenstorrent Inc., cuyas marcas aparecen en el nombre de otro repositorio del autor.
- Hay cambio reciente de pesos (2026-12-26, reemplazo de ambos shards); descargas anteriores presentan peor fidelidad (KL 0,0110 frente a 0,0091).

## Enlaces

- Repositorio principal: https://huggingface.co/Xylolabs/gemma-4-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Versión GGUF: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Versiones MLX: https://huggingface.co/models?search=Xylolabs/gemma-4-E4B-it-MLX
- Versión Tenstorrent-Tensix: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- GitHub de Google Gemma: https://github.com/google-gemma
- Documentación: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

# tencent/WeMM-Ecom-35B-A3B-GPTQ

## Resumen

WeMM-Ecom-35B-A3B-GPTQ es la version cuantizada en GPTQ W4A16 del modelo multimodal WeMM-Ecom-35B-A3B, desarrollado por WeChat Vision (Tencent). Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado especificamente para la comprension de contenido multimodal en el contexto del comercio electronico de WeChat, aunque mantiene capacidades generales de vision-lenguaje.

El modelo resuelve el problema de entender y razonar sobre contenido visual y textual propio de un marketplace: atributos de producto, moderacion de contenido, OCR, recuperacion, grounding, razonamiento sobre imagenes y conocimiento de producto. La version GPTQ reduce el peso del checkpoint a unos 20,3 GB en el repositorio, facilitando su despliegue en infraestructura con VRAM limitada manteniendo la ventana de contexto de 262.144 tokens del modelo base.

Es relevante ahora porque combina un contexto muy largo, capacidades multimodales (texto, imagen, multi-imagen y video) y un modo de razonamiento hibrido (thinking/instruct), todo bajo licencia Apache 2.0, lo que permite uso comercial. Ademas, la cuantizacion GPTQ con `compressed-tensors` permite servirlo con vLLM de forma practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tag `qwen3_5_moe`), vision encoder + LLM |
| Parametros totales | 35B (aproximado; el checkpoint GPTQ contiene 5.954.701.156 parametros almacenados en safetensors) |
| Parametros activos | Aproximadamente 3B (MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GPTQ W4A16 (4-bit pesos, 16-bit activaciones), grupos de 128, simetrica; vision encoder, output head y proyecciones sensibles en precision original; disponibles BF16, FP8, GPTQ y GGUF en la familia |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en formato `compressed-tensors` (GPTQ) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts multimodal con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, construida sobre la familia `qwen3_5_moe` segun los tags del repositorio. Integra un codificador visual para procesar imagenes, multi-imagen y video, junto con un decodificador de lenguaje de tipo MoE. La ventana de contexto alcanza los 262.144 tokens, lo que permite manejar documentos largos, conversaciones multi-turno extensas y secuencias con multiples imagenes.

La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se indica que el modelo soporta un modo de razonamiento hibrido (thinking e instruct) y que se evaluo en 28 benchmarks de comercio electronico en ocho escenarios y en 64 benchmarks generales en ocho categorias. La cuantizacion GPTQ se aplico con 4 bits en pesos y 16 bits en activaciones, con cuantizacion simetrica por grupos de 128 valores, preservando la precision original en el codificador visual, la cabeza de salida y determinadas proyecciones sensibles.

## Capacidades

- Comprension de contenido de comercio electronico: atributos de producto, moderacion, OCR, recuperacion, grounding, razonamiento y conocimiento de producto.
- Generacion de texto y razonamiento multimodal sobre imagenes, multi-imagen y video.
- Modo de razonamiento hibrido: modo thinking y modo instruct.
- Capacidades generales de vision-lenguaje: VQA general, comprension de documentos y graficos, razonamiento STEM, comprension espacial, grounding y conteo, comprension multi-imagen, seguimiento de instrucciones y tareas centradas en texto.
- Soporte de conversacion multi-turno y streaming.
- Idiomas: chino e ingles.
- No se especifica en la informacion disponible soporte explicito de tool calling o function calling.
- No se especifica en la informacion disponible soporte explicito de audio.

## Casos de uso

- Moderacion de contenido en marketplace: el modelo puede analizar imagenes y texto de anuncios para detectar productos prohibidos o contenido inapropiado, apoyandose en sus benchmarks de moderacion y en el contexto largo para revisar lotes de publicaciones.
- Extraccion de atributos de producto: a partir de imagenes y descripciones, generar fichas estructuradas con atributos (color, material, talla, categoria), usando las capacidades de OCR y grounding.
- Busqueda y recuperacion visual: generar representaciones o descripciones enriquecidas de productos para mejorar la recuperacion en el buscador del marketplace, aprovechando la comprension multi-imagen.
- Atencion al cliente automatizada: gestionar conversaciones multi-turno con contexto de 262.144 tokens, incluyendo historial de pedidos e imagenes enviadas por el usuario.
- Analisis de resenas con imagenes: procesar resenas que incluyen fotos para detectar problemas de calidad o discrepancias entre producto y anuncio, usando razonamiento multimodal.
- Generacion de descripciones de producto: redactar descripciones y textos de marketing a partir de imagenes del articulo, en chino o ingles.
- Analisis de video de producto: procesar videos de demostracion o unboxing para extraer informacion y responder preguntas sobre el contenido.
- Despliegue en produccion con vLLM: servir el checkpoint GPTQ mediante el backend `compressed-tensors` de vLLM con API compatible con OpenAI, para integracion en pipelines existentes.

## Benchmarks y rendimiento

La model card proporciona comparaciones agregadas del checkpoint BF16 (WeMM-Ecom-35B-A3B) frente a modelos de tamano similar, pero los resultados numericos completos estan en imagenes no textualizadas. Los datos agregados disponibles son:

| Comparacion | Diferencia media (puntos) | Ambito |
|---|---|---|
| vs Qwen3.5-35B-A3B | +3,92 | Benchmarks de comercio electronico |
| vs Qwen3.6-35B-A3B | +3,36 | Benchmarks de comercio electronico |
| vs MiniCPM-V-4.7-35B-A3B | +8,22 | Benchmarks de comercio electronico |
| vs Qwen3.5-35B-A3B | +0,17 | Benchmarks generales |
| vs MiniCPM-V-4.7-35B-A3B | +5,60 | Benchmarks generales |
| vs Valley3-32B | +9,13 | Benchmarks generales |

No se han publicado en la informacion disponible resultados numericos detallados por benchmark (MMLU, HumanEval, GSM8K, etc.) en formato textual. Las tablas completas de los 28 benchmarks de comercio electronico y los 64 generales estan referenciadas como imagenes en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint GPTQ ocupa aproximadamente 20,3 GB en disco; en VRAM se requiere espacio adicional para el KV cache, que con contexto de 262.144 tokens puede ser considerable. Para contexto corto, se puede estimar un minimo en torno a 24-32 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o GPUs con al menos 24-32 GB de VRAM para contexto moderado.
- Cabe en GPU de consumo: posible en RTX 4090 (24 GB) con contexto reducido y cuantizacion GPTQ, aunque el contexto largo requerira GPUs con mas memoria o tecnicas de offloading.
- Opciones de despliegue: vLLM con backend `compressed-tensors` (recomendado por el autor, con API compatible con OpenAI); la familia ofrece tambien formato GGUF para llama.cpp/Ollama, aunque esta version concreta es GPTQ.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de MoE con ~3B parametros activos favorece el throughput frente a modelos densos de 35B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| WeMM-Ecom-35B-A3B-GPTQ | 35B totales / ~3B activos | 262.144 | Apache 2.0 | BF16, FP8, GPTQ, GGUF | Especializado en e-commerce, multimodal |
| Qwen3.5-35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Referencia de comparacion en benchmarks del autor |
| Qwen3.6-35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Referencia de comparacion en benchmarks del autor |
| MiniCPM-V-4.7-35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Referencia de comparacion en benchmarks del autor |
| Valley3-32B | 32B | no disponible | no disponible | no disponible | Referencia de comparacion en benchmarks generales |

Los datos de contexto, licencia y rendimiento detallado de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Especializacion en e-commerce: aunque mantiene capacidades generales, parte de su entrenamiento esta orientado al dominio del marketplace de WeChat, lo que puede introducir sesgos hacia ese contexto.
- Riesgo de alucinacion: como todo modelo generativo, puede producir descripciones de producto o atributos incorrectos; en produccion conviene validar las salidas estructuradas.
- Contexto largo: aunque la ventana es de 262.144 tokens, el rendimiento efectivo en el extremo de la ventana no esta documentado en la informacion disponible.
- Cuantizacion: la version GPTQ W4A16 puede presentar una ligera degradacion frente al checkpoint BF16; el autor no cuantiza el vision encoder ni la cabeza de salida para mitigarlo, pero no se aportan metricas de la perdida exacta.
- Tool calling y agentes: no se documenta soporte explicito en la informacion disponible; conviene verificar antes de disenar pipelines de agentes.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones del fichero LICENSE del repositorio.
- Despliegue: requiere vLLM con backend `compressed-tensors`; otros motores pueden no soportar el formato GPTQ empaquetado de este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-GPTQ
- Modelo base (BF16): https://huggingface.co/tencent/WeMM-Ecom-35B-A3B
- Version FP8: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-FP8
- Version GGUF: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-GGUF
- Coleccion de la familia WeMM-Ecom: https://huggingface.co/collections/tencent/wemm-ecom
- Coleccion en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.30662
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Licencia: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B-GPTQ/blob/main/LICENSE
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/
- Modelos de la familia: [0.8B](https://huggingface.co/tencent/WeMM-Ecom-0.8B), [2B](https://huggingface.co/tencent/WeMM-Ecom-2B), [4B](https://huggingface.co/tencent/WeMM-Ecom-4B), [9B](https://huggingface.co/tencent/WeMM-Ecom-9B)

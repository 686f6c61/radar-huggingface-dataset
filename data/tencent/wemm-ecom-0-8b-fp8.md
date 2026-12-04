# tencent/WeMM-Ecom-0.8B-FP8

## Resumen

WeMM-Ecom-0.8B-FP8 es la version cuantizada en FP8 por bloques del modelo multimodal WeMM-Ecom-0.8B, desarrollado por WeChat Vision (Tencent) para la comprension de contenido en el contexto del comercio electronico de WeChat. Se trata de un modelo denso de aproximadamente 853 millones de parametros (852.985.920 segun los pesos en safetensors) que procesa entradas de texto, imagen, multiples imagenes y video, y que forma parte de una familia que se extiende hasta el modelo MoE WeMM-Ecom-35B-A3B.

El modelo resuelve la necesidad de comprender productos, atributos, moderacion de contenido, OCR, recuperacion y razonamiento visual en entornos de e-commerce, manteniendo al mismo tiempo capacidades generales de vision-lenguaje comparables a modelos del mismo tamano. Segun la model card, supera a Qwen3.5-0.8B en 16,43 puntos y a MiniCPM-V-4.7-1B en 13,03 puntos en la media de benchmarks de e-commerce, y mantiene una ventaja de 6,93 y 1,09 puntos respectivamente en capacidades generales.

Esta variante FP8 es relevante porque reduce el peso del checkpoint a 1,2 GB en el repositorio y permite desplegar el modelo en GPUs con soporte de FP8, con una ventana de contexto de 262.144 tokens y modo de pensamiento hibrido (instruct y thinking). La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo denso multimodal (familia qwen3_5), transformer con encoder de vision |
| Parametros totales | 852.985.920 (~0,85B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 E4M3 (block-wise, escala por bloque 128x128); tambien disponibles BF16, GPTQ y GGUF en la familia |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP8 E4M3) |

## Arquitectura y entrenamiento

WeMM-Ecom-0.8B-FP8 es un modelo denso de 0,8B parametros construido sobre la arquitectura qwen3_5, con un encoder de vision que permite procesar texto, imagenes, multiples imagenes y video. La cuantizacion es block-wise FP8 E4M3: los pesos usan una escala por cada bloque de 128x128 y las activaciones se cuantizan dinamicamente en FP8 durante la inferencia. El encoder de vision, la cabeza de salida y determinadas proyecciones sensibles conservan su precision original para preservar la calidad.

El modelo base WeMM-Ecom-0.8B fue entrenado por WeChat Vision (Tencent) y evaluado sobre 28 benchmarks de e-commerce en ocho escenarios (atributos de producto, moderacion, OCR, recuperacion, grounding, razonamiento, benchmarks publicos de e-commerce y conocimiento de producto) y 64 benchmarks generales en ocho categorias. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni confirma el uso de RLHF o DPO. El modelo soporta modo de pensamiento hibrido (instruct y thinking), lo que sugiere entrenamiento para razonamiento multi-paso. El checkpoint incluye su configuracion de cuantizacion, que vLLM detecta automaticamente.

## Capacidades

- Comprension de contenido de e-commerce: atributos de producto, moderacion, OCR, recuperacion, grounding y razonamiento sobre productos.
- Entrada multimodal: texto, imagen, multiples imagenes y video.
- Generacion de texto y razonamiento visual-lenguaje general (VQA, documentos, graficos, STEM, comprension espacial, conteo, seguimiento de instrucciones).
- Modo de pensamiento hibrido: modos instruct y thinking.
- Conversacion multi-turno con contexto largo de hasta 262.144 tokens.
- Capacidades multilingues limitadas a chino e ingles.
- Servido mediante API compatible con OpenAI a traves de vLLM (peticiones de texto, imagen, multi-imagen, video, multi-turno y streaming).
- No se detalla en la informacion disponible soporte explicito de tool calling o function calling.

## Casos de uso

- Moderacion de contenido en marketplaces: el modelo analiza imagenes y texto de listados para detectar productos prohibidos o contenido inapropiado, apoyandose en sus benchmarks especificos de moderacion.
- Extraccion de atributos de producto: a partir de fotos de producto, genera fichas estructuradas con atributos, categoria y descripcion, usando el modo instruct para respuestas directas.
- OCR en imagenes de producto y etiquetas: extrae texto de envases, etiquetas y documentos gracias a sus capacidades de OCR evaluadas en el suite de e-commerce.
- Busqueda visual y recuperacion: genera descripciones y representaciones de productos para motores de busqueda visual, con grounding sobre la imagen.
- Asistente de atencion al cliente: gestiona conversaciones multi-turno con contexto largo (262.144 tokens) para resolver dudas sobre pedidos, devoluciones y caracteristicas de productos.
- Analisis de video de producto: procesa videos de demostracion o unboxing para resumir contenido, detectar caracteristicas y validar anuncios.
- Razonamiento sobre conocimiento de producto: responde preguntas comparativas entre productos usando el modo thinking para razonamiento multi-paso.
- Despliegue en produccion con vLLM: al ser FP8 y compatible con la API de OpenAI, se integra en pipelines existentes con menor huella de memoria que el checkpoint BF16.

## Benchmarks y rendimiento

La model card presenta los resultados del checkpoint BF16 (WeMM-Ecom-0.8B) en forma de imagenes, sin tablas numericas textuales en la informacion disponible. Los unicos datos numericos explicitos son las diferencias medias frente a modelos comparables:

| Comparativa | Diferencia media (puntos, escala 0-100) |
|---|---|
| E-commerce vs Qwen3.5-0.8B | +16,43 |
| E-commerce vs MiniCPM-V-4.7-1B | +13,03 |
| General vs Qwen3.5-0.8B | +6,93 |
| General vs MiniCPM-V-4.7-1B | +1,09 |

Los resultados detallados por benchmark (28 de e-commerce y 64 generales, en modos instruct y thinking) estan publicados como imagenes en la model card y en el informe tecnico; no se han transcrito cifras concretas por benchmark en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 1,2 GB en el repositorio; con overhead de activaciones, cache KV y encoder de vision, se estima un uso moderado (del orden de pocos GB), aunque no se publica una cifra oficial.
- GPU recomendadas: se requiere una GPU con soporte de FP8 y un motor de servido con soporte de FP8 block-wise; la model card cita vLLM >= 0.31.0. GPUs de clase Hopper (H100) y Ada (L40S, RTX 4090) son las candidatas habituales para FP8.
- Cabe en GPU de consumo: si, previsiblemente en GPUs consumer con soporte FP8 (por ejemplo RTX 4090); no confirmado oficialmente para todas las variantes.
- Opciones de despliegue: vLLM (recomendado, deteccion automatica de la configuracion de cuantizacion); la familia ofrece tambien formatos GPTQ y GGUF para otros motores (llama.cpp, Ollama), aunque esta variante concreta es FP8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| WeMM-Ecom-0.8B-FP8 | ~0,85B | 262.144 | Apache 2.0 | Safetensors FP8, BF16, GPTQ, GGUF | Especializado en e-commerce, multimodal |
| Qwen3.5-0.8B | ~0,8B | no disponible | no disponible | no disponible | Referencia de comparacion en la model card; superado por 16,43 puntos en e-commerce |
| MiniCPM-V-4.7-1B | ~1B | no disponible | no disponible | no disponible | Referencia de comparacion; superado por 13,03 puntos en e-commerce |

No se dispone de datos de contexto, licencia ni rendimiento detallado de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en descripciones de producto y OCR con imagenes de baja calidad.
- La cuantizacion FP8 puede introducir degradacion de calidad frente al checkpoint BF16; la model card no cuantifica esa perdida.
- Requiere GPU con soporte FP8 y motor de servido compatible (vLLM >= 0.31.0); no funciona en hardware sin soporte FP8 con esta variante.
- El modelo esta optimizado para e-commerce de WeChat; su comportamiento en otros dominios puede ser inferior.
- No se detalla en la informacion disponible el soporte de tool calling ni el uso de datos de entrenamiento (posibles sesgos no documentados).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio para condiciones exactas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-0.8B-FP8
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Ecom-0.8B
- Variante GPTQ: https://huggingface.co/tencent/WeMM-Ecom-0.8B-GPTQ
- Variante GGUF: https://huggingface.co/tencent/WeMM-Ecom-0.8B-GGUF
- Coleccion de la familia: https://huggingface.co/collections/tencent/wemm-ecom
- Coleccion en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.30662
- Paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/

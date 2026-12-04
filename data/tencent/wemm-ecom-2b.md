# tencent/WeMM-Ecom-2B

## Resumen

WeMM-Ecom-2B es un modelo multimodal denso de 2.213 millones de parametros desarrollado por WeChat Vision (Tencent), disenado especificamente para la comprension de contenido en el contexto del comercio electronico de WeChat. Forma parte de una familia de cinco tamanos (0.8B, 2B, 4B, 9B y 35B-A3B) y se construye mediante fine-tuning sobre Qwen/Qwen3.5-2B, al que anade capacidades de vision y lenguaje orientadas a tareas de e-commerce: atributos de producto, moderacion de contenido, OCR, retrieval, grounding y razonamiento sobre productos.

El modelo resuelve el problema de que los modelos visual-language de proposito general rinden por debajo de lo deseable en dominios especializados como el catalogo de productos, donde la terminologia, la jerarquia de atributos y las imagenes de producto requieren un tratamiento particular. WeMM-Ecom-2B supera a Qwen3.5-2B en 10,59 puntos y a LFM3-VL-2B en 6,16 puntos en la media de benchmarks de e-commerce, manteniendo a la vez capacidades generales superiores a ambos (4,45 y 2,43 puntos respectivamente).

Su relevancia actual reside en que ofrece un contexto de 262.144 tokens, soporte de modo hibrido de razonamiento (instruct y thinking), entrada de texto, imagen, multi-imagen y video, y una licencia Apache 2.0 que permite uso comercial sin restricciones. Todo ello en un tamano de 2B parametros que puede desplegarse en hardware modesto, con formatos BF16, FP8, GPTQ y GGUF disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (base Qwen3.5-2B) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, FP8, GPTQ, GGUF |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint BF16); variantes FP8, GPTQ y GGUF publicadas por separado |

## Arquitectura y entrenamiento

WeMM-Ecom-2B es un modelo denso de 2B parametros construido sobre Qwen3.5-2B mediante fine-tuning multimodal. La arquitectura combina un codificador visual con el modelo de lenguaje base para procesar entradas de texto, imagen, multi-imagen y video, y genera respuestas de texto. El modelo soporta un modo hibrido de razonamiento que alterna entre respuestas directas (instruct) y cadenas de razonamiento extendidas (thinking), con presupuestos de salida configurables segun la tarea.

El entrenamiento se orienta a ocho escenarios de e-commerce (atributos de producto, moderacion, OCR, retrieval, grounding, razonamiento, benchmarks publicos de e-commerce y conocimiento de producto) y se evalua sobre 28 benchmarks de dominio, ademas de 64 benchmarks generales agrupados en ocho categorias (VQA general, documentos y graficos, razonamiento STEM, comprension espacial, grounding y conteo, multi-imagen, seguimiento de instrucciones y tareas centradas en texto). La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, por lo que esos datos no estan disponibles.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes, multi-imagen y video.
- Comprension fina de productos de e-commerce: atributos, categorias, moderacion de contenido y conocimiento de producto.
- OCR y extraccion de texto en imagenes de producto.
- Retrieval y grounding visual (localizacion de objetos y regiones).
- Razonamiento multi-paso con modo thinking hibrido y presupuestos de salida ajustables.
- Capacidades generales de VQA, comprension de documentos y graficos, razonamiento STEM, comprension espacial, conteo y seguimiento de instrucciones.
- Soporte multilingue limitado a chino e ingles.
- Compatibilidad con endpoints OpenAI (etiqueta endpoints_compatible) y despliegue via Transformers, con opciones de serving compatibles con OpenAI.
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Catalogacion automatica de productos: el modelo analiza imagenes de producto y genera atributos estructurados (categoria, color, material, talla) gracias a su comprension fina de e-commerce y su contexto de 262.144 tokens para procesar fichas completas.
- Moderacion de contenido en marketplace: clasifica imagenes y textos de anuncios para detectar productos prohibidos o contenido inapropiado, aprovechando los benchmarks de moderacion incluidos en su entrenamiento.
- Extraccion OCR en facturas y etiquetas: procesa imagenes de documentos comerciales y extrae texto estructurado, util para automatizar la digitalizacion de pedidos y albaranes.
- Busqueda visual y retrieval: genera representaciones de imagenes de producto para motores de busqueda visual dentro del catalogo, con capacidad de grounding para localizar el articulo en la imagen.
- Asistente de atencion al cliente: gestiona conversaciones multi-turno sobre productos con contexto largo, respondiendo dudas sobre caracteristicas, compatibilidad y disponibilidad a partir de imagenes y descripciones.
- Analisis de resenas con imagenes: interpreta resenas que incluyen fotos del producto recibido y detecta discrepancias entre la imagen y la descripcion del vendedor.
- Generacion de descripciones de producto: redacta fichas comerciales en chino o ingles a partir de una o varias imagenes, con modo thinking para descripciones mas elaboradas.
- Verificacion de calidad en video: analiza clips de producto para comprobar estado, embalaje o montaje, gracias al soporte de entrada de video.

## Benchmarks y rendimiento

La model card presenta los resultados como imagenes (tablas renderizadas) y solo ofrece agregados textuales. Los datos numericos por benchmark no estan disponibles en formato legible en la informacion proporcionada.

| Comparativa | Diferencia en media de benchmarks de e-commerce | Diferencia en media de benchmarks generales |
|---|---|---|
| WeMM-Ecom-2B vs Qwen3.5-2B | +10,59 puntos | +4,45 puntos |
| WeMM-Ecom-2B vs LFM3-VL-2B | +6,16 puntos | +2,43 puntos |

Escala de puntuacion 0-100. La suite de e-commerce cubre 28 benchmarks en ocho escenarios; la general, 64 benchmarks en ocho categorias. No se han publicado en la informacion disponible los resultados individuales por benchmark (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB para contexto moderado.
- VRAM estimada en FP8: alrededor de 2,2-2,5 GB para pesos.
- VRAM estimada en GPTQ (4 bits): aproximadamente 1,2-1,5 GB para pesos.
- VRAM estimada en GGUF (Q4_K_M): en torno a 1,3-1,6 GB, con opcion de descarga parcial a CPU.
- GPU consumer: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; en cuantizacion 4 bits puede ejecutarse en GPUs de 6-8 GB.
- GPU de datacenter: A100, H100 y L40S sobredimensionadas para este tamano; utiles para servir muchas instancias concurrentes.
- Despliegue: Transformers (con transformers>=5.2.0, accelerate, torch, torchvision y pillow), llama.cpp y Ollama mediante los pesos GGUF, y servidores compatibles con OpenAI (la model card menciona opciones de serving compatibles con OpenAI, sin detallar cuales).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-2B | 2,21B denso | 262.144 | Multimodal e-commerce | Apache 2.0 | Hugging Face, ModelScope, variantes FP8/GPTQ/GGUF |
| Qwen3.5-2B | ~2B denso | no disponible | Multimodal general | no disponible en la informacion | Hugging Face |
| LFM3-VL-2B | ~2B denso | no disponible | Vision-language general | no disponible en la informacion | Hugging Face |

WeMM-Ecom-2B supera a Qwen3.5-2B en 10,59 puntos (e-commerce) y 4,45 puntos (general), y a LFM3-VL-2B en 6,16 y 2,43 puntos respectivamente. No se dispone de datos de contexto ni licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: al estar entrenado sobre datos de e-commerce de WeChat, puede heredar sesgos culturales y comerciales del mercado chino; no se documentan evaluaciones de sesgo en la model card.
- Alucinacion: como todo modelo generativo, puede inventar atributos de producto o descripciones no presentes en la imagen; conviene validar salidas en flujos de produccion criticos.
- Idiomas: solo chino e ingles; no hay soporte declarado de castellano ni de otras lenguas, lo que limita su uso directo en mercados hispanohablantes.
- Contexto: aunque la ventana es de 262.144 tokens, el rendimiento real en contextos muy largos no esta documentado en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio por si incluye terminos adicionales.
- Dependencia de version: requiere transformers>=5.2.0, lo que puede complicar la integracion en entornos con versiones antiguas.
- Benchmarks: los resultados detallados solo estan publicados como imagenes en la model card, lo que dificulta su verificacion y comparacion automatizada.
- Dominio: el ajuste esta orientado a e-commerce; en tareas generales fuera de ese ambito puede rendir por debajo de modelos generalistas del mismo tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-2B
- Coleccion WeMM-Ecom en Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Variante 0.8B: https://huggingface.co/tencent/WeMM-Ecom-0.8B
- Variante 4B: https://huggingface.co/tencent/WeMM-Ecom-4B
- Variante 9B: https://huggingface.co/tencent/WeMM-Ecom-9B
- Variante 35B-A3B: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B
- Version FP8: https://huggingface.co/tencent/WeMM-Ecom-2B-FP8
- Version GPTQ: https://huggingface.co/tencent/WeMM-Ecom-2B-GPTQ
- Version GGUF: https://huggingface.co/tencent/WeMM-Ecom-2B-GGUF
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.30662
- Paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Coleccion en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Licencia: https://huggingface.co/tencent/WeMM-Ecom-2B/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

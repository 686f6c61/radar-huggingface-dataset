# tencent/WeMM-Ecom-4B

## Resumen

WeMM-Ecom-4B es un modelo multimodal de tipo image-text-to-text desarrollado por WeChat Vision (Tencent) dentro de la familia WeMM-Ecom, orientada especificamente a la comprension de contenido para el comercio electronico de WeChat. Se construye como un ajuste fino del modelo base Qwen/Qwen3.5-4B, una arquitectura transformer densa de aproximadamente 4.540 millones de parametros, y anade capacidades especializadas de entendimiento de producto, moderacion, OCR, retrieval y grounding visual sobre imagenes y video.

El modelo resuelve el problema de interpretar contenido visual y textual heterogeneo en entornos de e-commerce: fichas de producto, imagenes de catalogo, capturas de conversacion, material promocional y video corto. Segun la model card, supera al base Qwen3.5-4B en 6,47 puntos de media en el conjunto de 28 benchmarks de e-commerce repartidos en ocho escenarios, manteniendo a la vez capacidades generales con una mejora de 0,40 puntos sobre el base en 64 benchmarks generales.

Su relevancia actual radica en que ofrece una ventana de contexto de 262.144 tokens, soporte de modo hibrido de razonamiento (instruct y thinking), y disponibilidad en BF16, FP8, GPTQ y GGUF, lo que facilita su despliegue tanto en servidores como en entornos con cuantizacion. La licencia Apache 2.0 y su tamano contenido lo hacen atractivo para integraciones en produccion dentro de plataformas de comercio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), basado en Qwen3.5-4B |
| Parametros totales | 4.539.265.536 (aprox. 4,54 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, FP8, GPTQ, GGUF |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); variantes FP8, GPTQ y GGUF publicadas |

## Arquitectura y entrenamiento

WeMM-Ecom-4B es un modelo denso de 4B construido sobre Qwen3.5-4B, con un encoder visual integrado para procesar entradas de imagen, multiples imagenes y video. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion completa del dataset, pero si indica que el ajuste combina comprension fina de e-commerce con capacidades generales de vision-lenguaje y razonamiento, y que soporta modo hibrido de pensamiento (instruct y thinking). El modelo forma parte de una familia con variantes de 0,8B, 2B, 4B, 9B y 35B-A3B (esta ultima MoE), lo que sugiere una receta de entrenamiento comun escalada por tamano.

La evaluacion reportada cubre 28 benchmarks de e-commerce en ocho escenarios (atributos de producto, moderacion, OCR, retrieval, grounding, razonamiento, benchmarks publicos de e-commerce y conocimiento de producto) y 64 benchmarks generales en ocho categorias (VQA general, documentos y graficos, razonamiento STEM, comprension espacial, grounding y conteo, multi-imagen, seguimiento de instrucciones y tareas centradas en texto). No se especifican en la informacion disponible detalles sobre RLHF, DPO ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes, multiples imagenes y video.
- Comprension fina de e-commerce: atributos de producto, moderacion de contenido, OCR, retrieval y grounding visual.
- Modo hibrido de pensamiento: perfiles instruct y thinking con presupuestos de salida configurables.
- Capacidades generales de VQA, comprension de documentos y graficos, razonamiento STEM, comprension espacial, grounding y conteo, y seguimiento de instrucciones.
- Procesamiento de entradas de texto, imagen, multi-imagen y video.
- Soporte multilingue limitado a chino e ingles.
- Compatibilidad con endpoints y despliegue mediante opciones compatibles con OpenAI (segun la model card).
- No se documenta en la informacion disponible soporte explicito de tool calling o function calling, ni capacidades de audio.

## Casos de uso

- Catalogacion automatica de productos: el modelo puede extraer atributos (color, talla, material, categoria) a partir de imagenes de producto y texto asociado, aprovechando sus benchmarks especializados en atributos de producto y su ventana de 262.144 tokens para procesar fichas extensas.
- Moderacion de contenido en marketplace: clasificacion de imagenes y texto de anuncios para detectar material prohibido o de riesgo, apoyandose en los benchmarks de moderacion incluidos en la evaluacion del modelo.
- OCR y digitalizacion de documentacion comercial: extraccion de texto de facturas, etiquetas y capturas de conversacion, con capacidades de OCR evaluadas especificamente en el conjunto de benchmarks de e-commerce.
- Busqueda y retrieval visual: generacion de representaciones o descripciones para busqueda de productos por imagen dentro de un catalogo, usando las capacidades de retrieval y grounding visual reportadas.
- Asistencia conversacional en atencion al cliente: gestion de conversaciones multi-turno con contexto largo (262.144 tokens) para resolver dudas sobre pedidos, devoluciones o caracteristicas de producto, en chino o ingles.
- Analisis de video promocional: comprension de video corto para verificar contenido de anuncios, extraer elementos clave o generar descripciones, gracias al soporte de entrada de video indicado en la model card.
- Enriquecimiento de fichas de producto: generacion automatica de descripciones y respuestas a preguntas frecuentes a partir de imagenes y especificaciones, con modo thinking para tareas que requieran razonamiento multi-paso.

## Benchmarks y rendimiento

La model card reporta resultados en 28 benchmarks de e-commerce y 64 benchmarks generales, pero las tablas completas se presentan como imagenes (PNG) en el repositorio, por lo que los valores numericos concretos no estan disponibles en el texto proporcionado. Los unicos datos cuantitativos explicitos son las diferencias medias frente al base:

| Comparacion | Diferencia media |
|---|---|
| E-commerce (28 benchmarks, 8 escenarios) | +6,47 puntos sobre Qwen3.5-4B |
| Generales (64 benchmarks, 8 categorias) | +0,40 puntos sobre Qwen3.5-4B |

No se han publicado en la informacion disponible los valores absolutos por benchmark (MMLU, HumanEval, GSM8K u otros), por lo que no se presentan cifras que no esten confirmadas.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 16-24 GB para contexto moderado.
- VRAM estimada en FP8: alrededor de 4,5-5 GB para pesos; viable en GPUs de 8-12 GB con contexto reducido.
- VRAM estimada en GPTQ (4 bits): aproximadamente 2,5-3 GB para pesos; viable en GPUs consumer de 6-8 GB.
- VRAM estimada en GGUF (segun cuantizacion, p. ej. Q4_K_M): del orden de 2,5-3,5 GB; permite ejecucion en CPU o GPUs de gama baja.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue de alta concurrencia en BF16; RTX 4090 (24 GB) para BF16 con contexto amplio; RTX 3090/4080 para FP8; GPUs de 8 GB o menos para GPTQ/GGUF.
- Opciones de despliegue: Transformers (>=5.2.0), vLLM y TGI como servidores compatibles con OpenAI segun la model card, llama.cpp/Ollama mediante los pesos GGUF publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-4B | 4,54 B (denso) | 262.144 | Multimodal e-commerce | Apache 2.0 | Hugging Face, ModelScope, FP8/GPTQ/GGUF |
| Qwen3.5-4B (base) | ~4 B (denso) | No disponible | Multimodal general | No disponible en la informacion | Hugging Face |
| WeMM-Ecom-9B | ~9 B (denso) | No disponible | Multimodal e-commerce | Apache 2.0 | Hugging Face |
| WeMM-Ecom-35B-A3B | 35 B totales / 3 B activos (MoE) | No disponible | Multimodal e-commerce | Apache 2.0 | Hugging Face |

La model card afirma que la variante 35B-A3B supera a modelos open source de cientos de miles de millones de parametros en rendimiento de e-commerce, pero no se aportan cifras concretas en la informacion disponible para verificar esa comparacion.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion en tareas de OCR, atributos de producto y grounding, especialmente con imagenes de baja calidad o contextos de e-commerce poco representados.
- Los benchmarks estan sesgados hacia el ecosistema de WeChat y el mercado chino; la generalizacion a otros mercados no esta validada.
- No se documentan en la informacion disponible sesgos especificos ni evaluaciones de seguridad o robustez frente a contenido adversario.
- Aunque la licencia es Apache 2.0, conviene revisar el fichero LICENSE del repositorio por si incluye terminos adicionales.
- El modo thinking incrementa el consumo de tokens y la latencia; es necesario ajustar presupuestos de salida por tarea.
- El soporte de tool calling y agentes no esta confirmado en la model card; verificar antes de disenar flujos agenticos.
- Requiere Transformers >=5.2.0, lo que puede limitar la compatibilidad con stacks mas antiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Ecom-4B
- Coleccion WeMM-Ecom en Hugging Face: https://huggingface.co/collections/tencent/wemm-ecom
- Coleccion en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Ecom
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.30662
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2611.30662
- Repositorio GitHub: https://github.com/Tencent/WeMM-Ecom
- Variante FP8: https://huggingface.co/tencent/WeMM-Ecom-4B-FP8
- Variante GPTQ: https://huggingface.co/tencent/WeMM-Ecom-4B-GPTQ
- Variante GGUF: https://huggingface.co/tencent/WeMM-Ecom-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

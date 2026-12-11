# qompass/Qwen3-VL-2B-Instruct-base

## Resumen

Qwen3-VL-2B-Instruct es un modelo de lenguaje y vision (vision-language model, VLM) desarrollado por Qwen (Alibaba) y distribuido en este repositorio como espejo publico por el usuario `qompass`. Se trata de la variante densa de 2.000 millones de parametros de la familia Qwen3-VL, disenada para despliegue en entornos con recursos limitados (edge, portatiles con GPU consumer, servidores de baja capacidad) manteniendo capacidades multimodales avanzadas. El modelo resuelve tareas de comprension y generacion de texto a partir de imagenes y video, incluyendo OCR, grounding espacial, razonamiento visual y control de interfaces graficas.

La familia Qwen3-VL introduce mejoras sustanciales frente a generaciones anteriores: contexto nativo de 256.000 tokens expandible a 1 millon, comprension de video de larga duracion con indexacion a nivel de segundo, OCR en 32 idiomas, grounding 2D y 3D, y capacidades de agente visual para operar GUIs. La variante de 2B es la mas pequena de la familia y esta pensada para inferencia economica sin renunciar a las capacidades multimodales del resto de la gama.

Este repositorio concreto es un espejo (mirror) del modelo oficial `Qwen/Qwen3-VL-2B-Instruct`, publicado el 11 de diciembre de 2026, con licencia Apache-2.0. El peso real en safetensors es de 2.127.532.032 parametros y el repositorio ocupa 4,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ViT + LLM denso) con Interleaved-MRoPE, DeepStack y alineacion texto-timestamp |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens nativo, expandible a 1M |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estandar via transformers/bitsandbytes, no confirmado en la model card) |
| Idiomas soportados | no disponible (la model card menciona OCR en 32 idiomas, pero no lista los idiomas del modelo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Qwen3-VL-2B-Instruct combina un codificador visual (ViT) con un LLM denso de 2B parametros. La model card destaca tres innovaciones arquitectonicas: Interleaved-MRoPE, que asigna frecuencias completas a lo largo de las dimensiones temporal, de anchura y de altura para mejorar el razonamiento sobre video de horizonte largo; DeepStack, que fusiona caracteristicas ViT de multiples niveles para capturar detalles finos y afinar la alineacion imagen-texto; y alineacion texto-timestamp, que sustituye a T-RoPE para localizar eventos con precision temporal en video.

El modelo se distribuye en variantes Instruct y Thinking (razonamiento mejorado); este repositorio corresponde a la variante Instruct. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Se referencia el informe tecnico Qwen3 (arXiv:2505.09388) como publicacion asociada.

## Capacidades

- Generacion de texto y comprension de lenguaje a nivel comparable a LLMs puros, segun la model card.
- Comprension de imagenes: descripcion, VQA, reconocimiento de objetos, personajes, productos, lugares y especies.
- OCR en 32 idiomas, robusto ante baja iluminacion, desenfoque e inclinacion, con soporte de caracteres raros y jerga.
- Comprension de video de larga duracion con indexacion a nivel de segundo y recall completo.
- Grounding espacial 2D y 3D: posiciones de objetos, puntos de vista y oclusiones.
- Agente visual: reconocimiento de elementos de GUI, comprension de funciones e invocacion de herramientas en entornos PC y movil.
- Generacion de codigo visual: Draw.io, HTML, CSS y JavaScript a partir de imagenes o video.
- Razonamiento multimodal en STEM y matematicas con analisis causal.
- Soporte de tool calling / function calling (implicito en las capacidades de agente visual descritas).
- Capacidades multilingues: no detalladas en la model card (solo se especifica OCR en 32 idiomas).

## Casos de uso

- Digitalizacion de documentos con OCR multilingue: el modelo procesa documentos escaneados en 32 idiomas, incluyendo caracteres raros y jerga tecnica, y reconstruye la estructura del documento, adecuado para pipelines de archivo y compliance.
- Automatizacion de interfaces (RPA visual): gracias al agente visual, puede identificar elementos de GUI en capturas de PC o movil, comprender su funcion e invocar acciones, util para testing automatizado de aplicaciones.
- Generacion de prototipos UI a partir de capturas: convierte imagenes o video de una interfaz en codigo Draw.io, HTML, CSS o JavaScript, acelerando el diseno front-end.
- Analisis de video de vigilancia o deportivo: con contexto de 256K y alineacion texto-timestamp, permite localizar eventos concretos en grabaciones de horas de duracion.
- Asistencia en STEM: resuelve problemas de matematicas y ciencias a partir de imagenes de enunciados, diagramas o graficos, con razonamiento causal.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes en entornos de bajo recursos gracias a su tamano de 2B, desplegable en GPU consumer.
- Chatbot multimodal de atencion al cliente: gestiona conversaciones multi-turno con imagenes adjuntas (capturas de error, fotos de producto) en una ventana de contexto amplia.

## Benchmarks y rendimiento

La model card incluye graficos comparativos de rendimiento multimodal y de texto puro para las variantes 2B a 32B, pero no presenta los valores numericos en formato tabular. No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB en bf16 (peso del repo); en cuantizacion de 8 bits ~2,2 GB; en 4 bits ~1,1 GB (estimaciones a partir del numero de parametros, no confirmadas en la model card).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16; RTX 3060/4060/4090, A10, L4, A100 y H100 son adecuadas. En consumer GPU cabe holgadamente en bf16 en RTX 4090 y en cuantizacion en GPUs de 8 GB.
- Opciones de despliegue: transformers (se recomienda instalar desde el repositorio principal de GitHub, ya que la model card indica que se requiere la version mas reciente), con soporte de `flash_attention_2` para aceleracion en escenarios multi-imagen y video. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-VL-2B-Instruct (este) | 2,1B | 256K (1M expandible) | Apache-2.0 | Variante densa pequena de la familia Qwen3-VL |
| Qwen3-VL (variantes mayores, 4B-32B y MoE) | hasta 32B+ | 256K (1M expandible) | Apache-2.0 | Misma familia, mayor capacidad a mayor coste |
| Otros VLM de ~2B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada para una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo entrenado con datos web a gran escala, es previsible que herede sesgos de esos datos.
- Riesgo de alucinacion: no cuantificado en la model card; como todo LLM/VLM, puede generar descripciones o respuestas no fundamentadas, especialmente en imagenes ambiguas o de baja calidad.
- Limitaciones de contexto o idioma: aunque el contexto nativo es de 256K, el rendimiento en ventanas muy largas puede degradarse; los idiomas soportados no se detallan (solo OCR en 32 idiomas).
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; el repositorio es un espejo no oficial, por lo que se recomienda verificar la integridad frente al repositorio original de Qwen.
- Caveat de produccion: el modelo requiere una version reciente de transformers (no publicada en el momento de la model card, V4.57.0); conviene fijar versiones y validar el pipeline antes de desplegar.
- Al ser un espejo con 0 descargas y 0 likes, no hay validacion comunitaria de la integridad de los pesos; se recomienda contrastar hashes con el repositorio upstream.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/qompass/Qwen3-VL-2B-Instruct-base
- Repositorio oficial upstream: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct (referenciado en la model card)
- Demo en Spaces: https://huggingface.co/spaces/akhaliq/Qwen3-VL-2B-Instruct
- Informe tecnico Qwen3: https://arxiv.org/abs/2505.09388
- Paper referenciado (Qwen2.5-VL): https://arxiv.org/abs/2502.13923
- Paper referenciado (Qwen2-VL): https://arxiv.org/abs/2409.12191
- Paper referenciado (Qwen-VL): https://arxiv.org/abs/2308.12966
- Repositorio de transformers: https://github.com/huggingface/transformers

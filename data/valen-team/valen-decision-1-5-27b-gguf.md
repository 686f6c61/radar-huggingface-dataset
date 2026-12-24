# Valen-Team/Valen-Decision-1.5-27B-GGUF

## Resumen

Valen-Decision-1.5-27B-GGUF es la version cuantizada en formato GGUF del modelo Valen-Decision-1.5-27B, desarrollado por Valen-Team y construido sobre Qwen/Qwen3.8-27B. No es un modelo generativo al uso: es un modelo de toma de decisiones y clasificacion multimodal que recibe texto e imagenes y devuelve probabilidades para preguntas de tipo `choice`, `score`, `noul` y `bbox`, es decir, clasificacion, puntuacion, deteccion de ausencia y localizacion de cajas delimitadoras. La evaluacion completa de todas las preguntas de una peticion se realiza en un unico forward pass.

El modelo cuenta con 25.638.540.077 parametros y una arquitectura basada en Qwen3.8 con atencion bidireccional por bloques y una cabeza de grounding para bboxes. El repositorio GGUF ocupa 81,4 GB e incluye un fichero de texto Q8_0 de 25,43 GiB y un fichero de vision F32 de 1,72 GiB. Se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse con el runtime propio de Valen (llama.cpp personalizado, version 0.2.0), que expone los endpoints `/v1/systemone` y `/v1/decisions`.

Su relevancia actual reside en que cubre un nicho poco atendido: modelos que devuelven decisiones estructuradas y calibradas (probabilidades por candidato, cajas) en lugar de texto libre, lo que simplifica su integracion en pipelines de enrutamiento, control de calidad y moderacion sin necesidad de parsear respuestas generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8 con atencion bidireccional por bloques y cabeza de grounding para bboxes |
| Parametros totales | 25.638.540.077 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; los ejemplos de despliegue usan `-c 4096` |
| Tipos de cuantizacion | Q8_0 (texto, 25,43 GiB) y F32 (vision, 1,72 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto Q8_0 + vision F32); modelo base en safetensors en el repo nativo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y anade dos innovaciones tecnicas destacadas en la model card: atencion bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding para bboxes. Gracias a ello, un unico forward pass devuelve simultaneamente probabilidades para preguntas de tipo `choice`, `score` y `noul`, y una caja delimitadora para cada pregunta `bbox`. El modelo esta disenado para responder preguntas tipadas sobre un estado compartido (`shared-state`) que incluye mensajes de texto e imagenes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica explicitamente que los datos de entrenamiento de Valen-Decision-1.5 no son publicos. Si se publica el codigo de entrenamiento en el repositorio GitHub de Valen-Team, lo que permite reentrenar o afinar el modelo con datos propios. La conversion a GGUF se realizo para el runtime personalizado de Valen 0.2.0, con verificacion de equivalencia frente al modelo nativo en FP32: la diferencia maxima absoluta en probabilidad es de 0,00252, en caja de 0,0553 y en confianza de bbox de 0,0113, con un umbral de aceptacion de 0,08.

## Capacidades

- Clasificacion de mensajes de cliente mediante preguntas de tipo `choice` con criterios y probabilidades por candidato.
- Evaluacion de imagenes contra requisitos (screening de producto, verificacion de atributos visuales).
- Identificacion de acciones en videos mediante preguntas tipadas sobre frames.
- Localizacion de objetos con cajas delimitadoras (`bbox`) y confianza asociada.
- Puntuacion de atributos con preguntas de tipo `score`.
- Deteccion de ausencia o no aplicabilidad con preguntas de tipo `noul`.
- Evaluacion de multiples preguntas en un unico forward pass sobre un estado compartido de mensajes e imagenes.
- Salida estructurada y tipada (probabilidades, cajas) en lugar de texto libre, lo que facilita el parseo en produccion.
- Soporte multimodal texto-imagen (pipeline `image-text-to-text`).
- Compatible con endpoints (`endpoints_compatible`) y con el esquema nativo de Decisions.
- No se documentan capacidades de generacion de texto libre, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente como estado y responde con una pregunta `choice` cuyos candidatos son las colas o departamentos; las probabilidades permiten aplicar umbrales de confianza y derivar a revision humana los casos ambiguos.
- Screening de imagenes de producto en e-commerce: se envia la imagen junto con preguntas `choice` sobre cumplimiento de requisitos (fondo, presencia de etiqueta, calidad) y `bbox` para localizar el producto; el resultado se integra en un pipeline de control de calidad previo a publicacion.
- Etiquetado de acciones en video: muestreando frames y formulando preguntas tipadas sobre acciones presentes, el modelo devuelve probabilidades por accion y cajas cuando se requiere localizacion, util para indexado y busqueda de video.
- Moderacion y clasificacion de contenido: preguntas `score` para graduar toxicidad o adecuacion y `noul` para detectar casos no aplicables, con salida numerica directamente consumible por reglas de negocio.
- Analisis de sentimiento y atributos en resenas: el ejemplo de la model card clasifica sentimiento (`positive`/`negative`) en un unico pass; escalable a multiples atributos por resena en la misma peticion.
- Verificacion documental con imagenes: combinando texto e imagen en el estado compartido, el modelo puede comprobar si un documento cumple requisitos y localizar la region relevante con `bbox`.
- Automatizacion de decisiones en back-office: sustitucion de reglas heuristicas por un modelo calibrado que devuelve probabilidades, facilitando la auditoria y el ajuste de umbrales sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un "Decision Index" como metrica propia en la que los tamanos mayores puntuan mas alto, pero no se incluyen valores numericos. Si se documenta la equivalencia numerica entre el GGUF Q8_0 y el modelo nativo FP32 (diferencias maximas de 0,00252 en probabilidad, 0,0553 en caja y 0,0113 en confianza de bbox).

## Requisitos de hardware

- VRAM estimada: el fichero de texto Q8_0 ocupa 25,43 GiB y el de vision F32 1,72 GiB; en inferencia se requiere al menos el tamano de los pesos mas overhead de contexto, por lo que se recomienda un minimo de 32 GB de memoria.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de gama alta con 32 GB o mas (RTX 5090). El runtime documentado en la model card es CPU x86-64 (Ubuntu 22.04+, glibc 2.35+, AVX2/FMA/F16C/BMI2), por lo que tambien es viable en servidores sin GPU.
- Cabe en GPU consumer: solo en modelos con 32 GB o mas de VRAM; no cabe en GPUs de 24 GB con la cuantizacion Q8_0 publicada.
- Opciones de despliegue: runtime propio de Valen 0.2.0 (`serve` con `--mmproj` para vision), endpoints `/v1/systemone` y `/v1/decisions`. No se indica compatibilidad con vLLM, Ollama, TGI ni llama.cpp estandar.
- Latencia y throughput: no disponibles. Los ejemplos usan `-c 4096 -b 4096 -ub 4096 -t 4 --parallel 1`; la model card indica que para peticiones mayores deben aumentarse `-c`, `-b` y `-ub` conjuntamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-27B-GGUF | 25.638.540.077 | No disponible (ejemplos con 4096) | Decision multimodal con salida tipada (choice/score/noul/bbox) | Apache 2.0 | GGUF en HF, runtime propio |
| Valen-Decision-1.5-0.8B / 2B / 4B / 9B | No disponible | No disponible | Misma familia, mismos tipos de pregunta | Apache 2.0 | HF y API gratuita |
| Qwen/Qwen3.8-27B | No disponible | No disponible | Modelo base generativo sobre el que se construye | No disponible | HF |

No se dispone de datos de rendimiento comparativo entre estas variantes. La model card senala que los tamanos mayores obtienen mejor puntuacion en el Decision Index, pero sin cifras publicadas.

## Limitaciones y advertencias

- Los datos de entrenamiento no son publicos, lo que dificulta evaluar sesgos y cobertura de dominios.
- No se documentan idiomas soportados; el comportamiento multilingue no esta garantizado.
- Al ser un modelo de decision y no generativo, no debe usarse para producir texto libre, codigo ni razonamiento abierto.
- La salida son probabilidades y cajas; en produccion conviene definir politicas de incertidumbre y umbrales, como se sugiere en el Cookbook.
- La cuantizacion Q8_0 introduce diferencias frente a FP32 (hasta 0,0553 en caja), relevantes en tareas de localizacion precisa.
- No se indica compatibilidad con runtimes estandar (llama.cpp, vLLM, Ollama); el despliegue depende del runtime propio de Valen 0.2.0.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia que debe verificarse por separado.
- El repositorio ocupa 81,4 GB, lo que implica requisitos de almacenamiento y descarga considerables.
- No hay informacion sobre latencia ni throughput en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B-GGUF
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Variante 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Variante 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Variante 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Variante 9B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: https://arxiv.org/abs/2612.19976
- HF Daily Paper: https://huggingface.co/papers/2612.19976
- Demo web y API gratuita: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Codigo de entrenamiento: https://github.com/Valen-Team/Valen
- Release del runtime GGUF 0.2.0: https://github.com/Valen-Team/Valen/releases/tag/gguf-runtime-v0.2.0
- Guia GGUF: https://valen-team.github.io/docs/valen/gguf/
- Cookbook: https://valen-team.github.io/cookbook/
- Tutorial de enrutamiento de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Tutorial de screening de producto: https://valen-team.github.io/cookbook/product-screening/
- Tutorial de etiquetado de video: https://valen-team.github.io/cookbook/video-tagging/

# Peymandc/LFM2.5-VL-1.6B-Uncensored-Heretic-Peymandc-GGUF

## Resumen

LFM2.5-VL-1.6B-Uncensored-Heretic-Peymandc-GGUF es la version cuantizada en formato GGUF de un modelo vision-lenguaje (image-text-to-text) de 1.600 millones de parametros, derivado de LiquidAI/LFM2.5-VL-1.6B y modificado por el usuario Peymandc con la herramienta Heretic v2.1.0 para eliminar el comportamiento de rechazo (refusals) sin reentrenar ni hacer fine-tuning sobre datos nuevos. El resultado, medido sobre el modelo BF16 de origen, reduce los rechazos de 96/100 a 3/100 prompts de prueba (caida del 96,9 %) manteniendo una divergencia KL de 0,0138 respecto al original. La arquitectura subyacente es la familia LFM2.5-VL de Liquid AI, con codificador visual SigLIP2 y una ventana de contexto de 32.768 tokens, disenada para despliegue on-device y edge.

El repositorio distribuye seis cuantizaciones (Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16) entre 600 MB y 2,34 GB, mas un proyector multimodal mmproj de 856 MB necesario para la entrada de imagen. El modelo soporta tool calling para entrada de texto, es conversacional y multilingue en ocho idiomas (ingles, japones, coreano, frances, espanol, aleman, arabe y chino). Su relevancia radica en ofrecer capacidades de vision-lenguaje, OCR y documentos multi-imagen en un tamano ejecutable en portatiles y hardware de consumo, con la particularidad de incorporar la modificacion "abliterated"/decensored que anula la politica de rechazo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje LFM2.5-VL con codificador visual SigLIP2 (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 1.170.340.608 (segun metadatos del Hub; el nombre comercial indica 1.6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | Ingles, japones, coreano, frances, espanol, aleman, arabe y chino |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (con mmproj BF16 para vision) |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna del modelo base mas alla de identificarlo como un modelo vision-lenguaje de la familia LFM2.5-VL con codificador SigLIP2, capacidad de procesar imagen y texto para producir texto y una ventana de 32.768 tokens. Los ajustes de vision indicados en el repositorio incluyen `min_image_tokens=64`, `max_image_tokens=256` y `do_image_splitting=True`, ya integrados en la configuracion y la plantilla de chat.

La modificacion sobre el modelo original se realiza con Heretic v2.1.0, que edita los pesos sin reentrenamiento ni datos nuevos para eliminar el comportamiento de rechazo. Segun el autor, sobre el modelo BF16 la tasa de rechazo pasa de 96/100 a 3/100 prompts, con divergencia KL de 0,0138 frente al original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; la informacion tampoco indica innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en modo multiturno.
- Comprension de imagen y texto (image-text-to-text) con codificador SigLIP2.
- OCR y procesamiento de documentos, segun el autor, con soporte de entrada multi-imagen.
- Tool calling y function calling para entrada de texto.
- Razonamiento y generacion de codigo: no se confirma explicitamente en la informacion disponible.
- Capacidades matematicas: no se confirma explicitamente en la informacion disponible.
- Multilingue en ocho idiomas: ingles, japones, coreano, frances, espanol, aleman, arabe y chino.
- Orientado a despliegue on-device y edge con contexto largo de 32.768 tokens.
- Modo de pensamiento (thinking) o audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada con imagenes: el modelo puede recibir capturas o fotografias del usuario junto con texto y responder en conversaciones multiturno gracias a los 32.768 tokens de contexto.
- Digitalizacion de documentos y OCR en local: uso del mmproj con SigLIP2 para extraer texto y comprender documentos escaneados sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Asistente personal en portatil o dispositivo edge: las cuantizaciones Q3_K_M (600 MB) y Q4_K_M (731 MB) permiten ejecutarlo con llama.cpp, Ollama o LM Studio en equipos con poca memoria.
- Procesamiento de facturas y formularios: entrada multi-imagen para extraer campos y estructurar respuestas con tool calling cuando la entrada es texto.
- Analisis de imagenes medicas o tecnicas de bajo riesgo: clasificacion y descripcion de imagenes con contexto largo, siempre con supervision humana por el riesgo de alucinacion.
- Automatizacion de agentes conversacionales: integracion via API OpenAI-compatible de llama.cpp (`llama serve`) con function calling para orquestar herramientas de texto.
- Traduccion y asistencia multilingue: cobertura de espanol, ingles, frances, aleman, arabe, chino, japones y coreano en tareas de comprension y generacion.

## Benchmarks y rendimiento

La informacion disponible indica que, segun Liquid AI, el modelo base encabeza su propio conjunto de comparacion vision-lenguaje con una media de 56,0 y supera a su predecesor LFM2-VL-1.6B. No se detallan benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada.

| Metrica | Original | Este modelo (BF16) |
|---|---|---|
| Rechazos (100 prompts) | 96/100 | 3/100 |
| Divergencia KL respecto al original | 0 (referencia) | 0,0138 |
| Media comparativa vision-lenguaje de Liquid AI | 56,0 (segun Liquid AI) | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente el tamano del archivo mas espacio para la cache KV. Q3_K_M ~600 MB, Q4_K_M ~731 MB, Q5_K_M ~843 MB, Q6_K ~963 MB, Q8_0 ~1,25 GB y BF16 ~2,34 GB; anadir 856 MB de mmproj si se usa entrada de imagen.
- GPU recomendadas: no se especifican modelos concretos; al ser un modelo de ~1,6B disenado para edge, cabe en GPUs de consumo. No se dan recomendaciones concretas de A100, H100 o RTX 4090.
- Ejecucion en GPU de consumo: si, previsiblemente en cualquier equipo con ~2 GB o mas de memoria libre para las cuantizaciones bajas; no hay listado oficial en la informacion.
- Opciones de despliegue: llama.cpp (`llama cli`, `llama serve`), Ollama, LM Studio y aplicaciones basadas en llama.cpp; se menciona tambien soporte de vLLM y Transformers en la ficha del modelo safetensors.
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados por Liquid AI: temperature 0,1, min-p 0,15 y repetition penalty 1,05 (solo si aparece repeticion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Estado |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B (Liquid AI) | 1,6B (~1,17B metadatos) | 32.768 | Si (SigLIP2) | lfm1.0 | Original oficial |
| LFM2-VL-1.6B (predecesor) | no disponible | no disponible | Si | no disponible | Superado por LFM2.5-VL segun Liquid AI (media 56,0 vs predecesor) |
| Este modelo (Uncensored-Heretic-GGUF) | 1.170.340.608 | 32.768 | Si | lfm1.0 | Derivado modificado con Heretic v2.1.0 |

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede responder a solicitudes que el modelo original bloqueaba; requiere politicas de moderacion externas en produccion.
- Riesgo de alucinacion, especialmente en OCR y descripcion de imagenes densas, agravado en cuantizaciones bajas.
- Las cuantizaciones Q3_K_M y Q4_K_M son menos precisas y pueden comportarse de forma distinta al BF16.
- La vision requiere descargar el mmproj (856 MB) ademas del archivo de cuantizacion; sin el, el uso es solo texto.
- La licencia lfm1.0 puede restringir el uso comercial; es necesario revisar el archivo LICENSE antes de desplegar.
- El modelo esta disenado para edge/on-device; el rendimiento frente a modelos de mayor tamano no esta cuantificado en la informacion disponible.
- El repositorio tiene 0 descargas y 1 like; no hay evidencia de validacion comunitaria amplia.
- El ajuste de `max_image_tokens` y `max_tiles` intercambia velocidad por detalle; los valores por defecto (256 tokens imagen) pueden ser insuficientes para documentos muy densos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Peymandc/LFM2.5-VL-1.6B-Uncensored-Heretic-Peymandc-GGUF
- Modelo safetensors base: https://huggingface.co/Peymandc/LFM2.5-VL-1.6B-Uncensored-Heretic-Peymandc
- Modelo original: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Heretic: https://heretic-project.org
- Articulo arXiv referenciado en los tags: https://arxiv.org/abs/2511.23404
- Pagina de soporte del autor: https://huggingface.co/spaces/Peymandc/support

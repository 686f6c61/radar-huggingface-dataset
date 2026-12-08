# Omnico/T-Decision-1-2B-oQ8h

## Resumen

T-Decision-1-2B-oQ8h es una version cuantizada del modelo T-Decision-1-2B, publicada por el usuario Omnico en Hugging Face. Se trata de un checkpoint multimodal de aproximadamente 1.714 millones de parametros, construido sobre la arquitectura qwen3_5 segun las etiquetas del repositorio, que combina un modelo de lenguaje (1.383B parametros) con un modulo de vision (0.331B parametros). La cuantizacion se ha realizado con la herramienta oQ (oMLX v0.8.5) en modo de precision mixta, dando como resultado un peso medio efectivo de 14.753 bits por parametro.

El modelo esta empaquetado en formato MLX, la libreria de Apple para ejecutar modelos en silicio de la familia M (M1, M2, M3, M4), lo que lo orienta a inferencia local en equipos Mac. El repositorio ocupa 3.2 GB y el checkpoint final pesa 2.944 GiB, con una distribucion de cuantizacion que mezcla capas en 8 bits afines (grupo 64), capas en BF16 y capas en U32.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: no hay model card con detalles de entrenamiento, idiomas, licencia ni benchmarks. Aun asi, la ficha documenta lo que si es verificable a partir de los metadatos y del desglose de cuantizacion proporcionado por el autor, y senala explicitamente los vacios de informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tag del repo); transformer multimodal con modulo de vision |
| Parametros totales | 1.714.191.168 (1.714B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 8-bit grupo 64 (59,335% de los pesos), BF16 (20,645%), U32 (20,020%); media efectiva 14,753 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del checkpoint | 2.944 GiB (3.161 GB); repo de 3.2 GB |
| Desglose por componente | Lenguaje: 1.383B parametros, 2.498 GB; Vision: 0.331B parametros, 0.663 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3_5`, que sugiere una base derivada de la familia Qwen 3.5, y de la presencia de un modulo de vision con 0.331B parametros, lo que confirma que el modelo es multimodal (acepta entrada de imagen ademas de texto). El modelo de lenguaje concentra 1.383B parametros y el modulo visual 0.331B, sumando los 1.714B totales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Lo unico documentado es el proceso de cuantizacion: oMLX v0.8.5 aplico precision mixta, manteniendo en BF16 el 20,645% de los pesos y en U32 el 20,020%, mientras que el 59,335% restante se almacena en affine 8-bit con grupo de 64. Esta estrategia preserva en mayor precision las capas mas sensibles (probablemente embeddings, normas y cabezas de salida) y comprime las capas lineales, un patron habitual en cuantizacion de calidad.

## Capacidades

- Generacion de texto y razonamiento: el modelo de lenguaje de 1.383B parametros permite tareas de generacion y respuesta a instrucciones, aunque su tamano lo situa en la gama baja de capacidad.
- Procesamiento de vision: el modulo de vision de 0.331B parametros habilita tareas de comprension de imagen (descripcion, VQA, OCR basico), si bien no se documenta el rango de resolucion ni el tipo de encoder.
- Capacidades multilingues: no disponibles; no se especifican idiomas en la model card.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Modo thinking: no disponible; no se menciona en la informacion proporcionada.
- Capacidades especiales (audio, video): no disponibles.

## Casos de uso

- Inferencia local en Mac con MLX: el formato nativo MLX y el peso de 2.944 GiB permiten ejecutar el modelo en equipos Apple Silicon con memoria unificada de 8 GB o superior, integrandolo en flujos de trabajo locales sin GPU dedicada.
- Prototipado de asistentes multimodales: al combinar lenguaje y vision, sirve para construir demos de descripcion de imagenes o respuesta a preguntas sobre capturas y documentos escaneados en un entorno de desarrollo local.
- Clasificacion y extraccion de informacion de documentos: el modulo de vision puede procesar facturas, formularios o tickets y el modelo de lenguaje estructurar la salida, aunque la falta de benchmarks obliga a validar la precision en cada dominio.
- Educacion y experimentacion: su tamano contenido (1.714B) y su cuantizacion mixta lo hacen adecuado para estudiar tecnicas de cuantizacion oQ y comparar calidad frente al checkpoint original en BF16.
- Filtrado y moderacion de contenido con imagen: la combinacion texto-imagen permite clasificar publicaciones con adjuntos visuales en pipelines ligeros ejecutados en local.
- Investigacion sobre cuantizacion: el desglose por capas (8-bit, BF16, U32) documentado por el autor permite reproducir experimentos de precision mixta y medir el impacto en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 2.944 GiB, por lo que se necesita al menos 4 GB de memoria libre para cargarlo; con overhead de ejecucion (KV cache, activaciones) se recomienda un minimo de 6-8 GB.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es ejecutable de forma nativa en GPU NVIDIA sin conversion previa a otro formato.
- Cabe en consumer GPU: si, en equipos Mac con memoria unificada de 8 GB o mas; en NVIDIA consumer (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) requeriria conversion a GGUF o safetensors estandar, no disponible en el repositorio.
- Opciones de despliegue: libreria `mlx` (mlx-lm / mlx-vlm para el modulo de vision). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en el estado actual.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, el checkpoint comparte familia (qwen3_5) con los modelos Qwen 3.5 de Alibaba, pero no se dispone de sus especificaciones en esta busqueda para contrastar parametros, contexto o licencia.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia, lo que impide confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue en produccion.
- Idiomas no declarados: se desconoce la cobertura linguistica real; no asumir soporte de castellano sin validacion previa.
- Contexto desconocido: no se publica la longitud de contexto, un factor critico para decidir su uso en tareas de documento largo.
- Riesgo de alucinacion: inherente a modelos de lenguaje de 1.383B parametros; la cuantizacion a 8 bits en capas lineales puede incrementar ligeramente la degradacion en tareas de razonamiento.
- Origen y trazabilidad: el autor (Omnico) no publica model card detallada ni enlaces al modelo base; la etiqueta qwen3_5 no garantiza que sea un derivado oficial de Alibaba.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- Dependencia del ecosistema Apple: el formato MLX limita el despliegue a hardware Apple Silicon salvo conversion manual.
- Fecha de creacion futura (2026-12-08): metadato anomalo que conviene verificar; puede indicar un error de publicacion o una fecha programada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Omnico/T-Decision-1-2B-oQ8h
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx

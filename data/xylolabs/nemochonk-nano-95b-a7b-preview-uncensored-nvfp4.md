# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 es una cuantización en NVFP4 (formato de punto flotante de 4 bits nativo de las GPU Blackwell de NVIDIA) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por Xylolabs. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Mixture-of-Experts (MoE) de 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token, lo que explica la nomenclatura A7B.

La versión publicada por Xylolabs aplica un proceso de abliteration y desbloqueo de censura sobre el modelo base de Mistral AI, eliminando las capas de rechazo en determinados tipos de solicitudes. El repositorio ocupa 65,7 GB y se distribuye en formato compressed-tensors, lo que reduce el peso de los pesos de 16 bits a 4 bits y permite desplegar un modelo de 95B en GPUs con 48-80 GB de VRAM.

Su relevancia radica en la combinación de tres factores: una arquitectura MoE con solo 7B de parámetros activos que reduce el coste computacional por token, una cuantización FP4 que aprovecha los aceleradores de tensor de cuarta generación de NVIDIA (Blackwell) y un acceso restringido (gated) en Hugging Face que obliga a aceptar las condiciones del modelo antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, cuantizada en NVFP4 (compressed-tensors) |
| Parametros totales | ~95.000 millones (95B) |
| Parametros activos | ~7.000 millones (A7B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (4 bits en punto flotante, formato nativo de NVIDIA Blackwell); cuantizacion aplicada sobre los pesos del modelo base |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia de pesos abiertos con condiciones de aceptacion) |
| Formato de pesos | compressed-tensors (NVFP4); compatible con safetensors a traves del ecosistema compressed-tensors |

## Arquitectura y entrenamiento

El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, emplea una arquitectura Mixture-of-Experts con 95B de parametros totales y aproximadamente 7B activos por token. La derivacion publicada por Xylolabs anade dos transformaciones: primero, un proceso de abliteration que modifica las representaciones internas para desactivar el comportamiento de rechazo del modelo original; segundo, una cuantizacion NVFP4 mediante el toolkit compressed-tensors, que almacena los pesos en punto flotante de 4 bits con escalas compartidas y bloquea la conversion para reducir el tamano del repositorio a 65,7 GB frente a los aproximadamente 190 GB de los pesos en BF16.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF, DPO u otra tecnica de alineacion, ni de innovaciones tecnicas adicionales a las implicitas en la arquitectura MoE y en el formato NVFP4.

## Capacidades

- Generacion de texto en modo multimodal: acepta entradas de imagen y texto (pipeline `image-text-to-text`), lo que permite responder preguntas sobre imagenes, describir escenas y extraer informacion de documentos escaneados.
- Razonamiento de multiples pasos y generacion de codigo, heredadas del modelo base de Mistral AI (no se detallan capacidades especificas en la ficha proporcionada).
- Comportamiento desbloqueado (uncensored): el proceso de abliteration reduce los rechazos ante solicitudes que el modelo original filtraria, lo que amplia el rango de contenido generado.
- Capacidad multilingue: no disponible, no se han publicado datos sobre los idiomas soportados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): vision confirmada por el pipeline image-text-to-text; otros modos no disponibles.

## Casos de uso

- Analisis de imagenes medicas o tecnicas en entornos cerrados: la entrada multimodal permite procesar radiografias, planos o fotos de componentes y obtener descripciones textuales; el carácter uncensored evita rechazos en terminologia tecnica sensible que otros modelos filtran.
- Generacion de codigo en produccion: la arquitectura MoE con 7B activos reduce el coste por token y permite integrar el modelo en pipelines de generacion de codigo o revision de pull requests siempre que se satisfagan los requisitos de VRAM.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno; la longitud de contexto disponible no se especifica, por lo que el dimensionamiento debe validarse antes de desplegar en produccion.
- Extraccion de informacion de documentos con imagenes: combinando la entrada de imagen con la salida de texto se puede automatizar la transcripcion de facturas, informes o formularios escaneados y su volcado a bases de datos.
- Asistencia a desarrolladores en entornos sin censura: util en tareas de ingenieria de seguridad, pentesting autorizado o analisis de malwares donde el filtrado de contenido impide obtener respuestas utiles.
- Investigacion sobre abliteration y cuantizacion: el repositorio sirve como referencia reproducible para estudiar como la cuantizacion NVFP4 afecta a la calidad y a las capacidades de rechazo de un modelo MoE de 95B.
- Despliegue con alta eficiencia energetica en GPU Blackwell: la combinacion MoE + NVFP4 reduce el numero de operaciones activas y aprovecha las tensor cores FP4, adecuada para servidores de inferencia con presupuesto de VRAM limitado (48-80 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 65,7 GB; con overhead de activaciones y cache KV se recomiendan al menos 80 GB de VRAM para ejecutar el modelo completo en una unica GPU.
- GPU recomendadas: NVIDIA B200 o B100 (soporte nativo de FP4), hopper H100/H200 con conversion, o reparto en varias A100 de 80 GB mediante tensor paralelismo.
- Compatibilidad con GPU consumer: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB); requiere al menos dos RTX 4090 o un servidor con GPUs de centro de datos.
- Opciones de despliegue: vLLM (soporte de compressed-tensors y FP4 en versiones recientes), TensorRT-LLM, SGLang. No hay confirmacion de soporte en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 7B activos por token se espera un throughput alto en Blackwell, pero no se dan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 | 95B totales / 7B activos (MoE) | No disponible | mistral-5-ecosystem-open-weight-license | Gated en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B totales / 7B activos (MoE) | No disponible | mistral-5-ecosystem-open-weight-license (no confirmado) | No disponible |
| Versiones cuantizadas alternativas de MoE de 95B (p. ej. GGUF Q4) | 95B totales | No disponible | Depende del autor | No disponible |

La comparativa se limita al modelo base y a versiones cuantizadas equivalentes; no dispongo de datos de benchmarks ni de rendimiento relativo entre ellos.

## Limitaciones y advertencias

- El acceso al repositorio es restringido (gated) y requiere aceptar los terminos de la licencia `mistral-5-ecosystem-open-weight-license` antes de descargar los pesos; debe revisarse el uso comercial permitido por dicha licencia.
- Al ser una version "uncensored" (ablated), el modelo puede generar contenido que otros modelos rechazan; es imprescindible implementar filtros de salida y politicas de uso en produccion.
- Riesgo de alucinacion presente, como en cualquier modelo generativo; en tareas de vision y extraccion de informacion puede confundir elementos de la imagen o inventar texto no visible.
- No hay datos publicados sobre idiomas soportados ni sobre longitud de contexto, por lo que no se puede garantizar el rendimiento en castellano ni en contextos que superen la ventana nativa sin verificacion.
- La cuantizacion a 4 bits (NVFP4) puede degradar ligeramente la precision respecto a los pesos BF16 originales, especialmente en tareas de razonamiento numerico y generacion de codigo; debe validarse el caso de uso concreto.
- La inferencia en FP4 requiere GPUs con soporte nativo (Blackwell) o conversion a formatos compatibles; en hardware anterior el rendimiento puede ser suboptimo o requerir re-cuantizacion.
- El modelo base es una preview, por lo que su comportamiento y disponibilidad pueden cambiar en versiones posteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4
- Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview (no se proporciona URL directa; buscable en huggingface.co bajo el identificador `mistralai/NemoChonk-Nano-95B-A7B-Preview`)
- Formato compressed-tensors: https://github.com/neuralmagic/compressed-tensors (no referenciado en la informacion proporcionada)
- No se han proporcionado enlaces a papers, blogs, demos ni repos de codigo adicionales.

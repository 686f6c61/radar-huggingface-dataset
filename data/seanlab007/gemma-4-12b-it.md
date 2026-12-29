# seanlab007/gemma-4-12B-it

## Resumen

Gemma 4 12B Unified es un modelo multimodal de tipo *any-to-any* desarrollado por Google DeepMind y publicado en Hugging Face a través de la cuenta `seanlab007/gemma-4-12B-it`, como *finetune* sobre `google/gemma-4-12B`. Forma parte de la familia Gemma 4, disponible en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), y esta disenado para ejecucion local en GPU de consumo y estaciones de trabajo.

Su rasgo diferencial es la arquitectura *encoder-free*: a diferencia del resto de la familia, que emplea codificadores dedicados de vision y audio, la variante 12B Unified proyecta parches de imagen y formas de onda de audio directamente al espacio de embeddings del LLM mediante capas lineales ligeras. Todo entra en un unico transformador *decoder-only*, lo que reduce la latencia multimodal y permite ajustar el modelo completo en una sola pasada. Cuenta con 11.959.730.224 parametros, 48 capas, una ventana de contexto de 256K tokens y un vocabulario de 262K tokens.

La relevancia actual reside en que combina razonamiento configurable, soporte nativo de *function calling*, ventana de 256K y multimodalidad de texto, imagen y audio en un tamano que cabe en tarjetas graficas de consumo, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, hibrido de atencion (sliding window + atencion global), unificado y sin encoders dedicados por modalidad |
| Parametros totales | 11.959.730.224 (~11,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (formato safetensors en el repositorio; peso total 24,0 GB) |
| Idiomas soportados | Mas de 140 idiomas segun la model card de la familia Gemma 4; la variante hereda el soporte, aunque el campo de idiomas del Hub aparece como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Capas | 48 |
| Ventana deslizante | 1024 tokens |
| Vocabulario | 262K |
| Modalidades de entrada | Texto, imagen, audio |
| Modalidad de salida | Texto |
| Biblioteca | transformers |
| Pipeline | any-to-any |
| Tamano del repositorio | 24,0 GB |
| Modelo base | google/gemma-4-12B |

## Arquitectura y entrenamiento

El modelo emplea un transformador decoder-only denso con 48 capas y un mecanismo de atencion hibrido que intercala atencion local con ventana deslizante (1024 tokens) y atencion global completa, garantizando que la ultima capa sea global. Para optimizar memoria en contextos largos, las capas globales unifican claves y valores y aplican Proportional RoPE (p-RoPE). La ventana de contexto alcanza 256K tokens, frente a los 128K de los modelos pequenos E2B y E4B.

La innovacion central de la variante *Unified* es la ausencia de codificadores de vision y audio: los parches de imagen (con soporte de relacion de aspecto y resolucion variable) y las formas de onda de audio se proyectan mediante capas lineales hacia el espacio de embeddings del LLM, de modo que todas las modalidades atraviesan un unico decodificador. La model card de la familia menciona modos de razonamiento configurables, soporte nativo del rol `system` y mejoras en capacidades de codigo y *agentic*.

No se dispone de datos publicados sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion para este modelo concreto. La model card no detalla el proceso de *finetuning* aplicado por `seanlab007` sobre `google/gemma-4-12B`.

## Capacidades

- Generacion de texto y razonamiento con modos de *thinking* configurables (etiquetas think).
- Comprension de imagen con muestra de relacion de aspecto y resolucion variable.
- Comprension de audio nativa, sin codificador externo.
- Generacion de codigo y matemáticas, con mejoras notables en benchmarks de programacion segun la documentacion de la familia.
- Soporte nativo de *function calling* (tool calling).
- Flujos *agentic* y razonamiento multi-paso.
- Soporte multi-turno con rol `system` nativo.
- Multilingue: mas de 140 idiomas segun la familia Gemma 4.
- Entrada *any-to-any* (texto, imagen y audio) con salida de texto.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite mantener historial extenso y documentacion de referencia sin truncar, con salida en texto estructurado y rol `system` para controlar el tono.
- Asistentes de voz en local: al procesar audio de forma nativa sin codificador externo, puede integrarse en aplicaciones de transcripcion y respuesta por voz ejecutadas en portatil, reduciendo latencia frente a una tuberia con encoder separado.
- Analisis de capturas y documentos con imagen: la entrada de imagen con resolucion variable permite extraer informacion de interfaces, graficos o formularios y devolver texto estructurado.
- Generacion de codigo asistida en produccion: el soporte de *function calling* y las mejoras de codigo permiten integrarlo en pipelines de CI/CD para revision de cambios, generacion de pruebas o reparacion de errores, con llamadas a herramientas.
- Agentes autonomos multi-paso: la combinacion de tool calling, contexto de 256K y modo de razonamiento configurable permite orquestar tareas que requieren planificacion y llamadas a APIs.
- Despliegue en estacion de trabajo para analisis multimodal: un unico modelo denso de ~12B cabe en GPU de consumo y puede procesar texto, imagen y audio en un mismo flujo, simplificando la infraestructura.
- Traduccion y procesamiento multilingue: con mas de 140 idiomas soportados por la familia, es adecuado para clasificacion, resumen o extraccion en entornos con contenido mixto de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card de la familia menciona de forma cualitativa mejoras en benchmarks de codigo y razonamiento, pero no se incluyen tablas con valores concretos (MMLU, HumanEval, GSM8K u otros) para el modelo Gemma 4 12B Unified en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: con 11,96B parametros en pesos de 16 bits, los pesos ocupan aproximadamente 24 GB, lo que exige ~26-28 GB de VRAM contando cache KV y activaciones, mas contexto adicional para ventanas largas. El tamano del repositorio (24,0 GB) es coherente con esta cifra.
- En cuantizacion a 8 bits los pesos bajan a ~12 GB, manejable en tarjetas de 24 GB (RTX 4090, RTX 3090, RTX A6000) con margen para cache KV. En cuantizacion a 4 bits (~6-7 GB) el modelo es viable en GPU de consumo con 12-16 GB, aunque no se han verificado formatos GGUF oficiales en la informacion disponible.
- GPU recomendadas: H100 o A100 para despliegue sin cuantizacion y contextos de 256K; RTX 4090 (24 GB) con cuantizacion a 8 bits o 16 bits justo en contextos moderados; RTX 3090 y A6000 como alternativas similares.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con 8 bits o en tarjetas de 16 GB con cuantizacion a 4 bits, condicionado a la disponibilidad de formatos cuantizados.
- Opciones de despliegue: transformers (libreria principal declarada); vLLM, llama.cpp, Ollama o TGI como opciones habituales para modelos de este tamano, aunque no se confirma su soporte en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Gemma 4 12B Unified | 11,95B densos | 256K | Texto, imagen, audio (sin encoders) | Apache 2.0 | No disponible |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | No disponible |
| Gemma 4 31B Dense | 30,7B densos | 256K | Texto, imagen | Apache 2.0 | No disponible |
| Gemma 4 26B A4B MoE | MoE (activacion parcial) | 256K | No disponible | Apache 2.0 | No disponible |

La comparativa se limita a miembros de la misma familia, cuyos datos de parametros y contexto aparecen en la model card. Los modelos E4B y 31B incorporan codificadores dedicados (~150M para vision y audio en E4B; ~550M para vision en 31B), mientras que 12B Unified prescinde de ellos. No hay datos de rendimiento cuantitativo para comparar.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo de 12B parametros, puede producir contenido incorrecto o inventado, especialmente en tareas factuales y contextos largos; no se dispone de datos de evaluacion de fidelidad.
- Sesgos: no se documentan sesgos conocidos concretos en la informacion disponible; son previsibles los sesgos derivados de los datos de entrenamiento y del ajuste realizado por `seanlab007`.
- Contexto e idioma: la ventana de 256K tokens es amplia pero el rendimiento puede degradarse en los extremos; el soporte de mas de 140 idiomas procede de la documentacion de la familia y no se ha verificado especificamente para esta variante cuantizada o fine-tuneada.
- Licencia: aunque el campo del Hub indica Apache 2.0, el enlace a la licencia apunta a la licencia propia de Gemma 4 (ai.google.dev/gemma/docs/gemma_4_license), lo que introduce ambiguedad sobre los terminos reales de uso comercial; conviene revisar la licencia de Google antes de produccion.
- El repositorio tiene 0 descargas y 1 like: el *finetune* es reciente (creado y actualizado el 29 de diciembre de 2026) y no ha sido validado por la comunidad; no hay informacion sobre que datos se usaron en el ajuste ni que comportamiento diferencial tiene frente a `google/gemma-4-12B`.
- Los datos de cuantizacion, latencia y soporte de motores de despliegue no estan confirmados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/seanlab007/gemma-4-12B-it
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Google DeepMind: https://deepmind.google/models/gemma/
- Modelo base: https://huggingface.co/google/gemma-4-12B

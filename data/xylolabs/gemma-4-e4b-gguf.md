# Xylolabs/gemma-4-E4B-GGUF

## Resumen

Gemma 4 E4B es un modelo multimodal de Google DeepMind publicado bajo licencia Apache 2.0, dentro de la familia Gemma 4. Esta ficha concreta cubre la cuantizacion GGUF distribuida por Xylolabs a partir de los pesos originales de `google/gemma-4-E4B`, orientada a su uso con `llama.cpp`. La variante E4B pertenece al segmento "effective 4B" de la familia y, segun la model card upstream, procesa texto, imagen, video y audio (el audio esta disponible de forma nativa en los tamanos E2B, E4B y 12B). El repositorio incluye los pesos de texto en GGUF y los proyectores multimodales (`mmproj`) necesarios para entrada visual, aunque las torres de vision y audio del modelo original se han omitido del fichero principal y se sirven por separado.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de la familia Gemma 4 en hardware de consumo y en estaciones de trabajo con GPU unica, con cuantizacion Q4_K_M de 5,126 GB y una ventana de contexto declarada de 128K tokens en la tabla de compatibilidad de hardware del autor de la cuantizacion. El modelo base declara soporte para mas de 140 idiomas, aunque las etiquetas del repositorio solo listan ingles y coreano.

El modelo es un base model (no instruction-tuned): no incluye plantilla de chat ni formato instruct, por lo que se usa con continuacion de texto. Los metadatos del Hub indican 7.518.069.290 parametros en los pesos completos, un dato que conviene tratar con cautela porque no se detalla su desglose.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Gemma 4 (variante E4B); detalles internos de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 7.518.069.290 segun metadatos del Hub (desglose no disponible) |
| Parametros activos | no disponible (no se especifica si E4B es denso o MoE) |
| Longitud de contexto | 128K tokens segun la tabla de hardware del autor de la cuantizacion; la familia Gemma 4 declara hasta 256K en la model card upstream |
| Tipos de cuantizacion | Q4_K_M y Q4_K_M-proj8 (pesos de texto); mmproj en BF16 y Q8_0 (proyector multimodal); calibracion con imatrix |
| Idiomas soportados | en, ko (etiquetas del repositorio); la familia declara mas de 140 idiomas en la model card upstream |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros `mmproj` separados para multimodal |

## Arquitectura y entrenamiento

La model card upstream describe Gemma 4 como una familia con arquitecturas densas y de mezcla de expertos (MoE), con cinco tamanos: E2B, E4B, 12B, 26B A4B y 31B. La variante E4B es multimodal: procesa texto e imagen con soporte de relacion de aspecto y resolucion variable, ademas de video, y audio de forma nativa. Todos los modelos de la familia estan disenados como razonadores con modos de pensamiento configurables (etiquetas think). No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni del detalle de las etapas de alineacion (RLHF/DPO) para este tamano concreto.

Esta publicacion es una conversion a GGUF con cuantizacion, no un modelo nuevo: Xylolabs convierte los pesos de `google/gemma-4-E4B` y los calibra con una matriz de importancia (imatrix). La actualizacion del 7 de diciembre de 2026 introduce retencion completa en F32 de los embeddings por capa, calibracion imatrix y mejoras en las proyecciones para la variante Q4_K_M-proj8. Las torres de vision y audio se omiten del fichero principal y se sirven como proyectores `mmproj` aparte, lo que permite cargar solo el texto cuando no se necesita multimodalidad.

## Capacidades

- Generacion de texto por continuacion de prefijo (modelo base, sin formato instruct).
- Razonamiento con modos de pensamiento configurables, segun la model card upstream de la familia.
- Entrada multimodal: imagen con relacion de aspecto y resolucion variable, video y audio nativo en los tamanos E2B, E4B y 12B.
- Capacidades multilingues declaradas por la familia (mas de 140 idiomas), aunque el repositorio solo etiqueta ingles y coreano.
- Generacion de codigo y matematicas: la familia se presenta como apta para texto, codigo y razonamiento, sin cifras concretas para E4B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada para esta variante.

## Casos de uso

- Prototipado local de continuacion de texto: al ser un base model, se le pasa un prefijo y se usa para autocompletar documentacion, redactar borradores o generar variantes de texto sin necesidad de GPU de datacenter, gracias a los 5,126 GB de la cuantizacion Q4_K_M.
- Analisis de imagenes en local: cargando `mmproj-gemma-4-E4B-Q8_0.gguf` con `llama-mtmd-cli` se pueden describir capturas, extraer texto de imagenes o responder preguntas sobre figuras sin enviar datos a un servicio externo.
- Procesamiento de audio y video en el borde: la familia declara audio nativo en E4B y soporte de video, lo que permite transcripcion o resumen de contenido audiovisual en equipos con 24 GB de VRAM.
- Investigacion sobre cuantizacion: el repositorio publica metricas de divergencia KL y acuerdo top-1 frente a BF16 en WikiText-2, lo que lo convierte en un banco de pruebas util para estudiar el impacto de Q4_K_M en un modelo multimodal.
- Despliegue en estaciones de trabajo con GPU unica: la tabla de hardware del autor cubre desde RTX 3090/4090 (24 GB) hasta B300 (288 GB) con contexto de 128K, lo que facilita planificar infraestructura.
- Base para fine-tuning o evaluacion comparativa: al ser un base model con licencia Apache 2.0, se puede usar como punto de partida para ajuste supervisado o como referencia en estudios de modelos pequenos multimodales.

## Benchmarks y rendimiento

El autor de la cuantizacion publica metricas de fidelidad de la cuantizacion frente a los pesos BF16 en WikiText-2, no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Cuantizacion | Tamano | KL WikiText-2 | top-1 WikiText-2 | KL held-out | top-1 held-out | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M-proj8 | 5,328 GB | 0,018954 | 93,765 % | 0,017435 | 94,500 % | 7/7 |
| Q4_K_M | 5,126 GB | 0,027166 | 92,505 % | 0,024118 | 93,578 % | 7/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 5,2 GB para los pesos Q4_K_M; hay que sumar la cache KV, que crece con el contexto y puede ser considerable a 128K tokens.
- GPU recomendadas segun el autor: RTX 3090/4090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB) y B300 (288 GB).
- Cabe en GPU de consumo: si, en RTX 3090 y 4090 con 24 GB, y en RTX 5090 con 32 GB, segun la tabla del autor.
- Plataformas unificadas: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256 y 512 GB).
- Opciones de despliegue: `llama.cpp` (build `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con `llama-completion` para texto y `llama-mtmd-cli` para multimodal. No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de rendimiento de capacidad de modelos comparables, por lo que la comparacion se limita a parametros y disponibilidad declarados.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B (esta ficha, GGUF) | 7.518.069.290 segun metadatos | 128K segun tabla del autor; hasta 256K en la familia | Apache 2.0 | GGUF | Base model, multimodal con mmproj separado |
| Gemma 4 E2B | no disponible | hasta 256K (familia) | Apache 2.0 | no disponible | Tamano inferior de la familia, audio nativo |
| Gemma 4 12B | no disponible | hasta 256K (familia) | Apache 2.0 | no disponible | Tamano superior, audio nativo |
| Gemma 4 26B A4B | no disponible | hasta 256K (familia) | Apache 2.0 | no disponible | Variante MoE de la familia |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de E4B con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es un base model: no sigue instrucciones ni tiene plantilla de chat; usarlo como asistente requiere formato de continuacion o fine-tuning.
- Las torres de vision y audio no estan en el fichero principal; sin cargar el `mmproj` correspondiente no hay entrada multimodal.
- La tabla de hardware declara 128K de contexto, mientras que la model card de la familia declara hasta 256K; la diferencia no se explica en la informacion disponible.
- El repositorio solo etiqueta ingles y coreano, pese a que la familia declara mas de 140 idiomas; el rendimiento real en castellano no esta documentado.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion para esta variante.
- La licencia Apache 2.0 la declara la model card original; conviene verificar los terminos de uso de Gemma 4 en la documentacion oficial de Google antes de un despliegue comercial.
- Los metadatos de parametros (7.518 millones) no cuadran de forma evidente con la denominacion E4B; no se ofrece desglose, por lo que no debe usarse como cifra definitiva.
- Requiere una build reciente de `llama.cpp`; versiones antiguas pueden no cargar correctamente los ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Version concreta del modelo base citada: https://huggingface.co/google/gemma-4-E4B/blob/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd/README.md
- Build de llama.cpp recomendada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

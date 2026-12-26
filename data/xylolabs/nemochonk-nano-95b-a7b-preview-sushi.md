# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Sushi es una cuantizacion en formato Sushi del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por Xylolabs el 18 de diciembre de 2026. Se trata de un empaquetado de 52,61 GB (49,00 GiB en pesos safetensors) pensado para ejecutarse en Macs con Apple Silicon de 64 GB de memoria unificada mediante el motor de inferencia `sushi` (v1.11+, macOS 26.2 en adelante). El modelo base es un mixture-of-experts de 95,2B parametros totales y 6,7B activos, con ventana de contexto de 1M tokens y entrada multimodal texto-imagen.

La relevancia de este pack reside en que conserva intactas dos piezas criticas del checkpoint original: los expertos enrutados podados en MXFP4 nativo y el drafter MTP (multi-token prediction), junto con la torre de vision Pixtral de 30 capas. Ademas, ofrece un formato alternativo orientado a Mac que evita depender de la pila de software CUDA/NVFP4 para usuarios de sobremesa y portatil con Apple Silicon.

El modelo pertenece a la familia Mistral 5 Nano, el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition. Para Xylolabs, esta ficha es una de mas de una decena de variantes publicadas (GGUF, NVFP4, MLX 2/3/4 bits, Strata, Sushi-STQ-1.75bpw), lo que permite elegir el compromiso tamano/precision segun el hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con torre de vision Pixtral de 30 capas y drafter MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados podados conservados en MXFP4 nativo) en el pack Sushi; el autor publica tambien GGUF, NVFP4, MLX-4bit, MLX-3bit, MLX-2bit, Strata y Sushi-STQ-1.75bpw |
| Idiomas soportados | ~50 idiomas (segun la model card upstream); no se especifica lista concreta |
| Licencia | Mistral 5 Ecosystem Open-Weight License (Other) |
| Formato de pesos | safetensors (49,00 GiB en el pack Sushi; 52,66 GB pack completo) |
| Tokenizer | n4-v6, vocabulario ~262k |
| Modalidades | Texto e imagen en entrada; texto en salida |
| Tamano del repo | 52,7 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 95,2B parametros totales y solo 6,7B activos por token, lo que mantiene bajo el coste de inferencia a alto volumen. Incluye un encoder de vision Pixtral de 30 capas que permite entrada de imagenes. El preentrenamiento se realizo de forma conjunta entre Mistral AI y NVIDIA a traves de la Nemotron Coalition, segun la model card upstream. No se detallan el numero de tokens, la composicion del dataset ni el tipo de post-entrenamiento (RLHF, DPO o similares) en la informacion proporcionada.

La innovacion destacable del pack Sushi es el propio proceso de cuantizacion: mantiene los expertos enrutados podados en MXFP4 nativo tal como vienen en el checkpoint original, sin recuantizar de forma destructiva, y conserva el drafter MTP para decodificacion especulativa. El autor enlaza a un repositorio `tensix-bfp-gptq` que sugiere el uso de BFPT/BFP GPTQ para el empaquetado. El model card reporta metricas de fidelidad verificadas en NVIDIA H200 contra el checkpoint MXFP4 + BF16 original (ver seccion de benchmarks).

## Capacidades

- Generacion de texto y razonamiento en modo ajustable: esfuerzo de razonamiento low, high y max, con equilbrio tiempo/precision configurable por peticion.
- Entrada de imagenes (image-text-to-text) mediante la torre de vision Pixtral de 30 capas.
- Procesamiento de documentos largos y sesiones de agente extendidas gracias a la ventana de 1M tokens.
- Generacion de codigo y asistencia de copiloto, segun la model card upstream.
- Traduccion y trabajo multilengue en torno a ~50 idiomas.
- Flujos de agente de multiples pasos.
- Soporte para decodificacion especulativa via drafter MTP incluido en el pack.
- No se menciona soporte explicito de tool calling o function calling en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos: el modelo puede cargar informes, libros tecnicos o expedientes de cientos de miles de tokens gracias a su ventana de 1M tokens y a sus 6,7B parametros activos, que reducen el coste por peticion.
- Copilotos de codigo en local en Mac con Apple Silicon de 64 GB: al servir el pack Sushi con `sushi serve`, un desarrollador puede ejecutar el modelo sin GPU NVIDIA ni dependencias de nube.
- Procesamiento multimodal imagen-texto: transcripcion de capturas de pantalla, lectura de tablas o diagramas y resumen de paginas escaneadas aprovechando la torre Pixtral.
- Traduccion en produccion entre los ~50 idiomas soportados, con esfuerzo de razonamiento low para tareas de volumen y high o max para contenidos tecnicos.
- Flujos de agente de multiples pasos: sesiones prolongadas que encadenan llamadas a herramientas heramienta y a herramientas externas aprovechando el contexto de 1M tokens y el modo de razonamiento max para planificacion compleja.
- Trabajo de investigacion y fine-tuning local: el pack cuantizado permite explorar el modelo en Apple Silicon antes de pasar a un despliegue H100/H200 en FP8.
- Asistentes conversacionales de atencion al cliente con contexto largo: al mantener la ventana de 1M tokens y un modo low de baja latencia, se puede atender conversaciones multiturno de gran duracion.

## Benchmarks y rendimiento

Medido en NVIDIA H200 contra el checkpoint original MXFP4 + BF16, sobre WikiText-2, chat Mistral v15 y texto held-out en ingles/coreano (ventanas de 512 tokens, 12 prompts greedy):

| Metrica | Valor |
|---|---|
| Tamano del pack Sushi | 52,61 GB |
| WikiText-2 KL | 0,002878 |
| WikiText-2 top-1 | 97,70% |
| Chat KL | 0,002308 |
| Chat top-1 | 98,24% |
| Held-out KL | 0,004286 |
| Held-out top-1 | 97,58% |
| Respuestas correctas | 12/12 |

No se han publicado en la informacion disponible resultados de benchmarks clasicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Apple Silicon: el pack Sushi esta disenado para Macs de 64 GB de memoria unificada; el pack completo ocupa 52,66 GB y los pesos safetensors 49,00 GiB.
- Software de ejecucion: motor `sushi` v1.11 o superior, macOS 26.2 o posterior.
- Modelo base y otras variantes: la model card upstream indica que el modelo corre en una sola GPU H100 o H200 (FP8).
- VRAM estimada para cuantizaciones alternativas: no disponible de forma oficial; el pack Sushi es el formato orientado a memoria unificada de Mac, y las variantes MLX 2/3/4-bit o GGUF del mismo autor permiten reducir huella.
- Despliegue: `sushi serve` para Mac; llama.cpp/Ollama via la version GGUF; vLLM y TGI no se mencionan en la informacion disponible para estas variantes cuantizadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Sushi (Xylolabs) | 95,2B totales / 6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Pac que para Apple Silicon 64 GB (sushi) | Fidelidad frente al base: KL 0,002878 en WikiText-2 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (upstream) | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | MXFP4 + BF16, 1x H100/H200 (FP8) | Checkpoint de referencia |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF | mismo base | 1M tokens | misma licencia | Formato GGUF | Orientado a llama.cpp y Ollama |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit | mismo base | 1M tokens | misma licencia | MLX 4 bits | Alternativa para Apple Silicon con mayor compresion |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4 | mismo base | 1M tokens | misma licencia | NVFP4 | Pensado para GPU NVIDIA |

Las alternativas son todas variantes de cuantizacion del mismo modelo base, por lo que la comparativa con modelos de otras familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo upstream declara explicitamente que no esta disenado para diagnostico medico, asesoria legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LLM, requiere validacion en produccion.
- Lista concreta de idiomas no publicada, solo la cifra aproximada de ~50.
- Licencia Mistral 5 Ecosystem Open-Weight License: es una licencia "other" con atribuciones recogidas en NOTICE; conviene leer los terminos antes de uso comercial.
- El pack Sushi depende de macOS 26.2 o superior y de `sushi` v1.11+, por lo que no es portable a entornos Linux/CUDA sin cambiar de formato.
- La model card original no publica datos sobre datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad.
- Modelo etiquetado como "Preview": la API y el comportamiento pueden cambiar en versiones posteriores.

## Enlaces

- Ficha Hugging Face del pack Sushi: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi
- Modelo base upstream: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Variante Sushi-STQ-1.75bpw: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw
- Motor `sushi`: https://github.com/beamivalice/sushi
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi/blob/main/LICENSE.md
- Perfil Mistral en Hugging Face: https://huggingface.co/mistralai

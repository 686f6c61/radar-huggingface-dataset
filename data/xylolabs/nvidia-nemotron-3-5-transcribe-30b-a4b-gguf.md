# Xylolabs/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF es la version cuantizada en GGUF del modelo NVIDIA-Nemotron-3.5-Transcribe-30B-A4B, un modelo de reconocimiento automatico del habla (ASR) desarrollado por NVIDIA que convierte voz en texto en 40 idiomas. Esta publicacion corre a cargo de Xylolabs y distribuye tanto el modelo de lenguaje como el codificador de audio en formato GGUF para su uso con llama.cpp, lo que permite ejecutar la transcripcion en entornos locales sin depender de APIs en la nube.

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 32.913.266.240 parametros totales y, segun la nomenclatura A4B, aproximadamente 4.000 millones de parametros activos por token. La relevancia de esta version radica en que ofrece cuantizaciones con perdida de precision medida y documentada (Q8_0, Q4_K_M e IQ4_NL), con evaluaciones comparativas frente al modelo en BF16 en terminos de divergencia KL, coincidencia top-1 y tasa de errores de palabra.

La ficha se centra en la version GGUF de Xylolabs, aunque incluye los datos disponibles del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con codificador de audio; inferencia via llama.cpp |
| Parametros totales | 32.913.266.240 (32,9 B) |
| Parametros activos | 4 B (denominacion A4B; dato aproximado segun nomenclatura, no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, IQ4_NL (con imatrix) |
| Idiomas soportados | en, de, fr, es, pt, it, nl, ko, ja, zh (10 idiomas en la model card; el texto menciona 40 idiomas en el modelo base) |
| Licencia | OpenMDW-1.1 (campo `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (modelo de lenguaje y codificador de audio) |

## Arquitectura y entrenamiento

El modelo base es un modelo de transcripcion de voz que combina un codificador de audio con un modelo de lenguaje de arquitectura MoE de 32,9 mil millones de parametros totales. En esta publicacion, ambos componentes se distribuyen como ficheros GGUF independientes para llama.cpp; llama-server descarga automaticamente el codificador de audio al invocar el modelo. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

La innovacion tecnica destacable de esta version es el proceso de cuantizacion con imatrix llevado a cabo por Xylolabs, que documenta metricas de degradacion (divergencia KL media, coincidencia top-1 con BF16 y errores de palabra en clips de FLEURS) para cada tamano de cuantizacion. El modelo base expone un modo de razonamiento controlado mediante etiquetas think y el parametro `enable_thinking`, aunque la model card recomienda desactivarlo para tareas de transcripcion.

## Capacidades

- Reconocimiento automatico del habla: transcribe audio en formato WAV (y otros formatos admitidos por llama.cpp) a texto.
- Multilingue: soporte declarado para 10 idiomas en la model card (ingles, aleman, frances, espanol, portugues, italiano, neerlandes, coreano, japones y chino); el texto de la model card menciona 40 idiomas en el modelo base.
- Interfaz conversacional: se invoca mediante la API de chat completions de llama-server con contenido multimodal (`input_audio`).
- Modo de razonamiento (etiquetas think) controlable mediante `enable_thinking`; la model card recomienda mantenerlo desactivado para transcripcion.
- Capacidad de traduccion emergente en modo thinking, segun la model card (el modelo base puede derivar hacia traducciones no solicitadas).
- No se documentan capacidades de tool calling, agentes, vision ni generacion de codigo en la informacion disponible.

## Casos de uso

- Transcripcion local de reuniones y llamadas: el modelo puede procesar grabaciones WAV mediante llama-server con una ventana de contexto configurable (el ejemplo usa 16384 tokens), lo que permite transcribir conversaciones largas sin enviar audio a servicios externos.
- Subtitulado y generacion de actas en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, el audio no sale de la infraestructura propia, lo que resulta adecuado para sectores regulados como sanidad o legal.
- Procesamiento por lotes de archivos de audio en pipelines de datos: la cuantizacion Q4_K_M (25,27 GB) reduce los requisitos de memoria frente a BF16 manteniendo una tasa de errores de palabra de 6,34 % frente al 6,28 % de BF16 en los clips evaluados.
- Transcripcion multilingue en atencion al cliente: con soporte para espanol, aleman, frances, portugues, italiano, neerlandes, coreano, japones y chino, el modelo cubre despliegues internacionales con un unico artefacto.
- Integracion en aplicaciones de escritorio o servidores modestos: la cuantizacion IQ4_NL (19,76 GB) permite desplegar el modelo en equipos con menos VRAM, a costa de un mayor error en japones y coreano segun la model card.
- Archivado y busqueda de contenido audiovisual: la salida de texto puede indexarse para busqueda posterior en bibliotecas de podcasts, videos o grabaciones internas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, utiles para seleccionar el equilibrio entre tamano y precision en funcion del hardware disponible.

## Benchmarks y rendimiento

La model card publica metricas de la version GGUF de Xylolabs comparadas con el modelo base en BF16. Los errores de palabra se miden sobre 60 clips de FLEURS en ingles, aleman, frances, espanol y portugues con el codificador de audio Q8_0. La divergencia KL y la coincidencia top-1 comparan cada fichero con el modelo de lenguaje BF16 sobre WikiText-2, chat y texto en coreano y codigo. La columna "Answers" cuenta respuestas correctas a siete preguntas cortas con el modo thinking activado.

| Cuantizacion | Tamano | KL media | Top-1 | Errores de palabra | Answers |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 35,00 GB | 0,0169 | 95,55 % | 6,31 % | 7/7 |
| Xylolabs Q4_K_M | 25,27 GB | 0,0205 | 94,64 % | 6,34 % | 6/7 |
| Xylolabs IQ4_NL | 19,76 GB | 0,0347 | 92,81 % | 6,31 % | 7/7 |
| BF16 (referencia) | no disponible | no disponible | no disponible | 6,28 % | 7/7 |

Segun la model card, las tres cuantizaciones producen aproximadamente el mismo numero de errores de palabra que BF16 en estos clips. Para japones y coreano se recomienda Q4_K_M o Q8_0, ya que IQ4_NL genera ligeramente mas errores de caracteres. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 35 GB para Q8_0, 25,3 GB para Q4_K_M y 19,8 GB para IQ4_NL, segun el tamano de los ficheros; hay que anadir el codificador de audio (Q8_0 en las evaluaciones) y la memoria del contexto.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano de pesos, Q8_0 requiere GPUs de 40-48 GB o superiores (A100 80 GB, H100), Q4_K_M cabe en GPUs de 32-48 GB (A6000, L40S, A100 40 GB) e IQ4_NL en GPUs de 24 GB con margen limitado (RTX 4090, A5000) si se reduce el contexto.
- Cabe en GPU de consumo: IQ4_NL (19,76 GB) es la unica opcion realista para RTX 4090 de 24 GB; Q4_K_M y Q8_0 no caben en GPUs de consumo de 24 GB sin offloading a RAM.
- Opciones de despliegue: llama.cpp (llama-server, version b12087 o superior), con descarga automatica del codificador de audio; el modelo base dispone de recetas para NeMo Speech y SGLang-Omni.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos ASR comparables en la informacion proporcionada. La model card menciona comparaciones con ficheros de otros publicadores en `BENCHMARKS.md`, pero no incluye los nombres ni las cifras de esos modelos en el contenido disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Transcribe-30B-A4B-GGUF (Xylolabs) | 32,9 B totales, 4 B activos | no disponible | 6,31-6,34 % errores de palabra en FLEURS (5 idiomas) | OpenMDW-1.1 | Hugging Face, GGUF |
| Alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: con el modo thinking activado (`enable_thinking: true`), el modelo original y la cuantizacion Q4_K_M tienden a desviarse de la peticion; en Q4_K_M la respuesta incorrecta documentada es una traduccion inventada. La model card recomienda mantener `enable_thinking` en `false` para transcripcion.
- Limitaciones de idioma: IQ4_NL produce ligeramente mas errores de caracteres en japones y coreano; para esos idiomas se recomienda Q4_K_M o Q8_0. La model card lista 10 idiomas, aunque el texto menciona 40 en el modelo base; no se detallan cuales son los 30 restantes.
- Restricciones de licencia: OpenMDW-1.1 (campo `license: other` en el Hub). La model card incluye codigo de dos proyectos Apache-2.0 con avisos en `THIRD_PARTY_NOTICES.md`; conviene revisar los terminos de OpenMDW-1.1 antes de uso comercial.
- Caveats para produccion: requiere llama.cpp b12087 o superior para la descarga automatica del codificador de audio; el tamano del repositorio (148 GB) implica un coste de almacenamiento y descarga considerable si se quieren todas las cuantizaciones.
- Ambiguedad de parametros activos: el valor de 4 B activos se deduce de la nomenclatura A4B y no aparece confirmado explicitamente en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Informe tecnico: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nvidia/nemotron-transcribe
- Receta SGLang-Omni: https://sgl-project.github.io/sglang-omni/cookbook/nemotron_transcribe.html
- Dataset Granary-v2: https://huggingface.co/datasets/nvidia/Granary-v2
- Repositorio NeMo Speech: https://github.com/NVIDIA-NeMo/Speech
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Paper referenciado (arXiv:2310.09424): https://arxiv.org/abs/2310.09424

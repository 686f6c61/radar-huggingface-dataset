# pvelati/Qwen4-35B-A3B-Uncensored-W4NL64-I8

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) desarrollado por Alibaba Cloud (Qwen), con 35 mil millones de parametros totales y 3 mil millones activos por token, disenado para tareas multimodales de imagen-texto. Este repositorio concreto, publicado por el usuario pvelati, no contiene los pesos originales sino un contenedor reempaquetado con la herramienta Radiance 2.5.0, que recodifica los pesos en un formato cuantizado especifico (W4NL64 para expertos enrutados, int8 para las lineales del tronco) optimizado para ejecutarse en una unica tarjeta grafica de 32 GB.

La relevancia de esta publicacion radica en su enfoque de despliegue: consigue que un modelo de 35B con contexto nativo de 1.048.576 tokens quepa en una sola GPU consumer/profesional (Radeon AI PRO R9700) mediante la colocacion de la tabla n-gram PLE en disco o RAM del host, manteniendo fuera de VRAM sus 19,07 GiB. La arquitectura subyacente es hibrida, combinando atencion lineal con atencion completa cada cuarta capa, e incluye una torre de vision de 27 capas y una cabeza MTP para decodificacion especulativa.

El modelo se distribuye bajo licencia Apache 2.0, esta etiquetado como "uncensored" en el nombre del repositorio (aunque la model card no detalla el proceso de desalineacion) y soporta unicamente el idioma ingles segun los metadatos. Fue creado el 5 de diciembre de 2026 y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion completa cada 4 capas), 40 capas, hidden 2048, head_dim 256, 16 cabezas de consulta, 2 cabezas KV |
| Parametros totales | 35B (aproximado por nombre; no se detalla cifra exacta) |
| Parametros activos | 3B (top-8 de 256 expertos enrutados + 1 experto compartido, ancho de experto 512) |
| Longitud de contexto | 1.048.576 tokens nativos; en serving se configura max-model-len 262.144 |
| Tipos de cuantizacion | W4NL64 (codebook de 4 bits en grupos de 64 columnas con doble escala E4M3 + f32, rotacion Hadamard) para expertos enrutados; int8 rotado en grupos de 128 columnas para lineales del tronco; E4M3 para mezcla hyper-connection y matrices fc del MTP; int8 para la cabeza; tabla PLE en E4M3 con escala bf16 fija |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (.rad, arquitectura qwen4exp, RAD2 little-endian); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 40 capas que alterna atencion lineal con atencion completa cada cuarta capa, lo que reduce el coste computacional en contextos largos. Cada capa contiene 256 expertos enrutados con enrutamiento top-8 mas un experto compartido, con un ancho de experto de 512 y un tamano oculto de 2048. Incorpora ademas una torre de vision de 27 capas (hidden 1152, 16 cabezas, head_dim 72) para entrada de imagenes, y una cabeza MTP (multi-token prediction) de una capa hibrida con draft head de 2 bits que habilita decodificacion especulativa.

La innovacion principal de este contenedor es el esquema de cuantizacion Radiance: los expertos enrutados se codifican con el codebook w4nl en grupos de 64 columnas (escala E4M3 mas segunda escala f32, con rotacion Hadamard de 128 de ancho), mientras que las lineales del tronco usan int8 rotado en grupos de 128 columnas. La tabla PLE n-gram (160.003.584 filas por 128 columnas, 19,07 GiB) se almacena en E4M3 con escala bf16 fija y puede residir en disco o RAM del host en lugar de VRAM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO, ya que la model card del contenedor no lo detalla.

## Capacidades

- Generacion de texto y razonamiento en ingles, con contexto nativo de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision de 27 capas.
- Mezcla de expertos con 3B parametros activos, lo que reduce el coste por token frente a un denso equivalente.
- Decodificacion especulativa mediante cabeza MTP (draft head de 2 bits), aunque no hay drafter fijado en este checkpoint.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos con imagenes: el contexto nativo de 1.048.576 tokens permite ingerir manuales tecnicos, informes o expedientes completos con figuras incrustadas, y responder preguntas sobre ellos sin truncar.
- Analisis de capturas de pantalla y diagramas: la torre de vision permite extraer informacion de interfaces, graficos o esquemas junto con texto explicativo, util para automatizacion de QA visual.
- Despliegue en una sola GPU de 32 GB: el contenedor Radiance con tabla PLE en disco deja unos 20 GiB de pesos y activaciones en la Radeon AI PRO R9700, lo que permite servir el modelo en hardware de gama profesional sin cluster.
- Generacion de codigo asistida con contexto de repositorio: con 262.144 tokens configurados en serving, puede recibir varios ficheros de un proyecto y generar parches o explicaciones; requiere validar el soporte real de tool calling.
- Investigacion sobre cuantizacion extrema: el esquema W4NL64 con codebook y rotacion Hadamard sirve como caso de estudio para medir la perdida de calidad frente a GPTQ o calibracion IQR-V4 en modelos MoE.
- Prototipado de asistentes multimodales en ingles: para demos internas o entornos de evaluacion donde la licencia Apache 2.0 y el despliegue en una tarjeta son prioritarios sobre el rendimiento maximo.
- Clasificacion y extraccion de informacion en lotes: con max-num-seqs 4 y KV cache en int8, puede procesar lotes pequenos de documentos con imagen en pipelines de enriquecimiento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta validaciones de empaquetado: 22.149 pesos logicos (21.362 cuantizados y 787 mantenidos), 39,23 GiB de tamano segun rad-info, 184 claves de metadatos, 248.077 tokens y 247.587 merges en el tokenizador, plantilla de chat de 11.895 bytes, y SHA-256 e9a009b7d6b79d314e446bb7142f3bd4d0863e25f9f6bf0dbded1c02057bca9d. No hay datos de MMLU, HumanEval, GSM8K ni de calidad tras cuantizacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GiB de pesos y activaciones en la tarjeta, ya que la tabla PLE de 19,07 GiB se coloca en disco o RAM del host mediante ngram-placement. El contenedor completo ocupa unos 39 GiB en disco.
- GPU objetivo: Radeon AI PRO R9700 (32 GB) con tp: 1, segun la configuracion de serving documentada.
- GPU consumer: cabe en tarjetas de 24 GB solo si se mantiene la tabla PLE fuera de VRAM y se ajusta max-model-len; no se ha validado en ese escenario.
- Opciones de despliegue: exclusivamente el runtime Radiance 2.5.0 (imagen docker.io/stilldeadcode/radiance:2.5.0, digest sha256:25cdef937223b303d6c8657c902da018179a4af2bc97e3ad2c20450027cb82d1). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario .rad.
- Configuracion de serving recomendada: tp 1, max-model-len 262144, max-num-seqs 4, kv-cache-dtype i8, ngram-placement disk o ram.
- Latencia y throughput: no disponibles. La model card indica explicitamente que el serving no se ejecuto en la R9700 y que la cifra de VRAM es una estimacion por diferencia de tamano, no un pico medido.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B | 3B | 1.048.576 | Apache 2.0 | Safetensors, ecosistema estandar | Pesos de referencia sin cuantizar; requiere mas VRAM o multi-GPU |
| pvelati/Qwen4-35B-A3B-Uncensored-W4NL64-I8 | 35B | 3B | 1.048.576 nativo / 262.144 en serving | Apache 2.0 | Contenedor Radiance (.rad), solo runtime Radiance | Cuantizacion data-free sin calibracion; cabe en una R9700 |
| Alternativas de ~30-40B MoE | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion de expertos es data-free (busqueda w4nl64 sin GPTQ ni calibracion); el propio autor advierte que el export calibrado IQR-V4 de la documentacion de Radiance deberia puntuar mejor, por lo que se sacrifica calidad por conversion en un solo comando.
- Los formatos IQ8R e IQR-V4 fallaron en tiempo de declaracion en la maquina de compilacion (IQR-V4 reporto "4 op form(s) no kernel in loaded libraries"; IQ8R, una forma almacenada conflictiva para mtp.draft_head.weight), lo que limita las alternativas de cuantizacion probadas.
- El serving no se ejecuto en la R9700: la cifra de VRAM es una estimacion por resta del tamano del contenedor menos la tabla PLE, no un pico medido. El rendimiento real y la estabilidad en produccion estan sin validar.
- Dependencia total del runtime Radiance 2.5.0 y del formato .rad: no hay integracion con vLLM, llama.cpp, Ollama ni TGI, lo que dificulta el despliegue en infraestructura convencional.
- Idioma limitado al ingles; no se declaran capacidades multilingues.
- El nombre del repositorio incluye "Uncensored", pero la model card no documenta el proceso de desalineacion ni los riesgos asociados; en produccion debe asumirse ausencia de filtros de seguridad y evaluar el riesgo de contenido inapropiado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenedor es una recodificacion de pesos de Alibaba Cloud/Qwen y el autor no ofrece garantias sobre el proceso de conversion.
- Contexto: aunque el modelo declara 1.048.576 tokens nativos, la configuracion de serving documentada limita max-model-len a 262.144 y max-num-seqs a 4, lo que reduce el contexto efectivo y el paralelismo.
- Sin drafter fijado en el checkpoint: la decodificacion especulativa por MTP esta disponible pero no configurada por defecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pvelati/Qwen4-35B-A3B-Uncensored-W4NL64-I8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Imagen Docker de Radiance 2.5.0: docker.io/stilldeadcode/radiance:2.5.0 (digest sha256:25cdef937223b303d6c8657c902da018179a4af2bc97e3ad2c20450027cb82d1)
- Paper, blog o demo de Radiance: no disponible en la informacion proporcionada.

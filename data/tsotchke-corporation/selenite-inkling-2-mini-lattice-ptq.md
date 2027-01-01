# Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-PTQ

## Resumen

Selenite-Inkling-2-Mini-Lattice-PTQ es una compresión puramente post-entrenamiento (PTQ, sin tokens QAT ni actualizaciones de gradiente) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por Tsotchke Corporation. El paquete ocupa 9,42 GB, lo que supone un 82,2 % menos (5,60 veces más pequeño) que el equivalente en BF16 de 16 bits (52,777 GB) y un 51,8 % menos (2,07 veces) que el archivo mixto original de 19,526 GB, conservando los 422 tensores de visión y los 3.072 expertos MoE del modelo padre.

El modelo resuelve el problema de desplegar un VLM MoE multimodal de tamaño mini en GPUs de consumo: con la ruta de carga de transformers necesita unos 12,57 GB de VRAM en modo imagen-texto y 11,94 GB en modo solo texto, y con el runtime nativo georefine-llamacpp en formato GGUF cabe en una GPU de 12 GB. Preserva la calibración de respuestas del modelo padre (PPL en replies_64k de 8,628 a 9,026, +4,6 %) y sirve como base limpia para QAT o ajuste fino posterior.

La relevancia inmediata está en que demuestra una cuantización extrema bajo el esquema TCVQ-256 con NVFP4 y contenedores GLC-UNI1 mmap, sin degradación severa del padre, lo que permite evaluar modelos multimodales grandes en hardware asequible y evitar dependencias de extracción de shards a disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2Loop (MoE multimodal, image-text-to-text); implementación personalizada en modeling_selenite_inkling2.py |
| Parametros totales | no disponible (el paquete pesa 9,42 GB en cuantización TCVQ-256; el padre mixed-precision ocupa 19,526 GB y el BF16 equivalente, 52,777 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la ventana de calibración medida llega a 64k tokens; los ejemplos de uso fijan -c 4096) |
| Tipos de cuantizacion | TCVQ-256 (GGML_TYPE_GEOREFINE_TCVQ256), NVFP4, PTQ pura (0 tokens QAT, sin gradientes) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y contenedor único GLC-UNI1 (.glcu, mmap con modeling_selenite_inkling2.py); GGUF disponible en el repositorio hermano Selenite-Inkling-2-Mini-Lattice-GGUF con mmproj |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling-2-Mini de Thinking Machines, una arquitectura MoE multimodal que procesa texto e imagen (pipeline image-text-to-text) con 3.072 expertos y 422 tensores de visión. La ficha no detalla el número total de parámetros ni el número de tokens de entrenamiento del modelo padre, ni si este pasó por RLHF o DPO; no se ha publicado esa información en la documentación disponible.

La aportación de Tsotchke Corporation es la cuantización: el checkpoint se construye con un esquema Lattice (TCVQ-256 sobre NVFP4) que comprime los pesos a 9,42 GB sin ningún paso de QAT. La ficha cita métricas de fidelidad frente al modelo teacher en dos conjuntos de calibración: raw_64k con KL de 0,022121 y acierto Top-1 del 95,32 %, y replies_64k con PPL de 9,026 frente a 8,628 del teacher. La carga se hace mediante mmap directo sobre un único archivo Selenite-Inkling-2-Mini-Lattice-PTQ.glcu (GLC-UNI1), sin extraer shards a disco, con pytorch y transformers 5.28.0.dev0 o superior (soporte Inkling2Loop) y jinja2>=3.1.6 para la plantilla de chat multimodal.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat Jinja para estilo multimodal.
- Generación condicionada por imagen: descripción de escenas, imagen+texto (image-text-to-text) y respuestas conversacionales sobre la imagen.
- Razonamiento y matemáticas básicas: la ficha incluye un ejemplo 17 * 23.
- Rutas de atención por código y por generación estándar; se ejecuta con AutoModelForImageTextToText (VLM) o AutoModelForCausalLM (solo texto).
- Soporte de plantilla de chat multimodal (apply_chat_template con mensajes de tipo text e image).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés (en) según los metadatos del modelo.
- Modo thinking, audio u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal en inglés: el sistema recibe una captura o foto del usuario y la plantilla de chat multimodal permite respuestas a partir de imagen y texto; con 12 GB de VRAM se puede desplegar en una GPU de consumo.
- Ayuda a la accesibilidad: descripción de imágenes (alt text) en pipelines de publicación de contenido, cargando el modelo con AutoModelForImageTextToText y generando descripciones breves; la ficha aporta un ejemplo de aplicación en ese flujo.
- Verificación rápida de tablas y cálculos en capturas: el modelo resuelve operaciones sencillas como 17 * 23 y puede usarse para revisar tickets, facturas o notas manuscritas digitalizadas sin salir de la VLM.
- Preparación de datos para QAT o ajuste fino: al ser un checkpoint PTQ sin QAT, sirve como base limpia para construir un modelo propio ajustado, con un coste de almacenamiento de 9,42 GB en lugar de 52,777 GB en BF16.
- Inferencia local en equipos de desarrollo: con georefine-llamacpp en GGUF y 12 GB de VRAM (10,27 GiB en modo texto y 11,27 GiB con mmproj), se puede integrar en una estación de trabajo sin GPU de 16 GB o superior.
- Extracción de información multimodal en pipelines de CI/CD: el modelo puede invocarse por API local o como paso de validación de documentos con imagen y formar parte de un sistema automatizado de testes que verifique adjuntos o screenshots.
- Evaluación de cuantización en investigación: permite comparar el efecto de una cuantización agresiva (TCVQ-256) frente al teacher mediante KL y PPL con los conjuntos raw_64k y replies_64k, usando un repositorio hermano como referencia con QAT (9,41 GB, KL 0,019364).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La ficha sí incluye métricas de fidelidad respecto al modelo padre)

| Metrica | Valor | Referencia |
|---|---|---|
| KL raw_64k (Top-1) | 0,022121 (95,32 %) | teacher |
| PPL replies_64k | 9,026 | teacher: 8,628 (+4,6 %) |
| Tamaño en disco | 9,42 GB | 19,526 GB (upstream) / 52,777 GB (BF16) |

## Requisitos de hardware

- VRAM estimada con transformers: 12,57 GB con el modelo VLM completo (AutoModelForImageTextToText) y 11,94 GB en modo solo texto (AutoModelForCausalLM); recomendado GPU de 16 GB o superior.
- Con georefine-llamacpp/GGUF: 10,27 GiB (10 521 MiB) en texto con -ngl 99 -c 4096 y 11,27 GiB (11 541 MiB) con mmproj para multimodal; cabe en una GPU de 12 GB.
- Tiempo de carga en frío medido: 7,34 s en VLM y 6,14 s en texto (RTX PRO 6000).
- Opciones de despliegue: transformers con modeling_selenite_inkling2.py (carga mmap del .glcu), AutoModelForCausalLM para texto, georefine-llamacpp parserado con el repositorio GGUF (compatible con CUDA, Metal y C++), endpoints compatibles según tags de la ficha.
- vLLM, Ollama y TGI: no disponibles en la información proporcionada como rutas verificadas; los tags solo indican endpoints_compatible y modelopt.
- Latencia y throughput: no disponibles más allá del tiempo de carga en frío citado.

## Comparativa con modelos similares

| Repo | Tamaño | QAT | KL raw_64k (Top-1) | PPL replies_64k | Licencia |
|---|---|---|---|---|---|
| Selenite-Inkling-2-Mini-Lattice (9,41 GB) | 9,41 GB | 14,99M tokens | 0,019364 (95,67 %) | 7,222 | Apache 2.0 |
| Selenite-Inkling-2-Mini-Lattice-PTQ (este) | 9,42 GB | 0 | 0,022121 (95,32 %) | 9,026 | Apache 2.0 |
| Selenite-Inkling-2-Mini-Lattice-10.3GB | 10,30 GB | 14,99M tokens | 0,014509 (96,22 %) | 7,801 | Apache 2.0 |
| Selenite-Inkling-2-Mini-Lattice-10.3GB-PTQ | 10,32 GB | 0 | 0,015763 (96,03 %) | 8,965 | Apache 2.0 |
| Selenite-Inkling-2-Mini-Lattice-GGUF | 4 ficheros .gguf + mmproj | ambos | TCVQ256 bit-exact | mismos pesos | (ver repo) |

Frente a Inkling-2-Mini upstream (19,526 GB mixed-precision y 52,777 GB BF16), este checkpoint reduce el espacio en disco sin alterar los 422 tensores de visión ni los 3.072 expertos MoE.

## Limitaciones y advertencias

- Modelo únicamente en inglés; el resto de idiomas no están garantizados.
- La cuantización PTQ pura introduce una degradación medible: KL de 0,022121 (Top-1 95,32 %) y PPL replies_64k de 9,026 frente a 8,628 del teacher (+4,6 %); en tareas sensibles a precisión conviene validar antes de producción.
- Riesgo de alucinación en generación libre no cuantificado en la ficha; se recomienda usar decodificación greedy (do_sample=False) como en el ejemplo.
- Requiere transformers 5.28.0.dev0 o superior con soporte Inkling2Loop, trust_remote_code=True y jinja2>=3.1.6; versiones antiguas de jinja2 fallan en apply_chat_template.
- El contenedor .glcu requiere el script modeling_selenite_inkling2.py incluido en el repo; no es un checkpoint estándar, y la ruta VLM exige GPU de 16 GB o más en transformers.
- Licencia Apache 2.0: permite uso comercial, pero al ser derivado de Inkling-2-Mini conviene verificar los términos del modelo base antes de distribuirlo en producto.
- Datos de benchmarks estándar, capacidades de agentes y tool calling no están verificados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-PTQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Selenite-Inkling-2-Mini-Lattice (9,41 GB, con QAT): https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice
- Selenite-Inkling-2-Mini-Lattice-10.3GB: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-10.3GB
- Selenite-Inkling-2-Mini-Lattice-10.3GB-PTQ: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-10.3GB-PTQ
- Versión GGUF: https://huggingface.co/Tsotchke-Corporation/Selenite-Inkling-2-Mini-Lattice-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

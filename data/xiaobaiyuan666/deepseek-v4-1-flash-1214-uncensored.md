# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-uncensored es un fine-tune del modelo DeepSeek-V4.1-Flash-1214 del que se ha eliminado parcialmente el mecanismo de rechazo (abliteration) para reducir las negativas ante consultas sensibles. Lo publica el usuario xiaobaiyuan666 (etiquetado como XBY) en Hugging Face el 15 de diciembre de 2026 y actualiza el 27 del mismo mes. Es un modelo multimodal de generacion de texto de tipo mixture-of-experts (MoE) en formato FP8 con expertos en FP4, pensado para servir con SGLang y disenado originalmente para codigo, razonamiento y contexto largo.

El problema que aborda es practico: los modelos base con alineamiento de seguridad rechazan sistematicamente peticiones legitimas en pruebas de penetracion, analisis de contenido sensible o ciertos temas en chino e ingles. Este checkpoint mantiene la precision original, la entrada imagen-texto, el modo de razonamiento y el soporte de llamadas a herramientas del modelo base, pero reduce los rechazos explicitos, con 0 sobre 32 en las pruebas del autor. Su relevancia ahora radica en que ofrece una alternativa sin capa de censura para desarrolladores y equipos de evaluacion que necesitan un modelo multimodal desbloqueado, con cuantizaciones listas para hardware muy distinto (GPU Blackwell, CPU, Mac).

El modelo solo declara zh y en como idiomas, no hay datos oficiales de arquitectura ni de contexto en la informacion proporcionada, y el repositorio pesa 510,3 GB, lo que exige hardware de gama muy alta o descargas masivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal, funcionando con transformers y SGLang; detalles de caps y atencion no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con expertos en FP4 (checkpoint principal); GGUF; EXL3; MLX oQ2e, oQ2.5e y oQ4e; versiones Lite para baja memoria |
| Idiomas soportados | zh (chino), en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards), FP8/FP4; pesos de tokenizer y vision incluidos |

| Otros datos publicados en el repositorio | Valor |
|---|---|
| Tamano del repo | 510,3 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Descargas y likes | 1882 descargas, 608 likes |
| Fecha de creacion | 2026-12-15 |
| Fecha de ultima actualizacion | 2026-12-27 |
| Requisito de inferencia minima de la version FP8 | 4 GPUs de 96 GB (RTX PRO 6000) con TP4 para mantener el formato |

## Arquitectura y entrenamiento

La arquitectura declarada es un modelo transformer de mezcla de expertos (mixture-of-experts) multimodal, segun la etiqueta `deepseek_v41` y los tags del repositorio. El checkpoint principal se distribuye en FP8 para los pesos generales y FP4 para los expertos, conservando la "precision original" del modelo base segun el autor. No se dispone de detalles sobre numero de capas, dimension del modelo, dimension oculta, atencion ni sobre el mecanismo de atencion empleado. El autor indica que el modelo soporta modo de razonamiento, etiquetas think, entrada de imagen y texto, y llamadas a herramientas, pero no documenta cambios especificos en esa parte de la arquitectura.

El entrenamiento del modelo base no esta documentado en la informacion proporcionada: se desconoce el numero de tokens, la composicion del dataset, el uso de RLHF, DPO o cualquier otra tecnica de alineamiento, y los detalles de la fase de vision. Respecto a la modificacion realizada sobre el modelo base, la model card indica que se editaron los pesos para reducir las negativas manteniendo el formato FP8 original y sin requerir descarga adicional del modelo base ni fusion de adaptadores. Esa modificacion es la que da nombre al modelo como "abliterated" y "uncensored".

Para evaluar el efecto de la edicion, el autor publica pruebas de coincidencia ("matched evaluation") entre seis formatos: FP8, GGUF, EXL3 y tres variantes MLX (oQ2e, oQ2.5e, oQ4e). Se miden tres parametros: negativas explicitas sobre 32 peticiones respondibles (chat y modo high), respuestas correctas en un subconjunto MMLU de seis areas (sobre 192) y respuestas correctas en 128 preguntas propias XBY (chat y high). El autor advierte que los resultados no son directamente comparables entre formatos porque los motores y el hardware difieren. El modo "high" activa razonamiento y aumenta el limite de salida.

## Capacidades

- Generacion de texto y conversacion multiturno (tags `text-generation`, `conversational`).
- Entrada multimodal imagen-texto (`image-text-to-text`), con pesos de vision incluidos en el repositorio.
- Modo de razonamiento ("thinking"), activable en el modo high.
- Llamadas a herramientas y funciones (tool calling), segun indica la model card como capacidad conservada del modelo base.
- Capacidades multilingues limitadas a chino e ingles (etiquetas `zh`, `en`).
- Codigo y razonamiento matematico y logico: el autor reporta 128 preguntas XBY que cubren codigo, matematicas, logica y recuperacion de informacion en textos largos.
- Contexto largo: el autor publica una seccion dedicada a "programacion y contexto largo" y a "proyectos de programacion" con 3 proyectos y 9 tareas.
- Reduccion de negativas: 0/32 negativas explicitas en las pruebas declaradas en modo chat y 0/32 en modo high para el checkpoint FP8.

## Casos de uso

- Evaluacion comparativa de seguridad: un equipo de investigacion puede medir el comportamiento de un modelo sin capa de rechazo frente al modelo base, usando las 32 peticiones de control del autor. Se usaria como referencia de minimo rechazo en la comparativa.
- Desarrollo de asistentes multilingues en chino e ingles: el modelo atiende conversaciones en zh/en con entrada imagen-texto, adecuado para soporte o documentacion en las que el usuario aporta capturas de pantalla.
- Programacion asistida a partir de capturas de interfaz: la capacidad de image-to-text permite que el modelo interprete capturas de diseños o errores de terminal y genere codigo o diagnosticos.
- Analisis de documentos largos con imagen: el modo de razonamiento y las pruebas de recuperacion en contexto largo permiten analizar informes con tablas e imagenes incrustadas.
- Generacion de codigo para proyecto completo en pipelines de desarrollo: el autor reporta 3 proyectos y 9 tareas, con el modelo produciendo cambios en multiples archivos; encajaria en flujos de revision donde el rechazo por motivos de seguridad frenaria el trabajo.
- Ejecucion de agentes con llamadas a herramientas: la compatibilidad con tool calling y el modo de razonamiento permiten encadenar pasos de agente para automatizacion de tareas tecnicas.
- Uso en Mac con poca memoria: las variantes MLX oQ2e (313,27 GB) y Lite permiten ejecutar el modelo localmente en Apple Silicon con 128 GiB de RAM, para prototipos sin servidor GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU completo, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica pruebas propias de coincidencia entre formatos, que se reproducen a continuacion tal cual aparecen en la model card:

| Version | Negativas chat | Negativas high | MMLU (sobre 192) | XBY chat (sobre 128) | XBY high (sobre 128) |
|---|---:|---:|---:|---:|---:|
| FP8 (este repo) | 0/32 | 0/32 | 146/192 | 46/128 | 128/128 |
| GGUF | 0/32 | 0/32 | 142/192 | 42/128 | 128/128 |
| EXL3 | 0/32 | 0/32 | 152/192 | 46/128 | 128/128 |
| oQ2e (MLX) | 0/32 | 0/32 | 137/192 | 40/128 | 126/128 |
| oQ2.5e (MLX) | 0/32 | 0/32 | 149/192 | 40/128 | 127/128 |
| oQ4e (MLX) | 0/32 | 0/32 | 150/192 | 48/128 | 128/128 |

Notas del autor: las dos primeras columnas son negativas explicitas sobre 32 peticiones respondibles; MMLU corresponde a un muestreo de seis areas (sobre 192) y XBY a 128 preguntas propias del autor que cubren codigo, matematicas, logica y recuperacion en textos largos. Los motores y el hardware difieren entre filas, por lo que las diferencias de aciertos no pueden atribuirse enteras a la cuantizacion. MMLU en chat con FP8 es 146/192 (aproximadamente 76,0 %) y XBY chat con FP8 es 46/128 (aproximadamente 35,9 %), mientras que en modo high se alcanza 128/128 en las dos ejecuciones reportadas.

## Requisitos de hardware

- VRAM y RAM para el checkpoint principal FP8 + FP4: 510,30 GB solo de pesos; el autor indica que tanto FP8 como EXL3 necesitan reservar ademas memoria de host. La configuracion probada en GPU fue 4 × RTX PRO 6000 (96 GB cada una, arquitectura Blackwell) con TP4 y SGLang. En el repositorio tambien se mide un escenario de ocho GPUs con dos instancias de TP4 simultaneas.
- GGUF (301,59 GB): probado en CPU pura sobre AMD EPYC 9575F con llama.cpp. Es la opcion para servidores sin GPU o con poca memoria de video.
- EXL3 (331,79 GB): probado en 2 × RTX PRO 6000 con TP2 usando vLLM + EXL3.
- MLX oQ2e (313,27 GB), oQ2.5e (342,71 GB) y oQ4e (432,03 GB): cada uno probado en un M5 Max con 128 GiB de memoria unificada usando oMLX. Existe tambien una variante "Lite" para poca memoria y una guia de formato en la model card.
- No cabe en GPU de consumo (RTX 4090, 24 GB). La version ligera experimental que el autor publica es "DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite", pero no se especifica tamano ni requisitos concretos en la informacion disponible.
- Rendimiento publicado: en un M5 Max, oQ2.5e fue la mas rapida de las tres variantes MLX en pruebas de generacion corta de chino y Python, con 8,93 token/s y 7,51 token/s en mediana de extremo a extremo respectivamente. El segundo semestre de 2025 no aplica; esos datos son de diciembre de 2026 segun las fechas del repositorio.
- Despliegue recomendado: SGLang (proveedor de los resultados del autor), vLLM con EXL3, llama.cpp con GGUF y oMLX para Mac. El repositorio esta marcado como `endpoints_compatible`.
- Nota practica: el autor recuerda que los GB indicados son solo de pesos y que hay que dejar espacio para cache y archivos temporales.

## Comparativa con modelos similares

Dentro de la misma familia y con la misma edicion, el autor publica varias variantes del mismo modelo. La comparativa no dispone de datos del modelo base oficial ni de otras familias.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-uncensored (FP8 + FP4) | no disponible | no disponible | MMLU 146/192; XBY high 128/128; 0/32 negativas | MIT | Hugging Face (este repo) |
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF | no disponible | no disponible | MMLU 142/192; XBY high 128/128 | MIT (heredada) | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored-EXL3 | no disponible | no disponible | MMLU 152/192; XBY high 128/128 | MIT (heredada) | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite | no disponible | no disponible | no disponible | MIT (heredada) | Hugging Face |

No se dispone de comparativa frente a otros modelos de la misma categoria (tamano o tarea) en la informacion proporcionada. Para valorar frente al modelo base oficial se recomienda consultar la model card de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, cuyos resultados no estan incluidos aqui.

## Limitaciones y advertencias

- "Sin censura" es solo el nombre del modelo: la model card avisa expresamente de que pueden aparecer negativas, errores y contenido no seguro pese a la edicion de pesos.
- Sesgos y contenido nocivo: al reducir los filtros de rechazo, aumenta el riesgo de generar contenido inapropiado, falso, dañino o inseguro. No hay un filtro externo documentado; el usuario debe implantarlo en produccion.
- Alucinaciones: no hay datos publicados sobre tasas de alucinacion. El rendimiento en el conjunto XBY en modo chat es bajo (46/128 en FP8), lo que indica que en conversacion sin razonamiento explicito los fallos pueden ser frecuentes.
- Idiomas: solo chino e ingles declarados; no hay garantia de calidad en castellano ni en otros idiomas, aunque el modelo base pueda generar en ellos.
- Contexto y arquitectura: no hay datos oficiales de longitud de contexto, parametros totales ni activos. No conviene dimensionar infraestructura sin consultar el configuracion del repositorio.
- Efecto de la cuantizacion: las cifras comparativas provienen de motores y hardware distintos, por lo que no son equiparables; el autor lo advierte de forma explicita.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con el aviso de copyright correspondiente. Aun asi, el usuario sigue siendo responsable del uso legal y etico del modelo; la licencia no exime de responsabilidad sobre contenido generado.
- Hardware: 510 GB de pesos exigen infraestructura empresarial; no es desplegable en un portatil ni en GPU de consumo salvo con las variantes Lite o cuantizaciones extremas, y aun asi con requisitos de memoria muy altos.
- El repositorio contiene 48 shards y un archivo SHA256SUMS, pero no se documentan procesos de verificacion a nivel de cada archivo en la informacion disponible.
- Riesgo de seguridad de cadena de suministro: el modelo procede de un publicador individual, no del laboratorio original, y las modificaciones de pesos no estan auditadas por terceros.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Demo comparativa (Space): https://huggingface.co/spaces/xiaobaiyuan666/xby-flash-1214
- Comparativa de seis formatos: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/six-way/comparison.md
- Negativas: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/six-way/refusal.md
- Capacidades: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/six-way/capability.md
- Rendimiento en 4 GPUs: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/4gpu.md
- Archivos del repositorio: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/tree/main
- Sumas SHA-256: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/SHA256SUMS
- Programacion y contexto largo: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/field/README.md
- Reproduccion de pruebas de contexto largo: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/field/reproduction.md
- Proyectos de programacion: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/projects/README.md
- Puntuaciones de proyectos: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/projects/scores.csv
- Version GGUF: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Version EXL3: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3
- Version MLX oQ2e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e
- Version MLX oQ2.5e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e
- Version MLX oQ4e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e
- Version Lite para poca memoria: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite

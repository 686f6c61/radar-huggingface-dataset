# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e

## Resumen
DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e es una cuantizacion en formato MLX de un modelo multimodal de tipo mezcla de expertos (MoE) derivado de DeepSeek V4.1 Flash 1214, empaquetada por el usuario xiaobaiyuan666 para ejecutarse en Apple silicon con el runtime oMLX. El checkpoint incorpora los pesos de vision, el tokenizer, los pesos MTP (multi-token prediction) y el modulo Engram, con un total de 102.433.367.858 parametros en el modelo original y alrededor de 342,7 GB de pesos cuantizados.

La variante "Uncensored" reemplaza 54 proyecciones editadas del modelo base XBY Uncensored, repackadas en cuantizacion afina de 8 bits en grupos de 64 valores, manteniendo el resto de tensores, la configuracion y la asignacion de expertos de la cuantizacion comunitaria oQ2.5e. El modelo esta orientado a generacion image-text-to-text en chino e ingles y su licencia es MIT.

Su relevancia practica radica en que permite ejecutar en un Mac con 128 GiB de memoria unificada (M5 Max) un modelo MoE de 102.000 millones de parametros mediante descarga de expertos a SSD y un ratio de expertos residentes del 12,5%, alcanzando 9,92 tokens/s en decodificacion Metal, con un pico de asignacion de 37,79 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, deepseek_v41, con vision y modulo Engram; MTP incluido |
| Parametros totales | 102.433.367.858 |
| Parametros activos | No indicado por el autor; segun la configuracion de prueba, 48 de 384 expertos residentes por capa |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2.5e (cuantizacion MLX comunitaria) con 54 proyecciones repackadas en 8 bits afines, grupos de 64 valores |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors), repartidos en 27 shards; repo de 342,7 GB |

## Arquitectura y entrenamiento
El modelo es una variante cuantizada de DeepSeek V4.1 Flash 1214 (deepseek_v41), una arquitectura de mezcla de expertos de 102.433.367.858 parametros con capacidades multimodales (pipeline image-text-to-text) y un componente adicional denominado Engram que la propia model card requiere activar en tiempo de ejecucion. El mecanismo MTP (multi-token prediction) se incluye en el repositorio, aunque en las pruebas de rendimiento publicadas la decodificacion especulativa estaba desactivada.

No se dispone de informacion sobre el proceso de entrenamiento original: numero de tokens, composicion del dataset, uso de RLHF o DPO ni innovaciones de atencion. Lo que si se documenta es la construccion del checkpoint: se toman 54 proyecciones editadas del modelo XBY Uncensored y se repackean en 8 bits afines con grupos de 64 valores; el resto de tensores, tokenizer, configuracion, asignacion de expertos y redondeo se conservan de la cuantizacion mlx-community oQ2.5e-mtp. Los 27 shards editados se verificaron byte a byte contra el origen y contra las proyecciones repackeadas.

## Capacidades
- Generacion de texto y razonamiento en chino e ingles.
- Generacion de codigo (se valida con una prueba de generacion en Python).
- Capacidad matematica y aritmetica (prueba de aritmetica superada en el 5/5).
- Recuperacion de informacion del contexto (retrieval, 5/5 en las pruebas del autor).
- Soporte de parseo de herramientas (tool parsing, 5/5 en las pruebas del autor).
- Capacidades de vision mediante el pipeline image-text-to-text (vision validada en 5/5).
- Mecanismo MTP incluido en el repositorio (desactivado en las pruebas de rendimiento).
- Modulo Engram activable en oMLX.
- Variante "Uncensored": no implica ausencia de rechazos ni de contenido inseguro, segun el propio autor.

## Casos de uso
- Inferencia local en Apple silicon: el modelo esta empaquetado en formato MLX para uso en oMLX sobre Mac con 128 GiB, permitiendo ejecutar un MoE de 102.000 millones de parametros sin GPU dedicada mediante descarga de expertos a SSD.
- Asistente multimodal en escritorio: el pipeline image-text-to-text permite integrar descripcion de imagenes y preguntas sobre imagenes en aplicaciones locales de macOS con respuesta bilingue chino/ingles.
- Generacion de codigo en entorno local: las pruebas del autor muestran generacion en Python a 6,81 tokens/s en Metal, suficiente para autocompletado y scripts en flujos de trabajo personales.
- Experimentacion con agentes y tool calling: el modelo supera las pruebas de parseo de herramientas del autor (5/5), por lo que es util como base para prototipos de agentes locales con llamadas a funciones.
- Evaluacion de cuantizaciones extremas (oQ2.5e): este repo sirve como caso de estudio para investigar la degradacion de un MoE de 102.000 millones de parametros en cuantizacion de ~2,5 bits con repack de proyecciones a 8 bits.
- Investigacion sobre fine-tuning orientado a eliminar rechazos: la variante Uncensored documenta un procedimiento de edicion de 54 proyecciones y su verificacion byte a byte, util para reproducir tecnicas de edicion de pesos.
- Tareas de razonamiento y retrieval en datos propios: la combinacion de razonamiento aritmetico y recuperacion de contexto permite usarlo en analisis de documentos locales en chino o ingles, siempre que el contexto quepa en la ventana del modelo (no documentada).

## Benchmarks y rendimiento
El autor publica mediciones de rendimiento en un M5 Max de 128 GiB con oMLX 0.8.6rc2, Metal, descarga de Engram y MoE a SSD, 48 de 384 expertos residentes por capa y decodificacion especulativa desactivada. Las medianas corresponden a tres ejecuciones con prompts cortos de conteo y 64 tokens generados.

| Metrica | Valor medido |
|---|---|
| Decodificacion Metal (mediana de 3) | 9,92 tokens/s |
| Explicacion en chino (una ejecucion) | 7,32 tokens/s |
| Generacion en Python (una ejecucion) | 6,81 tokens/s |
| Tiempo hasta primer token en Metal (mediana) | 4254,61 ms |
| Extremo a extremo via HTTP en oMLX (mediana de 3) | 8,02 tokens/s |
| Prueba por HTTP: primer evento no vacio (mediana) | 2561,22 ms |
| Tiempo de carga | 6,96 s |
| Asignacion pico de MLX | 37,79 GiB |
| Pruebas funcionales (aritmetica, chino, retrieval, tool parsing, vision) | 5/5 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- Repositorio de pesos: 342,7 GB en disco, repartidos en 27 shards; se necesita espacio adicional para ficheros, cache y sistema.
- Memoria unificada: las pruebas se hicieron en un Mac con 128 GiB (M5 Max); el pico de asignacion de MLX fue de 37,79 GiB gracias a la descarga de expertos a SSD.
- GPU no Apple: no disponible, el formato MLX solo es ejecutable en Apple silicon.
- Cabe en GPU de consumo: no, el volumen de pesos (342,7 GB) excede la VRAM de cualquier GPU de consumo; en Apple silicon requiere 128 GiB de memoria unificada con offload de expertos a SSD.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior con soporte de DeepSeek V4.1, con Engram activado, descarga de expertos MoE a SSD al 12,5% residente y DSpark desactivado; vLLM, llama.cpp, Ollama y TGI no son aplicables al formato MLX.
- Latencia y throughput: medidos en el M5 Max de 128 GiB, con 9,92 tokens/s en Metal y 8,02 tokens/s por HTTP, con 4,25 s hasta el primer token en Metal y 6,96 s de carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e | 102.433.367.858 | no disponible | 9,92 tokens/s en M5 Max (128 GiB) | MIT | Hugging Face (0 descargas) |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp | no disponible (modelo base de cuantizacion) | no disponible | no disponible | no disponible | Hugging Face |
| xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos comparados son el origen o el modelo base del checkpoint; no se dispone de informacion publicada sobre alternativas externas de la misma categoria y las especificaciones de los modelos base no figuran en la informacion proporcionada.

## Limitaciones y advertencias
- El nombre "Uncensored" se refiere a la edicion de pesos, pero el autor advierte explicitamente de que las respuestas pueden contener rechazos, errores o contenido inseguro; las pruebas realizadas cubren funcionamiento basico y velocidad, no precision amplia ni tasas de rechazo.
- Riesgo de alucinacion no evaluado en la documentacion disponible; no hay benchmarks academicos publicados.
- La cuantizacion oQ2.5e es de muy baja precision (~2,5 bits) con redondeo de expertos, lo que puede degradar la calidad frente al modelo original; el impacto concreto no esta cuantificado.
- Solo soporta chino e ingles; no se declaran otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible.
- Requiere un entorno muy especifico: Apple silicon con 128 GiB, oMLX 0.8.6rc2 o superior, Engram activado, descarga de expertos a SSD y DSpark desactivado; fuera de ese entorno no hay via de despliegue.
- El rendimiento medido (entre 6,81 y 9,92 tokens/s) corresponde a una plataforma y configuracion concretas; no es extrapolable a otros Mac.
- En el momento de la ficha el repositorio registra 0 descargas y 0 likes, por lo que no hay validacion comunitaria independiente.
- La licencia MIT se aplica al paquete publicado, pero no se documentan las condiciones de licencia de los modelos base de los que deriva.

## Enlaces
- Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e
- Modelo completo XBY: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Arbol del modelo XBY Uncensored en la revision referenciada: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/tree/235ae66309a0371858760a95bf97a6f946a053df
- Cuantizacion base mlx-community: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp/tree/8e6d4366a0f4612bcccc081f8ee749c74b385de4
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checksums: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e/blob/main/SHA256SUMS
- Licencia MIT: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e/blob/main/LICENSE
- oMLX (repositorio): https://github.com/jundot/omlx
- Informe de rendimiento en Mac: benchmarks/M5-Max.md (dentro del repositorio del modelo)
- Resultados Metal: benchmarks/results.json (dentro del repositorio del modelo)
- Resultados HTTP: benchmarks/http-results.json (dentro del repositorio del modelo)

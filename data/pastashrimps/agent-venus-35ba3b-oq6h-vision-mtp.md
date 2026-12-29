# pastashrimps/Agent-Venus-35BA3B-oQ6h-Vision-MTP

## Resumen

Agent-Venus-35BA3B-oQ6h-Vision-MTP es una conversion cuantizada del modelo Agent-Venus-35BA3B de inclusionAI (Venus Team, Ant Group), publicada por el usuario pastashrimps para Apple silicon con oMLX. Se trata de un modelo vision-language de tipo mixture-of-experts con backbone Qwen4-35B-A3B: conserva las 40 capas del decoder, 256 expertos enrutados por capa, la capa draft nativa de multi-token prediction y el codificador de vision. La conversion aplica cuantizacion Trellis de 6 bits al grueso de las proyecciones de expertos, manteniendo en BF16 el encoder de vision y las puertas de enrutamiento.

Su relevancia es practica: permite ejecutar un modelo MoE de ~35B parametros totales (~3B activos) con vision, tool calling y decodificacion especulativa en equipos Apple silicon, reduciendo el almacenamiento en un 57,3 % respecto a los ficheros de pesos originales. No contiene entrenamiento adicional, fusion de modelos ni poda de expertos: solo cambia el layout de pesos y el empaquetado de tokenizer y processor.

El checkpoint ocupa 48,54 GB (45,21 GiB) en 10 ficheros safetensors, con una media de 6,834 bits por valor original, incluyendo una tabla PLE de 20,48 mil millones de valores (16,69 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con backbone Qwen4-35B-A3B, capa draft MTP y codificador de vision |
| Parametros totales | 35B (designacion del modelo base; no verificado en la conversion) |
| Parametros activos | ~3B por token (designacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 6 bits, afin 6 bits (grupo 32 y 64) y afin 8 bits (grupo 64 y 128); medio de 6,834 bits por valor; vision y routers en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 10 ficheros, 48,54 GB / 45,21 GiB |

## Arquitectura y entrenamiento

El modelo conserva la estructura del Agent-Venus-35BA3B original: 40 capas de decoder con 256 expertos enrutados por capa, expertos compartidos, un head MTP nativo para drafting especulativo (32 tensores logicos) y un encoder de vision. En esta conversion, las proyecciones de expertos enrutados se almacenan con 3 modulos en afin 6 bits (grupo 64), 21 en afin 8 bits (grupo 64) y 66 en Trellis 6 bits; los expertos compartidos usan 24 modulos en afin 8 bits (grupo 128) y 66 en Trellis 6 bits. La atencion y los embeddings se mantienen en afin 8 bits. Los 333 tensores de vision y las 41 puertas de enrutamiento permanecen en BF16.

El proceso de conversion paso el modelo BF16 fuente por 1.024 secuencias de 512 tokens, midio sensibilidad en las 40 capas y uso 122.880 posiciones de token adicionales para la codificacion Trellis y el refinado afin. La calibracion alcanzo 10.457 de 10.496 expertos enrutados; los 39 expertos no observados se mantienen en el modelo. No se realizo entrenamiento posterior, RLHF, DPO ni fusion; la cuantizacion es el unico cambio respecto al original.

## Capacidades

- Generacion de texto y comprension de imagen-texto (pipeline image-text-to-text).
- Razonamiento con esfuerzo configurable: el modo por defecto es `xhigh` y puede bajarse a `low` para respuestas mas breves.
- Tool calling y function calling, con guia de ordenacion de resultados de herramientas y media en el tokenizer.
- Uso en agentes y razonamiento multi-paso, orientado a flujos con herramientas.
- Multi-token prediction nativo (Lightning MTP) para decodificacion especulativa y mayor velocidad de generacion.
- Capacidades multilingues limitadas a ingles y chino.
- Vision: procesamiento de imagenes combinado con texto en un mismo turno conversacional.

## Casos de uso

- Agentes de automatizacion de escritorio o navegador en equipos Apple silicon: el modelo combina tool calling, razonamiento multi-paso y vision para interpretar capturas de pantalla y emitir llamadas a funciones; el MTP reduce la latencia en respuestas largas.
- Atencion al cliente multimodal: conversaciones multi-turno con imagenes adjuntas (tickets, capturas, documentos) en ingles o chino; una unica copia cargada puede servir a varios clientes concurrentes.
- Extraccion estructurada de informacion de documentos con imagen: convertir recibos o formularios en JSON mediante function calling, verificando los argumentos generados antes de actuar.
- Asistente de codigo con acceso a herramientas: el soporte de function calling permite integrarlo en entornos que ejecuten operaciones sobre repositorios, con respuesta en ingles o chino.
- Prototipado de pipelines de agentes en local sin GPU: sirve para validar prompts, plantillas de herramientas y ordenacion de resultados antes de mover el flujo a un despliegue en servidor.
- Analisis de imagenes con razonamiento previo: inspeccion de capturas o graficos y generacion de explicaciones paso a paso con el modo `xhigh`.
- Evaluacion comparativa de cuantizacion: como variante intermedia entre oQ4e y oQ8e, permite medir el impacto de 6 bits frente a 4 y 8 bits en tareas de tool use.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que esta version no incluye benchmark de tareas, medicion de throughput ni evaluacion de contexto largo.

## Requisitos de hardware

- VRAM/ memoria unificada: los pesos ocupan 45,21 GiB; es necesario reservar espacio adicional para buffers de inferencia, procesado de imagen y caches de contexto. La tabla PLE n-gram aporta 16,69 GiB del total de pesos.
- Plataforma: Apple silicon exclusivamente; la conversion se valido con oMLX 0.8.9 parcheado y MLX 0.32.5. No hay soporte documentado para GPU CUDA.
- Cabe en equipos Apple silicon con memoria unificada suficiente para superar los 45,21 GiB de pesos mas margen; no se especifica el minimo exacto de memoria del sistema.
- Despliegue: oMLX (buscando el modelo por su ID o colocando la carpeta en el directorio de modelos y seleccionando el motor VLM); los cargadores MLX genericos pueden carecer de los kernels Trellis.
- Multiples agentes: una copia cargada puede atender varios clientes, sumando memoria por cada contexto de conversacion.
- Latencia y throughput: no disponibles; la decodificacion especulativa con Lightning MTP esta pensada para acelerar la generacion, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Agent-Venus-35BA3B-oQ6h-Vision-MTP | ~35B totales, ~3B activos | no disponible | Apache 2.0 | Conversion MLX 6 bits; 45,21 GiB |
| Agent-Venus-35BA3B-oQ8e-Vision-MTP | ~35B totales, ~3B activos | no disponible | Apache 2.0 | Conversion MLX 8 bits; 14,52 GiB mas de pesos que oQ6h |
| Agent-Venus-35BA3B-oQ4e-Vision-MTP | ~35B totales, ~3B activos | no disponible | Apache 2.0 | Conversion MLX 4 bits; 12,41 GiB menos de pesos que oQ6h |
| inclusionAI/Agent-Venus-35BA3B | ~35B totales, ~3B activos | no disponible | Apache 2.0 | Modelo original en BF16 del que derivan las conversiones |

## Limitaciones y advertencias

- No hay benchmarks, mediciones de throughput ni evaluacion de contexto largo en esta version; el rendimiento real frente al modelo original no esta cuantificado.
- 39 expertos enrutados no fueron observados durante la calibracion y se conservan sin refinar; su comportamiento tras la cuantizacion no esta verificado.
- Riesgo de alucinacion en argumentos de herramientas: el autor recomienda revisar los argumentos generados antes de ejecutarlos.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Compatibilidad restringida: requiere una version de oMLX con soporte de `qwen4_moe` y `omlx_oqh.version = 2`; los cargadores MLX genericos pueden fallar por la ausencia de kernels Trellis.
- El tokenizer y la plantilla de chat provienen del paquete de compatibilidad del publicador; hay que mantener "Trust Remote Code" desactivado y revisar la guia de tokens de control y ordenacion de resultados de herramientas con media.
- Licencia Apache 2.0 heredada del modelo original, con el aviso de creditos a la Venus Team de Ant Group; la conversion no anade entrenamiento ni poda.
- El recuento de parametros de la ficha de Hugging Face figura sin verificar; no debe usarse para inferir el tamano de pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ6h-Vision-MTP
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Variante oQ8e: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ8e-Vision-MTP
- Variante oQ4e: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP
- Notas de conversion: ./CONVERSION.md (en el repositorio)
- Precision por modulo: ./details/precision.csv (en el repositorio)
- Cambios respecto al upstream: ./CHANGES.md (en el repositorio)
- Checksums: ./SHA256SUMS (en el repositorio)

# V3sr/Hy4.1-flash-chonk-GGUF

## Resumen

V3sr/Hy4.1-flash-chonk-GGUF es una cuantizacion GGUF del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario V3sr el 24 de diciembre de 2026. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidad image-text-to-text, orientado a tareas conversacionales y de vision-lenguaje. La cuantizacion esta disenada para ejecutarse con el runtime chonk.cpp v2.4.0 sobre una sola GPU, mediante una arquitectura de dos ficheros que separa el tronco denso del modelo de la tabla Engram.

El elemento diferencial de esta ficha es la estrategia de despliegue: todos los tensores no-MoE del tronco (1.256 tensores, 13,87 GiB, que incluyen MLA, indexador k-pool, iHC, expertos compartidos, proyecciones Engram, capa densa 0, embeddings y cabeza LM en F32) se mantienen en BF16/F32 nativos, mientras que la tabla Engram de 33,2 GiB en IQ4_NL se aisla en un segundo fichero que chonk.cpp puede mapear de forma perezosa fuera de la VRAM y de la RAM fijada. Esto permite ejecutar un modelo MoE de gran tamano en configuraciones de un solo acelerador con presupuesto de VRAM acotado.

La relevancia practica radica en que se ofrecen cuatro niveles de cuantizacion (IQ2_M, IQ3_XS, IQ4_XS y Q4_K_M) con tamanos totales que van de 94,3 GiB a 130,7 GiB, junto con un drafter DFly2.1 de 0,85B parametros para decodificacion especulativa y un proyector de vision mmproj opcional. El repositorio ocupa 382,9 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); tronco denso con MLA, indexador k-pool, iHC, expertos compartidos, capa densa 0 y tabla Engram |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion proporcionado (`-c 32768`); maximo oficial no disponible |
| Tipos de cuantizacion | IQ2_M, IQ3_XS, IQ4_XS, Q4_K_M (variantes del target); IQ4_NL para la tabla Engram; Q4_K_M, Q8_0 y BF16 para el drafter DFly2.1; Q8_0 y BF16 para el proyector de vision |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (otra licencia con nombre propio; enlace a LICENSE en el repositorio) |
| Formato de pesos | GGUF, dividido en dos ficheros (`00001-of-00002.gguf` y `00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash presenta una arquitectura MoE con componentes densos especificos: atencion de tipo MLA (multi-head latent attention), un indexador de k-pool, la innovacion denotada como iHC, expertos compartidos, proyecciones Engram, una capa densa en la posicion 0, embeddings y una cabeza de lenguaje en F32. La tabla Engram, de 33,2 GiB en cuantizacion IQ4_NL, actua como estructura de memoria adicional separada del tronco principal. Todos los tensores del tronco ajenos a los expertos MoE se conservan en precision BF16/F32.

La cuantizacion de V3sr aplica precisiones diferenciadas por componente: en IQ2_M se usa IQ2_S para las proyecciones gate/up y IQ3_XXS para down; en IQ3_XS se emplea IQ3_XXS para gate/up e IQ3_S para down, ademas de un ajuste denotado como Wiener `#35058`; en IQ4_XS se usa IQ4_XS para gate/up e IQ4_NL para down; y en Q4_K_M se usa Q4_K para gate/up y Q5_K para down. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni sobre el proceso de alineamiento. La model card del autor no menciona detalles del entrenamiento del modelo base.

El paquete incluye un drafter independiente DFly2.1 de 0,85B parametros con esquema de 60 KV, pensado para decodificacion especulativa con el tipo `--spec-type draft-dfly21`. Tambien se ofrece un proyector de vision (`mmproj`) en Q8_0 (0,73 GiB) y BF16 (0,97 GiB) para habilitar la entrada de imagenes.

## Capacidades

- Generacion de texto conversacional multirrol, con soporte de plantilla de chat (pipeline image-text-to-text).
- Comprension de imagenes combinadas con texto (vision-lenguaje) mediante el proyector mmproj opcional.
- Razonamiento multi-paso y agentes: la arquitectura MoE con expertos compartidos y capa densa sugiere uso en tareas de razonamiento, aunque no se detalla en la model card.
- Decodificacion especulativa mediante el drafter DFly2.1, orientada a reducir la latencia de generacion.
- Ejecucion con ventana de contexto de al menos 32.768 tokens (configuracion de ejemplo).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de cuantizacion mixta por componente para ajustar el equilibrio entre calidad y uso de memoria.

No se documentan explicitamente en la informacion disponible capacidades como tool calling, function calling, modo thinking ni soporte de audio. No se listan idiomas soportados.

## Casos de uso

- Despliegue de un modelo multimodal MoE en una sola GPU con VRAM limitada: la separacion de la tabla Engram en un segundo fichero y el mapeo perezoso permiten ejecutar el modelo con `--moe-cache-mib` ajustado al presupuesto de VRAM disponible (por ejemplo, 14.336 MiB en el ejemplo de la model card), idoneo para equipos con una A100 de 80 GB o similar.
- Analisis de documentos con imagenes: el soporte image-text-to-text con proyector mmproj permite procesar capturas, diagramas o paginas escaneadas junto a texto, usando el contexto de 32.768 tokens para documentos extensos.
- Atencion al cliente automatizada con imagenes adjuntas: un asistente conversacional multirrol que recibe capturas de pantalla o fotos del usuario y mantiene el hilo dentro de la ventana de contexto configurada.
- Generacion asistida por decodificacion especulativa: el uso del drafter DFly2.1-Q4_K_M (501 MiB) reduce la latencia en escenarios interactivos donde la respuesta debe ser rapida.
- Experimentacion e investigacion en cuantizacion: los cuatro niveles (IQ2_M a Q4_K_M) permiten comparar calidad de salida frente a reduccion de memoria en un mismo modelo, util para estudios de degradacion por cuantizacion.
- Inferencia local en estaciones de trabajo con mucha RAM y una GPU: el tronco BF16p y la tabla Engram en fichero aparte permiten ejecutar el modelo con asignacion de VRAM acotada, usando chonk.cpp v2.4.0 con `-ngl 99` y `-cmoe`.
- Servicio de vision-lenguaje mediante endpoints compatibles: los tags `endpoints_compatible` y `conversational` indican que el modelo puede exponerse a traves de una API compatible con llama-server para integrarlo en aplicaciones web o pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma precisa; la model card no indica una cifra de VRAM. El ejemplo de ejecucion usa `--moe-cache-mib 14336` (14.336 MiB) como presupuesto de cache MoE, lo que sugiere que ~14 GiB de VRAM pueden ser suficientes con la cuantizacion IQ2_M y mapeo perezoso de Engram. El tronco BF16p ocupa 13,87 GiB.
- Tamanos de los ficheros del target: IQ2_M total 94,3 GiB (61,1 + 33,2), IQ3_XS 102,2 GiB (69,0 + 33,2), IQ4_XS 122,0 GiB (88,8 + 33,2), Q4_K_M 130,7 GiB (97,5 + 33,2).
- Drafter DFly2.1: 0,49 GiB (Q4_K_M), 0,85 GiB (Q8_0) y 1,59 GiB (BF16).
- Proyector de vision mmproj: 0,73 GiB (Q8_0) o 0,97 GiB (BF16).
- GPU recomendadas: no disponible en la model card. Los tamanos de los ficheros (hasta 130,7 GiB) indican que el target no cabe completo en una GPU consumer; la ejecucion depende de chonk.cpp v2.4.0 con mapeo perezoso de Engram y cache MoE configurada.
- Capacidad en GPU consumer: no disponible; la suma de ficheros supera ampliamente la VRAM de tarjetas consumer (por ejemplo, RTX 4090 con 24 GB), aunque el presupuesto de cache MoE de ~14 GiB sugiere que una GPU con 16-24 GB podria ser suficiente para el tronco y la cache, quedando el resto mapeado en host.
- Opciones de despliegue: chonk.cpp v2.4.0 (recomendado y requerido segun la model card, con `llama-server`), mediante flags como `-md` para el drafter, `--spec-type draft-dfly21`, `-cmoe`, `-lm none`, `--moe-cache-mib` y `-ngl 99`. No se documentan otras opciones de despliegue.
- Latencia y throughput: no disponible; el uso de decodificacion especulativa con DFly2.1 se propone para mejorar la latencia, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V3sr/Hy4.1-flash-chonk-GGUF | no disponible | 32.768 (configuracion de ejemplo) | no disponible | tencent-hy-license | Hugging Face (0 descargas, 0 likes) |
| tencent/Hy4.1-flash (base) | no disponible | no disponible | no disponible | tencent-hy-license | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia `tencent-hy-license` es una licencia propia con restricciones que no se detallan en la model card; es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial.
- El repositorio no tiene descargas ni likes en el momento de la ficha (0 y 0 respectivamente), por lo que la cuantizacion no cuenta con validacion de la comunidad.
- El modelo esta contenido en dos ficheros GGUF por cuantizacion (y hasta 130,7 GiB en Q4_K_M), lo que exige espacio en disco y tiempo de descarga considerables; el repositorio completo ocupa 382,9 GB.
- La ejecucion requiere chonk.cpp v2.4.0 especificamente; no se garantiza compatibilidad con llama.cpp, Ollama o vLLM.
- La longitud de contexto maxima oficial no se documenta; el valor de 32.768 tokens proviene unicamente del ejemplo de ejecucion y podria no ser el limite del modelo.
- No se informa sobre idiomas soportados, sesgos, tasas de alucinacion ni evaluacion de calidad de la cuantizacion en IQ2_M, por lo que la precision en las cuantizaciones mas agresivas (IQ2_M, IQ3_XS) no esta verificada.
- El tag `moe` y los tag `dfly2` y `hy_v4_flash` indican caracteristicas estructurales, pero el recuento de parametros no esta verificado y no debe inferirse del tamano de los ficheros.
- Los identificadores de fichero y los checksums SHA-256 estan incluidos en la model card; cualquier descarga deberia verificarse contra ellos.
- La fecha de creacion (24 de diciembre de 2026) indica que se trata de una publicacion muy reciente, sin rodaje en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/V3sr/Hy4.1-flash-chonk-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- chonk.cpp (repositorio): https://github.com/V3sr/chonk.cpp
- chonk.cpp v2.4.0 (releases): https://github.com/V3sr/chonk.cpp/releases
- Discusiones: https://github.com/V3sr/chonk.cpp/discussions/18
- Coleccion de packs verificados: https://huggingface.co/collections/V3sr/chonkcpp-verified-single-gpu-moe-packs-6b2c3c4862fe30a887bae8be
- Contacto: andy@v3sr.ca

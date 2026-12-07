# WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3

## Resumen

Qwen3.8-Flash-Next es un modelo de mezcla de expertos (MoE) de 125.000 millones de parametros desarrollado por el equipo Qwen (Alibaba). Segun la model card, consta de 48 capas con 512 expertos enrutados por capa, de los cuales 10 se activan por token, lo que resulta en aproximadamente 6.000 millones de parametros activos. Esta ficha concreta es un artefacto de cuantizacion publicado por WaveCut, no el modelo original: se trata de una conversion del GGUF `UD-IQ2_XS` de Unsloth al formato propietario `.ninfer` del motor NInfer v3.

El artefacto empaqueta en un unico fichero de 50.926.685.952 bytes (47,43 GiB) el modelo de texto cuantizado en precision mixta, la torre de vision en BF16 (0,9 GB), el bloque MTP en Q8_0 (2,8 GB) y el drafter DFlash2 de incoai en Q4_0 (339 MB). Esta pensado para ejecutarse en una unica GPU consumer de gama alta, en concreto una RTX 5090 segun las etiquetas del repositorio, mediante el motor NInfer-all.

La relevancia de esta publicacion es doble: por un lado demuestra que un MoE de 125B puede comprimirse hasta unos 47 GiB manteniendo tipos de cuantizacion por tensor (IQ2_S, IQ2_XXS, IQ4_NL, Q2_0, Q5_0, Q6_K, Q8_0), y por otro introduce decodificacion especulativa integrada mediante el drafter DFlash2 y el bloque MTP, ademas de una tabla n-gram externa para decodificacion asistida. Es un artefacto de nicho, ligado a un motor concreto, y no un modelo de proposito general listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido: 48 capas, 512 expertos enrutados, 10 activos por token; combinacion de 12 capas de atencion dispersa (QSA) y 36 capas Gated DeltaNet |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | Aproximadamente 6.000 millones (6B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta por tensor: IQ2_S, IQ2_XXS, IQ4_NL, Q2_0, Q5_0, Q6_K, Q8_0, IQ4_XS; BF16/FP32 en normas y controles; torre de vision en BF16; MTP en Q8_0; drafter DFlash2 en Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.ninfer` (formato propietario del motor NInfer); derivado de GGUF de Unsloth |
| Tamano del repositorio | 50,9 GB |
| Tamano del fichero principal | 50.926.685.952 bytes (47,43 GiB) |
| Motor de inferencia | NInfer-all (rama `master` de iamwavecut/ninfer-all), release 2026-11-09.2 o posterior |
| Modelo base | unsloth/Qwen3.8-Flash-Next-GGUF, revision `084c631a` |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card combina dos mecanismos de atencion en una pila de 48 capas: 12 capas de atencion dispersa QSA con proyecciones Q6_K y un indexador en BF16, y 36 capas Gated DeltaNet (GDN) con query, key, value y output en Q8_0 y compuerta `z` en Q6_K. El bloque de expertos enrutados tiene 512 expertos por capa, con 10 activos por token, organizados en formato expert-major de modo que cada experto ocupa un rango contiguo de bytes. Las proyecciones de hiper-conexion se almacenan en Q8_0, con las matrices de inyeccion re-cuantizadas desde BF16. El router se mantiene en BF16.

El artefacto incluye ademas componentes auxiliares de inferencia: un bloque MTP (multi-token prediction) de 2,8 GB en Q8_0, el drafter DFlash2 de incoai en Q4_0 (339 MB) para decodificacion especulativa, una torre de vision en BF16 con las configuraciones de preprocesado de imagen y video del checkpoint, y una tabla n-gram para decodificacion asistida que no se incluye en el fichero sino que se referencia por hash SHA-256 (`dd55c289…6cc3`) y se publica por separado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.8-Flash-Next.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de vision en BF16 con preprocesadores de imagen y video permite entrada multimodal.
- Decodificacion especulativa mediante el drafter DFlash2 y el bloque MTP, que acelera la generacion de tokens.
- Decodificacion asistida por tabla n-gram externa (referenciada por hash, no embebida).
- Salida estructurada (structured output) segun las capacidades declaradas del motor NInfer-all.
- Reutilizacion de prefijo de prompt (prompt-prefix reuse) para conversaciones multi-turno.
- Hasta ocho peticiones concurrentes segun el motor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en una unica RTX 5090: el artefacto de 47,43 GiB esta disenado para caber en la memoria de una GPU consumer de gama alta, lo que permite ejecutar un MoE de 125B en hardware de escritorio sin cluster.
- Prototipado de asistentes multimodales: la inclusion de la torre de vision en BF16 permite procesar imagenes y video junto con texto en un unico fichero, util para demos de captioning o respuesta visual a preguntas.
- Investigacion sobre cuantizacion extrema: la asignacion de tipos por tensor (IQ2_S en gate/up de 40 capas, IQ2_XXS en 8, IQ4_NL/Q2_0/Q5_0 en down) sirve como caso de estudio para medir el impacto de la precision mixta en calidad y velocidad.
- Evaluacion de decodificacion especulativa: el drafter DFlash2 y el bloque MTP permiten comparar el throughput con y sin especulacion en el motor NInfer-all.
- Servicio de inferencia de baja concurrencia: con hasta ocho peticiones concurrentes y reutilizacion de prefijo, es adecuado para entornos de equipo pequeno o uso personal con prompts repetidos.
- Benchmarking de motores alternativos: al derivar de un GGUF de Unsloth, permite contrastar el rendimiento de NInfer-all frente a llama.cpp u otros motores sobre los mismos pesos de origen.
- Generacion con salida estructurada: para pipelines que requieren JSON u otros formatos validos, el motor declara soporte de structured output.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ocupa 47,43 GiB, por lo que se necesita una GPU con al menos 48 GB de memoria para cargarlo completo; la etiqueta `rtx-5090` sugiere que el autor lo ejecuta en una RTX 5090 (32 GB de VRAM), lo que implicaria offload parcial a memoria de host o un uso de memoria no detallado en la informacion disponible.
- GPU recomendadas: RTX 5090 segun las etiquetas del repositorio; GPUs de 48 GB o mas (A6000, L40S, A100 80GB, H100) como opcion holgada si el motor lo permite.
- Cabe en GPU consumer: si, segun la etiqueta `rtx-5090`, aunque el desajuste entre el tamano del fichero y la VRAM de la tarjeta no queda aclarado en la model card.
- Opciones de despliegue: exclusivamente el motor NInfer-all (rama `master` de iamwavecut/ninfer-all), release 2026-11-09.2 o posterior. Las builds estandar de NInfer rechazan este fichero. No es compatible con llama.cpp, vLLM, Ollama ni TGI en el formato `.ninfer`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este artefacto (WaveCut, NInfer v3) | 125B | ~6B | No disponible | `.ninfer` | qwen-community-license-1.0 | Hugging Face, motor NInfer-all |
| unsloth/Qwen3.8-Flash-Next-GGUF (base) | 125B | ~6B | No disponible | GGUF | qwen-community-license-1.0 | Hugging Face, llama.cpp y derivados |
| Qwen/Qwen3.8-Flash-Next (original) | 125B | ~6B | No disponible | safetensors (presumible) | qwen-community-license-1.0 | Hugging Face |

La comparativa se limita al mismo modelo en distintos formatos, ya que la informacion proporcionada no incluye datos de rendimiento ni referencias a modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Artefacto de nicho: solo funciona con el motor NInfer-all y su release 2026-11-09.2 o posterior; las builds estandar de NInfer lo rechazan.
- Dependencia de un componente externo: la tabla n-gram no esta incluida en el fichero y debe obtenerse del repositorio separado WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3, verificando el hash SHA-256.
- Cuantizacion extrema: el uso de IQ2_S e IQ2_XXS en las proyecciones gate/up de la mayoria de capas implica una perdida de calidad no cuantificada en la informacion disponible.
- Licencia: qwen-community-license-1.0 impone condiciones especificas para uso comercial; es necesario revisar el fichero LICENSE incluido en el repositorio antes de desplegar en produccion.
- Idiomas soportados no documentados en esta ficha.
- Longitud de contexto no documentada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; aplicable el riesgo general de los modelos de lenguaje.
- El repositorio tiene 415 descargas y 1 like, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.
- La model card incluye una seccion de patrocinio y un aviso del autor sobre el coste de las GPU; no afecta tecnicamente al modelo pero conviene tenerlo en cuenta sobre la sostenibilidad del proyecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3
- Modelo base GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor NInfer: https://github.com/Neroued/ninfer
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release 2026-11-09.2: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-11-09.2
- Commit del conversor: https://github.com/iamwavecut/ninfer-all/commit/2531b663a
- Commit de lectura de tablas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Tabla n-gram FP8 alternativa: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 en GGUF Q4_0: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Contacto del autor: https://selit.ski/#contact

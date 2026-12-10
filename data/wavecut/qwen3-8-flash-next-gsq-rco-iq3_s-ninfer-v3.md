# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

Qwen3.8-Flash-Next es un modelo de mezcla de expertos (MoE) de 125.000 millones de parametros desarrollado por Alibaba Qwen, con aproximadamente 6.000 millones de parametros activos por token. La arquitectura combina 48 capas con 512 expertos enrutados cada una (10 activos por token) junto con una mezcla de capas Gated DeltaNet y de atencion dispersa (QSA), lo que lo situa en la estirpe de modelos hibridos que buscan reducir el coste de inferencia manteniendo una capacidad de contexto amplia. Este repositorio concreto no es el modelo original, sino un artefacto de inferencia empaquetado para el motor NInfer en su version v3.

El artefacto lo publica el usuario WaveCut a partir de la cuantizacion GGUF de ISTA-DASLab (Qwen3.8-Flash-Next-GSQ-RCO-GGUF), aplicando un esquema de precision mixta de aproximadamente 3,50 bits por peso sobre los pesos del transformer. El fichero resultante ocupa 54,24 GiB y conserva los bloques ggml originales tensor a tensor, reempaquetados en un unico contenedor `.ninfer` que integra tambien la torre de vision en BF16, el bloque MTP y un drafter DFlash2 para decodificacion especulativa.

Su relevancia practica es doble: por un lado permite ejecutar un MoE de 125B con unos 6B activos en GPUs de consumo alto (RTX 3090, RTX 5090, RTX Pro 6000), y por otro demuestra un formato de despliegue alternativo a llama.cpp que incorpora decodificacion especulativa y soporte multimodal en el mismo fichero. La licencia es la Qwen Community License 1.0, con las restricciones comerciales habituales de esa familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 48 capas, 512 expertos enrutados por capa (10 activos), con 36 capas Gated DeltaNet y 12 capas de atencion dispersa (QSA) |
| Parametros totales | 125.000 millones |
| Parametros activos | aproximadamente 6.000 millones por token |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Precision mixta de aproximadamente 3,50 bits por peso: IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q2_0, Q4_K, Q5_K, Q6_K y Q8_0 segun tensor; router en BF16; torre de vision en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | `.ninfer` (contenedor propio del motor NInfer v3); artefacto derivado de GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO). Lo que si describe el artefacto es la estructura del modelo: 48 capas con 512 expertos enrutados cada una, de los cuales 10 se activan por token, mas expertos compartidos. Las capas se reparten entre 36 capas Gated DeltaNet (mecanismo de estado lineal) y 12 capas de atencion dispersa QSA, una combinacion hibrida que reduce el coste cuadratico de la atencion clasica en contextos largos.

El empaquetado aplica decisiones de cuantizacion por proyeccion: las compuertas y proyecciones up de los expertos usan IQ2_S en 20 capas, IQ3_XXS en 17, IQ3_S en 10 e IQ4_XS en una; las proyecciones down usan IQ4_NL en 39 capas y Q2_0 en 9. Los expertos se almacenan en orden expert-major, de modo que cada experto ocupa un rango contiguo de bytes, lo que facilita la carga selectiva. Las proyecciones de hiper-conexion se re-cuantizan de BF16 a Q8_0, y los controles GDN, normas, convoluciones, `A_log` y `dt_bias` se restauran en BF16/FP32 siguiendo las convenciones del exportador de llama.cpp. El artefacto incorpora ademas un bloque MTP (multi-token prediction) y un drafter DFlash2 de cinco capas con ventana deslizante y ancho 2.560, en cuantizacion Q4_0 (339 MB), que genera borradores a partir de los estados ocultos del propio modelo para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de pensamiento segun la plantilla de chat de Qwen3.8-Flash-Next.
- Comprension de imagen y video: la torre de vision (27 bloques, ancho 1.152, fusion de parches 2x2 sobre las 2.560 dimensiones del modelo de texto) procesa entradas image-text-to-text con los preprocesadores de imagen y video del checkpoint.
- Generacion de codigo y matematicas, coherente con la familia Qwen.
- Decodificacion especulativa integrada mediante el drafter DFlash2, activada por defecto cuando los expertos residen en host.
- Reutilizacion de prefijo de prompt y hasta ocho peticiones concurrentes en el motor NInfer.
- Salida estructurada (structured output) a traves del motor.
- Tabla de n-gramas externa para el componente de recuperacion n-gram, referenciada por hash SHA-256.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de 125B en estacion de trabajo: con 54,24 GiB de pesos y unos 6B parametros activos, el artefacto esta pensado para RTX 3090, RTX 5090 y RTX Pro 6000, permitiendo servir un modelo de gran capacidad sin clúster multi-GPU.
- Analisis de documentos con imagenes: la torre de vision en BF16 permite extraer informacion de capturas, diagramas y tablas escaneadas dentro del mismo pipeline de texto, sin un servicio OCR separado.
- Procesamiento de video con descripcion y resumen: los preprocesadores de video del checkpoint habilitan tareas de captioning y respuesta a preguntas sobre clips.
- Generacion de codigo asistida en local: el modelo puede integrarse en un IDE o en un pipeline de CI/CD para revision de parches y generacion de tests, manteniendo los datos dentro de la infraestructura propia.
- Razonamiento de varios pasos con salida estructurada: el soporte de structured output del motor NInfer permite forzar esquemas JSON en tareas de extraccion y clasificacion.
- Servicio concurrente de baja latencia: con reutilizacion de prefijo de prompt y hasta ocho peticiones simultaneas, es adecuado para un endpoint interno de asistencia tecnica donde muchas consultas comparten un system prompt largo.
- Investigacion sobre decodificacion especulativa: el artefacto incluye el drafter DFlash2 y permite comparar con y sin `--spec`, util para medir ganancias de throughput en MoE dispersos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 54,24 GiB solo para los pesos del modelo, mas la torre de vision (0,9 GB), el drafter DFlash2 (339 MB) y el estado de inferencia; en la practica se necesita una GPU con 64 GB o mas, o reparto entre varias.
- GPUs objetivo segun los tags del repositorio: RTX 3090, RTX 5090 y RTX Pro 6000.
- No cabe en GPUs de consumo de 24 GB en esta cuantizacion; requeriria cuantizaciones mas agresivas no publicadas en este artefacto.
- Motor de despliegue: exclusivamente NInfer, rama `master` de `iamwavecut/ninfer-all` desde el commit `5395ec30b`. Las builds estandar de NInfer rechazan estos ficheros.
- Componente n-gram: requiere descargar por separado la tabla `WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3` (o cualquier tabla con las mismas constantes hash y geometria, como la tabla FP8 de Edge0).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (este artefacto) | 125B | ~6B | no disponible | qwen-community-license-1.0 | `.ninfer` (NInfer v3) |
| Qwen3.8-Flash-Next GSQ-RCO (GGUF original de ISTA-DASLab) | 125B | ~6B | no disponible | qwen-community-license-1.0 | GGUF multi-shard |
| Qwen3.8-Flash-Next (modelo base Qwen) | 125B | ~6B | no disponible | qwen-community-license-1.0 | safetensors |

La comparacion con alternativas de otros desarrolladores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto solo funciona con NInfer `master` desde el commit `5395ec30b`; no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- El fichero no incluye la tabla de n-gramas; sin descargarla aparte, el componente n-gram no operara.
- La cuantizacion a aproximadamente 3,50 bits por peso degrada la fidelidad respecto al modelo en BF16, especialmente en tareas de razonamiento fino y matematicas.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de produccion.
- La licencia Qwen Community License 1.0 impone condiciones al uso comercial; es necesario revisar el fichero `LICENSE` incluido en el repositorio.
- El autor del empaquetado solicita patrocinio para costear las GPUs de desarrollo; el mantenimiento del artefacto depende de un particular, no de una organizacion.
- El repositorio ocupa 397,7 GB, aunque el fichero de pesos principal son 54,24 GiB; conviene planificar el espacio en disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Tabla n-gram FP8 de Edge0: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Drafter DFlash2 (incoai): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 en GGUF Q4_0: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Motor NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit minimo requerido: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Commit de soporte de tablas alternativas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Paper referenciado (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Contacto del autor: https://selit.ski/#contact

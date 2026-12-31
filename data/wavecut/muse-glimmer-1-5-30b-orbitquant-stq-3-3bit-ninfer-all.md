# WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-3.3bit-NInfer-all

## Resumen

Muse-Glimmer-1.5-30B-OrbitQuant-STQ-3.3bit-NInfer-all es una cuantizacion mixta de 3,3 bits por peso del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario WaveCut el 27 de diciembre de 2026. Empaqueta en un unico archivo `.ninfer` de 13,50 GiB (14,5 GB en el repositorio) el modelo de texto, la torre de vision y el modelo borrador DFlash2 utilizado para decodificacion especulativa. El modelo acepta texto, imagenes y video como entrada y genera texto.

La relevancia de esta ficha reside en que consigue comprimir un modelo de 30 mil millones de parametros hasta los 11,7 GB de pesos de texto con una divergencia KL de 0,035 frente a los pesos BF16 originales, lo que permite ejecutar el modelo con 131.072 tokens de contexto y vision activada en una GPU de 16 GB usando el runtime propietario NInfer-all con `--embedding-residency host`. Es, por tanto, un artefacto de interes para quien necesite un VLM de 30B en hardware de consumo, pero queda atado a un runtime especifico y a una licencia y ecosistema determinados.

La cuantizacion se ha realizado desde los pesos BF16 originales de Meta, no desde otra cuantizacion previa, empleando el formato de pesos de trellis STQ del proyecto sushi y el cuantizador OrbitQuant del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de texto e imagen; el artefacto no detalla la arquitectura interna) |
| Parametros totales | 30B (segun el nombre del modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (medido en RTX 4090 con `--embedding-residency host`); la documentacion de ejemplo usa `--max-context 65536` |
| Tipos de cuantizacion | STQ (trellis-coded weight format) con 3,3 bits por peso en promedio, precision mixta; texto, torre de vision y borrador DFlash2 comprimidos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all; un archivo unico de 13,50 GiB) |

## Arquitectura y entrenamiento

El artefacto deriva del modelo base `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal de 30B parametros con pipeline `image-text-to-text`. El modelo es capaz de leer texto, imagenes y video. La cuantizacion aplica precision mixta: el modelo de texto promedia 3,3 bits por peso, mientras que la torre de vision y el modelo borrador DFlash2 tambien se incluyen comprimidos en el mismo archivo. El autor indica que los tres componentes se generaron a partir de los pesos BF16 originales de Meta, no desde otra cuantizacion.

La tecnologia de compresion combina dos elementos: STQ, el formato de pesos con codificacion trellis del proyecto sushi, y OrbitQuant, el cuantizador del propio autor. La evaluacion presentada en la model card compara la divergencia KL frente al modelo original (0 = sin cambios): esta version obtiene 0,035, frente a 0,026 de Unsloth UD-Q3_K_XL (2,4 GB mas grande) y 0,029 de la cuantizacion de 4 bits de Meta (4,7 GB mas grande). El autor afirma haber comparado con nueve versiones de terceros y que ninguna de las que son mas pequenas es tambien mas cercana al original. No se detallan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto condicionada por imagen y video (pipeline `image-text-to-text`).
- Razonamiento con control de esfuerzo mediante el parametro `reasoning_effort` en la API de chat (por ejemplo, `"low"`).
- Decodificacion especulativa acelerada con el modelo borrador DFlash2 embebido en el archivo.
- Ejecucion con 131.072 tokens de contexto con vision y borradores activos sobre una GPU de 16 GB.
- Servidor HTTP compatible con el endpoint `/v1/chat/completions` de la API de OpenAI.
- Soporte de tool calling, agentes o capacidades multilingues: no documentado en la informacion disponible.
- Vision y audio: vision confirmada; audio no disponible.

## Casos de uso

- **Asistente visual en estacion de trabajo de 16 GB**: el modelo puede ejecutarse en una RTX con 16 GB con `--embedding-residency host` para mantener la tabla de embeddings en memoria de host; adecuado para analizar imagenes y documentos largos con 131.072 tokens de contexto.
- **Analisis de video local**: la torre de vision y el borrador caben en un archivo de 13,5 GiB, lo que permite desplegar un VLM de 30B en un contenedor Docker en una unica GPU sin fragmentar la descarga ni la carga.
- **Servidor de inferencia OpenAI-compatible**: el binario `ninfer-serve` expone `/v1/chat/completions`, de modo que se puede sustituir un endpoint remoto por uno local sin reescribir el cliente.
- **Prototipado con presupuesto de VRAM limitado**: el autor incluye una version de 4 bits separada para tarjetas de 24 GB cuando se necesita un tercio del error de la version de 3,3 bits; esta version de 3,3 bits sirve cuando 16 GB es el limite duro.
- **Evaluacion comparativa de cuantizaciones**: el artefacto esta construido desde los pesos BF16 originales y publica metricas KL, lo cual lo hace util para experimentos de destilacion por cuantizacion y estudios de fidelidad.
- **Interfaz web de demostracion**: al arrancar el servidor, `http://127.0.0.1:8080/` sirve una interfaz de chat util para validacion manual rapida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta una metrica de fidelidad de la cuantizacion:

| Modelo | Tamano de pesos de texto | Divergencia KL frente a BF16 |
|---|---|---|
| Este modelo (STQ 3,3 bits) | 11,7 GB | 0,035 |
| Unsloth UD-Q3_K_XL | +2,4 GB respecto a este | 0,026 |
| Cuantizacion de 4 bits de Meta | +4,7 GB respecto a este | 0,029 |
| Version OrbitQuant STQ 4 bits de WaveCut | +2,6 GB respecto a este | aprox. un tercio del error (dato del autor) |

## Requisitos de hardware

- **VRAM estimada**: 13,50 GiB para el archivo `.ninfer` completo; el autor indica que 131.072 tokens de contexto con imagenes y borradores caben en 16 GB bajo Linux con `--embedding-residency host` (medido en RTX 4090 con el resto de la memoria ocupada).
- **GPU recomendadas**: RTX 4090 (16 GB, caso medido por el autor); el autor recomienda una tarjeta de 24 GB para la version de 4 bits. No hay datos para A100 ni H100.
- **Consumer GPU**: si, en tarjetas de 16 GB o mas (RTX 4090 y equivalentes). Para Pascal y Volta existe una variante Docker con `cuda12.9`.
- **Despliegue**: obligatorio NInfer-all 2026-12-27.18 o posterior (`ninfer-serve` en Linux, `ninfer-serve.exe` en Windows), o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo | 30B | 131.072 | Apache 2.0 | Hugging Face, solo NInfer-all | 3,3 bits, KL 0,035, texto de 11,7 GB |
| Muse-Glimmer-1.5-30B (Meta, 4 bits) | 30B | no disponible | Apache 2.0 | Hugging Face | KL 0,029, 4,7 GB mas |
| Unsloth UD-Q3_K_XL del mismo base | 30B | no disponible | Apache 2.0 (heredada) | Hugging Face | KL 0,026, 2,4 GB mas |
| WaveCut OrbitQuant STQ 4 bits | 30B | no disponible | Apache 2.0 | Hugging Face | +2,6 GB, un tercio del error segun autor |

## Limitaciones y advertencias

- El artefacto solo funciona con NInfer-all, runtime desarrollado por el propio autor; no se documenta tarjeta OpenWebUI ni soporte en vLLM, llama.cpp, Ollama o TGI. Existe un riesgo de dependencia de proveedor y de mantenimiento comunitario limitado.
- La model card incluye una peticion expresa de financiacion para sufragar alquileres de GPUs, lo que sugiere un proyecto con recursos limitados para mantenimiento continuado.
- Con 3,3 bits por peso y KL 0,035 hay degradacion medible frente a BF16; el autor reconoce que la version de 4 bits reduce el error a un tercio a cambio de 2,6 GB.
- El modelo base no documenta idiomas soportados en la ficha, por lo que no se puede garantizar cobertura del castellano.
- No hay datos sobre sesgos, tasas de alucinacion, rendimiento en tool calling ni evaluacion de seguridad.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero no se detallan las condiciones del modelo base mas alla de lo indicado en Hugging Face.
- El repositorio tiene 490 descargas y 1 like en el momento de la consulta: comunidad pequena, poca validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-3.3bit-NInfer-all
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version de 4 bits del mismo autor: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-4bit-NInfer-all
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release concreta 2026-12-27.18: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-27.18
- Guia de Muse Glimmer en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html#orbitquant-stq
- Cuantizador OrbitQuant: https://github.com/iamwavecut/OrbitQuant
- Proyecto sushi (formato STQ): https://github.com/beamivalice/sushi
- Archivo de pesos: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-3.3bit-NInfer-all/blob/main/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-3.3bit-ninferall-v4.ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (y cuda12.9 para Pascal y Volta)

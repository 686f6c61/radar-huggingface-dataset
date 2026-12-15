# SynnJJ/DeepSeek-V4.1-Flash-1214-EXL3-3.2bpw-M5Ultra

## Resumen
SynnJJ/DeepSeek-V4.1-Flash-1214-EXL3-3.2bpw-M5Ultra es una cuantizacion calibrada en formato EXL3 (codigo `mul1`) del modelo multimodal `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario SynnJJ. Su proposito es reducir el peso del modelo a 219,9 GiB en RAM (236,1 GB en el repositorio) para que quepa integro en Macs Apple Silicon de 256 GB de memoria unificada, como un Mac Studio con M5 Ultra, ejecutando la pila TensorFold v1.4.2 o superior con Metal.

La cuantizacion aplica precision mixta: 4,0 bpw EXL3 en las capas MoE de entrada y salida (0, 1, 38 y 39), 3,5 bpw en capas frontera e indexer, 3,0 bpw en las 28 capas MoE centrales restantes y 8,0 bpw en todas las proyecciones densas (atencion, expertos compartidos, indexer, compresor y `engram.wkv`), con un promedio efectivo de decodificador de 3,2598 bpw. El checkpoint omite deliberadamente las tablas `engram.embed` en bruto (203 GB) para dejar espacio a la cache KV de 256K a 1M tokens dentro de los 256 GiB, y mantiene sin perdida el tower de vision (BF16/F32), los embeddings de tokens (BF16) y el drafter especulativo DSpark de 3 capas (FP8/MXFP4 nativo).

Es relevante ahora porque demuestra una via practica para ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo de gama alta con memoria unificada, combinando cuantizacion EXL3, decodificacion especulativa nativa y tablas Engram transmitidas desde SSD NVMe, algo poco comun en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (etiqueta `deepseek_v41`), con atencion MLA, capas Engram y drafter especulativo DSpark de 3 capas |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens (256K) con ~0,67 GiB de cache KV MLA; soporta hasta 1M (~2,67 GiB de cache KV) |
| Tipos de cuantizacion | EXL3 `mul1` en precision mixta (3,0 / 3,5 / 4,0 / 8,0 bpw); BF16 en embeddings y vision; FP8/MXFP4 nativo en DSpark; FP8 sin perdida en tablas Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3), con manifiesto `engram-manifest.json` y `engram-token-map.bin` para las tablas Engram empaquetadas |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE multimodal de DeepSeek con atencion MLA (Multi-head Latent Attention), capas Engram en las capas 1 y 14, un tower de vision de 302 tensores y un drafter especulativo DSpark de 3 capas (`mtp.0..2`, 2.401 tensores). Esta publicacion no entrena el modelo: cuantiza los pesos del modelo base con ExLlamaV3 1.7.4 usando un dataset de calibracion multidominio de 250 x 2048 muestras (codigo, OpenR1-Math, tool calling y texto general), con `--moe_affinity_eps 0.01`, `--scaled_hessian` y `refit_scales`.

La innovacion tecnica principal es la combinacion de EXL3 en el backbone con el drafter DSpark nativo en FP8/MXFP4, lo que permite decodificacion especulativa sin perdida sobre pesos cuantizados. Ademas, las tablas Engram se empaquetan en FP8 y se transmiten desde SSD NVMe con `tf-dsv41-engram-pack`, de modo que no ocupan memoria unificada. El repositorio incluye un parche de 5 archivos (`patches/tensorfold-1.4.2-dspark-on-exl3.patch`) para TensorFold v1.4.2 que habilita el drafting DSpark sobre EXL3, elimina el limite del 70 % de RAM en Metal ResidencySet y permite verificar las tablas Engram empaquetadas sin los safetensors en bruto. Los datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento conversacional en modo multimodal (pipeline `image-text-to-text`).
- Comprension de imagenes mediante el tower de vision de 302 tensores mantenido en BF16/F32 sin perdida.
- Razonamiento multi-paso con decodificacion especulativa DSpark de 3 capas (hasta 3 tokens por paso de borrador).
- Soporte de tool calling y function calling (el dataset de calibracion incluye datos de tool calling).
- Capacidades matematicas y de codigo (OpenR1-Math y datos de programacion en la calibracion).
- Contexto largo de hasta 256K tokens, ampliable a 1M con ~2,67 GiB de cache KV MLA.
- Capas Engram para memoria/recuperacion de conocimiento externo transmitida desde SSD.
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso
- Asistente multimodal local en Mac Studio M5 Ultra: el modelo cabe en 219,9 GiB de memoria unificada con 256K de contexto, permitiendo conversaciones con imagenes y texto sin conexion a la nube.
- Analisis de documentos e imagenes extensos: con 256K a 1M tokens de contexto y el tower de vision sin perdida, se pueden procesar informes largos con figuras y tablas en una sola pasada.
- Generacion de codigo asistida: el soporte de tool calling y los datos de codigo en la calibracion lo hacen adecuado para agentes de programacion locales que invocan herramientas y ejecutan pasos multi-turno.
- Investigacion con memoria externa via Engram: las tablas Engram transmitidas desde NVMe permiten recuperar conocimiento sin consumir RAM, util para experimentos de memoria aumentada en un solo equipo.
- Desarrollo y evaluacion de decodificacion especulativa: el checkpoint y el parche de TensorFold sirven como banco de pruebas para medir el rendimiento de DSpark sobre pesos EXL3 en Metal.
- Prototipado de agentes autonomos en estacion de trabajo: con contexto largo y tool calling, se pueden orquestar tareas multi-paso en local sin depender de APIs externas.
- Evaluacion comparativa de cuantizacion: el esquema de precision mixta (3,0 a 8,0 bpw) permite estudiar el impacto de la cuantizacion por capa en calidad y velocidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la verificacion del runtime Metal en M5 Ultra, los benchmarks de DSpark y las pruebas de calidad estan en curso.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 219,9 GiB en RAM para el checkpoint completo, mas ~0,67 GiB de cache KV a 256K (o ~2,67 GiB a 1M) y ~23,6 GiB reservados para macOS; limite wired recomendado de 238.000 MiB (`sudo sysctl iogpu.wired_limit_mb=238000`).
- GPU recomendadas: Apple Silicon de 256 GB de memoria unificada, en concreto Mac Studio con M5 Ultra (tambien etiquetado para M3 Ultra); no esta disenado para GPU NVIDIA.
- Cabe en GPU de consumo: solo en equipos Apple Silicon con 256 GB de memoria unificada; no cabe en RTX 4090 (24 GB) ni en A100/H100 de 80 GB.
- Opciones de despliegue: TensorFold v1.4.2 o superior con el parche incluido, ExLlamaV3 1.7.4 para la cuantizacion, `tf-dsv41-engram-pack` para empaquetar las tablas Engram y `tf-dsv41-token-map` para el mapa de tokens. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: se recomienda SSD NVMe para las tablas Engram empaquetadas; los safetensors en bruto `model-00047/48` (203 GB) pueden eliminarse tras verificar el empaquetado.
- Latencia y throughput: no disponible (pruebas en curso).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SynnJJ/DeepSeek-V4.1-Flash-1214-EXL3-3.2bpw-M5Ultra | no disponible | 256K (hasta 1M) | MIT | Hugging Face | Cuantizacion EXL3 para Apple Silicon de 256 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | Hugging Face | Modelo original sin cuantizar; incluye tablas Engram en bruto de 203 GB |
| Otras cuantizaciones del mismo base | no disponible | no disponible | MIT | no disponible | No se han encontrado en la informacion proporcionada |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Requiere hardware muy especifico: Apple Silicon con 256 GB de memoria unificada y la pila TensorFold con parche; no es portable a GPU NVIDIA sin reconversion.
- El parche de TensorFold v1.4.2 es necesario para habilitar DSpark sobre EXL3, ampliar el limite de RAM en Metal y verificar Engram sin los safetensors en bruto; sin el, el modelo no funciona segun lo descrito.
- Las tablas Engram no estan incluidas en el repositorio: hay que descargar `model-00047/48` del modelo base, empaquetarlas y verificarlas antes de usar el checkpoint.
- La verificacion end-to-end en Metal, los benchmarks de DSpark y las pruebas de calidad estan en curso, por lo que el rendimiento real no esta confirmado.
- La cuantizacion a 3,0 bpw en 28 capas MoE puede degradar la calidad respecto al modelo base; no hay datos publicados de la perdida.
- Riesgo de alucinacion y sesgos: no disponible (no se han publicado evaluaciones).
- Idiomas soportados no declarados; el soporte multilingue no esta verificado.
- Licencia MIT heredada del modelo base; conviene revisar los terminos del modelo original antes de uso comercial.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir requisitos de VRAM.

## Enlaces
- Hugging Face: https://huggingface.co/SynnJJ/DeepSeek-V4.1-Flash-1214-EXL3-3.2bpw-M5Ultra
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Parche incluido en el repositorio: `patches/tensorfold-1.4.2-dspark-on-exl3.patch`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.

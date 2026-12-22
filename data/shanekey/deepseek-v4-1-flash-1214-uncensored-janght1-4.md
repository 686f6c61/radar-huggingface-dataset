# shanekey/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4 es una cuantizacion mixta de muy bajo peso (1.430 bits por peso) del checkpoint `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED`, publicada por el usuario `shanekey` sobre el modelo base de DealignAI. Se trata de un modelo MoE multimodal (image-text-to-text) con capacidad de razonamiento en modo thinking, tool calling nativo y una ventana de contexto declarada de 1M tokens. El paquete emplea el formato de cuantizacion propietario JANGHT (Trellis JANGT + Hadamard-32 JANGH) y se distribuye en safetensors para la libreria MLX, con soporte declarado para Apple Silicon, DGX Spark y GPU CUDA Blackwell (RTX PRO 6000).

El objetivo del artefacto es hacer viable un modelo MoE de gran tamano en equipos de 128 GB de memoria unificada o VRAM: la parte residente en memoria ocupa 94,55 GiB (101,52 GB), mientras que las tablas n-grama Engram (189,13 GiB) se transmiten desde SSD bajo demanda. Incluye un drafter especulativo DSpark (MTP, 3 etapas) de 2,60 GiB y una torre de vision cuantizada a `q6/g64` GPTQ.

Es relevante ahora porque combina contexto de 1M, vision-lenguaje, tool calling y decodificacion especulativa en un unico bundle de ~304 GB en disco, orientado a despliegues locales de alta capacidad. La licencia es `dealignai-community-v0.3` (categoria `other`), no una licencia open source estandar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje), con capas de atencion, expertos compartidos, indexer/compressor y tablas Engram n-grama; drafter especulativo DSpark MTP de 3 etapas |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir el tamano a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | 1M tokens (declarado en la model card) |
| Tipos de cuantizacion | Mixta JANGHT a 1,430 bpw: JANGT 1/1,5/2,5 bits y JANGH 2 bits en expertos ruteados; MXFP8 bit-exact en atencion, expertos compartidos, indexer/compressor y Engram; GPTQ `q6/g64` en embeddings, `lm_head`, torre de vision y aligner; BF16 en patch embeddings, norms y biases; FP8 E4M3/E8M0 en tablas Engram |
| Idiomas soportados | en, zh, es, fr, ru, th |
| Licencia | `dealignai-community-v0.3` (license: other) |
| Formato de pesos | safetensors (libreria MLX); 43 shards alineados a 16 KiB para el modelo principal, mas `engram/` y `dspark/` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas y 384 expertos ruteados por capa (15.360 expertos en total, sin poda), acompanados de expertos compartidos, proyecciones de atencion, un indexer/compressor y tablas Engram de n-gramas. La torre de vision y el aligner vision-lenguaje se conservan y se cuantizan a `q6/g64` GPTQ, con patch embeddings, norms y biases en BF16. El drafter DSpark anade tres etapas MTP para decodificacion especulativa, con expertos ruteados cuantizados a `gu1 / dn1.5` y atencion y expertos compartidos en MXFP8 bit-exact.

La cuantizacion JANGHT se recalibro sobre 1.558 trayectorias multidominio (2,53M tokens y 78 imagenes multimodales) que cubren ciberseguridad ofensiva, ingenieria de software multilingue, diseno frontend/UI, flujos agenticos de Terminal-Bench, matematicas de competicion y recuperacion de contexto largo, en los cuatro modos de razonamiento (`off`, `low`, `high`, `max`). Cada uno de los 15.360 expertos ruteados y las 130 proyecciones de vision y aligner recibieron estadisticas de activacion completas, con asignacion de bits por programacion dinamica KL por unidad. Los pesos de atencion, expertos compartidos, indexer/compressor y Engram son un repack MXFP8 bit-exact de los pesos FP8 originales, sin perdida por recuantizacion. No se detalla en la informacion disponible el numero de tokens de preentrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en cuatro niveles de esfuerzo (`off`, `low`, `high`, `max`), con etiquetas think.
- Vision-lenguaje: entrada de imagen y texto (pipeline `image-text-to-text`), con torre de vision y aligner cuantizados a `q6/g64`.
- Tool calling / function calling nativo.
- Uso agentico y razonamiento multi-paso (flujos tipo Terminal-Bench).
- Contexto largo de hasta 1M tokens, con recuperacion en contexto largo calibrada.
- Multilingue en en, zh, es, fr, ru y th.
- Decodificacion especulativa integrada mediante el drafter DSpark MTP (se declara mas de 100 tok/s en codigo).
- Variante "uncensored" / abliterated respecto al modelo base, con evaluacion declarada en HarmBench y MMLU.

## Casos de uso

- Asistente de codigo en produccion: el modelo soporta tool calling nativo y contexto de 1M tokens, lo que permite integrarlo en pipelines de CI/CD para revision de parches, generacion de tests y analisis de repositorios completos sin trocear el contexto.
- Agentes de terminal y automatizacion de sistemas: los flujos agenticos multi-paso calibrados sobre Terminal-Bench lo hacen adecuado para tareas de shell, gestion de ficheros y diagnostico de entornos, con el drafter DSpark acelerando la generacion.
- Analisis de documentos e imagenes: al ser image-text-to-text, puede procesar capturas de interfaz, diagramas o documentos escaneados junto con texto, util en soporte tecnico y auditoria de diseno frontend/UI.
- Atencion al cliente multilingue: con soporte para es, en, zh, fr, ru y th y ventana de 1M tokens, puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos.
- Investigacion en ciberseguridad ofensiva: la calibracion cubre dominios de seguridad ofensiva y sistemas, y la variante abliterated reduce rechazos, lo que encaja en entornos de pentesting y analisis de vulnerabilidades controlados.
- Razonamiento matematico y competicion: los modos de esfuerzo `high` y `max` permiten resolver problemas de matematicas de competicion con cadenas de razonamiento largas.
- Despliegue local en estacion de trabajo de 128 GB: encaja en un DGX Spark, una RTX PRO 6000 o un Mac con 128 GB de memoria unificada, con las tablas Engram transmitidas desde SSD NVMe.

## Benchmarks y rendimiento

La model card publica una evaluacion de calidad de cuantizacion frente al checkpoint sin cuantizar, con KL calculado en direccion fuente-a-cuantizado sobre 174 conversaciones retenidas (228.380 tokens de asistente, 309.069 tokens puntuados, 16 imagenes de vision-lenguaje en 8 dominios y los 4 modos de razonamiento):

| Dominio retenido | Posiciones | KL medio | KL mediana | KL P95 | Top-1 | Top-5 | ΔNLL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Codigo (multilingue) | 56.123 | 0,1490 | 0,0015 | 0,7410 | 89,79% | 99,50% | +0,1297 |
| Seguridad ofensiva y sistemas | 73.115 | 0,2132 | 0,0385 | 0,9296 | 84,81% | 98,86% | +0,1985 |
| Frontend y diseno UI | 9.681 | 0,1556 | 0,0005 | 0,8809 | 89,76% | 99,32% | no disponible en el extracto |

No se han publicado en la informacion disponible resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, HarmBench) con cifras concretas, pese a que los tags los mencionan. Tampoco se detalla el rendimiento del drafter mas alla del dato de aceptacion `τ = 2,925` (96,5% del de la fuente) y la cifra declarada de mas de 100 tok/s en codigo.

## Requisitos de hardware

- Memoria residente: 94,55 GiB (101,52 GB) en RAM unificada o VRAM, compuestos por 91,95 GiB del modelo principal mas torre de vision y 2,60 GiB del drafter DSpark.
- Almacenamiento: 283,67 GiB (304,59 GB) en disco, incluidas las tablas Engram de 189,13 GiB que se transmiten por `pread` desde SSD y nunca se cargan en RAM. Se recomienda SSD NVMe interno o Thunderbolt.
- GPU y plataformas recomendadas segun la model card: 1x DGX Spark (128 GB), 1x o 2x RTX PRO 6000 (Blackwell), 1x Apple Silicon de 128 GB (M5 Max, M4 Max o M3 Ultra).
- GPU de consumo: no se declara compatibilidad con GPU de consumo de 24-48 GB; el requisito residente de ~95 GiB lo excluye de RTX 4090 y similares.
- Opciones de despliegue: libreria MLX (Apple Silicon) y runtime CUDA `jjang-ai/janght-cuda` para Blackwell; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: se declara mas de 100 tok/s en generacion de codigo con el drafter DSpark; no hay mas cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4 | No disponible (15.360 expertos ruteados, 40 capas) | 1M | Texto e imagen | `dealignai-community-v0.3` | Hugging Face, MLX y CUDA |
| DeepSeek-V4.1-Flash-1214-UNCENSORED (base) | No disponible | 1M (segun el derivado) | Texto e imagen | No disponible en la informacion | Hugging Face |
| Otras cuantizaciones del mismo base | No disponible | No disponible | Texto e imagen | No disponible | No disponible |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada; la unica comparacion documentada es frente al checkpoint base sin cuantizar, mediante las metricas KL de la seccion anterior.

## Limitaciones y advertencias

- La cuantizacion a 1,430 bpw introduce degradacion medible: KL medio de 0,1490 en codigo y 0,2132 en seguridad ofensiva, con Top-1 entre 84,81% y 89,79% frente al modelo fuente. En tareas sensibles a precision conviene validar antes de produccion.
- El modelo es una variante "uncensored" / abliterated: reduce los rechazos y puede generar contenido que otros modelos bloquean. Requiere politicas de moderacion y supervision humana en produccion.
- Las tablas Engram se transmiten desde SSD en cada token; el rendimiento depende de la velocidad del almacenamiento y de la latencia de `pread`. Un SSD lento degradara el throughput.
- La licencia `dealignai-community-v0.3` es `other` y no una licencia open source estandar; deben revisarse sus terminos antes de cualquier uso comercial.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano del modelo ni los requisitos de VRAM.
- El bundle ocupa 304,59 GB en disco, lo que exige almacenamiento NVMe de gran capacidad y complica la distribucion y el versionado.
- El soporte de despliegue documentado se limita a MLX y al runtime CUDA de jjang-ai; no hay evidencia de integracion con vLLM, llama.cpp u Ollama.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad ni de sesgos en la informacion disponible.
- La model card no detalla la composicion del dataset de entrenamiento del modelo base ni si se aplico RLHF o DPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shanekey/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4
- Modelo base: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Perfil de DealignAI en Hugging Face: https://huggingface.co/dealignai
- Runtime CUDA JANGHT: https://github.com/jjang-ai/janght-cuda
- Web de DealignAI: https://dealign.ai
- Cuenta de X de DealignAI: https://x.com/dealignai

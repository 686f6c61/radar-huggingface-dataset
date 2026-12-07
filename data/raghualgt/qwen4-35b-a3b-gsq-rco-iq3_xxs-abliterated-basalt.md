# raghualgt/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-abliterated-Basalt

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-abliterated-Basalt es un empaquetado autocontenido en formato `.basalt` (contenedor v2) del modelo Qwen4-35B-A3B de Alibaba Qwen, en su variante abliterated y cuantizada a IQ3_XXS con el esquema GSQ-RCO. Lo publica el usuario raghualgt sobre el trabajo previo de SC117, IsValorum e ISTA-DASLab, y esta pensado exclusivamente para el motor de inferencia Basalt v0.7.0 o superior sobre GPUs NVIDIA Blackwell (sm_120 / sm_121).

El modelo subyacente es un transformer con arquitectura MoE (mixture of experts) de 35.000 millones de parametros totales y 3.000 millones activos por token, con 256 expertos por capa, capacidad multimodal (image-text-to-text), tabla de embeddings n-gram por capa (PLE), drafter especulativo MTP integrado y soporte de contexto muy largo (hasta 400.000 tokens en la configuracion recomendada). La variante abliterated elimina los rechazos del alineamiento original, lo que la orienta a usos de investigacion sin restricciones de contenido.

Su relevancia practica radica en que comprime un modelo MoE multimodal de 35B en un unico fichero de 27,93 GiB que cabe en GPUs consumer de 16 GB de VRAM (RTX 5080 Laptop, RTX 5070 Ti, RTX 5080) combinadas con 32 GB de RAM, gracias a la lectura directa de la tabla PLE desde NVMe y a la gestion de KV cache en RAM fijada. Es, por tanto, una opcion para desplegar inferencia local de contexto largo con vision en hardware de gama alta de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision projector, PLE n-gram por capa y drafter MTP especulativo |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 409.600 tokens (configuracion recomendada); 262.144 tokens como alternativa con mas margen de RAM |
| Tipos de cuantizacion | IQ3_XXS (expertos enrutados), IQ4_NL (tabla PLE), Q8_0 (proyecciones K/V QSA y densos MTP), BF16 (embeddings y vision projector), Q2_0 (expertos MTP), hc8 (copias hyper-connection a 8 bits) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`BASALTMF`, 17 secciones); origen en GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 256 expertos por capa con 3B parametros activos sobre 35B totales. Esta variante anade tres componentes tecnicos destacables. Primero, una tabla de embeddings n-gram por capa (PLE) de dimensiones 128 x 160.003.584 en cuantizacion IQ4_NL, que ocupa 11,52 GB del contenedor. Segundo, un drafter especulativo MTP integrado en el bloque `blk.40`, con densos en Q8_0/BF16 y expertos en Q2_0, que permite decodificacion especulativa. Tercero, un proyector multimodal de vision en BF16 (902 MB) que habilita la entrada de imagenes.

La cuantizacion emplea el esquema GSQ-RCO sobre los expertos enrutados (IQ3_XXS) y anade una abliteration P3 Rank-2 aplicada en las capas L8 a L33, que elimina la direccion de rechazo del modelo original. El contenedor incluye ademas copias hyper-connection a 8 bits (hc8) y proyecciones K/V QSA en Q8_0. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento configurable (`--reasoning-effort` en niveles high, medium).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) mediante el proyector de vision BF16.
- Generacion de codigo, con preset de muestreo especifico para coding.
- Decodificacion especulativa mediante el drafter MTP integrado, que acelera la generacion.
- Contexto muy largo de hasta 400.000 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Soporte bilingue ingles y chino.
- API compatible con OpenAI (`/v1`) y Anthropic (`/v1/messages`) a traves del motor Basalt.
- Variante abliterated: no aplica rechazos de contenido del alineamiento original.

## Casos de uso

- Analisis de documentos extensos: con 400.000 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin fragmentacion, manteniendo coherencia entre secciones distantes.
- Asistencia de codigo en local: el preset de coding (temperatura 0.6) y el soporte de contexto largo permiten integrar el modelo en flujos de revision de repositorios completos o generacion de parches sobre proyectos grandes.
- Procesamiento de documentos escaneados con vision: el proyector multimodal permite extraer informacion de imagenes, capturas y PDFs renderizados, util para digitalizacion de archivos o extraccion de datos de formularios.
- Investigacion sobre alineamiento y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento del modelo sin rechazos, comparar respuestas con la version original y analizar sesgos residuales.
- Despliegue local en estaciones de trabajo con GPU consumer: cabe en 16 GB de VRAM mas 32 GB de RAM, lo que permite ejecutar un MoE de 35B multimodal sin infraestructura de centro de datos.
- Chat multi-turno de contexto largo: la gestion de KV cache en RAM fijada con `--kv-resident 20480` mantiene conversaciones de cientos de miles de tokens con todos los expertos residentes en VRAM, sin desalojo.
- Traduccion y generacion bilingue ingles-chino: los dos idiomas declarados cubren casos de localizacion tecnica y atencion al cliente en esos mercados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia del autor sobre una RTX 5080 Laptop de 16 GB con Basalt v0.7.0, y la tabla de la model card aparece truncada en el momento de la consulta, por lo que no se pueden reproducir las cifras de decode, prefill ni aceptacion del drafter MTP.

| Metrica | Valor |
|---|---|
| Benchmarks de calidad (MMLU, HumanEval, GSM8K) | No disponible |
| Throughput de decodificacion | No disponible (tabla truncada en la fuente) |
| Prefill a 244K y 389K tokens | No disponible (tabla truncada en la fuente) |
| Aceptacion media del drafter MTP | No disponible (tabla truncada en la fuente) |

## Requisitos de hardware

- VRAM: 16 GB es suficiente segun el autor, con todos los slots de expertos (10.240, 11,3 GiB) residentes en VRAM.
- RAM: 32 GB como minimo recomendado; con `--ple-io direct` la tabla n-gram de 10,73 GiB se lee desde NVMe en lugar de fijarse en RAM.
- GPU compatibles: NVIDIA Blackwell con sm_120 o sm_121 (RTX 5070 Ti, RTX 5080 de sobremesa, RTX 5080 Laptop) y CUDA 13.
- Almacenamiento: el fichero ocupa 27,93 GiB (29,99 GB); se recomienda NVMe para la lectura directa de PLE.
- Motor de despliegue: Basalt v0.7.0 o superior, con APIs compatibles OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones para este contenedor.
- KV cache: con `--kv int8 --kv-resident 20480` el desbordamiento a 400K ocupa 4,03 GiB en RAM fijada; a 256K ocupa 2,58 GiB. Sin `--kv-resident`, el KV elastico en VRAM consume unos 14,2 GiB de RAM compartida en Windows, con una perdida de unos 15 tok/s de decodificacion a 244K.
- Latencia y throughput: no disponibles con precision por el truncamiento de la tabla de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-abliterated-Basalt (este) | 35B totales / 3B activos | Hasta 409.600 | Apache 2.0 | Basalt v2, motor Basalt | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | No disponible en la informacion | Apache 2.0 (segun este derivado) | Safetensors/GGUF (no confirmado) | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | No disponible | Apache 2.0 (segun este derivado) | GGUF | Hugging Face |
| IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF | 35B totales / 3B activos | No disponible | No disponible | GGUF | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad del modelo original; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion agresiva IQ3_XXS en los expertos puede incrementar la perdida de fidelidad frente al modelo en BF16.
- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta verificado.
- Dependencia exclusiva del motor Basalt v0.7.0 o superior y de GPUs NVIDIA Blackwell con CUDA 13; no es portable a otras GPUs ni a otros motores sin conversion.
- En sistemas con 32 GB de RAM, `--ple-io ram` provoca fallo de inicio por falta de memoria; es obligatorio usar `--ple-io direct`.
- El fichero es un contenedor propietario (`.basalt` v2) con 17 secciones; la integridad debe verificarse con el SHA-256 publicado (`99aab867...2c737e`).
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria ni benchmarks independientes.
- La tabla de rendimiento de la model card esta truncada, por lo que no se pueden confirmar las cifras de latencia ni de aceptacion del drafter.
- Licencia Apache 2.0 permite uso comercial, pero el uso de una variante abliterated puede contravenir politicas de plataformas o requisitos regulatorios de moderacion de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raghualgt/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-abliterated-Basalt
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente de la cuantizacion abliterated GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Fuente del proyector de vision: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Fuente de la tabla n-gram PLE: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Fuente de la cuantizacion GSQ-RCO base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Paper referencia 1: arxiv:2604.18556
- Paper referencia 2: arxiv:2605.00649

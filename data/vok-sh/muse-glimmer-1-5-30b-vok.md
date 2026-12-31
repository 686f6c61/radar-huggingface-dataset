# vok-sh/Muse-Glimmer-1.5-30B-Vok

## Resumen

Muse-Glimmer-1.5-30B-Vok es una conversión cuantizada a FP4 del modelo de chat y código Muse-Glimmer-1.5-30B de Meta, publicada por el usuario vok-sh para su uso con Vok, un motor de inferencia local de código abierto bajo licencia Apache-2.0. El modelo original es un transformer de aproximadamente 17.000 millones de parámetros de pesos (denominado comercialmente 30B) orientado a generación de texto, razonamiento y programación, e incluye soporte nativo de tool calling y de agentes.

La versión Vok empaqueta los pesos en formato safetensors propietario de Vok con cuantización FP4 en las capas lineales y cabeza de salida en FP8, y añade un drafter DFlash-2 para decodificación especulativa que acelera la generación sin alterar la salida verificada. El repositorio ocupa 19,99 GB (18,62 GiB), frente a los 65,10 GB del par BF16 original, lo que permite ejecutar el modelo en GPU de 24 GB o superiores, con un pico medido de 18,3–19,1 GiB de VRAM en modo de un solo slot.

Su relevancia es práctica: expone el modelo a través de endpoints compatibles con OpenAI y Anthropic, además de MCP, y permite servirlo localmente con contexto de hasta 262.144 tokens. La contrapartida es que los pesos no son cargables directamente con transformers, vLLM, SGLang ni llama.cpp: requieren el runtime Vok (versión 0.4.6 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Muse Glimmer de Meta); detalles internos no disponibles |
| Parametros totales | 16.859.378.432 (pesos completos segun metadatos del Hub); 30B en la denominacion comercial |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens con configuracion de servidor `--context 262144`; 32.768 tokens en configuraciones tipicas |
| Tipos de cuantizacion | FP4 en pesos lineales, FP8 en cabeza de salida; opcion de acumulacion FP32 exacta (`--exact`) |
| Idiomas soportados | Ingles (en), coreano (ko) y multilingue (segun etiquetas de la model card) |
| Licencia | Apache-2.0 para los pesos, con Muse Glimmer Usage Policy adicional; runtime Vok bajo Apache-2.0 |
| Formato de pesos | Safetensors con layout propietario de Vok (rama `fp4`, identica a `main`); drafter DFlash-2 incluido |

## Arquitectura y entrenamiento

La model card de esta conversion no documenta la arquitectura interna del modelo base mas alla de su naturaleza de transformer de chat y codigo de Meta. La conversion de vok-sh sustituye las capas lineales por pesos FP4 y la cabeza de salida por FP8, y conserva el chat template, el tokenizador y el formato de tool calls. Sobre ese modelo se incorpora un drafter DFlash-2 que propone bloques neuronales de 16 posiciones; con `--drafts 127` se habilitan ademas tramos de recuperacion de contexto previo. Todas las propuestas del drafter son verificadas por el modelo objetivo, por lo que no comprometen la cordura de la salida. Tambien se incluye un modo `--exact` de referencia con multiplicacion en precision FP32.

Respecto al entrenamiento del modelo base, no se proporcionan en la informacion disponible datos sobre numero de tokens, composicion del dataset ni si se aplico RLHF o DPO. La conversion omite la torre de vision y el proyector, de modo que el resultado es exclusivamente de texto.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto configurable de hasta 262.144 tokens.
- Programacion y generacion de codigo, con casos de ejemplo como algoritmos en Rust (la model card demuestra la fusion de intervalos semiabiertos).
- Razonamiento controlable mediante el parametro `reasoning_effort` (valores `none`, `low`, `medium`, `high`, `xhigh`), con la cadena de razonamiento separada en `message.reasoning_content` y `delta.reasoning_content` por SSE.
- Tool calling y function calling con formato de tool calls incluido en el repositorio.
- Soporte de agentes y flujos MCP a traves del endpoint `/mcp`.
- Compatibilidad con las APIs de OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y de Anthropic (`/v1/messages`), con integracion documentada para Claude Code.
- Capacidades multilingues limitadas a ingles, coreano y uso multilingue general.
- Decodificacion especulativa integrada mediante DFlash-2 para acelerar la inferencia.
- Gestion de estado de GPU: endpoints `/v1/sleep` y `/v1/wake` para gestion de VRAM en Linux CUDA.
- Sin capacidades de vision, audio ni lectura de imagenes: el modelo es solo texto.

## Casos de uso

- Asistencia a la programacion en local: un desarrollador puede lanzar `vok serve` y consultar el modelo sobre fragmentos de codigo desde su editor o terminal mediante la API compatible con OpenAI, manteniendo los datos en su maquina.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con un contexto de hasta 32.768 tokens en la configuracion tipica, suficiente para historiales largos y documentacion de producto, y puede escalar a 262.144 tokens para casos de recuperacion extensa.
- Agentes autonomas con herramientas: el formato de tool calls nativo y el endpoint MCP permiten conectar el modelo a herramientas externas para tareas multi-paso, como consultas a bases de datos o ejecucion de acciones en sistemas internos.
- Integracion en Claude Code y entornos Anthropic: la compatibilidad con `/v1/messages` y el comando `vok connect claude` permiten sustituir el backend remoto por un modelo local cuantizado, util en entornos con restricciones de privacidad.
- Generacion de codigo en pipelines de CI/CD: los endpoints `/v1/chat/completions` y `/v1/completions` permiten invocar el modelo desde scripts de integracion para tareas como revisiones automaticas, generacion de tests o documentacion tecnica.
- Razonamiento con control de esfuerzo computacional: el parametro `reasoning_effort` permite usar `none` para respuestas directas de baja latencia o `high`/`xhigh` para problemas complejos, separando el razonamiento de la respuesta final para auditoria.
- Servidor multiusuario local: con `--slots 32` y un pool KV compartido verificado en una RTX 5090 de 32 GB (455.200 posiciones KV8), un equipo pequeno puede compartir el modelo entre varios usuarios sin depender de la nube.
- Procesamiento de documentos muy largos: el soporte de 262.144 tokens facilita tareas de resumen, extraccion o preguntas sobre libros y bases de codigo extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El unico dato de rendimiento publicado es de velocidad de inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de generacion | 238,3 tokens por segundo | Una conversacion en RTX 5090, Vok 0.6.7 pre-release, 2026-12-31 (VokBench) |

## Requisitos de hardware

- VRAM de inferencia: pico de 18,3–19,1 GiB en modo de un solo slot; requiere GPU de 24 GB como minimo.
- GPU recomendadas: RTX 5090 de 32 GB verificada para servicio con 32 slots; la model card lista como medidas en VokBench la RTX 5090, RTX 4090, RTX PRO 6000, H100 y Strix Halo. En uso diario del autor (sin ejecucion publica): RTX 3090, RTX 4070 Ti SUPER y RTX 4080.
- Cabe en GPU de consumo de 24 GB o mas; no se indica soporte en GPU de 16 GB.
- Opciones de despliegue: exclusivamente el runtime Vok (version 0.4.6 o superior), disponible para Linux x86-64 y ARM64, macOS Apple Silicon e Intel, y Windows x64. No es directamente cargable con transformers, vLLM, SGLang ni llama.cpp.
- Gestion de memoria: pool KV paginado compartido entre slots, con `--context` como tope por peticion y no como reserva por slot; `--kv 8` o `--kv 16` para precision de la cache KV.
- Latencia y throughput: 238,3 tokens por segundo en RTX 5090 para una conversacion, con el drafter DFlash-2 habilitado (`--draft block --drafts 127`).

## Comparativa con modelos similares

| Modelo | Parametros de pesos | Cuantizacion | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Vok (este) | 16.859.378.432 | FP4 (lineales) + FP8 (cabeza) | Hasta 262.144 tokens configurable | Apache-2.0 + Muse Glimmer Usage Policy | Vok >= 0.4.6 |
| Muse-Glimmer-1.5-30B (Meta, BF16) | No disponible en la informacion | BF16 | No disponible en la informacion | Apache-2.0 + Muse Glimmer Usage Policy | Compatible con runtimes estandar (inferido por el formato) |
| Muse-Glimmer-1.5-30B NVFP4 de Meta | No disponible en la informacion | NVFP4 | No disponible en la informacion | Apache-2.0 + Muse Glimmer Usage Policy | No disponible en la informacion |

La comparativa se limita a variantes de la misma familia porque la informacion disponible no describe modelos alternativos de terceros. En tamano de descarga, esta conversion (19,99 GB) es un 69,3 % mas pequena que el par BF16 original (65,10 GB) y un 12,9 % mas pequena que el par NVFP4 de Meta con su assistant original (22,95 GB), a costa de quedar ligada al runtime Vok.

## Limitaciones y advertencias

- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo de chat y codigo debe usarse con verificacion de salidas, especialmente en codigo ejecutable.
- Solo texto: la torre de vision y el proyector se han omitido; el modelo no lee imagenes ni procesa audio.
- Idiomas soportados oficialmente ingles y coreano; el uso en castellano u otros idiomas no esta respaldado por la model card y puede degradar el rendimiento.
- Cobertura linguistica y de conocimiento limitada a lo que declare el modelo base de Meta; sin datos de evaluacion multilingue disponibles.
- Licencia Apache-2.0 acompanada de la Muse Glimmer Usage Policy: es necesario revisar dicha politica antes de un uso comercial o de redistribucion.
- Restriccion de portabilidad: los pesos usan el layout safetensors propio de Vok y no cargan en transformers, vLLM, SGLang ni llama.cpp; el despliegue obliga a instalar Vok >= 0.4.6.
- El runtime Vok 0.6.7 usado en la medicion de velocidad es una version pre-release; el rendimiento puede variar en versiones estables.
- Con cuantizacion FP4 hay degradacion potencial de la precision numerica; existe modo `--exact` en FP32 como referencia, pero reduce o anula la aceleracion de la decodificacion especulativa (`--drafts 0`).
- El modelo requiere como minimo 24 GB de VRAM; no cabe en GPU de 16 GB ni en configuraciones de memoria unificada por debajo de ese umbral sin degradaciones no documentadas.
- Los datos corresponden a un repositorio con muy baja adopcion (349 descargas y 1 like en la fecha de actualizacion); conviene validar la conversion en el caso de uso propio antes de llevarla a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vok-sh/Muse-Glimmer-1.5-30B-Vok
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio del runtime Vok: https://github.com/vok-sh/vok
- Documentacion del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalador de Vok: https://vok.sh/install
- Descargas de paquetes verificadas: https://vok.sh/packages
- Releases con SHA256SUMS: https://github.com/vok-sh/vok/releases/latest
- VokBench del modelo: https://bench.vok.sh/models/muse-glimmer-1.5-30b
- Ejecucion de referencia en RTX 5090: https://bench.vok.sh/runs/run-01a2ca669e53591756ef
- Resultados de VokBench para LLM: https://bench.vok.sh/llm
- Politica de uso de Muse Glimmer: USAGE_POLICY.md en el repositorio del modelo

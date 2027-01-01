# wrldsuksgo2mars/NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.8bpw-auto

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de mezcla de expertos (MoE) de Mistral AI, publicado por primera vez en 2026. Esta ficha cubre la version cuantizada a 2,80 bpw creada por el usuario wrldsuksgo2mars mediante el formato FITQ 2.0 de Morrowmake, que reduce el modelo original a 34,65 GiB en disco manteniendo una ventana de decodificacion hibrilada con un modulo MTP (Multi-Token Prediction) y un codificador de vision Pixtral.

El modelo base tiene 95.000 millones de parametros totales con 7.000 millones activos por token (de ahi el sufijo A7B), y esta disenado para tareas multimodal de texto e imagen. La version FITQ 2.80 bpw es especialmente relevante para desarrolladores con GPU de 48-80 GB que quieren ejecutar un MoE de esta escala en local sin recurrir a infraestructura de clúster: reduce los pesos a un bitrate medio de 2,80 bits por parametro con asignacion natural de cuantizacion (los expertos de enrutamiento bajan a 2,73 bpw mientras que la cabeza LM se mantiene en 6 bpw).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) tipo transformer, con codificador de vision Pixtral |
| Parametros totales | 95.000.000.000 (95B) |
| Parametros activos | 7.000.000.000 (7B) por token |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FITQ 2.0: fq1p25 a plain8, asignacion natural a 2,80 bpw; activaciones A8 block-128 dinamico |
| Idiomas soportados | No disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (requiere licencia comercial aparte para ciertas empresas) |
| Formato de pesos | safetensors (shards FITQ 2.0, tile_order input_major), 12 shards |

## Arquitectura y entrenamiento

NemoChonk-Nano-95B-A7B-Preview es una arquitectura MoE dispersa: 95B parametros totales con 7B activos por token. Esta version cuantizada anade un modulo MTP drafter (Multi-Token Prediction) que permite decodificacion especulativa, y mantiene el codificador de vision Pixtral (1,20 GiB) y el drafter (1,21 GiB) en el bundle de pesos. La cuantizacion FITQ 2.0 aplica sensibilidad Fisher estandar mas una metrica H_out bilateral alineada, calculada sobre el dataset `NemoChonk-Nano-95B-A7B-Preview-sensitivity-FITQ-2.0.5-agentic-v1` y calibrada con el panel `agentic-quant-panel-fitq-v1`. La asignacion de bits es no uniforme: los expertos de enrutamiento reciben 2,73 bpw, el decodificador efectivo 2,91 bpw y la cabeza LM 6,00 bpw (fq6), con `mtp_linear.weight` en BF16 exacto para no degradar la decodificacion especulativa.

El modelo base fue entrenado por Mistral AI; la informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La cuantizacion se realizo con FITQ (Morrowmake), un framework de cuantizacion que soporta asignacion por tensor segun sensibilidad, verificacion de integridad (`fitq verify .`) y compatibilidad con tensor parallelism TP=1 y TP=2. Los ficheros de configuracion (`params.json` y `tekken.json`) son los originales sin modificar de Mistral; el tokenizador es Tekken v15 con verificacion byte-exacta frente a `mistral-common` en turnos sin razonamiento, con razonamiento y con llamadas a herramientas.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen + texto, pipeline image-text-to-text).
- Comprension de imagenes mediante el codificador de vision Pixtral integrado en el bundle.
- Decodificacion especulativa acelerada gracias al MTP drafter incluido.
- Soporte de tool calling / function calling: el tokenizador esta verificado byte-exacto en turnos de tool-call.
- Uso en agentes multi-paso con etiquetas think de razonamiento (verificado en el tokenizador).
- Generacion de codigo: el modelo base es de proposito general y la cuantizacion esta calibrada con un panel agentico.
- Capacidad multilingue: no confirmada en la informacion proporcionada.
- Capacidades de vision y texto combinadas en un unico pipeline.

## Casos de uso

- Asistente multimodal de atencion al cliente: el modelo procesa imagenes (capturas, fotos de producto, tickets) junto con texto en conversaciones multi-turno, y el codificador Pixtral permite entender el contenido visual sin servidor externo.
- Agente de automatizacion con tool calling: su soporte verificado de function calling y razonamiento multi-paso lo hace adecuado para orquestar APIs y flujos de trabajo en produccion.
- Analisis de documentos escaneados: combinacion de OCR visual y razonamiento textual para extraer y resumir informacion de facturas, contratos o formularios.
- Generacion de codigo asistida con contexto visual: integrar en IDE para sugerir codigo a partir de capturas de pantalla o diagramas de arquitectura.
- Inferencia local en estaciones de trabajo con GPU de 48-80 GB: el tamano de 34,64 GiB de pesos permite desplegar el modelo en una sola A100 80GB, H100 80GB o dos RTX 4090 (24GB x 2, TP=2).
- Evaluacion de research sobre cuantizacion: el modelo sirve como banco de pruebas para estudiar el impacto de FITQ 2.0 a 2,80 bpw sobre un MoE de 95B frente a versiones sin cuantizar.
- Servicio de razonamiento visual en entornos con presupuesto de memoria limitado: la decodificacion especulativa con MTP reduce latencia sin requerir un modelo drafter separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 34,64 GiB de pesos GPU (32,23 GiB decodificador + 1,20 GiB vision encoder + 1,21 GiB MTP drafter). Con activaciones A8 block-128 y KV cache, se recomienda al menos 40-48 GiB de VRAM para contexto moderado.
- GPU recomendadas: A100 80GB, H100 80GB, H200, o configuracion TP=2 con dos RTX 4090 (24GB cada una, 48GB combinados) o dos A6000 (48GB cada una).
- Cabe en consumer GPU: si, en RTX 4090 con TP=2 (dos tarjetas) o en una unica GPU de 48GB+ (RTX 6000 Ada, A6000). No cabe en una RTX 4090 individual de 24GB.
- Opciones de despliegue: el modelo es un MoE cuantizado en FITQ 2.0, por lo que requiere el runtime FITQ de Morrowmake o un backend compatible con este formato; el formato GGUF/llama.cpp no esta confirmado en la informacion. La compatibilidad nativa con tensor parallelism TP=1 y TP=2 esta anunciada.
- Latencia y throughput: no disponibles en la informacion proporcionada. El MTP drafter esta disenado para reducir latencia mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.8bpw-auto | 95B totales / 7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | safetensors (FITQ 2.0) | Cuantizado a 2,80 bpw, 34,65 GiB en disco, vision Pixtral + MTP |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | safetensors | Modelo base sin cuantizar; referencia de la ficha |
| Otros MoE de 100B | No disponible | No disponible | No disponible | No disponible | No se dispone de modelos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan una comparativa cuantitativa frente a alternativas.

## Limitaciones y advertencias

- Licencia: Mistral 5 Ecosystem Open-Weight License. La seccion 2 exige que ciertas empresas firmen una licencia comercial separada con Mistral antes de usar el modelo o sus derivados. Revisar antes de uso en produccion.
- Cuantizacion agresiva a 2,80 bpw: los expertos enrutados a 2,73 bpw y varios tensores a fq1p25-fq2 pueden degradar la calidad frente al modelo base, especialmente en tareas de razonamiento y codigo. No se han publicado benchmarks que cuantifiquen esta perdida.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se dispone de evaluaciones especificas para esta version cuantizada.
- Idiomas soportados no confirmados: la informacion no lista los idiomas del modelo base; verificar antes de usar en entornos multilingues.
- Contexto no especificado: la longitud de contexto no aparece en la informacion proporcionada; determinarla antes de desplegar conversaciones largas.
- Tokenizador multimodal: el tokenizador `tokenizer.json` solo esta verificado para texto; para entradas con imagen debe usarse `tekken.json` junto con `mistral-common`.
- Requiere runtime compatible con FITQ 2.0: no se confirma compatibilidad con llama.cpp, vLLM, TGI u Ollama en la informacion disponible.
- El modulo MTP drafter solo funciona si `mtp_linear.weight` se mantiene en BF16 exacto (recon_guard); no re-comprimir ese tensor.
- Modelo creado por un usuario particular (wrldsuksgo2mars) con 0 descargas y 0 likes: aunque el proceso FITQ es reproducible y verificable (`fitq verify .`), no es una publicacion oficial de Mistral.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se recomienda evaluar sesgos en el dominio de aplicacion.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.8bpw-auto
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Dataset de sensibilidad: https://huggingface.co/datasets/wrldsuksgo2mars/NemoChonk-Nano-95B-A7B-Preview-sensitivity-FITQ-2.0.5-agentic-v1
- Panel de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-fitq-v1
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Licencia: https://huggingface.co/wrldsuksgo2mars/NemoChonk-Nano-95B-A7B-Preview-FITQ2-2.8bpw-auto/blob/main/LICENSE.md

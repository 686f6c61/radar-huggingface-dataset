# XeWay/Hy4.1-Flash-AutoRound-Native-INT4

## Resumen

Hy4.1-Flash-AutoRound-Native-INT4 es un empaquetado de inferencia local, en formato propio de XeWay, del modelo Hy4.1-flash de Tencent, derivado de la cuantización AutoRound MXFP4/MXFP8 publicada por Intel (intel-ai/Hy4.1-flash-MXFP4-AutoRound, revisión `ef8237b5816e966177ce025a6420dca28d3944fc`). Se trata de un modelo de mezcla de expertos (MoE) de gran escala con 42 bloques, de los cuales 41 son capas MoE con 512 expertos enrutados y 16 activos por token, más cuatro capas Engram. El paquete está pensado para ejecutarse en GPU Intel Arc (Alchemist y Battlemage) mediante el motor XeWay, que expone una API compatible con OpenAI y Anthropic.

El interés de esta variante reside en la compresión agresiva de los expertos: los expertos enrutados se almacenan como AutoRound4 con códigos empaquetados de 64 B y una escala FP16 por cada 128 valores (4,125 bits por peso), mientras que las proyecciones densas, la cabeza de salida y la tabla Engram mantienen mayor precisión (Q8_0 y BF16 respectivamente). El resultado es un pack autocontenido de 213,5 GB (198,8 GiB) que incluye pesos, tokenizador, plantilla de chat, tabla Engram y el borrador especulativo DFly2.1 del propio checkpoint.

La fila de "resumen" del README original contiene una inconsistencia: en la tabla de ficheros se etiqueta la fila como "this repository" para el pack MXFP4, si bien la descripción de este repositorio corresponde al pack INT4, que es la variante con AutoRound4 y 4,125 bpw. Conviene consultar `xeway_model.json` y los SHA-256 publicados antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas Engram; arquitectura declarada `hy_v4_flash` |
| Parametros totales | no disponible (el README no consigna el numero total; 41 capas MoE x 512 expertos, 16 activos por token, mas 4 capas Engram) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`); el benchmark medido del drafter en 3 GPU se ejecuto con 32.768 tokens |
| Tipos de cuantizacion | Expertos enrutados: AutoRound4 (64 B de codigos empaquetados + escala FP16 por 128 valores, 4,125 bpw); proyecciones densas, atencion/MLA, sparse/indexer, shared-expert y cabeza de salida: Q8_0 (8,5 bpw); embedding de tokens y tabla Engram: BF16; router, normas, gates, sinks y tensores hyper-connection: BF16/F32; borrador DFly2.1: mezcla de F32, BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (etiqueta `other`; enlace a la licencia en el repositorio tencent/Hy4.1-flash) |
| Formato de pesos | XeWay Native pack (`xeway-native-plain-v1`): `experts.bin`, `tensors.bin`, `dfly/tensors.bin`; sin shards GGUF ni metadatos GGUF. Tamano del repo: 213,5 GB (198,8 GiB) |

Otros datos del pack: `xeway_model.json` SHA-256 `5eaf2f6e9579963edca826f53f85a51d7878c7e8d1cd829cb7f2b46d781f724b`; `experts.bin` SHA-256 `92f8f2220c769ac135d886cfa5a7cc77d305579479ee7f1a93b0426940de4851`. Directorio: `model.meta`, `tensors.bin` + `tensors.txt` (1.257 tensores), `experts.bin` + `native_experts.txt`, `dfly/` (97 tensores, 2.064.383.232 B), `tokenizer/`, `LICENSE` y `xeway_model.json`. Tokenizador `hy_v4` BPE con 120.832 tokens, 119.744 merges, BOS 120000, EOS 120025, PAD 120002, y 24 especiales `:opensource` renombrados a nombres simples manteniendo los IDs.

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 42 bloques: 41 capas MoE de 512 expertos enrutados cada una con 16 expertos activos por token, y cuatro capas Engram (capas 1, 11, 21 y 31) que comparten una única tabla BF16 de 660.006.416 filas por 96 valores (126,72 GB / 118,0 GiB) dentro de `tensors.bin`. Las filas de esa tabla se leen del fichero solo cuando coincide un bucket de hash, de modo que no necesita residir en VRAM. El bloque incluye atención MLA con índice disperso (sparse/indexer), expertos compartidos, matrices FFN densas y tensores de hyper-conexion con 4 flujos.

El empaquetado no entrena nada nuevo: es una conversión del checkpoint AutoRound MXFP4/MXFP8 de Intel sobre tencent/Hy4.1-flash. El README no documenta el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF/DPO. Sí describe la innovación de despliegue: decodificación especulativa por bloques con el borrador DFly2.1 del propio checkpoint (5 capas, 7 borradores por bloque, tamano de bloque 8, capas objetivo 25, 29, 33, 37 y 41, token de máscara 120009, `fuse012`, corrección de logits de rango 128 y cabeza de confianza), activable con `--spec 8 --max-t 8 --draft mtp` y desactivable con `--spec 0`. En particiones por capas entre varias tarjetas, las capas objetivo del borrador deben quedar en la última etapa (por ejemplo, para tres tarjetas: `--layer-split 12,25 --split-device 1,2`). Gestiona la memoria de expertos con `--mmap-experts` y `--expert-cache`, y los pesos que caben en VRAM permanecen allí mientras el resto se lee de RAM del sistema o del fichero del pack.

## Capacidades

- Generación de texto: el pack es solo texto, sin torre de visión; el manifiesto declara `vision.status = absent`.
- Contexto muy largo: hasta 1.048.576 tokens configurables con `--max-context` (el benchmark medido del borrador se hizo a 32.768 tokens).
- Razonamiento y código: soportados en cuanto a generación de texto, sin métricas publicadas en la información disponible; la model card menciona la plantilla de chat y las etiquetas think del checkpoint, pero no detalla modo de pensamiento.
- API compatible con OpenAI y Anthropic mediante el motor XeWay, lo que permite integrarlo en clientes ya existentes sin adaptar el código de llamada.
- Decodificación especulativa nativa (DFly2.1) para reducir la latencia con `--spec`.
- Ejecución multi-GPU dividida por capas (`--layer-split`, `--split-device`) sobre 1..N tarjetas Intel Arc.
- Concurrencia limitada: una chat cada vez (`max_par: 1`).
- Tool calling / function calling y uso de agentes: no documentado en la información disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU Intel Arc: el pack está diseñado para ejecutarse en Alchemist y Battlemage con XeWay, y permite aprovechar VRAM más RAM del sistema para los expertos, lo que encaja en equipos con 1..N tarjetas B70.
- Procesamiento de documentos extensos: con hasta 1.048.576 tokens de contexto se pueden analizar informes, manuales o transcripciones completas en una sola pasada, según la configuración `--max-context`.
- Sustitución de API remota por una local compatible con OpenAI/Anthropic: cualquier cliente existente puede apuntar a XeWay sin reescribir la capa de integración.
- Automatización de tareas con modelos de razonamiento con etiquetas think: el checkpoint base es un MoE orientado a razonamiento; util para resúmenes analíticos, generación de código y preguntas técnicas siempre que el despliegue acepte una única conversación simultánea.
- Escenarios de privacidad y soberanía de datos: al resolver el empaquetado de pesos localmente, no se envían documentos a servicios externos; adecuado para sectores con datos sensibles.
- Prototipado de investigación sobre cuantización de bajo bit: las variantes INT4/INT3/INT2 del mismo checkpoint permiten estudiar la degradación de calidad al bajar de 4,125 a 2,25 bpw con el mismo pipeline de inferencia.
- Benchmark de infraestructura de ejecución: el iniicio de decodificación especulativa DFly2.1 y el reparto entre tarjetas permiten medir throughput y latencia en configuraciones de 1 a 3 B70.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Los pesos del pack suman 213,5 GB (198,8 GiB). Con los expertos enrutados fuera de VRAM (`--mmap-experts` o `--expert-cache`) el espacio residirá en RAM del sistema o se leerá del fichero; no se publica una cifra exacta de VRAM mínima.
- La tabla Engram completa es de 126,72 GB (118,0 GiB) en BF16, pero se lee por filas bajo demanda, por lo que no necesita estar completa en VRAM.
- GPU medidas en la model card: una B70 (prueba de humo) y 3× B70 (benchmark del borrador con INT2). No se han medido configuraciones con menos VRAM, más tarjetas ni tarjetas Alchemist.
- Target: GPU Intel Arc Alchemist y Battlemage exclusivamente; el pack usa la librería y el motor XeWay, no GGUF.
- Despliegue: XeWay (https://github.com/WelcomeToTheWeb/XeWay) con API compatible con OpenAI y Anthropic. No es ejecutable con llama.cpp, vLLM u Ollama.
- Latencia y throughput: no disponible (solo se indica que el benchmark medido del borrador con 3× B70 se hizo con 32.768 tokens de contexto y en variante INT2, no en este pack INT4).

## Comparativa con modelos similares

| Modelo | Formato | Expertos / bits por peso | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XeWay/Hy4.1-Flash-AutoRound-Native-INT4 (este) | XeWay Native | 41 capas × 512 expertos, 16 activos; AutoRound4 4,125 bpw | Hasta 1.048.576 tokens | tencent-hy-license | XeWay únicamente |
| XeWay/Hy4.1-Flash-AutoRound-Native-MXFP4 | XeWay Native | MXFP4 lossless regroup, 4,25 bpw | no disponible | tencent-hy-license | XeWay únicamente; 215,8 GB |
| XeWay/Hy4.1-Flash-AutoRound-Native-INT3 | XeWay Native | AutoRound3 group-128 affine, 3,25 bpw | no disponible | tencent-hy-license | XeWay únicamente; 197,2 GB |
| XeWay/Hy4.1-Flash-AutoRound-Native-INT2 | XeWay Native | AutoRound2 group-128 affine, 2,25 bpw | no disponible | tencent-hy-license | XeWay únicamente; 178,7 GB; probado en benchmark con 3× B70 |
| intel-ai/Hy4.1-flash-MXFP4-AutoRound | checkpoint de origen (MXFP4/MXFP8) | MXFP4/MXFP8 AutoRound | no disponible | no disponible | repositorio de Intel en Hugging Face |
| tencent/Hy4.1-flash | modelo base | no disponible | no disponible | tencent-hy-license | Hugging Face, licencia y pesos abiertos |

## Limitaciones y advertencias

- El pack emplea el formato propietario `xeway-native-plain-v1` y requiere el motor XeWay; no hay shards GGUF ni compatibilidad con llama.cpp o vLLM.
- Es un pack solo texto: no dispone de torre de visión, por lo que no acepta imágenes.
- Concurrencia de una única conversación (`max_par: 1`): no apto como servidor multiusuario sin un despliegue paralelo de instancias separadas.
- Tamaño de 213,5 GB: no cabe en GPU de consumo ni en estaciones de trabajo convencionales sin recurrir a lectura de expertos desde RAM o disco, con la penalización de latencia que ello implica.
- Las mediciones de prestaciones solo cubren una B70 (prueba de humo) y 3× B70 con la variante INT2; el rendimiento real de este pack INT4 a contextos largos no está verificado.
- La licencia `tencent-hy-license` es de tipo `other`; hay que revisar `LICENSE` del repositorio base para conocer restricciones de uso comercial.
- El README contiene una inconsistencia de etiquetado entre la fila "this repository" del pack MXFP4 y la descripción del repositorio INT4; conviene validar los ficheros y SHA-256 antes de producción.
- No se publican métricas de sesgo ni idiomas soportados; las traducciones a otros idiomas distintos de los del checkpoint base no están garantizadas.
- Riesgo de alucinación: no hay evidencia publicada de evaluación; con un contexto de hasta 1.048.576 tokens conviene validar que no se degrada la coherencia en ventanas y prompts largos.
- El borrador especulativo DFly2.1 impone restricciones de colocación de capas en repartos multi-tarjeta; una configuración incorrecta de `--layer-split` o `--split-device` puede desactivarlo o dar resultados inconsistentes.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT4
- Variante MXFP4 del mismo autor: https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-MXFP4
- Variante INT3 (referenciada en el README): https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT3
- Variante INT2 (referenciada en el README): https://huggingface.co/XeWay/Hy4.1-Flash-AutoRound-Native-INT2
- Checkpoint de Intel base del empaquetado: https://huggingface.co/intel-ai/Hy4.1-flash-MXFP4-AutoRound
- Modelo base de Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Motor de inferencia XeWay: https://github.com/WelcomeToTheWeb/XeWay

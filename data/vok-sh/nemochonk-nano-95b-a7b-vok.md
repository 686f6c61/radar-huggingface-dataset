# vok-sh/NemoChonk-Nano-95B-A7B-Vok

## Resumen

NemoChonk-Nano-95B-A7B-Vok es una cuantización en 4 bits del modelo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral, publicada por el usuario `vok-sh` específicamente para el motor de inferencia local Vok. El modelo activa 7.000 millones de parámetros por token sobre un total declarado de 95.000 millones, lo que permite ejecutarlo en una única GPU de 32 GB apoyada en RAM del sistema (64 GB o más) gracias a un esquema de expertos en niveles (parte caliente en VRAM, resto fijado en RAM). El checkpoint ocupa 55,64 GB en disco, de los cuales 55,63 GB corresponden al `model.safetensors` propietario de Vok.

Es un modelo de texto (sin capacidad de visión: los pesos del codificador visual se han omitido) orientado a chat y generación de texto, con soporte multilingüe en nueve idiomas (inglés, francés, alemán, español, italiano, portugués, chino, japonés y coreano). Su relevancia inmediata radica en que demuestra que un MoE de 95B puede servirse en 4 bits en un equipo de gama alta con una sola GPU consumer-top (RTX 5090) y RAM del sistema, a base de cuantización MXFP4 de expertos y una capa MTP integrada que actúa como borrador para decodificación especulativa.

La advertencia principal para el lector es que el formato de pesos es exclusivo de Vok: no es cargable directamente por `transformers`, vLLM, SGLang ni llama.cpp, y requiere `vok >= 0.4.15` (licencia Apache-2.0) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 512 expertos enrutados por capa más expertos compartidos; capa MTP nativa para decodificación especulativa (depth 3) |
| Parametros totales | 95B según la model card (54.592.446.175 parámetros almacenados en el checkpoint cuantizado) |
| Parametros activos | 7B (7.000 millones) |
| Longitud de contexto | 32.768 tokens según los comandos de ejemplo del autor (`--context 32768`); el pool KV compartido con 32 slots alcanza 141.264 posiciones (KV en 8 bits) |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados (los 512 expertos por capa, todos retenidos); FP8 en proyecciones densas, atención, GDP, expertos compartidos y cabeza de salida |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ko (multilingüe) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (pesos); Vok y @vok/llm bajo Apache-2.0 |
| Formato de pesos | Safetensors con layout propietario de Vok (rama `fp4`, idéntica a `main`); compatible con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`), Anthropic (`/v1/messages`) y MCP (`/mcp`) |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE de Mistral con 95B de parámetros totales y 7B activos por token. La variante Vok conserva todos los expertos enrutados (512 por capa) pero los almacena en MXFP4, mientras que las capas densas, la atención, los expertos compartidos y la cabeza de salida se cuantizan a FP8. Se incorpora además una capa de predicción multi-token (MTP) nativa con profundidad 3, activada por defecto, que actúa como borrador de tokens que el modelo verifica: es decodificación especulativa incluida en los propios pesos y desactivable con `--drafts 0`.

El autor no publica en la model card detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el proceso de ajuste (RLHF, DPO u otros). Tampoco hay información sobre la innovación de atención del modelo base más allá de la nomenclatura de capas y del esquema de cuantización. Lo que sí se detalla es el mecanismo de ejecución del propio peso cuantizado: expertos enrutados «calientes» (240 de 512 por capa) en VRAM y el resto en RAM fijada (45,7 GiB), con 31,0 GiB de pico de VRAM en configuración de 32 slots sobre una RTX 5090.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat, con plantilla de chat incluida y tokenizador Tekken.
- Modelo de mezcla de expertos con activación de 7B parámetros por token, lo que reduce el coste por token frente a un modelo denso de tamaño equivalente.
- Capacidad de razonamiento y generación de código según los ejemplos de la model card (petición de búsqueda binaria en Rust con comprobación de casos límite).
- Multilingüismo explícito en nueve idiomas (en, fr, de, es, it, pt, zh, ja, ko).
- Compatibilidad de API con el formato OpenAI y el formato Anthropic (`/v1/messages`, con integración de Claude Code mediante `vok connect claude`).
- Soporte de MCP (Model Context Protocol) a través del endpoint `/mcp`.
- Decodificación especulativa nativa mediante la capa MTP (depth 3), activada por defecto.
- Gestión de memoria orientada a producción: pool KV paginado compartido entre slots, `/monitor` local y liberación/recuperación de VRAM (`POST /v1/sleep`, `/v1/wake` en Linux CUDA; `/api/models/unload` en cualquier sistema).
- No dispone de visión: los pesos del codificador visual se han omitido deliberadamente.

## Casos de uso

- Asistencia de programación local en terminal: el modelo se sirve con `vok serve` y consume APIs compatibles con OpenAI o Anthropic, de modo que herramientas como Claude Code pueden apuntar a `localhost` mediante `vok connect claude`. La ventana de 32.768 tokens permite mantener el contexto de un fichero o una sesión de depuración sin salir del equipo.
- Chat multiusuario autoalojado: con 32 slots sobre un pool KV compartido de 141.264 posiciones en KV8 y una solo GPU de 32 GB + 64 GB de RAM, se pueden atender varias conversaciones concurrentes de una PYME o un equipo interno sin depender de servicios en la nube.
- Agente con herramientas vía MCP: el endpoint `/mcp` permite exponer herramientas locales a un agente, mientras la compatibilidad OpenAI/Anthropic facilita integrarlo en frameworks de agentes existentes. La capa MTP acelera la generación en tareas de varios pasos.
- Generación de código en pipelines CI/CD: al ser un servidor compatible con `/v1/chat/completions` y `/v1/responses`, puede actuar como backend de revisión automática de diffs, generación de tests o explicación de errores de compilación, con `temperature=0` para reproducibilidad.
- Traducción y localización técnica en nueve idiomas (en, fr, de, es, it, pt, zh, ja, ko): útil para generar documentación, changelogs o mensajes de interfaz en equipos distribuidos, aunque conviene validar el chino, japonés y coreano por el riesgo de deriva de calidad fuera de los idiomas europeos.
- Prototipado de razonamiento en investigación: permite estudiar el comportamiento de un MoE de 95B activando solo 7B parámetros por token sin acceso a clústeres con GPUs de 80 GB, cuantificando el impacto de MXFP4/FP8 en tareas de código, matemáticas y diálogo.
- Despliegue en ordenadores de gama alta para uso personal o de laboratorio: la RTX 5090 con 64 GB de RAM y el perfil de 1 slot cubren sesiones interactivas con contexto de 32.768 tokens, y con dos GPUs de 32 GB los 512 expertos residen íntegramente en VRAM sin streaming por PCIe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una medición de velocidad: 126,9 tokens por segundo en una RTX 5090 con una sola conversación (Vok 0.4.16, 2026-12-23), publicada en VokBench.

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad (RTX 5090) | 126,9 tokens/s | Un solo chat, Vok 0.4.16, 2026-12-23 |
| VRAM pico | 31,0 GiB | 1× RTX 5090, 32 slots, 240/512 expertos calientes por capa |
| RAM fijada (pinned) | 45,7 GiB | Mismo escenario, con 64 GB+ de RAM |

No hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 31,0 GiB pico en configuración de 32 slots sobre una RTX 5090 de 32 GB, con 45,7 GiB de RAM fijada y 64 GB+ de RAM del sistema. En GPUs de 64 GB o más (o 2× 32 GB) los 512 expertos por capa caben íntegramente en VRAM.
- GPU recomendadas para residente completo: GPUs de 64 GB o 96 GB, o dos GPUs de 32 GB o más (por ejemplo 2× RTX 5090 con `--device gpu:0,1`).
- GPU mínima para inferencia en niveles: 1× RTX 5090 (32 GB) + 64 GB de RAM. También se ha medido con RTX 4090, RTX PRO 6000, H100 y Strix Halo. En la lista de no probado aparecen A100, H200, B200, RX 7900 XTX, Instinct MI300X, Apple M1 a M5 y otras.
- Cabe en GPU consumer: sí, en RTX 5090 (medida) y previsiblemente en cualquier GPU con 32 GB o más; en GPUs de 24 GB no consta que se haya probado.
- Opciones de despliegue: exclusivamente el motor Vok (>= 0.4.15) mediante `vok serve`, `vok chat`, `vok pull`. No es cargable por `transformers`, vLLM, SGLang ni llama.cpp.
- Latencia y throughput: 126,9 tokens/s en RTX 5090 para un único chat. No hay cifras de latencia ni de throughput con 32 slots concurrentes.
- Requisitos de sistema: instalación por script en Linux (x86-64 y ARM64), macOS (Apple Silicon e Intel) y Windows x64 mediante PowerShell; perfiles `ai`.
- Aviso: Intel Arc figura como «no soportado todavía».

## Comparativa con modelos similares

Los datos de comparación disponibles se limitan a los pesos y configuraciones publicados. No se dispone de benchmarks comparativos entre modelos.

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Loaders compatibles |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Vok | 95B / 7B | 32.768 tokens (por petición) | MXFP4 (expertos) + FP8 (denso/atención/cabeza) | Mistral 5 Ecosystem Open-Weight License | Solo Vok >= 0.4.15 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | No disponible en esta ficha | No disponible en esta ficha | Mistral 5 Ecosystem Open-Weight License | No disponible en esta ficha |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo es solo texto: los pesos del codificador visual se han omitido, por lo que no puede procesar imágenes.
- El formato de pesos es propietario de Vok y es incompatible con `transformers`, vLLM, SGLang y llama.cpp. Queda atado al runtime `vok >= 0.4.15`; cualquier cambio de versión puede afectar a la carga o al rendimiento.
- El autor no documenta en la model card el número de tokens de entrenamiento, la composición del dataset, ni procesos de alineación (RLHF, DPO), lo que dificulta evaluar sesgos, contaminación de datos y degradación por idioma.
- La cuantización a 4 bits (MXFP4 en expertos y FP8 en resto) introduce error numérico adicional respecto al modelo base en FP16/BF16; no se publican evaluaciones de degradación frente al modelo sin cuantizar.
- Riesgo de alucinación: al ser un modelo de chat con 32.768 tokens de contexto por petición, las tareas que exigan contexto más largo o verificaciones factuales deben apoyarse en herramientas externas (MCP) o en validación posteriores.
- Multilingüismo declarado de nueve idiomas, pero sin evaluaciones de calidad por idioma; conviene validar la salida en zh, ja y ko.
- Uso comercial sujeto a la Mistral 5 Ecosystem Open-Weight License, que no se reproduce en la información disponible; debe leerse el `LICENSE.md` del repositorio antes de desplegar en producción.
- Revocabilidad de memoria: `/v1/sleep`, `/v1/wake` y `/api/models/unload` implican reintentos o latencias extra si se usa liberación de VRAM en producción.
- Cifras de rendimiento limitadas a un solo escenario (RTX 5090, un chat); no hay datos de concurrencia de 32 slots ni de otras GPUs.
- El modelo encaja con RAM del sistema por encima de 64 GB; con menos RAM puede fallar la carga o la ejecución en el modo de niveles.
- Como material derivado de fecha reciente (repositorio actualizado el 31 de diciembre de 2026, 82 descargas y 0 likes), la comunidad lo está probando todavía; documentación y soporte limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vok-sh/NemoChonk-Nano-95B-A7B-Vok
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Vok (GitHub): https://github.com/vok-sh/vok
- Guía de instalación de Vok: https://vok.sh/install
- Paquetes y sumas SHA-256: https://vok.sh/packages
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- Documentación de formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Benchmarks de velocidad (VokBench): https://bench.vok.sh/models/nemochonk-nano-95b-a7b-preview
- Ejecución de referencia en VokBench: https://bench.vok.sh/runs/lab-nemo-5090-20261223-vok-solo-prose
- Resultados generales por GPU en VokBench: https://bench.vok.sh/llm
- Licencia de pesos (`LICENSE.md`): https://huggingface.co/vok-sh/NemoChonk-Nano-95B-A7B-Vok/blob/main/LICENSE.md
- Rama `fp4`: https://huggingface.co/vok-sh/NemoChonk-Nano-95B-A7B-Vok/tree/fp4

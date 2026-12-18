# xuan233333/DeepSeek-V4.1-Flash-1214-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-FLARE es un paquete de inferencia firmado que empaqueta el modelo DeepSeek V4.1 Flash 1214 (un modelo de mezcla de expertos multimodal texto-imagen) para el runtime Flare de NVIDIA, un motor de inferencia escrito en Rust orientado a sistemas DGX y GPU locales. Lo publica el usuario xuan233333 y deriva del checkpoint oficial deepseek-ai/DeepSeek-V4.1-Flash-1214 bajo licencia MIT.

El modelo base es un transformer MoE de 40 capas con anchura oculta de 5.120, 64 cabezas de atención, 384 expertos enrutados más un experto compartido con enrutamiento top-6, vocabulario de 129.280 entradas, ventana de contexto de 1.048.576 tokens y tres capas MTP (multi-token prediction) de borrador. Los pesos de expertos se almacenan en MXFP4 con bloques 32×32 y escalas E8M0.

La relevancia de este repositorio no reside en el modelo en sí, sino en el formato: incluye pesos preparados, kernels compilados, grafos de ejecución capturados y metadatos firmados para plataformas concretas (GB300 con TP=1, RTX PRO 6000 Blackwell con TP=3/TP=4 y 4× DGX Spark con TP=4 sobre RoCEv2). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto-imagen) con 3 capas MTP de borrador |
| Parametros totales | no disponible |
| Parametros activos | no disponible (384 expertos enrutados + 1 compartido, top-6) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (bloques 32×32, escalas E8M0), MXFP4-CSF inline, MXFP8 en `lm_head` y `draft_head`, NVFP4 en cabeza de borrador DSpark |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Flare firmado (`model.safetensors` de metadatos + ficheros companion direccionados por contenido + `publisher.json`) |

Datos adicionales del checkpoint base: 40 capas, hidden width 5.120, 64 cabezas de atención, 384 expertos enrutados más uno compartido, enrutamiento top-6, vocabulario de 129.280 entradas.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y anchura oculta de 5.120. El bloque MoE emplea 384 expertos enrutados más un experto compartido con enrutamiento top-6, y los pesos de expertos se almacenan en MXFP4 con bloques 32×32 y escalas E8M0. Incluye tres capas MTP (multi-token prediction) que actúan como borradores para decodificación especulativa, y admite entrada de texto e imagen con una ventana de contexto de 1.048.576 tokens.

El paquete Flare no reentrena el modelo: prepara el checkpoint para cada plataforma. En `gb300` mantiene los 15.360 paquetes de escalas de expertos de las 40 capas principales residentes en HBM mediante MXFP4-CSF inline de 1 bit con un decodificador de escalas dedicado (Warp-3), con 8 capas completas 384/384 fijadas y 32 capas dinámicas gestionadas por un mover persistente de 8 SM sobre Grace NVLink-C2C. En `gb202` comparte shards canónicos LCM=12 entre TP=4 y TP=3 en un único paquete firmado. En `gb10` aplica escalas CSF inline, tablas Engram shardeadas por rango (47,22 GiB/rango), prefill y atención con sharding por filas de 8.192 tokens y decodificación especulativa adaptativa DSpark. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo multimodal texto-imagen (pipeline `image-text-to-text`).
- Procesamiento de imágenes junto con texto en la misma petición.
- Ventana de contexto de hasta 1.048.576 tokens por petición.
- Llamada a herramientas en paralelo (parallel tool calling), según la model card del modelo base.
- Capacidades de agente de código, ciencia, GUI y matemáticas de investigación, según la model card del modelo base.
- Decodificación especulativa mediante tres capas MTP de borrador, con modo adaptativo MTP-7 en `gb300` y DSpark en `gb10`.
- API compatible con OpenAI bajo el nombre de modelo `DeepSeek-V4.1-Flash`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de código en producción: el modelo declara mejoras en benchmarks de coding-agent y soporta llamada a herramientas en paralelo, lo que permite integrarlo en pipelines que encadenan edición de ficheros, ejecución de tests y consultas a APIs dentro de una misma sesión.
- Análisis de documentos largos con imágenes: la ventana de 1.048.576 tokens permite introducir repositorios completos, expedientes o informes extensos junto con capturas y diagramas, sin trocear el contexto.
- Automatización de interfaces gráficas: el modelo base reporta mejoras en benchmarks de GUI y acepta entrada de imagen, lo que lo hace apto para agentes que interpretan pantallas y deciden acciones.
- Asistencia matemática y científica: las mejoras declaradas en research math y science lo sitúan como opción para resolución de problemas con pasos intermedios largos, donde el contexto extendido evita perder el hilo de la derivación.
- Servicio de inferencia local en DGX: con el paquete `gb300` se obtienen 90,4K–94,2K tok/s en prefill frío de 32K–140K y 456–486 tok/s en decodificación C=1, suficiente para servir a un equipo interno con API compatible con OpenAI.
- Despliegue multi-GPU en estación de trabajo: el paquete `gb202` cubre 4× RTX PRO 6000 Blackwell con C=64, 22,38M tokens de KV y 4.380 tok/s en C=64, apto para cargas de alto rendimiento en un solo host.
- Clúster de bajo consumo con 4× DGX Spark: el paquete `gb10` sobre RoCEv2 ofrece 12,77M tokens de KV por rango y 74–76,6 tok/s sostenidos en C=1, adecuado para prototipado y evaluación distribuida.
- Atención al cliente multimodal: la combinación de contexto de un millón de tokens y entrada de imagen permite gestionar conversaciones multi-turno con historial extenso y capturas adjuntas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona mejoras cualitativas en coding-agent, science, GUI y research math respecto a la versión anterior, sin cifras.

Métricas de rendimiento del runtime sí disponibles:

| Plataforma | Configuración | Prefill | Decode C=1 | Decode alto batch | KV |
|---|---|---|---|---|---|
| `gb300` | 1× GB300 SM103, TP=1, C=32 | 90,4K–94,2K tok/s (32K–140K) | 456–486 tok/s | 2.982–3.620 tok/s (C=32) | 5,34M tokens (4,5 GiB) |
| `gb202-tp4` | 4× RTX PRO 6000 Blackwell, C=64 | hasta 90,8K | 482 tok/s | 4.380 tok/s (C=64) | 22,38M–22,76M tokens |
| `gb202-tp3` | 3× RTX PRO 6000 Blackwell, C=16 | 70,1K | no disponible | 1.857–1.954 tok/s (C=16) | 2,02M–2,78M tokens |
| `gb10` | 4× DGX Spark, TP=4, RoCEv2 | 10,2K–12,6K tok/s (8K–128K) | 74,0–76,6 tok/s | 578,9 tok/s (C=32 STEM) | 12,77M tokens/rango |

## Requisitos de hardware

- `gb300`: 1× NVIDIA GB300 de 256 GB (SM103) en Linux ARM64 con memoria host Grace NVLink-C2C. Paquete de 462,33 GiB. Requiere Flare con Execution ABI 6 y soporte de `persistent_workers`.
- `gb202`: 3× o 4× RTX PRO 6000 Blackwell de 96 GB (SM120) en un solo host Linux x86-64. Paquete de 481,38 GiB. Compatible con `ghcr.io/local-inference-lab/flare:release` v0.7.4; las variantes con `--elastic-scratch-vmm` desbloquean más KV y mayor prefill.
- `gb10`: 4× DGX Spark con TP=4 sobre RoCEv2. Paquete de 482,76 GiB. Requiere Flare v0.7.4 o posterior (RoCE Proxy ABI 15).
- No cabe en GPU de consumo: los tres paquetes superan los 460 GiB y están dirigidos a hardware Blackwell de centro de datos o estación de trabajo.
- Opciones de despliegue: únicamente el runtime Flare (contenedor o ejecutable instalado vía repositorio APT firmado). Transformers, vLLM, SGLang y llama.cpp no cargan este formato.
- Latencia y throughput: ver la tabla de benchmarks y rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FLARE | no disponible (MoE 384+1, top-6, 40 capas) | 1.048.576 | MIT | Paquete Flare firmado; solo runtime Flare |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible (mismo checkpoint) | 1.048.576 | MIT | Pesos originales; cargable con runtimes estándar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible en la información disponible es con el checkpoint base del que deriva: mismo modelo, misma licencia y mismo contexto, pero el paquete FLARE fija el despliegue al runtime Flare y a tres plataformas concretas, mientras que el checkpoint original no está restringido a ese runtime.

## Limitaciones y advertencias

- El formato es propietario de Flare: no se puede cargar con Transformers, vLLM, SGLang ni llama.cpp, lo que bloquea su uso fuera del ecosistema NVIDIA Flare.
- El paquete está atado a hardware específico (GB300 SM103, RTX PRO 6000 Blackwell SM120, DGX Spark GB10). No hay revisión para GPU Ampere, Hopper ni consumer.
- Requiere versiones concretas de Flare (ABI 6 en `gb300`, v0.7.4 en `gb202`, v0.7.4 o superior con RoCE Proxy ABI 15 en `gb10`); versiones distintas pueden fallar al cargar.
- Los ficheros del paquete (`model.safetensors` primario, companions y `publisher.json`) deben mantenerse juntos con sus nombres originales; mezclar ficheros entre revisiones invalida el paquete firmado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual, no el laboratorio DeepSeek; conviene verificar la firma del publicador antes de desplegar.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; no se han publicado evaluaciones de fiabilidad.
- Idiomas soportados: no disponible.
- Licencia MIT en el modelo base; el paquete incluye metadatos firmados cuyo régimen de uso no se detalla más allá de la licencia declarada.
- El checkpoint original almacena pesos de expertos en MXFP4, por lo que la precisión efectiva de esos pesos ya está cuantizada de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xuan233333/DeepSeek-V4.1-Flash-1214-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/flare-local-inference
- Configuración `gb300`: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE/blob/gb300/README.md
- Imagen de contenedor: `ghcr.io/local-inference-lab/flare:release` (v0.7.4)

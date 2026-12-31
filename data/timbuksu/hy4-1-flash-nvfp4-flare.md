# timbuksu/Hy4.1-flash-NVFP4-FLARE

## Resumen

Hy4.1-flash-NVFP4-FLARE es una exportación cuantizada y empaquetada para el runtime Flare del modelo Tencent Hy4.1-flash, publicada por el usuario timbuksu. Se distribuye como un "runtime core" firmado, orientado específicamente a una GPU NVIDIA Blackwell SM120 (gb202) de 96 GiB, con el objetivo de maximizar la capacidad de KV cache, acelerar el prefill y reducir la huella de VRAM sin pérdida apreciable de precisión. El pipeline declarado es image-text-to-text, por lo que el paquete incluye un codificador de visión BF16 SigLIP2.

El modelo es un MoE densamente cuantizado con política NVFP4 en expertos enrutados, MXFP8 en proyecciones densas y BF16 exacto en proyecciones de alta sensibilidad. Incorpora mecanismos propios del runtime: decodificación especulativa DFly2.1 de 7 tokens, atención de ventana deslizante de 512 con sink aprendible, capas Engram de tablas n-gram en memoria host y compresión de escalas CSF. La relevancia actual radica en mostrar cómo combinar cuantización de bajo bit, atención híbrida y offloading selectivo a RAM/almacenamiento permite servir un MoE de gran tamaño en una única GPU de 96 GiB con contexto de 1,21 M tokens.

El repositorio ocupa 226,2 GB y no registra descargas en el momento de la consulta. La licencia es Tencent HY License, de tipo "other", por lo que conviene revisar las condiciones antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer MoE con atención híbrida (ventana deslizante de 512 en 30 capas y atención completa en el resto), LatentMoE en expertos enrutados, capas Engram n-gram y codificador de visión SigLIP2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.210.000 tokens (1,21 M) de KV en VRAM pura |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP8 (proyecciones densas, kv_b y draft body), BF16 (proyecciones de alta sensibilidad y visión), BF12 + CSR (lm_head), NVFP4_E4M3_GLOBAL (tablas Engram) |
| Idiomas soportados | no disponible en la model card; la calibración de la política de cuantización se hizo con seis lenguas (inglés, español afín a chino y código multilingüe) |
| Licencia | tencent-hy-license (etiquetada como "other") |
| Formato de pesos | runtime core propietario de Flare, firmado por el publisher timbuksu; no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

La arquitectura es de tipo transformer con mezcla de expertos. El paquete aplica una política de cuantización "compact-1m" calibrada sobre 528.759 tokens decontaminados que cubren seis lenguas: código, chat en inglés, razonamiento STEM, uso de herramientas, prosa legal de contexto largo y chino. Las proyecciones de mayor sensibilidad (`q_a_proj`, `kv_a_proj_with_mqa`, doce `kv_b_proj` y `o_proj` indexados de forma dispersa y `routed_expert_{down,up}_proj`) permanecen en BF16 exacto, mientras que las proyecciones densas usan MXFP8 con ejecución W8A8 para formas grandes (≥ 14 millones de pesos) y W8A16 en formas pequeñas.

La atención emplea ventana deslizante de 512 en 30 capas con `MXFP8` en el `kv_b` y un layout partido que ahorra unos 413 MiB de VRAM residente. El prefill usa `b12x.attention.varlen` sin absorber, con ventana (511, 0) y un sink FP32 fusionado; la decodificación usa Triton con split-K adaptativo y softmax online FP32 fusionado. Los expertos enrutados LatentMoE están cuantizados a NVFP4 con compresión de escalas CSF y suma determinista en FP32 del top-k. La `lm_head` usa BF12 + CSR con resultado bit-exacto respecto a BF16, ahorrando 176,31 MiB. Las Embeddings de tokens se mapean desde memoria host (`HostRowGather`, 710 MiB en RAM fijada), liberando unos 708 MiB de VRAM para KV y slots de visión concurrentes.

La decodificación especulativa DFly2.1 maneja 7 tokens con cuerpo borrador MXFP8 y corrección de logits diferida; la verificación especulativa exacta preserva la distribución del modelo objetivo. Las tablas Engram n-gram de orden 3 residen en RAM en 4 bits (33,2 GiB) o en disco. El aislamiento de cómputo se hace mediante grafos de prefill fragmentados en bloques de 4096 tokens. No hay información sobre RLHF, DPO ni proceso de entrenamiento del modelo base dentro de la información disponible.

## Capacidades

- Generación de texto y razonamiento de contexto largo, gracias a 1,21 M tokens de ventana de atención.
- Capacidades multimodales image-text-to-text: codificador de visión BF16 SigLIP2 con concurrencia de hasta 4 imágenes y layout `RowNewline`.
- Modo de razonamiento explícito parametrizado mediante etiquetas think, con `reasoning_effort` en `none`, `low`, `medium` y `high`, además de `enable_thinking: false` y `thinking: {"type": "disabled"}` en la interfaz estilo Anthropic para desactivarlo.
- Soporte de tool calling mediante parseo `HY_ARGUMENT_TAGS`.
- Decodificación especulativa integrada para reducir latencia en inferencia autoregresiva.
- Procesamiento de documentos extensos (prosa legal, contratos, bases de código) sin truncamiento agresivo.
- Capacidad multilingüe no certificada explícitamente, pero calibrada sobre seis lenguas.
- Ejecución de código, matemáticas y STEM implícitas en la mezcla de entrenamiento calibrada; no se publican evaluaciones específicas.

## Casos de uso

- Análisis de contratos y documentación legal extensa: la ventana de 1,21 M tokens permite introducir expedientes completos de varios cientos de miles de palabras sin truncado ni resumen previo, manteniendo referencias cruzadas entre cláusulas.
- Asistentes multimodales sobre documentos escaneados: el codificador SigLIP2 con 4 imágenes concurrentes permite procesar lotes de capturas o páginas escaneadas junto con el texto, útil en flujos de extracción de datos de formularios y facturas.
- Copiloto de código en repositorios grandes: el modelo puede indexar contextos de código muy largos (miles de ficheros) y aprovechar tool calling para invocar herramientas de CI/CD o búsqueda semántica en un pipeline interno.
- Agentes multiescalón con razonamiento gestionado: la parametrización de `reasoning_effort` permite activar razonamiento profundo en tareas de planificación y desactivarlo en tareas de baja latencia, útil en routers de agentes.
- Servicio de chat de alta concurrencia con latencia baja: con 10,4 K tokens/s de prefill y decodificación especulativa de 7 tokens, es adecuado para backends de chat empresarial con picos de tráfico en una sola GPU.
- Investigación y evaluación de cuantización en MoE: el paquete documenta exhaustivamente una política híbrida NVFP4/MXFP8/BF16 con métricas de ahorro de VRAM verificables, lo que lo convierte en referencia para estudiar trade-offs precisión-rendimiento.
- Inferencia sobre corpus STEM y técnicos en un único nodo: la KV cache pura en VRAM de 1,21 M tokens y las Embeddings offloaded a RAM permiten servir razonamiento largo en entornos con una GPU de 96 GiB y 64 GiB de RAM host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Se citan únicamente cifras operativas: 1,21 M tokens de KV en VRAM pura, 10,4 K tokens/s de prefill, ahorro de 413 MiB por `--swa-kv-quantization mxfp8`, 176,31 MiB por BF12+CSR en `lm_head`, 708 MiB liberados por mapeado host de Embeddings y 33,2 GiB de tablas Engram en RAM.

## Requisitos de hardware

- GPU obligatoria: una NVIDIA Blackwell SM120 / gb202 con 96 GiB de VRAM. El paquete no está pensado para GPU consumer; no cabe en RTX 4090 ni en A100/H100 de 80 GiB porque el runtime core y la política de memoria están fijados a SM120.
- RAM host recomendada: 64 GiB o más para mantener residentes las tablas Engram (33,2 GiB); alternativamente se pueden servir desde disco con `--embedding-table-storage disk`.
- VRAM estimada en inferencia: no disponible como cifra desglosada; el autor expone ahorros individuales de varias decenas o cientos de MiB por optimización, pero no publica el presupuesto total.
- Contenedor: `ghcr.io/timothysu/hyperflare-inference:hy4-flash`, Linux amd64, UID/GID 10001:10001, con NVIDIA Container Toolkit.
- Opciones de despliegue: solo el runtime Flare empaquetado en la imagen Docker. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill estimado en 10,4 K tokens/s según el título del paquete; throughput de decodificación no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4.1-flash-NVFP4-FLARE | MoE, totales no disponibles | 1,21 M | tencent-hy-license | runtime Flare SM120, repo de 226,2 GB |
| tencent/Hy4.1-flash (base) | no disponible | no disponible | tencent-hy-license | Hugging Face (modelo base) |
| Hy4.1-flash-NVFP4-FLARE-src (fuente) | no disponible | no disponible | no disponible | Hugging Face, fuente de la exportación |

No se dispone de cifras de benchmarks ni de otros modelos comparables con especificaciones recogidas en la información proporcionada.

## Limitaciones y advertencias

- Requiere hardware muy específico: una GPU NVIDIA Blackwell SM120 de 96 GiB. No es ejecutable en A100, H100 ni GPU consumer; la portabilidad a otras arquitecturas no está soportada.
- Licencia Tencent HY License con cláusula "other": es imprescindible revisar el texto antes de cualquier uso comercial o redistribución.
- Los pesos no se publican en formatos estándar (safetensors, GGUF); solo se ofrece el runtime core firmado, lo que limita la inspección y la integración con herramientas habituales.
- El runtime depende de las imágenes Docker de terceros publicadas por timothysu, con firma del publisher; no es un canal de distribución oficial de Tencent.
- El comportamiento multilingüe real no está medido: la calibración se hizo sobre seis lenguas, pero no hay evaluaciones publicadas por idioma.
- Riesgo de alucinación no evaluado; no se reportan benchmarks de fidelidad ni de generación de código.
- La cuantización NVFP4 en expertos y MXFP8 en proyecciones densas implica pérdida potencial de precisión en tareas sensibles, pese a las proyecciones BF16 exactas preservadas.
- El tamaño del repositorio (226,2 GB) y la necesidad de 64 GiB de RAM host pueden ser un cuello de botella en entornos de despliegue modestos.
- Las etiquetas think admiten control de esfuerzo, pero no hay garantías publicadas sobre consistencia del razonamiento en modo `low`.
- No hay datos de throughput en decodificación ni de latencia p99 en concurrencia, imprescindibles antes de dimensionar un despliegue en producción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/timbuksu/Hy4.1-flash-NVFP4-FLARE)
- [Modelo base fuente](https://huggingface.co/timbuksu/Hy4.1-flash-NVFP4-FLARE-src)
- [Modelo original Tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
- [Licencia Tencent HY](https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE)
- [Repositorio hyperflare-inference](https://github.com/timothysu/hyperflare-inference)
- [Guía del NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html#configuring-docker)

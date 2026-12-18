# wclin/DenSpark

## Resumen

DenSpark es un GGUF derivado de Qwen4-35B-A3B, publicado por el usuario wclin, que integra tres LoRA sobre la cuantización Unsloth UD-Q4_K_M del modelo base: LPFchan Multilingual-Fix v3.2 (corrección de chino tradicional), Pi-Agent v4 (refuerzo de tool calling para agentes de codificación) y Baguvics langleak-fix v1.0 (corrección de fugas de idioma). El resultado es un único archivo de unos 32,8 GiB con arquitectura MoE (`qwen4exp`) de 41 bloques y 256 expertos (8 activos más experto compartido), con atención híbrida Gated-DeltaNet y atención completa cada 4 capas.

El modelo es multimodal nativo (texto, imagen y vídeo), aunque el codificador visual se distribuye aparte como `mmproj-F16.gguf` (858 MiB, F16), siguiendo el diseño estándar de los GGUF de Qwen4. La ventana de contexto declarada alcanza 1.048.576 tokens, con un indexador disperso de top_k=2048, Hyper-Connection y una cabeza de borrador MTP de 1 capa. Se distribuye bajo licencia Apache-2.0, igual que sus cuatro componentes.

Su relevancia radica en que agrupa en un solo archivo tres ajustes post-entrenamiento orientados a casos concretos (chino tradicional correcto, tool calling robusto y ausencia de fugas de idioma) que normalmente habría que aplicar por separado. No obstante, el propio autor reconoce que la verificación del combinado de las tres LoRA es parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE): 41 bloques, 256 expertos (8 activos + experto compartido), atención híbrida Gated-DeltaNet + atención completa cada 4 capas, indexador disperso top_k=2048, Hyper-Connection, cabeza MTP de 1 capa |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | 1.048.576 tokens (declarada) |
| Tipos de cuantizacion | Q4_K (GGUF `file_type=15`), calibración imatrix de Unsloth (632 entradas / 93 chunks); el codificador visual va en F16 |
| Idiomas soportados | No disponible (la model card menciona chino tradicional y corrección de fugas de idioma, sin listado oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único `DenSpark.gguf`, 35.184.586.816 bytes ≈ 32,8 GiB, 912 tensores) + `mmproj-F16.gguf` (858 MiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `qwen4exp`, un transformer con mezcla de expertos de 256 expertos y 8 activos más un experto compartido. Combina capas Gated-DeltaNet (atención lineal recurrente) con atención completa cada 4 capas, un indexador disperso con top_k=2048 para gestionar el contexto largo, Hyper-Connection entre capas y una cabeza de predicción multi-token (MTP) de 1 capa que actúa como borrador para decodificación especulativa. El modelo base es Qwen/Qwen4-35B-A3B y el pipeline es `image-text-to-text`.

El proceso de construcción es un "bake" de tres LoRA sobre la cuantización UD-Q4_K_M de Unsloth (dos shards fusionados): LPFchan Multilingual-Fix v3.2, que solo modifica `output.weight` con rank 37 para corregir la mezcla de chino simplificado y tradicional; Pi-Agent v4, que actúa sobre atención, Gated-DeltaNet y MLP de expertos compartidos para reforzar el tool calling en agentes de codificación; y Baguvics langleak-fix v1.0, que toca 130 tensores para corregir fugas de idioma. Las tres LoRA son Apache-2.0. La plantilla de chat Jinja (≈11,6 KB) va embebida y se aplica automáticamente con `llama.cpp --jinja`; las recomendaciones de muestreo integradas son temp=1.0, top_k=20 y top_p=0.95.

## Capacidades

- Generación de texto y razonamiento, con etiquetas think activables (la model card indica que las respuestas de prueba incluyen la marca `[Start thinking]`).
- Capacidad multimodal nativa: entrada de texto, imagen y vídeo, siempre que se cargue `mmproj-F16.gguf` junto al modelo principal.
- Tool calling y function calling reforzados mediante la LoRA Pi-Agent v4, orientada a agentes de codificación y entornos de terminal (tag `terminal-bench`).
- Razonamiento agéntico multi-paso y uso de herramientas en cadena.
- Chino tradicional corregido (sin mezcla con simplificado) y mitigación de fugas de idioma.
- Contexto muy largo: hasta 1.048.576 tokens declarados, con indexador disperso para eficiencia.
- Decodificación especulativa mediante la cabeza MTP incluida en la arquitectura.
- Modo conversacional con plantilla de chat Jinja embebida.

## Casos de uso

- Agentes de codificación en terminal: la LoRA Pi-Agent v4 refuerza el tool calling, de modo que el modelo puede encadenar comandos de shell, edición de archivos y ejecución de tests dentro de un bucle agéntico; es adecuado porque el ajuste se hizo específicamente sobre trazas de agentes de codificación.
- Atención al cliente en chino tradicional: la corrección de LPFchan v3.2 elimina la mezcla simplificado/tradicional, lo que hace viable un asistente en zh-TW sin post-procesado lingüístico.
- Análisis de documentos extensos: con 1.048.576 tokens de contexto y el indexador disperso top_k=2048, se pueden procesar contratos, informes o bases de código completas en una sola pasada.
- Procesamiento de imágenes y vídeo: cargando `mmproj-F16.gguf` se pueden hacer preguntas sobre capturas, diagramas o fotogramas de vídeo, útil para soporte técnico con capturas de pantalla.
- Pipelines de automatización con herramientas: el soporte de function calling permite integrar el modelo en flujos que consultan APIs, bases de datos o sistemas internos mediante llamadas estructuradas.
- Despliegue local en hardware de consumo de gama alta: al ser un único GGUF Q4_K de 32,8 GiB, cabe en equipos con 48 GB de memoria unificada (el autor reporta 43–51 t/s en un M4 Pro de 48 GB), lo que permite uso offline sin GPU de datacenter.
- Asistentes multilingües con control de fugas: la LoRA langleak-fix reduce la aparición de fragmentos en el idioma equivocado, relevante en entornos donde el idioma de salida debe ser estricto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta una prueba de humo de inferencia con la versión de doble LoRA: respuestas factuales correctas, aparición de la marca `[Start thinking]` y una velocidad de aproximadamente 43–51 tokens/s en un M4 Pro de 48 GB. No hay cifras de MMLU, HumanEval, GSM8K ni Terminal-Bench.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo principal ocupa 32,8 GiB; sumando `mmproj-F16.gguf` (858 MiB) y el espacio de trabajo del contexto, se recomienda un mínimo de 40–48 GB de memoria total para uso multimodal con contexto moderado.
- GPU de datacenter: A100 80 GB, H100 80 GB o similares pueden cargar el modelo completo con margen amplio; también cabe en GPUs de 48 GB (A6000, L40S).
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090) sin descargar capas a RAM del sistema; en equipos con 48 GB de memoria unificada (Apple M4 Pro 48 GB) funciona según el autor a 43–51 t/s.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server` con `--jinja` y `--mmproj`), vLLM y Ollama (estos últimos detectan automáticamente el `mmproj` del mismo directorio según la model card).
- Latencia y throughput: único dato disponible, 43–51 t/s en M4 Pro 48 GB; no hay mediciones en GPU.
- Advertencia de memoria: el autor menciona un límite de memoria de 507 en oMLX/Splash y recomienda no tener otro modelo de 33 GB residente simultáneamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DenSpark (wclin) | 56,4B totales / 3B activos (metadatos) | 1.048.576 | Apache-2.0 | GGUF Q4_K con tres LoRA fusionadas; multimodal con mmproj aparte |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | 1.048.576 (según la model card de DenSpark) | Apache-2.0 | Modelo original sin los ajustes de chino tradicional, tool calling ni langleak |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_M) | 35B-A3B | No disponible | Apache-2.0 | Cuantización de referencia sobre la que se construye DenSpark; sin LoRA |
| Qwen4-35B-A3B + LoRA individuales | 35B-A3B | No disponible | Apache-2.0 | Requiere aplicar cada LoRA por separado; DenSpark las agrupa en un archivo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Verificación incompleta: el autor declara explícitamente que faltan la medición sistemática de mezcla de chino tradicional en la versión de tres LoRA, las pruebas específicas de tool calling y cualquier validación por terceros del combinado de las tres LoRA.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; el único control es una prueba de humo con cuatro sondas.
- Sesgos: no hay información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento del modelo base.
- Idiomas: no se publica el listado oficial de idiomas soportados; los ajustes se centran en chino tradicional e inglés, por lo que el rendimiento en otros idiomas no está verificado.
- Contexto: la ventana de 1.048.576 tokens es declarada, pero no se aportan mediciones de calidad de recuperación a longitudes extremas.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar que cada LoRA componente mantenga efectivamente esa licencia en su repositorio original.
- Hardware: el tamaño (32,8 GiB) impide su uso en GPUs de consumo de 24 GB sin offloading, lo que degrada la latencia.
- Multimodalidad: sin `mmproj-F16.gguf` el modelo no procesa imágenes; el archivo debe descargarse y cargarse explícitamente en `llama.cpp`.
- Repositorio: el modelo figura como `gated: true` en la model card, lo que puede requerir aceptar condiciones de acceso en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/wclin/DenSpark
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA A (LPFchan Multilingual-Fix): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA B (Pi-Agent): https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA C (langleak-fix): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA

# smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-GGUF

## Resumen

Plato v2.5 ShortThink es una cuantización GGUF de la familia Muse-Glimmer 1.5 de 30B, publicada por el usuario smoothovalrock sobre los pesos base `meta-models/Muse-Glimmer-1.5-30B` y su variante `INT4`. El modelo es multimodal (pipeline `image-text-to-text`) y está orientado a razonamiento con modo de pensamiento corto ("ShortThink"), programación, tool calling y decodificación especulativa mediante un drafter emparejado de tipo DFlash-2.

La release se organiza en tres niveles de cuantización (9,60 GiB para 12-16 GB de VRAM, 11,79 GiB en IQ3_M para 16 GB y 14,61 GiB en INT4-Q4_K para 24 GB o más), más un proyector de visión `mmproj`, un adaptador LoRA de 5,46 MiB para actualizar instalaciones previas de la versión v2 sin redescargar el modelo completo y un sidecar opcional de control de fases Harmony.

Su relevancia práctica radica en que permite desplegar un modelo de 30B con visión y razonamiento en GPUs de consumo mediante cuantizaciones de 3,63 a 4,50 bits por peso, manteniendo las matrices de embeddings y de salida en Q4_K idénticas entre niveles para compartir un único drafter especulativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (según el modelo base; detalles internos no disponibles en la model card) |
| Parámetros totales | Etiqueta 30B en el nombre del repositorio; el recuento no está verificado y no se infiere tamaño a partir de él |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32 768 tokens en la configuración de ejemplo (`-c 32768`) |
| Tipos de cuantización | INT4-Q4_K (4,50 BPW), IQ3_M (3,63 BPW, `imatrix`), EvoPress-12GB (uniformidad no definida, no uniforme en FFN) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MITNC-1.0 (MIT + No Claude) para los deltas, drafter, harnesses y model card de Clifford Swartz; pesos base Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, LM Studio y Ollama), más LoRA GGUF y sidecar GGUF |

Detalles adicionales de los artefactos:

| Archivo | Tamaño | VRAM objetivo | Descripción |
|---|---:|---|---|
| `...INT4-Q4_K.gguf` | 14,61 GiB | 24 GB o más | Troncal principal en INT4 nativo, `gs=256` uniforme |
| `...IQ3_M.gguf` | 11,79 GiB | 16 GB | Cuantización `imatrix`; mantiene los 106 tensores GQA K/V, embeddings y cabeza en Q4_K |
| `...EvoPress-12GB.gguf` | 9,60 GiB | 12-16 GB | Cuantización no uniforme de las FFN; mantiene las 262 matrices de atención, embeddings y cabeza en Q4_K |
| `dflash-...-Q4_K.gguf` | 1,75 GiB | Todos los troncales v2.5 | Drafter especulativo DFlash-2 de bloques paralelos de 15 tokens |
| `mmproj-...-INT4.gguf` | 1,55 GiB | Visión opcional | Proyector multimodal `ViT-G/14` |
| `lora-SEAL-ShortThink-Glimmer15-r1.gguf` | 5,46 MiB | Usuarios de v2 | Adaptador `--lora` con `scale=1.0` |
| `shortthink-phase-gated-...-s068.gguf` | 3,99 MiB | llama.cpp-glimmer15 | Sidecar opcional de control de fases Harmony |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base más allá de indicar que se trata de un modelo multimodal con atención GQA (menciona 106 tensores GQA de clave/valor y 52 capas de atención en el contexto del análisis de capas), una pila de 38 matrices MLP `ffn_down` en las capas `L=[8..45]`, y una cabeza de salida `output.weight[200007, 328]` compatible con la plantilla de chat Harmony. El entrenamiento original de `Muse-Glimmer-1.5-30B` queda fuera del alcance de esta model card, que describe únicamente el post-procesado.

El trabajo técnico de esta release es un ajuste de la dirección latente interna denominado "circular-reflection direction", proyectado sobre las 38 matrices `ffn_down` sin tocar ninguna de las 52 capas de atención y sin aplicar prohibiciones superficiales de tokens (no hay listas de bloqueo de palabras como "Wait" o "Actually"). Se evita además la promoción de precisión mixta Q8_0 que añadiría unos 4,8 GB al archivo. Acoplado a ello se incluye un guardián discreto de 4 bits `QACD` de 2 filas (7 488 bytes) sobre `output.weight` para el canal Harmony. El drafter DFlash-2 se destiló sobre 1 800 trazas de `v2.5-ShortThink` y alcanza 7,105 a 7,558 tokens aceptados por ronda, con 13,99 de 16 en llamadas paralelas de herramientas ATEM.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento corto ("ShortThink", etiquetas think embebidas en la plantilla Harmony con `reasoning_effort` ajustable, por defecto "medium" = 32).
- Programación y asistencia de código.
- Llamada a herramientas (tool calling), incluidas llamadas paralelas con la plantilla Harmony.
- Capacidad multimodal imagen-texto mediante el proyector `ViT-G/14` (`mmproj`), activable como opción.
- Decodificación especulativa nativa con drafter DFlash-2 emparejado, con bloques paralelos de hasta 15 tokens.
- Ajuste de fase Harmony opcional mediante sidecar (`to=self`).
- Comportamiento "uncensored" / "heretic" declarado en los tags del autor.
- Idioma: solo inglés.

## Casos de uso

- Asistente de programación en local: con 32 768 tokens de contexto y soporte de tool calling, el modelo puede resolver tareas multi-paso (leer ficheros de un repositorio, aplicar parches) mediante un agente conectado a herramientas de ejecución, ejecutándose en una RTX 4090 con la cuantización INT4-Q4_K.
- Atención al cliente automatizada con imágenes: el proyector de visión permite al modelo interpretar capturas, fotos de tickets o documentación escaneada junto con el texto de la conversación en inglés.
- Análisis documental con contexto largo: los 32K tokens permiten procesar informes o pliegos completos en una sola pasada; la cuantización EvoPress-12GB permite ejecutarlo en GPUs de 12 GB con latencia mayor.
- Agentes de automatización con llamadas paralelas: el drafter DFlash-2 mejora el throughput en flujos donde el agente emite hasta 16 llamadas de herramienta en paralelo, reduciendo el tiempo de turno.
- Prototipado de razonamiento rápido: el modo ShortThink reduce la longitud de la cadena de pensamiento, útil en pipelines de clasificación o extracción donde el coste de tokens de razonamiento debe acotarse.
- Punto de entrada en LM Studio, Ollama o llama-server: los valores de muestreo (`temp=0.6`, `top_k=40`, `top_p=0.95`, `min_p=0.01`) están embebidos en los GGUF, de modo que el despliegue funciona con los valores calibrados sin configuración adicional.
- Evaluación de investigación sobre ablation ("heretic"/"uncensored"): útil para estudiar el efecto de proyectar direcciones internas sobre el comportamiento de rechazo, dado que la release documenta exactamente qué matrices fueron modificadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas del drafter especulativo: 7,105 a 7,558 tokens aceptados por ronda y 13,99 de 16 en llamadas paralelas ATEM.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GB con la cuantización EvoPress-12GB, 16 GB con IQ3_M y 24 GB o más con INT4-Q4_K; verificar en la máquina destino mediante el tamaño real de los AQL en la modelo técnico.
- GPUs objetivo por tier: EvoPress-12GB para GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); IQ3_M para 16 GB (RTX 4080, RTX 5080, A4000); INT4-Q4_K para 24 GB o más (RTX 3090, RTX 4090, A6000, L40S).
- Complementos opcionales: el proyector `mmproj` añade 1,55 GiB y el drafter 1,75 GiB de VRAM extra sobre el tier elegido.
- Cabe en GPU de consumo: sí, en 12 GB o más con EvoPress-12GB.
- Opciones de despliegue: `llama-server`/llama.cpp (comando documentado con `--spec-type draft-dflash`, `-ngl 999 -ngld 999 -fa on -c 32768 -ub 512 -ctk f16 -ctv f16 --jinja`), LM Studio (ejecutable ya publicado por el autor), Ollama y OpenWebUI. Como fuente de LGB ha sido la opción predeterminada de tiempo.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; la única referencia de velocidad es la tasa de aceptación del drafter (7,1-7,6 tokens por ronda).

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Visión | Licencia | Cuantizaciones disponibles |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B Plato v2.5 ShortThink (este) | Etiqueta 30B, 9,6-14,6 GiB en GGUF | 32 768 tokens en la configuración de ejemplo | Sí (`mmproj` ViT-G/14) | MITNC-1.0 para deltas; base Apache-2.0 | Q4_K, IQ3_M, EvoPress no uniforme |
| `smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF` (versión v2) | Mismo troncal base | No disponible | Sí | Igual que la actual (mismo autor) | GGUF v2, sin el modo ShortThink destilado |
| `SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF` | Mismo troncal base | No disponible | No disponible | No disponible | GGUF (sin cuantificación EvoPress) |
| `CBNCBN` (lessthink SEAL) | No disponible | No disponible | No disponible | No disponible | No disponible |

Diferencias relevantes: frente a la versión v2, esta release añade el ajuste ShortThink sobre 38 matrices `ffn_down`, el drafter DFlash-2 v5 y el sidecar de fases; frente a la variante de SummonGovernance, evita la promoción a Q8_0 de precisión mixta (unos 4,8 GB extra) y no utiliza bloqueos superficiales de tokens.

## Limitaciones y advertencias

- El modelo solo está entrenado y validado en inglés; el rendimiento en castellano u otros idiomas no está documentado.
- El nombre indica 30B pero el recuento de parámetros no está verificado en la model card; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- Es un modelo derivado con modificaciones que eliminan direcciones internas y con etiquetas "uncensored"/"heretic": el comportamiento de rechazo ante peticiones dañinas se reduce y puede desviarse del original; en producción de cara al usuario conviene añadir filtros propios.
- Riesgo de alucinación estándar en modelos de este tamaño, no cuantificado por falta de benchmarks publicados.
- La licencia MITNC-1.0 ("No Claude") prohíbe explícitamente el uso relacionado con Claude; revisar el fichero LICENSE antes de un despliegue comercial. Los pesos base siguen siendo Apache-2.0.
- El drafter especulativo solo funciona con `llama.cpp` que soporte `--spec-type draft-dflash`; versiones antiguas no lo cargarán correctamente.
- La cuantización IQ3_M a 3,63 BPW introduce mayor degradación de calidad que INT4-Q4_K; no hay evaluaciones publicadas que cuantifiquen esa pérdida.
- El repositorio tiene 0 descargas y 0 likes y fue creado en la misma fecha que se consulta; no hay evidencia de uso en comunidad que permita valorar estabilidad.
- Los troncales completos, el `mmproj` y el drafter se alojan en un repositorio hermano, no en este; quien descargue solo este repositorio obtendrá únicamente los adaptadores y sidecars.

## Enlaces

- Repositorio Hugging Face de esta release: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-GGUF
- Repositorio hermano con los GGUF completos, drafter y mmproj: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Trabajo previo de CBNCBN (lessthink SEAL): https://huggingface.co/CBNCBN
- Trabajo previo de SummonGovernance: https://huggingface.co/SummonGovernance/Muse-Glimmer-1.5-30B-abliterated-short-thinking-GGUF
- Licencia MITNC-1.0: archivo LICENSE dentro del repositorio

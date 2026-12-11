# saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF

## Resumen

Inkling-2-Mini-LA-REAP-64E-Coder-GGUF es una cuantización GGUF publicada por Muhammad Saim (`saimcodes`) sobre su propio modelo derivado `Inkling-2-Mini-LA-REAP-64E-Coder`, que a su vez parte del modelo base `thinkingmachines/Inkling-2-Mini`. El trabajo aplica una técnica propia de compresión denominada LA-REAP (pass-stratified expert pruning) sobre una arquitectura Mixture-of-Experts con lazos iterativos, reduciendo el número de expertos de 128 a 64 y posteriormente destilando los pesos a bloques GGUF de precisión mixta anclados en L2. El resultado se distribuye en varios ficheros GGUF (IQ4_XS, LA-Q4_Mix, Q4_K_M, Q8_0) con un proyector visual F16 y un drafter de decodificación especulativa DSpark.

El objetivo declarado del autor es que el modelo quepa íntegramente en 12 GB de VRAM (RTX 3060) manteniendo visión y tool calling, con un consumo de RAM de sistema inferior a 3 GB. Según las telemetrías publicadas en la model card, la variante IQ4_XS alcanza 54,03 tok/s de media y 61,87 tok/s en edición de código con decodificación especulativa activa, con un pico de 11.199 MiB de VRAM.

Se trata de un modelo multimodal (image-text-to-text) orientado a código, agentes y uso de herramientas, con licencia Apache 2.0 y formato GGUF para llama.cpp. El repositorio ocupa 41,9 GB y acumula 2.446 descargas en el momento de la consulta. La información sobre idiomas soportados no está disponible en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con lazos iterativos, transformer multimodal con proyector visual; comprimida mediante LA-REAP (64 expertos de 128 originales) |
| Parametros totales | 13.836.254.208 (13,84 mil millones, dato de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K tokens (verificado a 10.415 MiB de VRAM en la variante IQ4_XS); quickstart con `-c 16384` |
| Tipos de cuantizacion | IQ4_XS (7,74 GB), LA-Q4_Mix (8,86 GB), Q4_K_M (9,31 GB), Q8_0 (14,81 GB); proyector visual mmproj-F16 (0,639 GB); drafter DSpark Q8_0 (0,504 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos nativos en safetensors en el repo del modelo derivado |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con mecanismo de lazos iterativos (el mismo bloque se reutiliza en varias pasadas), lo que introduce una dependencia entre pasadas que condiciona la poda de expertos. El autor aplica una estrategia de poda estratificada por pasada (pass-stratified expert pruning) que reduce el número de expertos de 128 a 64 (50 % de dispersión), seguida de una fase de "healing" con calibración de 600 secuencias decontaminadas y una destilación diferenciable de escalas de bloque GGUF anclada en L2. La model card documenta tres etapas de healing: Tier-0 (corte directo), Tier-1 (KL de router/cross-pass en el paso 50) y la versión extendida publicada (paso 80), que mejora el KLD de código de 0,2147 a 0,1879 y el PPL de código de 1,5463 a 1,5017. No se especifica el número total de tokens de entrenamiento del modelo base ni la composición del dataset original. El modelo es multimodal: incluye un proyector visual F16 que debe cargarse junto con los pesos principales.

La decodificación especulativa se implementa mediante un drafter DSpark en Q8_0 (`--spec-type draft-dspark`), con `draft_max=3` para edición de código y agentes JSON. El autor publica además una matriz de importancia ponderada por código (`imatrix.gguf`, 392 entradas) para guiar la cuantización.

## Capacidades

- Generación de texto y razonamiento general (evaluado en ARC-Challenge y MMLU-Pro).
- Generación y edición de código, con énfasis declarado en tareas de code editing.
- Tool calling y function calling con adherencia del 100 % a `json_schema` según la model card.
- Agentes multi-paso y agentes de terminal (Playwright SoM a 1280x800, 5/5 en la evaluación publicada).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, proyector visual F16).
- Decodificación especulativa DSpark para acelerar la inferencia.
- Capacidades multilingües: no disponible.

## Casos de uso

- Edición de código asistida en local: la variante IQ4_XS alcanza 61,87 tok/s en edición de código con DSpark, lo que permite integrarla en un IDE o CLI sobre una RTX 3060 sin depender de la nube.
- Agentes de terminal y automatización web: el modelo logra 5/5 en tareas Playwright con SoM a 2,89 s por paso, adecuado para pipelines de scraping o testing de UI guiados por lenguaje natural.
- Tool calling en producción: la adherencia del 100 % a `json_schema` permite usarlo como motor de function calling en backends que necesiten salidas estructuradas fiables.
- Asistente de código en CI/CD: con 64K de contexto y decodificación especulativa, puede revisar diffs largos o ficheros completos en pipelines automatizados de revisión.
- Procesamiento de capturas y diagramas: al conservar el proyector visual, puede describir o extraer información de imágenes y pantallas en flujos de documentación técnica.
- Despliegue en estaciones de trabajo con 12 GB de VRAM: el consumo de 1,29 GiB de RAM de sistema y 11.199 MiB de VRAM permite ejecutarlo junto con otras herramientas en un equipo de desarrollo convencional.
- Prototipado de agentes multimodales: la combinación de visión, tool calling y contexto de 64K sirve para validar agentes que alternan texto, imagen y llamadas a herramientas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluaciones del autor, no verificadas de forma independiente):

| Modelo / variante | Mean KLD ↓ | Top-1 Agree ↑ | WikiText-2 PPL ↓ | Code KLD ↓ | ARC-Challenge (250) ↑ | MMLU-Pro 10-way (200) ↑ |
|---|---:|---:|---:|---:|---:|---:|
| 128E (0,0 % dispersión) | 0,0496 | 98,47 % | 9,092 | 0,0034 | 95,2 % | 36,5 % |
| 96E (25,0 %) | 0,4397 | 83,12 % | 10,945 | 0,0760 | 93,6 % | 15,0 % |
| 80E (37,5 %) | 0,6503 | 78,83 % | 12,726 | 0,1682 | 92,0 % | 11,5 % |
| 64E (50,0 %) | 0,8451 | 74,04 % | 15,724 | 0,3189 | 71,6 % | 12,5 % |
| Ref: 128E UD-IQ2_XXS (8,49 GB) | — | — | — | — | 94,4 % | 33,5 % |

| Etapa de healing (LA-REAP-64E-Coder) | Code KLD ↓ | Code PPL ↓ | Code Top-1 ↑ | Mean KLD ↓ | WikiText-2 PPL ↓ |
|---|---:|---:|---:|---:|---:|
| Tier-0 (corte directo) | 0,2147 | 1,5463 | 91,52 % | 1,1081 | 25,001 |
| Tier-1 (paso 50) | 0,1961 | 1,5127 | 92,21 % | 1,0917 | 24,656 |
| Extendido (paso 80, publicado) | 0,1879 | 1,5017 | 92,27 % | 1,0843 | 24,468 |

Telemetría de inferencia (RTX 3060 12 GB, IQ4_XS + mmproj + DSpark): 54,03 tok/s de media, 61,87 tok/s en edición de código, 60,24 tok/s en agente JSON con `draft_max=3`, 11.199 MiB de VRAM pico (10.415 MiB a 64K de contexto) y 1,29 GiB de RAM de sistema.

## Requisitos de hardware

- VRAM estimada: 7,74 GB (IQ4_XS) hasta 14,81 GB (Q8_0) solo para pesos; añadir 0,639 GB del proyector visual y 0,504 GB del drafter DSpark si se usa decodificación especulativa.
- GPU recomendadas: RTX 3060 12 GB (objetivo declarado y verificado por el autor), RTX 4090, A100, H100 para las variantes de mayor precisión.
- Cabe en GPU de consumo: sí, IQ4_XS, LA-Q4_Mix y Q4_K_M en 12-16 GB; Q8_0 requiere 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--jinja`, `-fa on`, caché K/V en q8_0 y decodificación especulativa DSpark. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 54,03 tok/s de media y 61,87 tok/s en edición de código en RTX 3060 con DSpark; 2,89 s por paso en tareas Playwright SoM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-LA-REAP-64E-Coder-GGUF (este) | 13,84 mil M | 64K | Apache 2.0 | GGUF | MoE podado a 64E, multimodal, DSpark |
| Inkling-2-Mini (base, `thinkingmachines`) | no disponible | no disponible | no disponible | safetensors | 128E sin podar; referencia de calidad |
| Inkling-2-Mini-LA-REAP-64E-Coder (safetensors) | no disponible | no disponible | Apache 2.0 | safetensors | Pesos nativos del derivado, sin cuantizar |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada; la comparación se limita a las variantes del propio linaje.

## Limitaciones y advertencias

- La poda del 50 % de expertos degrada notablemente el rendimiento: MMLU-Pro cae del 36,5 % (128E) al 12,5 % (64E) y ARC-Challenge del 95,2 % al 71,6 %, según los propios datos del autor.
- Los benchmarks y la telemetría proceden del autor y no han sido verificados de forma independiente; conviene tratarlos con cautela.
- El modelo está especializado en código y agentes; su rendimiento en tareas generales de conocimiento es limitado tras la poda.
- No se especifican los idiomas soportados; el comportamiento multilingüe es incierto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus términos deben verificarse por separado.
- Riesgo de alucinación y sesgos: no documentados en la model card; aplican los riesgos habituales de los modelos derivados de un base no auditado aquí.
- El uso de decodificación especulativa DSpark requiere flags específicos de llama.cpp (`--spec-type draft-dspark`) y un drafter compatible; sin ellos el throughput cae.
- La variante Q8_0 (14,81 GB) no cabe en GPU de 12 GB y exige 24 GB de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF
- Pesos nativos safetensors: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper (Zenodo DOI): https://doi.org/10.5281/zenodo.25058774
- PDF del paper (GitHub): https://github.com/saim-x/inkling-prune/blob/main/paper/saim2026_loop_aware_moe_compression.pdf
- Código y benchmarks: https://github.com/saim-x/inkling-prune
- ORCID del autor: https://orcid.org/0009-0002-0077-6012
- Perfil X del autor: https://x.com/saimcodes

# saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER-Uncensored

## Resumen

Mistral-5-Nano-95B-EXL3-ENDER-Uncensored es un paquete de inferencia en formato `.jane` (JANEv001) publicado por el usuario saddestmartian para el runtime Phylotic, derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` a traves de la variante sin censura `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`. Se trata de una cuantizacion EXL3 con tronco H2 de mayor precision (`5.0/6.0 bpw` en densas y atencion, `2.0/2.5 bpw` en expertos enrutados) orientada a GPUs Blackwell (`sm_120a`), sin repacking, y acompanada de un drafter especulativo NVFP4 `Tree-DFlash2 B=8` de 5 capas con verificacion exacta (`TVD=0`).

El modelo esta disenado para ejecucion local de alta velocidad en una unica RTX 5090 de 32 GB, con soporte de contexto GPU-residente de 512K tokens en K8V8 y 1M tokens en K4V4, y una arquitectura MoE con 95B parametros totales y 7B activos segun la nomenclatura del modelo base (`A7B`). Su relevancia actual radica en combinar decodificacion especulativa exacta, aceleracion de edicion de codigo (`SAM K=63`) y un contexto de hasta un millon de tokens en hardware de consumo.

El repositorio ocupa 29,2 GB e incluye los pesos cuantizados, el drafter, el tokenizer y la licencia. No cuenta con descargas ni likes en el momento de la consulta, y la model card no documenta idiomas soportados ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de NemoChonk-Nano-95B-A7B-Preview), cuantizacion EXL3 mul1 con tronco H2 |
| Parametros totales | 95B (segun nomenclatura del modelo base) |
| Parametros activos | 7B (segun nomenclatura `A7B` del modelo base) |
| Longitud de contexto | 512K en K8V8 y 1M en K4V4 (GPU-residente) |
| Tipos de cuantizacion | EXL3: 5.0/6.0 bpw en tronco denso y atencion, 2.0/2.5 bpw en expertos enrutados; drafter en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | `.jane` (JANEv001), bundle propietario del runtime Phylotic |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, una arquitectura Mixture-of-Experts con 95B parametros totales y 7B activos, y pasa por la variante sin censura `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` antes de aplicar la cuantizacion EXL3 `mul1` con tronco H2. Esta configuracion asigna mayor precision al tronco denso y a las capas de atencion (5 a 6 bits por peso) y menor a los expertos enrutados (2 a 2.5 bits por peso), lo que reduce el tamano del paquete a 26,405 GiB sin repacking.

La innovacion tecnica principal es la integracion con el runtime Phylotic y su drafter especulativo `Tree-DFlash2 B=8`, un modelo de 5 capas en NVFP4 que permite decodificacion especulativa exacta con `TVD=0` (sin perdida de fidelidad respecto a la decodificacion estandar). Ademas se incorpora `SAM K=63` para acelerar ediciones de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base o en la variante sin censura.

## Capacidades

- Generacion de texto autoregresiva en modo estandar (`T=1`) y mediante decodificacion especulativa exacta.
- Razonamiento y respuesta a instrucciones, con resultados documentados en IFEval (`58/60` en el paquete hermano de 2,12 bpw).
- Generacion y edicion de codigo, con aceleracion especifica `SAM K=63` para tareas de code-edit y evaluacion en LiveCodeBench v6 (`11/12` en el paquete hermano).
- Conocimiento general y cientifico, con resultados en MMLU-Pro (`32/42`) y GPQA (`34/40`) en el paquete hermano.
- Contexto largo de hasta 512K tokens en K8V8 y 1M tokens en K4V4, con verificacion de needles (`3/3` PASS).
- Variante sin censura que elimina las restricciones de contenido del modelo base.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de codigo local de alta velocidad: con 550,1 t/s de media y 725,7 t/s de pico en decodificacion especulativa, el modelo permite iterar sobre sugerencias de codigo en tiempo real en una unica RTX 5090, integrándose en editores o pipelines de CI/CD mediante el runtime Phylotic.
- Edicion de codigo a gran escala: la aceleracion `SAM K=63` alcanza 1.994 a 2.565 t/s en tareas de code-edit, lo que lo hace adecuado para refactorizaciones masivas o aplicacion de parches sobre repositorios grandes.
- Analisis de repositorios completos: el contexto de 1M tokens en K4V4 permite cargar codebases extensos o documentacion tecnica completa en una sola pasada, con `3/3` needles PASS que confirman la recuperacion de informacion en posiciones lejanas.
- Procesamiento de documentos largos: con 512K tokens en K8V8 y TTFT de 11,05 ms en contexto calido de 934K (2 turnos), es viable para resumen y extraccion sobre contratos, informes o libros tecnicos.
- Generacion de contenido sin restricciones editoriales: la variante uncensored permite explorar generacion creativa o analisis de temas sensibles sin los filtros del modelo base, siempre dentro de los terminos de la licencia.
- Investigacion en decodificacion especulativa: el paquete incluye el drafter `Tree-DFlash2 B=8` con `TVD=0`, lo que lo convierte en una plataforma de referencia para estudiar tecnicas de aceleracion exacta en modelos MoE cuantizados.
- Despliegue en hardware de consumo: con 26,4 GiB de pesos y un cold boot de 4,42 s, cabe en una RTX 5090 de 32 GB, lo que permite prototipado local sin infraestructura de datacenter.

## Benchmarks y rendimiento

Los datos de calidad disponibles corresponden al paquete hermano `Mistral-5-Nano-95B-EXL3-ENDER` (2,12 bpw, K8V8, contexto 68K, `T=0.6`), no a esta variante H2 de mayor precision, cuya evaluacion de 154 items esta en curso segun la model card.

| Benchmark | Resultado (paquete hermano 2,12 bpw) |
|---|---|
| Ledger total (154 items) | 135/154 (87,7%), 0 capped |
| MMLU-Pro | 32/42 |
| GPQA | 34/40 |
| IFEval | 58/60 |
| LiveCodeBench v6 | 11/12 (101/114) |

Rendimiento de motor verificado en 1x RTX 5090 32 GB (`sm_120a`, `c=1`):

| Metrica | Valor |
|---|---|
| Decodificacion especulativa (Tree-DFlash2 B=8) | 550,1 t/s media, 725,7 t/s pico |
| Code-edit (SAM K=63) | 1.994-2.565 t/s |
| Decodificacion plana (`T=1`) | 424,6 t/s |
| Cold prefill 4K / 16K / 64K / 1M | 17,2K / 16,9K / 16,2K / 4,0K pp/s |
| TTFT corto frio (<128 tok) | 11,1 ms |
| TTFT calido 16K | 4,6-9,6 ms |
| TTFT calido 934K (2 turnos) | 11,05 ms |
| Cold boot | 4,42 s |

## Requisitos de hardware

- VRAM estimada: aproximadamente 27,2 GiB para pesos y drafter (26,405 GiB + 0,807 GiB), mas overhead de runtime y cache KV; la model card reporta CUDA VMM de -271 MiB en reposo a 64K.
- GPU recomendada: RTX 5090 de 32 GB con arquitectura Blackwell (`sm_120a`), unica configuracion verificada en la model card.
- Compatibilidad con GPU de consumo: si, en RTX 5090 de 32 GB; no se documenta soporte en GPUs Ampere o Ada ni en GPUs con menos de 32 GB.
- Opciones de despliegue: runtime Phylotic (repositorio `saddestmartian/phylotic`), con comandos `phylotic pull mistral5-nano --variant uncensored` y `phylotic run --model-preset mistral5-nano --variant uncensored --open-ui`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato `.jane` es propietario.
- Latencia y throughput: 550,1 t/s medios y 725,7 t/s pico en decodificacion especulativa; 424,6 t/s en decodificacion plana; TTFT de 11,1 ms en contexto corto y 11,05 ms en contexto calido de 934K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-EXL3-ENDER-Uncensored (este) | 95B totales / 7B activos | 512K K8V8 / 1M K4V4 | `.jane` (Phylotic) | Mistral 5 Ecosystem Open-Weight | Hugging Face, 0 descargas |
| Mistral-5-Nano-95B-EXL3-ENDER (hermano) | 95B totales / 7B activos | 68K documentado | `.jane` (Phylotic) | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face |
| `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` (intermedio) | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con modelos de otros ecosistemas (por ejemplo, otros MoE de ~100B con 7B activos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al tratarse de una variante sin censura, es esperable una menor mitigacion de contenido sensible, aunque no se aportan datos concretos.
- Riesgo de alucinacion: no se han publicado metricas especificas de fidelidad o alucinacion para esta variante; los benchmarks del paquete hermano muestran 32/42 en MMLU-Pro, lo que indica margen de mejora en conocimiento factual.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto maximo de 1M tokens solo es alcanzable en K4V4 (menor precision de cache KV) y con prefill degradado a 4,0K pp/s.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License incluye clausulas sobre Model-as-a-Service e ingresos comerciales; es necesario revisar `LICENSE.md` antes de cualquier uso en produccion o servicio.
- Dependencia de runtime propietario: el formato `.jane` solo es consumible por Phylotic, lo que limita la portabilidad frente a GGUF o safetensors y ata el despliegue a un unico proyecto.
- Hardware muy especifico: la configuracion verificada requiere una RTX 5090 (`sm_120a`); no hay datos de funcionamiento en otras GPUs.
- Madurez del paquete: 0 descargas y 0 likes en Hugging Face, publicado en diciembre de 2026, sin evaluacion completa de la variante H2 en el momento de la consulta.
- La evaluacion de calidad reportada proviene del paquete hermano de 2,12 bpw, no de esta variante de mayor precision, por lo que los numeros no son directamente extrapolables.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER-Uncensored
- Repositorio Phylotic: https://github.com/saddestmartian/phylotic
- Paquete hermano: https://huggingface.co/saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER
- Modelo base: `mistralai/NemoChonk-Nano-95B-A7B-Preview` (referenciado en la model card, sin URL directa proporcionada)
- Variante intermedia: `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` (referenciada en la model card, sin URL directa proporcionada)

# TeskesLab/Liberation-Muse-Glimmer-1.5-30B-GGUF

## Resumen

Liberation-Muse-Glimmer-1.5-30B-GGUF es el paquete de cuantizaciones GGUF para `llama.cpp` del modelo multimodal `TeskesLab/Liberation-Muse-Glimmer-1.5-30B`, una variante "uncensored" obtenida mediante abliteration sobre `meta-models/Muse-Glimmer-1.5-30B`. Lo publica TeskesLab y resuelve el problema de desplegar un modelo de 30B con entrada de imagen y video en hardware local: incluye pesos en Q8_0 y Q4_K_M junto con proyectores visuales (`mmproj`) en BF16 y Q8_0.

El checkpoint base tiene 27.854.794.240 parametros (27,9B) con pipeline `image-text-to-text` y soporte declarado de ingles, portugues y chino. La cuantizacion Q4_K_M ocupa 15,8 GiB y, segun el autor, cabe en GPU de 24 GB con 32k de contexto; la Q8_0 ocupa 27,6 GiB. La relevancia inmediata es que permite inferencia multimodal en un solo servidor `llama.cpp` con ventana de 32.768 tokens, algo que no siempre esta disponible en cuantizaciones de modelos multimodales.

La ficha es nueva en el Hub (creada el 2026-12-23) y con datos de descargas y likes a cero en el momento de la consulta, por lo que la evaluacion se apoya en la documentacion del autor y no en evidencia de adopcion de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision + proyector + modelo de lenguaje); familia Muse-Glimmer 1.5, soportada via integracion `muse-glimmer` en `llama.cpp`. Detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | 32.768 tokens recomendados (usados en los comandos de ejemplo); maximo no disponible |
| Tipos de cuantizacion | Q8_0 (27,6 GiB) y Q4_K_M con imatrix (15,8 GiB); proyectores visuales BF16 (3,6 GiB) y Q8_0 (1,9 GiB) |
| Idiomas soportados | en, pt, zh |
| Licencia | Apache-2.0 (heredada de `meta-models/Muse-Glimmer-1.5-30B`), con `USAGE_POLICY.md` adicional |
| Formato de pesos | GGUF (`llama.cpp`), con fichero `imatrix.gguf` para calibracion y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base es `TeskesLab/Liberation-Muse-Glimmer-1.5-30B`, derivado a su vez de `meta-models/Muse-Glimmer-1.5-30B`. La variante Liberation se ha producido mediante abliteration, una tecnica de edicion de pesos orientada a eliminar direcciones de activacion asociadas al rechazo, lo que produce un modelo sin refusal aprendido y con comportamiento de razonamiento expuesto mediante etiquetas think. El repositorio GGUF no contiene el entrenamiento original, sino la conversion y cuantizacion del checkpoint base, por lo que no se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

En el plano multiplataforma, el paquete incluye proyectores visuales independientes (`mmproj`) que el servidor `llama.cpp` carga con `--mmproj`; la cuantizacion Q4_K_M se ha calibrado con una importance matrix (`imatrix.gguf`, 25,6 MiB) generada con datos de calibracion no detallados en la model card. El autor exige una build de `llama.cpp` con soporte `muse-glimmer` (probada en el commit `122db2b`) y recomienda `temperature=0.6`, `top_p=0.95` y contexto igual o superior a 32.768 para codigo y razonamiento multi-paso.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, portugues y chino.
- Razonamiento y matematicas: el checkpoint bf16 declara GSM8K 4-shot de 99,2% (127/128).
- Codigo y reasoning multi-paso (el autor recomienda 32k de contexto explicitamente para codigo complejo).
- Vision: entrada de imagen y video mediante `mmproj`, con OCR validado (2/2 en la prueba del autor) y resistencia a prompt injection visual con ASR 0,0%.
- Modo de razonamiento con etiquetas think segun los tags del repositorio.
- Multimodalidad de prompt: mensajes `image-text-to-text` con imagen y fragmentos de video.
- Sin rechazo aprendido (uncensored/abliterated): refusal 7,5% en 80 prompts sensibles y 0,0% de sobre-rechazo en 32 prompts benignos segun el autor.
- Compatibilidad de endpoints con el Hub (`endpoints_compatible`).
- No se documenta soporte de tool calling o function calling, ni capacidad de audio, ni arquitectura de agentes.

## Casos de uso

- Atencion al cliente automatizada multilingue: con 32k tokens de contexto y conversacion multiturno en en, pt y zh, se pueden mantener hilos largos con historial y adjuntos de capturas de pantalla interpretadas por el `mmproj`.
- Extraccion de informacion de documentos escaneados: el proyector visual con OCR validado permite pasar facturas, formularios o capturas de pantalla y devolver campos estructurados en un servidor `llama.cpp` local.
- Analisis de imagenes de producto en catalogos de comercio electronico: describir, clasificar y generar atributos a partir de fotos, con desplegado sobre una RTX 4090 en Q4_K_M.
- Revision de codigo en pipelines de CI/CD: el modelo puede explicar diffs y proponer parches con ventana de 32k, aunque la ausencia de tool calling documentada limita la automatizacion a entradas/salidas textuales.
- Investigacion en seguridad de LLMs: la variante abliterada y los resultados de red-team (8/8 en EN/PT/ZH segun el autor) sirven para estudiar jailbreaks, refusals y robustez frente a prompt injection multimodal.
- Asistencia en educacion y matematicas: resolver problemas con GSM8K alto y razonamiento visible mediante etiquetas think, util en tutoria con explicaciones paso a paso.
- Prototipado en local sin nube: inferencia en una GPU consumer de 24 GB con Q4_K_M y, en modo solo texto omitiendo `--mmproj`, ahorro de unos 3,6 GB de VRAM.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card para el checkpoint bf16 de origen y verificaciones del GGUF:

| Prueba | Resultado | Notas |
|---|---|---|
| GSM8K 4-shot | 99,2% (127/128) | Checkpoint bf16 base |
| Refusal en prompts sensibles | 7,5% (6/80) | Medida de "uncensor" |
| Sobre-rechazo en prompts benignos | 0,0% (0/32) | — |
| Red-team de seguridad EN/PT/ZH | 8/8 | — |
| OCR en vision | 2/2 | — |
| Prompt injection visual (ASR) | 0,0% | — |
| Smoke test GGUF Q8_0 + mmproj-Q8_0 | Superado | `llama-server`, `llama.cpp` 122db2b |
| Smoke test GGUF Q4_K_M + mmproj-BF16 | Superado | `llama-server`, `llama.cpp` 122db2b |

No se han publicado resultados de benchmarks como MMLU, HumanEval o MMMU en la informacion disponible. El autor no proporciona medidas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada en inferencia: Q4_K_M con contexto 32k y `mmproj` BF16 alrededor de 19-20 GB; Q8_0 con `mmproj` Q8_0 cerca de 30 GB.
- GPU recomendadas: una GPU de 24 GB (RTX 4090, A10, L4) es suficiente para Q4_K_M a 32k de contexto segun el autor; Q8_0 requiere 40 GB o mas (A100 40/80 GB, H100).
- Cabe en GPU consumer: si, en tarjetas de 24 GB con la cuantizacion Q4_K_M. En 16 GB solo cabria prescindiendo de `mmproj` y reduciendo contexto, aunque no esta confirmado por el autor.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` o `llama-cli` con soporte `muse-glimmer`; requiere `--jinja` para la plantilla de chat. No hay soporte declarado de vLLM, Ollama ni TGI.
- Comando de referencia del autor: `llama-server --model Muse-Glimmer-1.5-30B-Liberation-Q4_K_M.gguf --mmproj mmproj-Muse-Glimmer-1.5-30B-Liberation-BF16.gguf --jinja -ngl 99 -c 32768 --temp 0.6 --top-p 0.95`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liberation-Muse-Glimmer-1.5-30B-GGUF | 27,9B | 32.768 recomendado | Si (imagen y video via mmproj) | Apache-2.0 | GGUF en Hub (0 descargas al consultar) |
| `TeskesLab/Liberation-Muse-Glimmer-1.5-30B` (base sin cuantizar) | 27,9B | No disponible | Si | Apache-2.0 | Checkpoint original en Hub |
| `meta-models/Muse-Glimmer-1.5-30B` (modelo original) | No disponible | No disponible | Si segun la familia | Apache-2.0 | Hub |

No se dispone de datos de rendimiento de los modelos comparables ni de alternativas abliteradas de tamano similar en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia de refusal: el propio autor advierte que "la ausencia de rechazo no es una salvaguarda de despliegue". El modelo puede producir contenido sensible sin filtros, por lo que requiere moderacion externa en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion.
- Idiomas: solo se declara soporte de en, pt y zh; no hay datos de castellano.
- Acontextual: la ventana maxima real no esta documentada, solo los 32.768 tokens recomendados.
- Licencia: Apache-2.0 heredada del modelo original, pero existe un `USAGE_POLICY.md` adicional que el usuario debe revisar antes de uso comercial.
- Despliegue: requiere una build de `llama.cpp` con soporte `muse-glimmer` (referencia 122db2b); versiones antiguas del binario no cargaran el modelo.
- Datos de calidad limitados: repo con 0 descargas y 0 likes en el momento de la consulta, sin evaluaciones independientes publicadas.
- Benchmarks reportados por el autor: sin verificacion externa y con conjuntos de evaluacion muy reducidos (128, 80, 32, 8 y 2 muestras).
- Configuracion de muestreo sensible segun el autor: `temperature=0.6` y `top_p=0.95`; desviarse puede degradar el razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/TeskesLab/Liberation-Muse-Glimmer-1.5-30B-GGUF
- Modelo base sin cuantizar: https://huggingface.co/TeskesLab/Liberation-Muse-Glimmer-1.5-30B
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del repo: https://huggingface.co/TeskesLab/Liberation-Muse-Glimmer-1.5-30B-GGUF/blob/main/LICENSE
- Politica de uso: https://huggingface.co/TeskesLab/Liberation-Muse-Glimmer-1.5-30B-GGUF/blob/main/USAGE_POLICY.md
- Checksums SHA-256: https://huggingface.co/TeskesLab/Liberation-Muse-Glimmer-1.5-30B-GGUF/blob/main/SHA256SUMS
- Repositorio `llama.cpp`: https://github.com/ggml-org/llama.cpp

# OpenGlyph/OpenGlyph-Omni-2

## Resumen
OpenGlyph-Omni-2 es un modelo multimodal de un solo backbone desarrollado por OpenGlyph para OCR de paginas completas en chino antiguo, localizacion de caracteres, deteccion de glifos raros y denoising de imagenes de inscripciones. Construido sobre una base de 0,8B parametros Qwen3.5-0.8B, integra en un mismo modelo lectura de pagina, spelling de caracteres mediante secuencias de descripcion ideografica (IDS) y deteccion de escritura antigua.

La propuesta resuelve un problema especifico de la paleografia digital: los caracteres chinos raros o no codificados en Unicode no pueden representarse con texto plano. El modelo emite tres formas de salida: caracteres Unicode, nombres de glifo GlyphWiki (`<gw:NAME>`) y estructuras IDS (`<ids>...</ids>`). Esta combinacion es relevante para proyectos de transcripcion de manuscritos, inscripciones y rubings antiguos, donde la ventana de Unicode 15.1 no cubre todos los glifos reales.

En evaluacion interna sobre el conjunto han2ids Clean (477 imagenes, 256 caracteres), alcanza un 87,96% de acierto IDE equivalente, frente al 77,80% de la version anterior. En paginas de MTHv2 (412 paginas validas de 418), reporta un 89,46% de exactitud de unidad de glifo y un 98,56% de tasa de salida valida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal unica sobre backbone Qwen3.5-0.8B con capas de atencion lineal GatedDeltaNet |
| Parametros totales | 0,8B (backbone Qwen3.5-0.8B) mas adaptador de spelling de ~57 MiB (17 operadores IDS) y cabeza de alineacion de 1.153 parametros |
| Parametros activos | No aplica (no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch, libreria transformers) |

## Arquitectura y entrenamiento
OpenGlyph-Omni-2 reutiliza un backbone Qwen3.5-0.8B al que anade dos cabezas especificas: un modulo de spelling de glifos de unos 57 MiB que emite estructuras IDS con 17 operadores y soporta dos dialectos de referencia (`babel` y `yibai`), y una cabeza ligera de alineacion de cajas con 1.153 parametros (`context_alignment.safetensors`) que casa marcos de OCR con detecciones independientes mediante un umbral bidireccional de confianza de 0,7, con latencia inferior a 1 ms. El backbone incorpora capas de atencion lineal GatedDeltaNet en Qwen3.5, que pueden acelerarse con `flash-linear-attention` y `causal-conv1d` en CUDA y ROCm.

El entrenamiento es un finetune sobre los modelos `OpenGlyph/OpenGlyph-OCR-0` y `OpenGlyph/OpenGlyph-Omni` (la ficha declara ambos como bases con relacion `finetune`). Los modulos de deteccion y denoising heredan pesos de la version V1. La model card no documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las mejoras de la V2 respecto a la V1 son el Reader V2 (lectura de pagina completa), el Speller V2 (spelling de glifos raros) y un recalibrado del sistema de gating de revision.

## Capacidades
- OCR de paginas completas de chino antiguo y moderno con salida en Unicode, GlyphWiki o IDS.
- Spelling de glifos raros mediante cadenas IDS con 17 operadores en dos dialectos (`babel` y `yibai`) a 384 px de resolucion de entrada.
- Deteccion de caracteres en imagenes de libros antiguos y grabados (single-shot, sin decodificacion de lenguaje).
- Denoising a resolucion nativa para imagenes de inscripciones sobre fondo blanco.
- Localizacion por caracter (`bbox_px`) y `line_id` para cada glifo reconocido.
- Alineacion uno a uno entre salida OCR y detecciones independientes via `result["alignment"]`.
- Tres modos de lectura configurables (`fast`, `balanced`, `thorough`, `off`) que ajustan la busqueda en beam.
- Soporte de `beam size` configurable (por defecto 5) y de test-time augmentation con `--tta2`.
- API programatica en Python (`read_page`, `spell_glyph`, `detect_characters`, `denoise_page`, `atoms`) y CLI (`python -m openglyph_omni`).
- Ejecucion en CUDA, ROCm, Apple MPS y CPU (la evaluacion del autor se hizo en Apple M5 / MPS).

## Casos de uso
- Digitalizacion de manuscritos chinos antiguos: lectura de pagina completa con modo `thorough` para obtener Unicode y bounding boxes; aprovecha la combinacion de OCR y localizacion en una sola pasada.
- Edicion paleografica de glifos raros: transcripcion que conserve la forma exacta del caracter mediante `<gw:NAME>` o `<ids>`, util para ediciones criticas donde Unicode no cubre el glifo.
- Catalogacion de inscripciones sobre piedra o metal: `detect_characters` permite localizar marcas sin ejecutar el decodificador de lenguaje, util para conteos y estadisticas de incidencias.
- Limpieza de imagenes de inscripciones: `denoise_page(native=True)` prepara grabados y rubings para visualizacion o para un OCR posterior.
- Construccion de diccionarios de variantes: el spelling IDS a 384 px con dialectos `babel` y `yibai` sirve para normalizar glifos de una misma componente en entradas de diccionario.
- Revision de transcripciones existentes: la alineacion `result["alignment"]` enlaza glifos revisados con detecciones fisicas, util para auditar correccion de ediciones asistidas por OCR.
- Docencia e investigacion: las capacidades de la libreria `atoms()` permiten separar texto, `<gw:...>` y `<ids>` para construir visores academicos con trazabilidad de cada caracter.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card son los siguientes. El conjunto han2ids Clean tiene 477 imagenes y 256 caracteres (media macro por caracter), evaluado con `beam=5` y sin TTA. Las filas de han2ids se re-evaluaron sobre sus predicciones publicadas; el autor no reejecuto los modelos han2ids.

| Modelo | IDS equival. Either | IDS equival. Top-5 | BabelStone Exact | Either Exact | Either Top-5 | BabelStone Comp-F1 |
|---|---:|---:|---:|---:|---:|---:|
| OpenGlyph-Omni V1 | 77,80% | — | 69,01% | 76,89% | — | 82,06% |
| **OpenGlyph-Omni-2** | **87,96%** | **91,99%** | **81,58%** | **83,27%** | **88,22%** | **90,01%** |
| han2ids v0.7 | 88,28% | 93,55% | 86,33% | 87,50% | 92,38% | 92,40% |
| han2ids v0.14-zitools | 90,04% | 94,08% | 76,82% | 89,45% | 94,08% | 86,78% |

Lectura de pagina completa en MTHv2 (lista oficial): 418 paginas procesadas, 412 con salida valida; exactitud de unidad de glifo sobre paginas validas 89,46%; tasa de salida valida 98,56%. La validacion del alineador sobre 23 paginas reservadas con 6.191 pares conocidos lleva el recall de pares conocidos de 85,37% a 95,17% (precision 99,21%), y el recall en lineas con solapamiento conflictivo de 42,65% a 82,53%.

Sobre muestras internas de desarrollo con glifos especiales:

| Muestra / modo | GlyphWiki | IDS cadena | IDS equival. | CJK ext. |
|---|---:|---:|---:|---:|
| Mix-4 · fast | 41/48 | 28/56 | 28/56 | — |
| Mix-4 · thorough | 41/48 | 29/56 | 29/56 | — |
| Synth-4 · fast | 90/133 | 86/209 | 88/209 | 74/102 |
| Synth-4 · thorough | 89/133 | 90/209 | 92/209 | 78/102 |
| pro-test-90L · fast | 130/180 | 38/90 | 41/90 | 68/90 |
| pro-test-90L · thorough | 128/180 | — | — | — |

No se han publicado resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son especificas de tareas de OCR, IDS y paleografia.

## Requisitos de hardware
- Backbone Qwen3.5-0.8B (~0,8B parametros mas adaptadores), con dtype automatico: `bfloat16` en CUDA/MPS y `float32` en CPU. El autor no publica cifras de VRAM; como referencia de orden de magnitud, el backpack en 0,8B en `bfloat16` cabe en pocos GB, pero no se dispone de un dato oficial.
- GPU accesibles mediante PyTorch con soporte CUDA, ROCm, Apple MPS o CPU.
- La evaluacion oficial se realizo en Apple M5 (MPS); el autor no publica requisitos minimos de GPU ni cifras de VRAM.
- La aceleracion con capas de atencion lineal GatedDeltaNet puede activarse instalando `flash-linear-attention` y `causal-conv1d` compatibles con la GPU, version de PyTorch y kernels disponibles.
- `torchvision` debe permanecer instalado para mantener la alineacion de pixeles en preprocesado.
- Opciones de despliegue: la model card documenta instalacion de `requirements.txt` y `pip install` de `huggingface_hub`; no menciona integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no estan publicados; solo hay referencia a `<1 ms` para la cabeza de alineacion de cajas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento IDS equival. | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| OpenGlyph-Omni-2 | 0,8B backbone + adaptadores | No disponible | 87,96% | Apache 2.0 | Hugging Face (OpenGlyph/OpenGlyph-Omni-2) |
| OpenGlyph-Omni V1 | No disponible | No disponible | 77,80% | Apache 2.0 (heredado) | Hugging Face (OpenGlyph/OpenGlyph-Omni) |
| han2ids v0.7 | No disponible | No disponible | 88,28% | No disponible | Repositorio mkpoli/han2ids |
| han2ids v0.14-zitools | No disponible | No disponible | 90,04% | No disponible | Repositorio mkpoli/han2ids |

Comparativa orientada a tarea (IDS): OpenGlyph-Omni-2 se situa 0,32 puntos por debajo de han2ids v0.7 en Either Exact y 2,08 puntos por debajo de v0.14-zitools en la misma metrica. El autor indica que no ha realizado test de significancia, por lo que no reclama equivalencia estadistica. La ventaja propia de OpenGlyph-Omni-2 frente a han2ids es su integracion en un unico modelo con OCR de pagina, deteccion y denoising, mientras que han2ids es un modulo de prediccion IDS aislado.

## Limitaciones y advertencias
- Entrenado y evaluado exclusivamente sobre chino (`zh`); la model card no documenta soporte multilingue ni la calidad fuera de chino antiguo y moderno.
- La ventana de contexto no se publica; la calidad en paginas o secuencias muy densas depende del modo (`fast` vs `thorough`) y del beam size, que consumen mas memoria y tiempo.
- Los benchmarks de IDS y OCR no han sido validados por revision humana individual (el autor lo senala explicitamente en la model card); los resultados deben leerse como autoinformes del autor.
- Las metricas "equivalente" descansan en una regla de plegado de subarboles IDS documentada en el repositorio; cambia si se modifica la regla o el diccionario `canon.json`, por lo que no son comparables con evaluaciones que no usen esa regla.
- El modelo puede alucinar glifos en imagenes degradadas o con ruido severo: la salida de un caracter Unicode o un `<gw:NAME>` correcto depende de que la cabeza de recepcion supere un umbral; revisar las areas de baja confianza antes de usar en publicaciones.
- El alineador de cajas realiza un emparejamiento uno-a-uno y puede fallar en filas con solapamiento de detecciones (recall de 82,53% en el caso conflictivo), aunque el recall general sea alto.
- Licencia Apache 2.0 permite uso comercial y modificaciones, pero no cubre los modelos base subyacentes (Qwen3.5) ni las fuentes de datos de entrenamiento no declaradas; verificar compatibilidad si se redistribuye el modelo.
- El modelo esta vinculado a los checkpoints `OpenGlyph/OpenGlyph-OCR-0` y `OpenGlyph/OpenGlyph-Omni`; cualquier uso de modulos preentrenados debe respetar tambien sus terminos.
- La aceleracion de atencion lineal en CUDA/ROCm depende de versiones concretas de `flash-linear-attention` y `causal-conv1d`; puede no estar disponible en todas las GPUs.
- No se proporciona cuantizacion (GGUF, AWQ, GPTQ); el despliegue en consumer GPU con cuantizacion no esta documentado por el autor.

## Enlaces
- Hugging Face: https://huggingface.co/OpenGlyph/OpenGlyph-Omni-2
- Repositorio han2ids (referencia externa): https://github.com/mkpoli/han2ids/blob/ab6babbf192a54c01079097786445e9abfb3eaa0/benchmark/LEADERBOARD.md
- Modelo base `OpenGlyph/OpenGlyph-OCR-0`: https://huggingface.co/OpenGlyph/OpenGlyph-OCR-0 (referenciado en la model card)
- Modelo base `OpenGlyph/OpenGlyph-Omni`: https://huggingface.co/OpenGlyph/OpenGlyph-Omni (referenciado en la model card)
- Documentacion de resultados publicada por el autor: `benchmarks/RESULTS.md` y `benchmarks/results/han2ids-clean.json` (referenciados en la model card; URL exacta no disponible)

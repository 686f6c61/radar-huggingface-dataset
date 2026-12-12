# YourHighnessLA/L0xRE-Qwen4-35B-A3B-Mid

## Resumen

L0xRE-Qwen4-35B-A3B-Mid es una cuantización GGUF de alta precisión del modelo Qwen4-35B-A3B, publicada por el usuario YourHighnessLA bajo el ecosistema de runtime L0xRE v0.1.8. El objetivo declarado es ofrecer una versión "peso-residente" del modelo base que quepa íntegramente en GPUs de 16 GB o más (para contextos de 512K y 1M tokens), y que pueda ejecutarse también en una RTX 3060 de 12 GB mediante descarga de expertos MoE a CPU (`--cpu-moe`) con un camino rápido de prefill para el MoE (Option B).

El paquete incluye el cuerpo y la cabeza del modelo en mayor precisión, una tabla PLE n-gram cuantizada a Q5_1 mapeada en host, un modelo borrador especulativo DFlash2 en Q6_K y un proyector de visión BF16 que se carga bajo demanda. Según la model card, el cuerpo y la cabeza ocupan aproximadamente 12,06 GiB y alcanzan una perplejidad de 7,3992, lo que sitúa la cuantización en un compromiso entre tamaño y fidelidad respecto al modelo original.

Es relevante porque combina tres piezas poco habituales en un mismo paquete GGUF: decodificación especulativa con un draft model dedicado (DFlash2, `n_max=3`), soporte de contexto de hasta 1M de tokens y un proyector de visión BF16 separado. Todo ello bajo licencia Apache 2.0 y con artefactos verificables mediante SHA256SUMS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B); detalles internos no disponibles |
| Parametros totales | 395.158.784 (según safetensors del repo); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (512K y 1M soportados según la model card) |
| Tipos de cuantizacion | GGUF con mezcla de bits: cuerpo/cabeza en mayor precisión (~12,06 GiB), PLE n-gram en Q5_1, draft model en Q6_K, proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards principales + draft model + mmproj + SHA256SUMS + build receipt JSON) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, número de expertos, mecanismo de atención), por lo que esos datos se consideran no disponibles en la información proporcionada.

La innovación principal de esta ficha no está en el entrenamiento (no se ha reentrenado el modelo) sino en el empaquetado para inferencia: se separa el cuerpo y la cabeza en mayor precisión del resto de componentes, se incluye una tabla PLE n-gram (Q5_1) mapeada en host para reducir presión de VRAM, se añade un draft model DFlash2 Q6_K para decodificación especulativa con `--spec-draft-n-max 3`, y se ofrece un proyector de visión BF16 cargable bajo demanda. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto conversacional (el tag `conversational` está presente en el repo).
- Razonamiento y matemáticas: heredado del modelo base; sin datos específicos de benchmarks en la información disponible.
- Generación de código: presumible por el modelo base, pero no confirmado en la model card.
- Visión: soportada mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`, que se carga bajo demanda.
- Contexto largo: hasta 1M tokens, lo que habilita tareas de recuperación y razonamiento sobre documentos extensos.
- Decodificación especulativa: integrada mediante el draft model DFlash2 Q6_K.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Multilingüismo: no disponible.

## Casos de uso

- Análisis de documentos extensos: con hasta 1M tokens de contexto, el modelo puede procesar informes anuales, expedientes legales o bases de código completas en una sola pasada, sin necesidad de chunking agresivo.
- Despliegue en estación de trabajo con GPU de 16 GB: el paquete está diseñado para operar con el cuerpo y la cabeza residentes en VRAM en configuraciones de 512K y 1M, lo que permite usar el modelo en un equipo de sobremesa con una GPU de gama alta de consumo.
- Inferencia en RTX 3060 de 12 GB: mediante `--cpu-moe` y el camino rápido de prefill MoE (Option B), el modelo puede ejecutarse en GPUs de 12 GB descargando expertos a CPU, lo que lo hace viable en hardware de gama media.
- Asistentes conversacionales de contexto largo: el tag `conversational` y la ventana de 1M permiten mantener conversaciones multi-turno con memoria extensa de la sesión.
- Procesamiento de imágenes con descripción textual: el proyector BF16 permite tareas de visión-lenguaje (descripción, VQA, extracción de información de capturas o documentos escaneados), cargándolo solo cuando se necesita.
- Aceleración de la generación con draft model: en escenarios de baja latencia (chat interactivo, autocompletado), la decodificación especulativa DFlash2 con `n_max=3` puede reducir el tiempo por token respecto a la decodificación estándar.
- Entornos con requisitos de verificabilidad: los artefactos incluyen SHA256SUMS y un build receipt JSON, lo que facilita la auditoría de la cadena de cuantización en pipelines regulados.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es la perplejidad del cuerpo y la cabeza de la cuantización: PPL 7,3992. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Valor |
|---|---|
| Perplejidad (cuerpo + cabeza, cuantización Mid) | 7,3992 |
| Tamano cuerpo + cabeza | ~12,06 GiB |
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada: ~12,06 GiB para cuerpo y cabeza; el paquete completo en disco ocupa 30,6 GB (dos shards GGUF de ~13,0 GB y ~14,3 GB, más draft model de ~0,31 GB y proyector de visión de ~0,84 GB).
- Configuración recomendada: GPU con 16 GB o más de VRAM para operación completamente residente en GPU con contextos de 512K y 1M.
- Configuración mínima: RTX 3060 de 12 GB mediante `--cpu-moe` (expertos MoE en CPU) y Option B MoE prefill fast-path.
- GPUs recomendadas: no se especifican modelos concretos más allá de la RTX 3060 y el umbral de 16 GB; por tamaño, cabría esperar RTX 4080/4090, RTX 5080/5090, A100, H100, entre otras, aunque no está confirmado en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB, con `--cpu-moe`) y en GPUs de 16 GB o más (residente en GPU).
- Opciones de despliegue: requiere el runtime L0xRE v0.1.8 o superior. No se confirma compatibilidad con llama.cpp, Ollama, vLLM o TGI en la información disponible, aunque el tag `endpoints_compatible` sugiere algún grado de compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| L0xRE-Qwen4-35B-A3B-Mid | 35B totales / 3B activos (MoE) | Hasta 1M | Apache 2.0 | GGUF (L0xRE) | Cuantización Mid con draft DFlash2 y proyector de visión BF16 |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | No disponible en esta ficha | Apache 2.0 | safetensors | Modelo original sin cuantizar; referencia de calidad |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 35B totales / 3B activos | Depende de la variante | Apache 2.0 (heredada) | GGUF | No se dispone de datos comparativos de perplejidad en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento (benchmarks) con alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia estricta del runtime L0xRE v0.1.8 o superior: no es un GGUF estándar y puede no cargar en llama.cpp, Ollama u otros motores sin adaptación.
- La model card no documenta sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas; se heredan los del modelo base, que no están descritos en la información disponible.
- El contexto de 1M tokens es una capacidad declarada por el autor; no se han publicado evaluaciones de recuperación en esa longitud (needle-in-a-haystack u otras).
- El rendimiento real de la decodificación especulativa depende del draft model DFlash2 y de la configuración `--spec-draft-n-max 3`; no se han publicado métricas de aceleración.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B por si impone condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- El tamaño del repo (30,6 GB) y la necesidad de mapear la tabla PLE en host implican requisitos de RAM considerables además de la VRAM.
- Verificar siempre los digests contra SHA256SUMS antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Qwen4-35B-A3B-Mid
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime L0xRE: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
- Repositorio o demo del draft model DFlash2: no disponible en la información proporcionada

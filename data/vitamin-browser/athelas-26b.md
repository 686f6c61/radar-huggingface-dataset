# vitamin-browser/athelas-26b

## Resumen

Athelas-26B (`v90-s9`, Harness-10) es un adaptador LoRA de rango 64 desarrollado por vitamin-browser sobre el modelo base `thinkingmachines/Inkling-2-Mini`, orientado específicamente a tareas de ingeniería inversa de código JavaScript y TypeScript: desminificación (deobfuscation), recuperación de nombres de propiedades y reconstrucción de la estructura de ficheros de módulos dentro del pipeline denominado SourceMedic.

El adaptador no es un modelo generalista: su entrenamiento se ha realizado sobre 100 % de código abierto de GitHub con licencias permisivas (MIT, Apache-2.0, BSD e ISC), mediante refuerzo de una sola época con un registro de 61 632 hashes únicos de prompts y sin solapamiento con el conjunto de evaluación ciego (Blind Lockbox). El resultado es un modelo especializado en un nicho muy concreto, donde compite contra su propia versión anterior (`v89-s10`) y no contra modelos de propósito general.

Es relevante ahora porque automatiza una tarea que tradicionalmente requiere trabajo manual o heurísticas frágiles (recuperar nombres significativos y estructura modular de bundles minificados), y porque publica una batería de cinco evaluaciones verificadas con métricas reproducibles de precisión de partición (ARI), cobertura de renombrado y F1 de propiedades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64) sobre modelo base multimodal `thinkingmachines/Inkling-2-Mini`; el repositorio no detalla la arquitectura interna del modelo base |
| Parametros totales | 26B indicados en el nombre del modelo; parámetros del adaptador no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería peft); tamaño del repositorio 31,2 GB |

## Arquitectura y entrenamiento

Athelas-26B se distribuye como un adaptador LoRA de rango 64 compatible con la librería `peft`, pensado para cargarse sobre el modelo base `thinkingmachines/Inkling-2-Mini`. La pipeline declarada en Hugging Face es `image-text-to-text`, lo que indica que el modelo base es multimodal, aunque el adaptador está entrenado para tareas de análisis de código. No se publican detalles sobre el número de capas, cabezas de atención ni tipo de atención del modelo base.

El entrenamiento se realizó con el estado de Tinker `athelas-v90-r64-h10-balanced-oss-step9` (estado y pesos de muestreo publicados en Tinker). Los datos proceden íntegramente de repositorios OSS de GitHub con licencias permisivas (MIT, Apache-2.0, BSD, ISC), con refuerzo de una sola época estricta (`<= 1,00x`) controlado por `r64_seen_ledger.py` con 61 632 hashes únicos de prompt y sin solapamiento con el conjunto Blind Lockbox. El adaptador se corresponde con el commit `25708b5` (Harness-10) del repositorio SourceMedic. No se especifica la composición exacta del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Desminificación de JavaScript y TypeScript: recuperación de nombres significativos para variables, funciones y clases ofuscadas.
- Recuperación de propiedades: identificación de nombres de propiedades de objetos a partir de su uso.
- Reconstrucción de estructura de módulos (Module Architect): propuesta de particiones de ficheros y árboles de módulos a partir de bundles.
- Generación de planes de reconstrucción validables (el benchmark reporta un 85,0 % de planes válidos en Blind Lockbox v1 — Arch).
- Procesamiento de código con cobertura verificada y *soft* F1 (36,65 % y 38,40 % respectivamente sobre Blind Lockbox v1 — Deobf).
- Soporte multilingüe limitado al inglés (`en`).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles para este adaptador, más allá de la modalidad `image-text-to-text` del modelo base.

## Casos de uso

- Auditoría de seguridad de bundles de terceros: el adaptador recupera nombres de funciones y propiedades a partir de código minificado, lo que facilita identificar puntos de entrada, llamadas a red y manejadores de eventos en librerías JavaScript de producción antes de integrarlas.
- Reconstrucción de código fuente para mantenimiento de dependencias abandonadas: a partir de un paquete minificado sin source maps, Athelas-26B propone una partición de módulos y nombres de símbolos que después se revisa manualmente para reincorporar el código al flujo de desarrollo.
- Análisis de impacto de cambios en código legado: al recuperar nombres de propiedades (Property F1 de 47,61 % en Wide Bench), el modelo permite aproximar qué partes de un bundle consumen una propiedad o método concreto antes de modificar una interfaz.
- Generación de source maps aproximados: el pipeline puede producir una propuesta de estructura y nombres utilizables como punto de partida para inspección en el navegador con DevTools, aun admitiendo que la recuperación exacta es baja (Exact Match del 45,50 % en Wide Bench).
- Formación de analistas de malware JavaScript: el adaptador puede servir como asistente que propone nombres y particiones sobre muestras ofuscadas, lo que reduce el tiempo dedicado a renombrar símbolos antes del análisis semántico.
- Integración en pipelines de CI para detectar cambios sospechosos en dependencias: ejecutado sobre bundles minificados, permite comparar estructuras reconstruidas entre versiones y alertar cuando desaparece o aparece una propiedad relevante.
- Estudios de investigación sobre recuperación de información desde código ofuscado: el modelo cuenta con métricas publicadas de partición (ARI 0,4531 sobre 80 ítems `eval_architect`) que permiten reproducir comparativas con otros métodos.

## Benchmarks y rendimiento

| Benchmark | Metrica | v89-s10 (prod previa) | v90-s9 (esta version) | Delta |
|---|---:|---:|---:|---:|
| Blind Lockbox v1 — Arch (40 OSS no vistos) | Mean Reward | 0.3561 | 0.3989 | +0.0428 |
| Blind Lockbox v1 — Arch (40 OSS no vistos) | Valid Plan Rate | 75.0 % | 85.0 % | +10.0 pp |
| Blind Lockbox v1 — Arch (40 OSS no vistos) | Partition ARI | 0.3282 | 0.3589 | +0.0307 |
| Blind Lockbox v1 — Deobf (30 OSS no vistos) | Verified vF1 | 36.30 % | 36.65 % | +0.35 pp |
| Blind Lockbox v1 — Deobf (30 OSS no vistos) | Soft vF1 | 37.92 % | 38.40 % | +0.48 pp |
| Blind Lockbox v1 — Deobf (30 OSS no vistos) | Rename Coverage | 89.62 % | 89.95 % | +0.33 pp |
| Blind Lockbox v1 — Deobf (30 OSS no vistos) | Property F1 | 6.48 % | 7.28 % | +0.80 pp |
| Blind Lockbox v1 — Deobf (30 OSS no vistos) | STRICT Valid | 100.0 % | 100.0 % | 0.0 pp |
| Wide Bench (42 assets) | Verified vF1 | 56.20 % | 57.16 % | +0.96 pp |
| Wide Bench (42 assets) | Soft vF1 | 60.83 % | 61.98 % | +1.15 pp |
| Wide Bench (42 assets) | Exact Match | 44.92 % | 45.50 % | +0.58 pp |
| Wide Bench (42 assets) | Property F1 | 47.61 % | 46.45 % | -1.16 pp |
| Bench-v2 (51 assets + 32 Chrome) | STRICT / Chrome / Collisions | 51/51, 32/32, 10 | 51/51, 32/32, 0 | -1 colisión |
| Bench-v2 (51 assets + 32 Chrome) | Verified vF1 / Coverage | 58.59 % / 98.87 % | 58.32 % / 98.99 % | -0.27 pp / +0.12 pp |
| Chrome v0 (24 casos) | Exact Match / Subtoken F1 | 53.14 % / 59.85 % | 53.26 % / 59.68 % | +0.12 pp / -0.17 pp |
| `eval_architect` (80 ítems no vistos) | ARI / V-measure / Valid | 0.4366 / 0.5952 / 87.5 % | 0.4531 / 0.6038 / 87.5 % | +0.0165 / +0.0086 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia basada en el tamaño del repositorio: 31,2 GB en pesos, lo que implica al menos ~32 GB de VRAM en precisión nativa sin cuantizar y margen adicional para el KV-cache; cuantizaciones oficiales no disponibles.
- GPU recomendadas para carga completa a 26B: A100 40/80 GB, H100 80 GB, o configuraciones multi-GPU en consumer (2× RTX 4090 con 48 GB combinados) si el framework lo permite.
- En GPU de consumo individual: RTX 4090 (24 GB) requeriría cuantización agresiva no publicada por el autor; RTX 3090 (24 GB) en la misma situación; GPUs de 16 GB o menos no son viables a 26B sin cuantización específica.
- Opciones de despliegue: al ser un adaptador LoRA sobre `peft`, debe cargarse junto al modelo base en un stack compatible con Transformers + PEFT; despliegue con vLLM, llama.cpp, Ollama o TGI no está documentado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athelas-26B (v90-s9) | 26B (nombre) | no disponible | LoRA para desminificación JS/TS | apache-2.0 | Hugging Face, 250 descargas |
| Athelas-26B (v89-s10, versión previa) | 26B (nombre) | no disponible | Igual, iteración anterior | apache-2.0 | Estado interno del autor |
| `thinkingmachines/Inkling-2-Mini` (modelo base) | no disponible en la ficha | no disponible | Modelo multimodal general | no disponible | Hugging Face (referenciado como base) |
| `tiktoken` / `source-map` tooling | no aplica | no aplica | Herramientas deterministas de source maps | MIT/Apache varios | npm |

No se identifican en la información disponible otros modelos de la misma categoría (desminificación de JavaScript con LoRA) para una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La Exact Match en Wide Bench es del 45,50 %, y la de recuperación de propiedades (Property F1) del 46–47 %, lo que implica que aproximadamente la mitad de las propuestas de nombre son incorrectas o incompletas; el modelo debe usarse como asistente y no como sustituto de revisión manual.
- La cobertura de renombrado es alta (89,95 % en Blind Lockbox v1 — Deobf), pero la corrección verificada es mucho menor (36,65 % vF1), lo que sugiere propuestas plausibles no necesariamente correctas; existe riesgo de alucinación de nombres plausibles pero inexistentes en el código original.
- Property F1 en Wide Bench ha retrocedido (-1,16 pp) respecto a la versión previa, lo que indica que la mejora global del adaptador no es uniforme en todas las métricas.
- Idiomas soportados limitados al inglés (`en`); comentarios o cadenas en otros idiomas no están explícitamente cubiertos.
- El modelo está ajustado a JavaScript y TypeScript; su uso sobre otros lenguajes o sobre código sin relación con minificación/desminificación probablemente degrada de forma sustancial.
- Los datos de entrenamiento proceden solo de repositorios con licencias permisivas (MIT, Apache-2.0, BSD, ISC); por tanto, puede tener menor cobertura sobre código con licencias copyleft o sobre bundles comerciales.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y el cumplimiento de la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, cuya licencia no está documentada en la información disponible.
- La librería declarada es `peft`; requiere el modelo base y compatibilidad de versiones con Transformers, lo que puede complicar el despliegue en producción respecto a un modelo autónomo con cuantizaciones listas.
- Contexto máximo no documentado: no es posible planificar tareas sobre ficheros o bundles grandes sin verificar empíricamente la ventana disponible.
- Benchmark publicados solo por el autor, sin replicación externa conocida en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/vitamin-browser/athelas-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Tinker training state (pub): `tinker://90b6d47b-d363-5d31-aa91-c384c8f6a4ac:train:0/weights/athelas-v90-r64-h10-balanced-oss-step9-state`
- Tinker sampler weights (pub): `tinker://90b6d47b-d363-5d31-aa91-c384c8f6a4ac:train:0/sampler_weights/athelas-v90-r64-h10-balanced-oss-step9`
- Commit del harness SourceMedic: `25708b5` (Harness-10)

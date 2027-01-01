# pora1245/Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning

## Resumen

Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning es un checkpoint cuantizado a 2 bits (esquema FITQ 2.0, variante `t2` con decodificación especulativa Lightning) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario pora1245. El modelo original tiene unos 30.000 millones de parámetros en BF16 (aproximadamente 60 GB); esta versión comprime el tronco a una media de 2,026 bits por peso y añade un cabezal de salida en 3 bits, con el objetivo de que el modelo completo quepa en GPUs de 8 GB de VRAM en configuraciones de concurrencia C=1..2.

La pieza diferencial es el ajuste de comportamiento sin coste adicional en pesos (`fitq heal`, +0 B): según la model card, recupera el uso de herramientas con base documental, rechaza búsquedas vacías o fallidas (10/10 frente a 0% de la versión FITQ 1.0 t2) y reduce las alucinaciones en coreano y en conocimiento general, alcanzando 96/100 en el test de alucinación y uso de herramientas frente a 92 del BF16 sin tocar. Incorpora además borradores de decodificación especulativa DFlash-2 (`3l` y `5l`) y un sidecar de visión `vision_fq4` de 971 MB que se carga en RAM del host con 0 MiB de VRAM permanente.

Es relevante ahora porque demuestra que un modelo multimodal de 30B puede operar en GPUs consumer de gama media (RTX 3060 de 8 GB) manteniendo el 95,0% de retención de perplejidad del BF16 en inglés y el 93,5% en coreano, con una tasa de flips de alta confianza en coreano del 0,38%, inferior incluso a la variante de 3 bits FITQ 1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); 52 capas de decodificador; cuantización FITQ 2.0 no uniforme con cabezal `lm_head` en `fq3` |
| Parámetros totales | ~30B en el modelo base BF16; componente de visión de 1,92B parámetros |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explícita (la model card mide KL a 16K de contexto; el espacio disponible reportado es de 89,5K tokens en Windows 11 Clean y 126,7K en Linux para C=2 con el borrador `3l`) |
| Tipos de cuantización | FITQ 2.0 (`t2`, media de 2,026 bpw en el tronco), `fq3` en `lm_head`, `fq2`+`fc=fq3`+`Plain8` en drafters, `vision_fq4` en el sidecar de visión; `embed_tokens` (2,505 GiB) y layer norms en BF16 exacto |
| Idiomas soportados | Inglés (`en`), coreano (`ko`) y multilingüe (`multilingual`); el resto de idiomas no está detallado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados); runtime propietario HDLab Lightning con carpeta `engine/` incluida (2,81 MB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-1.5-30B`, un modelo base multimodal de tipo image-text-to-text con 52 capas de decodificador. Sobre él se aplica una cuantización FITQ 2.0 con asignación no uniforme de bits: 2,026 bpw de media en el tronco, `lm_head` en 3 bits (`fq3`) y reasignación de precisión entre las 52 capas del decodificador. El modelo original tiene aproximadamente 60 GB de pesos en BF16; esta versión ocupa un repositorio de 11,3 GB en disco. Los `embed_tokens` (2,505 GiB) y las layer norms se mantienen sin cuantizar en BF16 exacto.

El pipeline de cuantización emplea LDLQ (cuantización de redondeo consciente del Hessiano) para los borradores `DFlash-2` de decodificación especulativa (`fq2` para las proyecciones normales, `fc=fq3` para las proyecciones cuello de botella y `Plain8` para los codebooks de 8 bits, 100,2 MiB de estos últimos que se descargan a RAM del host). Según la model card, los borradores retienen el 94,1% (`3l`) y el 96,2% (`5l`) de la longitud de aceptación del BF16, y el `5l` produce cadenas esperadas un 37,9% más largas que el `3l`. La fase de ajuste `fitq heal` se aplica sin añadir pesos nuevos (+0 B) y actúa sobre el uso de herramientas, el rechazo de búsquedas vacías y la contención factual en coreano, con un guard de inteligencia general en conjuntos de retención. No se detallan en la información disponible el número de tokens de entrenamiento del modelo original, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y procesamiento de texto multimodal (pipeline `image-text-to-text`).
- Visión: codificación de imágenes mediante sidecar `vision_fq4` con 303 capas lineales de visión cuantizadas (1,92B parámetros, 971 MB en disco, 926 MiB en RAM).
- Visión en modo streaming: los pesos de visión permanecen en RAM y usan 0 MiB de VRAM permanente, pidiendo prestados 89,5 MiB del KV tail solo durante la codificación de imagen.
- Decodificación especulativa: borradores nativos DFlash-2 (`3l` y `5l`) con `ddtree` adaptativo (`k=15/7/3`).
- Uso de herramientas con base documental (grounded tool use) y rechazo de resultados de búsqueda vacíos o fallidos (100% en el test de 10 casos).
- Capacidad de abstención ante entidades inexistentes (100% en 25/25) y seguridad en modo ciego (56/56).
- Multilingüe con especial énfasis en inglés y coreano.
- Ejecución en GPUs de 8 GB con C=1..2 concurrentes.

## Casos de uso

- Despliegue en estaciones de trabajo con 8 GB de VRAM: el modelo cabe en GPUs como la RTX 3060 con 5,79 GiB de pesos activos en GPU y 8 GB de capacidad, permitiendo ejecutar un modelo multimodal de 30B en hardware consumer sin offload agresivo a disco.
- Atención al cliente en inglés y coreano: el ajuste `fitq heal` reduce a 0,38% los flips de alta confianza en coreano (menos que la variante de 3 bits) y el modelo tiene comportamiento de abstención ante entidades inexistentes, lo que reduce respuestas fabricadas en conversaciones multi-turno.
- Asistentes con uso de herramientas y búsqueda web: soporta grounded tool use y rechaza explícitamente búsquedas vacías o fallidas, lo que evita que el agente invente resultados cuando la consulta no devuelve datos.
- Procesamiento de imágenes con presupuesto de VRAM estricto: el sidecar `vision_fq4` permite describir o analizar imágenes usando 0 MiB de VRAM permanente, con solo 89,5 MiB prestados del KV tail durante la codificación.
- Investigación en cuantización y decodificación especulativa: los borradores DFlash-2 y los datos comparativos frente a FITQ 1.0 (retención de PPL, tasa de flips, longitudes de cadena) permiten reproducir experimentos de cuantización mixta en GPUs de 8 GB.
- Generación de código y razonamiento con latencia reducida: la decodificación especulativa con `3l` alcanza 89,5K tokens en Windows 11 Clean y 126,7K en Linux bajo C=2, útil en pipelines de asistencia con latencia crítica.
- Evaluación de seguridad y alucinaciones: el comportamiento de rechazo de búsquedas y la abstención ante entidades inexistentes lo convierten en candidato para pruebas de confianza en producción.

## Benchmarks y rendimiento

Datos publicados en la model card (RTX 3060, 8 GB simulados, `rht_int8_kv`, `embed_tokens` en host, `ddtree` adaptativo k=15/7/3, `cached_tokens=0`):

| Métrica | FITQ 1.0 t2 (legado) | FITQ 1.0 t3 (3 bits) | FITQ 2.0 t2 (esta versión) | BF16 baseline |
|---|---:|---:|---:|---:|
| Pesos activos en GPU (C=2) | 5,60 GiB | 9,30 GiB | 5,79 GiB | — |
| Retención de PPL (STD24 / KO16) | 89,9% / 86,0% | 97,3% / 97,5% | 95,0% / 93,5% | 100% |
| Flips de alta confianza en coreano (KO16) | 0,50% | 0,43% | 0,38% | — |
| Alucinación y uso de herramientas (100 ítems) | 83/100 | — | 96/100 | 92/100 |
| Abstención ante entidad inexistente | 60% (15/25) | — | 100% (25/25) | 88% |
| Rechazo de búsqueda vacía/fallida | 0% (0/10) | — | 100% (10/10) | 0% |
| Retención de conocimiento general | 88% (22/25) | — | 100% (25/25) | 96% |
| Pesos GPU del borrador (3l / 5l) | 310 / 718 MiB | 310 / 718 MiB | 337 / 745 MiB | — |
| Sidecar de visión (disco / GPU permanente) | 967 MB / 0 MiB | 967 MB / 0 MiB | 971 MB / 0 MiB | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 5,79 GiB de pesos activos en GPU en la configuración C=2 de 8 GB; los borradores ocupan 337 MiB (`3l`) o 745 MiB (`5l`) adicionales.
- Longitud de contexto máxima con ese presupuesto: 89,5K tokens en Windows 11 Clean y 126,7K en Linux con el borrador `3l` y C=2.
- Sidecar de visión: 926 MiB de RAM del host, con 0 MiB de VRAM permanente y 89,5 MiB temporales desde el KV tail durante la codificación de imagen.
- GPU recomendadas: RTX 3060 de 8 GB (la configuración medida); el modelo está diseñado para GPUs de 8 GB en general. Para variantes de 3 y 4 bits, la model card remite a la suite FITQ 1.0 pensada para GPUs de 12–24 GB o superiores.
- Opciones de despliegue: el runtime propietario HDLab Lightning (`v0.92.1+`, `v0.93.2` recomendado), con carpetas `engine/` y herramientas de compilación `engine/tools/build.py`; no se ofrecen conversiones a vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible (la model card solo reporta tokens de contexto alcanzables y porciones de VRAM, no tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning (este) | ~30B, 2,026 bpw | 89,5K–126,7K con 8 GB | Retención PPL 95,0%/93,5%; alucinación 96/100 | Apache 2.0 | Hugging Face, 220 descargas |
| Muse-Glimmer-1.5-30B-FITQ-Lightning (FITQ 1.0 t2) | ~30B, 2 bpw | No disponible | Retención PPL 89,9%/86,0%; alucinación 83/100 | Apache 2.0 (heredada) | Hugging Face |
| Muse-Glimmer-1.5-30B-FITQ-Lightning (FITQ 1.0 t3) | ~30B, 3 bpw | No disponible | Retención PPL 97,3%/97,5%; requiere 9,30 GiB en GPU | — | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~30B | No disponible | Baseline PPL y 92/100 en alucinación | — | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits introduce pérdida de fidelidad: retención del 95,0% en inglés y 93,5% en coreano; para tareas de código y STEM donde prima la fidelidad de la distribución, la model card recomienda explícitamente las variantes de 3 y 4 bits.
- El modelo está especializado en inglés y coreano; el resto de idiomas soportados no está detallado y pueden degradarse más con la cuantización.
- Riesgo de alucinación inherente al modelo base, mitigado parcialmente por la fase `fitq heal`; los resultados de abstención y rechazo son de conjuntos de prueba reducidos (10, 25 y 56 ítems) y no garantizan comportamiento en producción.
- Requiere el runtime HDLab Lightning propietario (`v0.92.1+`) y una librería Python específica; no hay compatibilidad documentada con vLLM, llama.cpp, Ollama o TGI.
- Los pesos cuantizados usan un formato `FITQ 2.0` específico del runtime; la portabilidad a otras herramientas de inferencia no está garantizada.
- El repositorio incluye una carpeta `engine/` compilada de 2,81 MB que conviene auditar antes de ejecutar en entornos no confiables.
- La integridad del comportamiento "healing" depende del prompt y del contexto de uso; el 96/100 del test de alucinación no equivale a la latencia de la verificación en producción.
- La licencia del modelo base y de esta cuantización es Apache 2.0, pero el runtime HDLab Lightning se distribuye bajo los términos de su repositorio de GitHub y debe revisarse antes de uso comercial.
- Los pesos del sidecar de visión y de los borradores consumen RAM del host (926 MiB y 100,2 MiB de codebooks, respectivamente), por lo que el sistema completo necesita presupuesto de RAM además de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Suite FITQ 1.0 hermana: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-Lightning
- Runtime HDLab Lightning: https://github.com/pora1245/hdlab-Lightning
- Guía del runtime (AGENTS.md): https://github.com/pora1245/hdlab-Lightning/blob/main/AGENTS.md
- README en coreano: README_KO.md (en el repositorio de Hugging Face)

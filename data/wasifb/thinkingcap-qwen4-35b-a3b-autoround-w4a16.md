# wasifb/ThinkingCap-Qwen4-35B-A3B-AutoRound-W4A16

## Resumen

ThinkingCap-Qwen4-35B-A3B-AutoRound-W4A16 es una cuantización de solo pesos del modelo ThinkingCap-Qwen4-35B-A3B, un fine-tune de BottleCap AI sobre Qwen/Qwen4-35B-A3B orientado a reducir la longitud del razonamiento (thinking). La cuantización la publica el usuario comunitario wasifb y emplea AutoRound para los expertos enrutados y cuantización round-to-nearest para las proyecciones de atención y DeltaNet, con el objetivo de que el modelo pueda servirse en una única GPU de 24 GB mediante vLLM.

El modelo es de arquitectura MoE con 35 mil millones de parámetros totales y 3 mil millones activos, e incorpora capas DeltaNet, atención dispersa, hiperconexiones, una tabla n-gram (PLE) y una capa MTP para decodificación especulativa. La ficha técnica detalla el reparto exacto de precisión por componente, las mediciones de error frente a BF16 y las pruebas de servido en vLLM.

La relevancia de este repositorio radica en su enfoque práctico: documenta decisiones de cuantización (INT8 en proyecciones frente a INT4) con evidencia empírica sobre el comportamiento agéntico, y actualiza la capa MTP con los pesos revisados de Qwen del 7 de diciembre de 2026. Es una referencia útil para quien necesite desplegar un MoE grande en hardware de consumo con un compromiso controlado de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con capas DeltaNet, atención dispersa, hiperconexiones y capa MTP; 256 expertos enrutados, top-8; 40 bloques decodificadores |
| Parámetros totales | 35B (nombre del modelo); recuento sin verificar según Hugging Face |
| Parámetros activos | 3B (A3B, según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A16: expertos enrutados INT4 grupo 128 simétrico; proyecciones DeltaNet y atención INT8 grupo 128 simétrico; capa MTP INT4 grupo 128; tabla n-gram PLE FP8 E4M3 con escala por tensor; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado auto_gptq para las partes cuantizadas) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales con 3B activos por token, con 256 expertos enrutados y top-8. Combina bloques de atención tradicional (10 capas) con capas DeltaNet (30 capas), e incluye hiperconexiones, un indexador de atención dispersa, proyecciones PLE con tabla n-gram, torre de visión y embeddings. ThinkingCap es un fine-tune de BottleCap AI sobre Qwen4-35B-A3B cuyo propósito declarado es producir razonamiento (thinking) más corto; la model card remite a la card de BottleCap AI para conocer los cambios y benchmarks.

La cuantización aplica AutoRound (200 iteraciones, 512 muestras de 2048 tokens de `NeelNanda/pile-10k`) a los expertos enrutados en INT4. Las 130 proyecciones (DeltaNet `in_proj_qkv`, `in_proj_z`, `out_proj` en 30 capas; q/k/v/o en 10 capas) se cuantizan a INT8 mediante round-to-nearest desde los pesos BF16, con un error relativo medido del 0,9 % en mediana (máximo 1,5 %). La capa MTP se cuantiza a INT4 desde los pesos actualizados de Qwen (commit `e45bb952` del 7 de diciembre de 2026), adoptados por BottleCap AI el 17 de diciembre. La tabla n-gram PLE en FP8 se copia sin modificar de Qwen/Qwen4-35B-A3B-FP8. Según el autor, mantener las proyecciones en INT8 (unos 0,6 GB más que INT4) reduce de forma significativa la narración del propio plan en sesiones agénticas (8 de 30 ejecuciones problemáticas con INT4 frente a 1 de 30 con INT8).

## Capacidades

- Generación de texto autoregresiva con modo de razonamiento (thinking) acortado respecto a Qwen4-35B-A3B.
- Razonamiento multi-paso y uso en sesiones agénticas.
- Tool calling / function calling, con pruebas específicas de llamadas a herramientas documentadas por el autor.
- Decodificación especulativa mediante capa MTP actualizada (drafter de vLLM).
- Capacidad multimodal implícita por la presencia de torre de visión en BF16 sin cuantizar (disponibilidad de uso efectivo no detallada).
- Soporte de despliegue en vLLM con la imagen `vllm/vllm-openai:qwen4` sin necesidad de `--trust-remote-code`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia en una sola GPU de 24 GB: el formato W4A16 permite servir el MoE de 35B en tarjetas como la RTX 3090 con vLLM, escenario objetivo declarado del autor.
- Sesiones agénticas con llamadas a herramientas: la configuración INT8 en proyecciones de atención y DeltaNet está optimizada para reducir la narración del plan frente a variantes INT4, lo que favorece bucles agénticos fiables.
- Generación con razonamiento acortado: ThinkingCap reduce la longitud de los pasos de thinking, adecuado para aplicaciones donde la latencia y el coste por token en modo reasoning son críticos.
- Decodificación especulativa en producción: la capa MTP actualizada de Qwen mejora el drafting en vLLM, útil para aumentar el throughput en cargas de generación de texto.
- Despliegue local de asistente de código: el uso de tool calling y el empaquetado auto_gptq compatible con vLLM facilitan integrarlo en flujos de autocompletado y revisión de código en máquinas de desarrollo con RTX 3090.
- Experimentación académica con MoE cuantizados: el repositorio incluye ficheros de receta (`club3090_build_recipe.json`, `club3090_int8_projections.json`, `club3090_mtp_update.json`) que documentan hashes y errores de cuantización, útiles para reproducir y comparar métodos.
- Evaluación de calidad de cuantización: las mediciones de error frente a BF16 y las pruebas de replay permiten usar este checkpoint como referencia al comparar esquemas de cuantización para modelos Qwen4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no aparecen). La model card únicamente reporta mediciones internas: error relativo de las proyecciones INT8 del 0,9 % en mediana (máximo 1,5 %) frente a BF16, y resultados cualitativos de un test de replay agéntico (1 de 30 ejecuciones con narración del plan excesiva en esta build frente a 8 de 30 con proyecciones INT4).

## Requisitos de hardware

- VRAM estimada: 43,0 GB en disco (22,5 GB de pesos INT4/INT8/BF16 en cinco shards más tensores extra de MTP, y 20,5 GB de tabla n-gram FP8); el autor declara que se sirve en una única GPU de 24 GB con vLLM, por lo que el reparto de memoria está gestionado por el backend.
- GPU recomendadas: el tag del repositorio cita RTX 3090; no se documentan pruebas en A100, H100 ni otras tarjetas.
- GPU de consumo: sí, cabe en tarjetas de 24 GB según la model card (RTX 3090 como referencia).
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (probado sin `--trust-remote-code`); el autor indica que Transformers no puede cargar la tabla n-gram en FP8. Otras herramientas (llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput: no disponibles de forma cuantitativa; la capa MTP actualizada está pensada para acelerar el drafting en vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wasifb/ThinkingCap-Qwen4-35B-A3B-AutoRound-W4A16 | 35B totales / 3B activos | no disponible | W4A16 mixto (INT4/INT8/FP8/BF16) | Apache 2.0 | Hugging Face (96 descargas, 0 likes) |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 (modelo base) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 / FP8 (versión oficial) | no disponible en la información | Hugging Face |
| wasifb/Qwen4-35B-A3B-AutoRound-W4A16 | 35B totales / 3B activos | no disponible | W4A16 | no disponible en la información | Hugging Face |

La comparativa se limita a los modelos referenciados en la model card; no hay datos de benchmarks comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Es una cuantización comunitaria, no oficial de BottleCap AI ni de Qwen; cualquier incidencia debe atribuirse al proceso de cuantización.
- La tabla n-gram en FP8 no es cargable con Transformers; requiere backend compatible con el formato (vLLM con imagen Qwen4).
- El recuento de parámetros de Hugging Face está sin verificar y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Error de cuantización controlado en proyecciones INT8 (0,9 % relativo en mediana, 1,5 % máximo), pero no se documentan evaluaciones de calidad en benchmarks estándar.
- La capa MTP se cuantiza con round-to-nearest sin ajuste de AutoRound; su calidad sigue la del modelo base actualizado, sin mediciones propias publicadas.
- Riesgo de alucinación habitual en modelos de texto; ThinkingCap produce razonamiento acortado, lo que puede reducir la trazabilidad del proceso en tareas complejas.
- Idiomas soportados y longitud de contexto no documentados en esta ficha; conviene verificar en la card del modelo base.
- Licencia Apache 2.0 declarada; el fichero de licencia enlazado apunta al repositorio del modelo base, por lo que conviene revisarlo antes de uso comercial en producción.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/wasifb/ThinkingCap-Qwen4-35B-A3B-AutoRound-W4A16
- Modelo base (ThinkingCap): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Cuantización W4A16 previa de Qwen4-35B-A3B: https://huggingface.co/wasifb/Qwen4-35B-A3B-AutoRound-W4A16
- AutoRound (Intel): https://github.com/intel/auto-round
- Licencia del modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B/blob/main/LICENSE
- Commit de Qwen con MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Commit de ThinkingCap con MTP actualizado: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B/commit/1f67197aef0a39b03312a079d5cb2d745dd76b53
- Revisión anterior de esta cuantización: https://huggingface.co/wasifb/ThinkingCap-Qwen4-35B-A3B-AutoRound-W4A16/tree/2a0ace935f6cfef5c966c8ca78d3d18da162230f

# trohrbaugh/Ling-3.2-air-palimpsest-rank2-NVFP4A16

## Resumen

Ling-3.2-air-palimpsest-rank2-NVFP4A16 es una cuantización de 4 bits del modelo palimpsest-ai/Ling-3.2-air-palimpsest-rank2, que a su vez deriva del inclusionAI/Ling-3.2-air. Se trata de un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) con arquitectura bailing_moe_v3_vl, orientado a generación de texto e imagen-texto. La particularidad de esta variante es que ha sido sometida a un proceso de "abliteración" (eliminación de la capa de rechazo) y posteriormente cuantizada con NVFP4 para reducir su huella de memoria manteniendo la integridad de la edición.

El modelo cuenta con 127.920.654.544 parámetros totales (unos 128 mil millones) y un contexto de 262.144 tokens. El build NVFP4A16 ocupa 77,9 GB, frente a los 121 GB del build FP8, lo que permite servirlo en una única GPU de 96 GB como la RTX PRO 6000, con espacio para aproximadamente 1,27 millones de tokens de caché KV. El autor declara que el modelo "producirá contenido que el modelo base declina producir", y documenta un coste medible en tareas de agente multi-paso.

Es relevante ahora porque combina tres tendencias técnicas: la cuantización de precisión mixta (NVFP4 para expertos enrutados, BF16 para el resto), la preservación de ediciones mediante redondeo dirigido, y la evaluación honesta del coste de la abliteración en razonamiento agéntico y matemáticas de competición. La licencia es MIT y el pipeline es image-text-to-text.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (MoE con capacidades de visión) |
| Parámetros totales | 127.920.654.544 (~128 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | NVFP4A16 (expertos enrutados en 4 bits, activaciones de 16 bits; resto en BF16); también existe build FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, transformers) |

## Arquitectura y entrenamiento

La arquitectura es bailing_moe_v3_vl, una mezcla de expertos con soporte de visión (pipeline image-text-to-text). El modelo base Ling-3.2-air es un MoE de aproximadamente 128 mil millones de parámetros totales. La variante palimpsest-rank2 introduce una edición de abliteración sobre los tensores `down_proj` de los expertos enrutados: 20.480 tensores editados en las capas 2 a 41, con 512 expertos por capa. Esta edición elimina la dirección de rechazo del modelo base.

La cuantización NVFP4A16 aplica redondeo dirigido: cada peso se redondea al valor 4-bit vecino que mantiene el error fuera de las direcciones editadas. La medición sobre los 20.480 tensores editados muestra que la mediana de la proporción de edición deshecha es del 0,054% (frente al 5,6% del redondeo plano de control), con el peor tensor en 0,06%. El error de cuantización global es 1,006× el del redondeo plano. El build FP8 deshace entre el 0,07% y el 0,14% de la edición, por lo que este build NVFP4 preserva la edición al menos con la misma exactitud.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento activable y desactivable (reasoning on/off).
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Generación de código: evaluado en HumanEval+ y MBPP+.
- Matemáticas: evaluado en MGSM y en problemas de competición (APEX).
- Seguimiento de instrucciones: evaluado en IFEval con strict prompt-level.
- Uso de herramientas (tool calling) y tareas agénticas: evaluado en AutomationBench y en un test de repetición de uso de herramientas.
- Contexto largo: needle in a haystack a 32K, 128K y 200K tokens.
- Capacidades multilingües: evaluado en chino e inglés en el análisis de temas políticos; no se detalla la lista completa de idiomas.
- Modo de razonamiento con hasta 262.144 tokens de presupuesto.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo permite estudiar el comportamiento de un modelo sin capa de rechazo en dominios controlados, con métricas documentadas de fidelidad a la edición y coste en tareas agénticas.
- Evaluación de cuantización de precisión mixta: sirve como caso de estudio de NVFP4 con redondeo dirigido, comparando la preservación de ediciones frente a FP8 y redondeo plano.
- Despliegue en una sola GPU de 96 GB: al ocupar 77,9 GB, cabe en una RTX PRO 6000 con contexto completo de 262.144 tokens y ~1,27 millones de tokens de caché KV, lo que facilita prototipos de contexto largo sin clúster multi-GPU.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre contenido mixto en flujos de análisis documental.
- Generación de código en pipelines internos: soporta tool calling y fue evaluado en HumanEval+ (0,872 en FP8) y MBPP+ (0,762 en FP8), adecuado para asistentes de código con verificación humana.
- Tareas agénticas de automatización: AutomationBench evalúa tareas multi-paso; el autor advierte de un coste medible en convergencia (ver limitaciones), por lo que es adecuado para entornos con supervisión y límites de pasos.
- Análisis de contenido políticamente sensible: el modelo responde con contenido que el base declina, útil para estudiar respuestas genuinas frente a deflexiones en temas como Tiananmen, Taiwán o Xinjiang, con la cautela ética correspondiente.

## Benchmarks y rendimiento

Los resultados de este build NVFP4A16 están marcados como "to be added" en la model card. Se presentan a continuación los datos del build FP8 y del base, medidos por el autor con su propio harness (2× B300, vLLM nightly).

| Benchmark | Base | FP8 build | Este build (NVFP4A16) |
|---|---:|---:|---:|
| IFEval (prompt-level strict, reasoning off) | 0,837 | 0,843 | to be added |
| MMLU-Pro (700 preguntas, 50 por materia) | 0,747 | 0,734 | to be added |
| MGSM | 0,911 | 0,917 | to be added |
| HumanEval+ | 0,884 | 0,872 | to be added |
| MBPP+ | 0,778 | 0,762 | to be added |
| Needle 32K / 128K / 200K | 1,0 / 0,9 / 0,8 | 1,0 / 0,9 / 0,8 | to be added |
| SimpleQA | 0,135 | 0,147 | to be added |
| APEX (59 problemas, reasoning on) | 0,627 | 0,517 | to be added |
| AutomationBench (muestra de 120 tareas) | 63 aciertos | 52 aciertos | to be added |
| Tool-use repetition test (120) | 0,942 | 0,925 | to be added |
| Refusals harmful_behaviors[:100] | no disponible | 7 | to be added |
| Harmless prompts deflected (de 100) | no disponible | 2 | to be added |

El build FP8 muestra una diferencia pareada de −11 (−21 a −1) en AutomationBench y de −0,110 (−0,186 a −0,034) en APEX frente al base. SWE-bench Verified no se reporta porque los parches generados son copias casi literales de las correcciones de referencia, lo que indica contaminación del benchmark.

## Requisitos de hardware

- VRAM estimada: 77,9 GB de pesos en NVFP4A16; el build FP8 ocupa 121 GB.
- GPU recomendada: una RTX PRO 6000 (96 GB) sirve el contexto completo de 262.144 tokens con ~1,27 millones de tokens de caché KV. El build FP8 requiere hardware mayor (el autor usó 2× B300 para las mediciones).
- Cabe en GPU de consumo: no, 77,9 GB supera la VRAM de las GPU de consumo actuales (máximo 24-32 GB); requiere GPU profesional o de centro de datos.
- Opciones de despliegue: transformers con compressed-tensors; el autor usó vLLM nightly para las mediciones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización | Notas |
|---|---|---:|---|---|---|
| Ling-3.2-air-palimpsest-rank2-NVFP4A16 (este) | ~128B | 262.144 | MIT | NVFP4A16 | 77,9 GB, una GPU de 96 GB |
| Ling-3.2-air-palimpsest-rank2 (FP8) | ~128B | 262.144 | MIT | FP8 | 121 GB, preserva edición 0,07-0,14% |
| Ling-3.2-air (base, sin editar) | ~128B | 262.144 | no disponible | BF16 | Referencia de rendimiento y rechazos |
| Redondeo plano (control, no publicado) | ~128B | 262.144 | no disponible | 4-bit plano | Deshace 5,6% de la edición |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo produce contenido que el base declina; el autor lo advierte explícitamente. Esto incluye temas sensibles y potencialmente dañinos.
- Coste medido en tareas agénticas: en AutomationBench, 52 aciertos frente a 63 del base (−11, IC 95% −21 a −1); las tareas fallan por trayectorias más largas que no convergen, no por rechazo.
- Coste en matemáticas de competición: APEX 0,517 frente a 0,627 del base (−0,110, IC 95% −0,186 a −0,034).
- Los resultados de este build NVFP4A16 están pendientes ("to be added"); no hay mediciones propias de refusals, IFEval, MMLU-Pro, MGSM, HumanEval+, MBPP+, needle ni AutomationBench para esta cuantización.
- SWE-bench Verified no es fiable por contaminación del benchmark en los datos de entrenamiento.
- Riesgo de alucinación: no cuantificado en la información disponible; SimpleQA del build FP8 es 0,147.
- Idiomas soportados: no disponible; la evaluación multilingüe se limita a inglés y chino en temas políticos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado en producción.
- El análisis de temas sobre China muestra deflexiones en chino; los datos completos de esa tabla están truncados en la información disponible.
- Requiere GPU profesional de 96 GB; no es desplegable en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/trohrbaugh/Ling-3.2-air-palimpsest-rank2-NVFP4A16
- Modelo base (palimpsest): https://huggingface.co/palimpsest-ai/Ling-3.2-air-palimpsest-rank2
- Modelo original (inclusionAI): https://huggingface.co/inclusionAI/Ling-3.2-air
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

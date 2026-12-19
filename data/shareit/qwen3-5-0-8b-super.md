# shareit/qwen3.5-0.8B-Super

## Resumen

`shareit/qwen3.5-0.8B-Super` es un ajuste fino por entrenamiento continuado del modelo multimodal `Qwen/Qwen3.5-0.8B` de Alibaba Qwen, publicado por el usuario `shareit` en Hugging Face. El modelo conserva la arquitectura y el pipeline `image-text-to-text` del original, con 852.985.920 parámetros totales (aproximadamente 0,85B) y una licencia Apache 2.0 heredada del modelo base.

El autor describe el modelo como una mejora empírica del base: seleccionó el checkpoint óptimo tras 0,50B tokens de entrenamiento continuado sobre un corpus de 2,00B tokens filtrados de 4,88B candidatos, sin datos sintéticos generados por LLM y con decontaminación por 13-gramas frente a los nueve benchmarks de evaluación. El resultado neto es modesto pero positivo en la media de nueve benchmarks (39,16% → 39,36%, +0,20 puntos porcentuales), con mejoras claras en visión (AI2D: +2,30 pp), código (HumanEval+MBPP: +1,86 pp) y C-Eval (+1,94 pp), aunque con retrocesos en MMLU-Pro, MMLU-Redux, SuperGPQA e IFEval.

Su relevancia radica en ser un ejemplo de ajuste continuado de bajo coste sobre un modelo pequeño multimodal, con evaluación local reproducible y trazabilidad detallada de los datos de entrenamiento, lo que facilita auditar qué se ganó y qué se perdió respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (clase `Qwen3_5ForConditionalGeneration`), pipeline image-text-to-text |
| Parametros totales | 852.985.920 (≈0,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors y bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponible (el autor menciona corpus multilingue y evalúa MMMLU en 14 idiomas) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-0.8B) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B`, un transformer multimodal de la familia Qwen3.5 con capacidad de entrada de imagen y texto (`Qwen3_5ForConditionalGeneration`). El autor no documenta cambios estructurales sobre el base; el ajuste consiste en entrenamiento continuado (continual learning) sobre el checkpoint base.

El entrenamiento continuado utilizó 2,00B tokens seleccionados de 4,88B tokens candidatos procedentes de 12 corpus abiertos vetados: `common-pile/stackv2_edu_filtered`, `OpenCoder-LLM/opc-fineweb-code-corpus`, `common-pile/stackexchange`, `common-pile/github_archive`, `bigcode/commitpackft`, `finemath-4plus`, `infiwebmath-4plus`, `finepdfs_edu` (inglés y multilingüe), `arxiv_papers_filtered`, `dolmino-mix-1124/pes2o`, `fineweb-edu 2025`, `libretexts_filtered` y `project_gutenberg_filtered`. La composición es 37,9% código y ciencias de la computación, y el autor afirma que el 100% de los datos son de autoría humana, sin datos sintéticos de LLM. Se aplicó decontaminación estricta por 13-gramas (1,85M hashes) contra los nueve benchmarks de evaluación. El checkpoint final corresponde a 0,50B tokens, con parada temprana a 1,00B por diagnóstico de saturación de capacidad del MLP de 0,8B. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking y thinking (etiquetas think, activables mediante `enable_thinking=True` en la plantilla de chat).
- Generación de código: el autor reporta mejoras en HumanEval (34,2% → 34,8%) y MBPP (39,3% → 42,4%) en Pass@1.
- Razonamiento matemático y de sentido común evaluado en C-Eval, MMLU-Pro, MMLU-Redux 2.0, SuperGPQA y GPQA Diamond.
- Comprensión de imágenes y texto (pipeline image-text-to-text), evaluada en AI2D_TEST (57,80% → 60,10%).
- Capacidades multilingües evaluadas en MMMLU sobre 14 idiomas (36,50% → 35,79%).
- Seguimiento de instrucciones evaluado en IFEval Prompt-Strict (56,19% → 55,27%).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Generación de código asistida en entornos con recursos limitados: con 0,85B parámetros y pesos safetensors de 1,7 GB, el modelo cabe en GPU de consumo y puede servir como autocompletado o generación de funciones Python en IDE locales; el autor reporta mejora en HumanEval y MBPP respecto al base.
- Análisis de imágenes con descripción textual: al ser un modelo image-text-to-text, puede emplearse para responder preguntas sobre diagramas, gráficos o capturas en aplicaciones de accesibilidad o documentación técnica, aprovechando la mejora de +2,30 pp en AI2D_TEST.
- Evaluación comparativa de ajustes continuados: sirve como caso de estudio reproducible para investigadores que quieran replicar el pipeline de selección de checkpoint y decontaminación por 13-gramas descrito por el autor.
- Prototipado de asistentes conversacionales multilingües: el modelo soporta plantilla de chat y evaluación en 14 idiomas (MMMLU), adecuado para pruebas de concepto en entornos sin presupuesto de API.
- Razonamiento con modo thinking en tareas de código: el autor reporta una mejora de +8,33 pp en `coding_think` (10,13% → 18,46%) al activar `enable_thinking=True`, útil para depuración de algoritmos en local.
- Filtrado y anotación de corpus técnicos: el modelo puede clasificar o resumir fragmentos de código y documentación científica (arxiv, StackExchange) en pipelines de curación de datos, dado su entrenamiento sobre corpus similares.
- Despliegue en dispositivos con VRAM reducida: al tratarse de un modelo sub-1B, es candidato para inferencia en portátiles con GPU de 8 GB o incluso CPU, aunque no se publican cifras de latencia.

## Benchmarks y rendimiento

Evaluación local idéntica (mismos prompts, plantillas y graders deterministas), modo no-thinking:

| Benchmark | Base Qwen/Qwen3.5-0.8B | qwen3.5-0.8B-Super | Delta |
|---|---|---|---|
| MMLU-Pro (Non-Thinking) | 32,57% | 31,36% | -1,21 pp |
| MMLU-Redux 2.0 (Non-Thinking) | 56,47% | 54,87% | -1,60 pp |
| C-Eval (Non-Thinking) | 46,95% | 48,89% | +1,94 pp |
| SuperGPQA (Non-Thinking) | 19,10% | 18,30% | -0,80 pp |
| GPQA Diamond (Non-Thinking) | 10,10% | 11,11% | +1,01 pp |
| IFEval Prompt-Strict (Non-Thinking) | 56,19% | 55,27% | -0,92 pp |
| MMMLU 14-Lang (Non-Thinking) | 36,50% | 35,79% | -0,71 pp |
| Coding Suite (HumanEval + MBPP Pass@1) | 36,72% | 38,58% | +1,86 pp |
| AI2D_TEST (Multimodal Vision) | 57,80% | 60,10% | +2,30 pp |
| Media global (9 benchmarks) | 39,16% | 39,36% | +0,20 pp |

Verificación secundaria en modo thinking (`enable_thinking=True`):

| Benchmark | Base Qwen3.5-0.8B | qwen3.5-0.8B-Super | Delta |
|---|---|---|---|
| mmlu_pro_think | 16,07% | 16,07% | +0,00 pp |
| gpqa_diamond_think | 8,59% | 11,11% | +2,52 pp |
| coding_think | 10,13% | 18,46% | +8,33 pp |

La model card incluye además una columna de referencia ("Model Card (Ref)") con valores del modelo base oficial: MMLU-Pro 29,7%, MMLU-Redux 2.0 48,5%, C-Eval 46,4%, SuperGPQA 16,9%, IFEval 52,1%, MMMLU 34,1%, AI2D_TEST 68,7% y GPQA Diamond thinking 11,9%.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1,7-2 GB solo para pesos, más el overhead de activaciones y KV cache; con cuantización de 8 bits o 4 bits (no documentada por el autor, pero estándar en la familia Qwen) cabría por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque el modelo está claramente orientado a GPU de consumo.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU con 4 GB o más; también es viable en CPU para inferencia de baja latencia.
- Opciones de despliegue: la model card solo documenta `transformers` con `Qwen3_5ForConditionalGeneration` y `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la disponibilidad de GGUF no está confirmada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `Qwen/Qwen3.5-0.8B` (base) | ≈0,85B | no disponible | Apache 2.0 | Referencia directa; mejor en MMLU-Pro, MMLU-Redux, SuperGPQA, IFEval y MMMLU |
| `shareit/qwen3.5-0.8B-Super` | 852.985.920 | no disponible | Apache 2.0 | Mejor en C-Eval, GPQA Diamond, código y AI2D_TEST; media global +0,20 pp |
| Otros modelos sub-1B de la familia Qwen | no disponible | no disponible | Apache 2.0 (según familia) | No se han proporcionado datos concretos en la información disponible |

No se dispone de comparativas con modelos de otras familias (Llama, Gemma, Phi) en la información proporcionada.

## Limitaciones y advertencias

- El ajuste no es uniformemente mejor que el base: retrocede en cinco de los nueve benchmarks no-thinking (MMLU-Pro -1,21 pp, MMLU-Redux -1,60 pp, SuperGPQA -0,80 pp, IFEval -0,92 pp, MMMLU -0,71 pp). La mejora media de +0,20 pp es marginal y debe evaluarse por tarea.
- El modelo base tiene 0,85B parámetros, lo que implica una capacidad de razonamiento limitada: GPQA Diamond en modo no-thinking apenas alcanza el 11,11% y SuperGPQA el 18,30%, muy por debajo de modelos de mayor tamaño.
- Riesgo de alucinación no cuantificado en la model card; los benchmarks de conocimiento (MMLU, SuperGPQA) muestran valores bajos que sugieren fiabilidad limitada en dominios especializados.
- La evaluación se realizó con un harness local propio del autor, no con los harness oficiales de cada benchmark, lo que dificulta la comparación directa con cifras publicadas por otros modelos.
- No se documentan sesgos conocidos, limitaciones de idioma ni restricciones específicas de uso comercial más allá de la licencia Apache 2.0.
- La model card no especifica la longitud de contexto efectiva, los tipos de cuantización soportados ni el soporte de tool calling, lo que dificulta planificar su uso en producción.
- El repositorio tiene 33 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de las cifras reportadas.
- El autor del modelo (`shareit`) no está asociado a Qwen ni a Alibaba; conviene tratar las afirmaciones de la model card como no auditadas por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shareit/qwen3.5-0.8B-Super
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Resultados de búsqueda web: las búsquedas devolvieron únicamente páginas de la aplicación SHAREit (transferencia de archivos), sin relación con este modelo; no se han encontrado papers, blogs, repositorios ni demos adicionales.

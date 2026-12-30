# tuteliq/Mistral-Small-3.2-24B-Instruct-2506

## Resumen
Mistral-Small-3.2-24B-Instruct-2506 es una actualización menor del modelo Mistral-Small-3.1-24B-Instruct-2503, publicado por Mistral AI y reempaquetado en el repositorio de Hugging Face `tuteliq/Mistral-Small-3.2-24B-Instruct-2506`. Se trata de un modelo de lenguaje y visión de 24.011 millones de parámetros, licenciado bajo Apache 2.0, con soporte declarado para 24 idiomas y orientado a casos de instrucción general, razonamiento STEM, generación de código y comprensión de documentos e imágenes.

La actualización se centra en tres ejes concretos: mejor seguimiento de instrucciones precisas, reducción de generaciones infinitas y respuestas repetitivas (aproximadamente 2x menos según métricas internas), y una plantilla de function calling más robusta. El modelo mantiene las capacidades y la arquitectura base de Small 3.1, por lo que es una migración de bajo riesgo para despliegues existentes que usen vLLM o Transformers.

Su relevancia actual radica en que combina un tamaño de 24B (desplegable en dos GPU de 48 GB o en una sola A100/H100 de 80 GB) con licencia Apache 2.0, multimodalidad y un rendimiento notable en instrucciones y código. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card está marcada con `inference: false`.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Mistral 3 (transformer decoder-only multimodal); tipo `mistral3` |
| Parámetros totales | 24.011.361.280 (aproximadamente 24B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (safetensors en precisión completa; compatible con cuantizaciones estándar vía vLLM) |
| Idiomas soportados | 24: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño de repo: 48,0 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only multimodal de 24B parámetros derivado de `mistralai/Mistral-Small-3.1-24B-Base-2503` y refinado como modelo instruct. La model card indica que Small 3.2 es una actualización menor de Small 3.1 instruct y que conserva las "Key Features" de esa versión, sin detallar en el texto proporcionado el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas como RLHF o DPO.

Los cambios documentados se centran en el ajuste instructivo: mejora en el seguimiento de instrucciones, reducción de errores de repetición y de generaciones infinitas, y una plantilla de function calling más robusta implementada en `mistral-common`. La tokenización y el procesado de prompts se gestionan mediante `mistral-common` (>= 1.6.2) y el parser de tool calling nativo de vLLM (`--tool-call-parser mistral`). No se detallan innovaciones arquitectónicas adicionales como atención lineal o decodificación especulativa.

## Capacidades
- Generación de texto en 24 idiomas, con foco declarado en inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino, árabe, farsi, indonesio, malayo, nepalí, polaco, rumano, serbio, sueco, turco, ucraniano, vietnamita, hindi y bengalí.
- Razonamiento STEM: MMLU, MMLU Pro con 5-shot CoT, MATH, GPQA Main y GPQA Diamond.
- Generación de código: resultados en MBPP Plus y HumanEval Plus (Pass@5).
- Comprensión visual: MMMU, Mathvista, ChartQA, DocVQA y AI2D; el despliegue en vLLM admite hasta 10 imágenes por prompt (`--limit-mm-per-prompt '{"image":10}'`).
- Function calling y tool calling mediante plantilla Mistral y soporte en vLLM con `--enable-auto-tool-choice`.
- Seguimiento de instrucciones y control de tono medido en Wildbench v2, Arena Hard v2 e IF interno.
- Mejora específica frente a 3.1 en reducción de generaciones infinitas (de 2,11 % a 1,29 % en métrica interna).
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Soporte de audio: no disponible en la información proporcionada.

## Casos de uso
- Atención al cliente multilingüe: con 24 idiomas declarados y una plantilla de chat robusta, puede gestionar conversaciones multi-turno; la mejora de 2x en generaciones infinitas reduce el riesgo de respuestas repetitivas o bucles en producción.
- Asistente de programación: su Pass@5 de 92,90 % en HumanEval Plus y 78,33 % en MBPP Plus lo hace adecuado para autocompletado, revisión y generación de código en pipelines internos.
- Automatización con herramientas (agentic): el soporte de function calling con parser `mistral` en vLLM permite integrar el modelo en flujos con APIs externas, consultas a bases de datos o ejecución de acciones multi-paso.
- Análisis de documentos escaneados: su rendimiento en DocVQA (94,86 %) y ChartQA (87,4 %) lo convierte en candidato para extracción de datos de facturas, informes y gráficos mediante prompts con imagen.
- Tutoría STEM: los resultados en MATH (69,42 %), GPQA y MMLU Pro (69,06 %) permiten usarlo como apoyo en explicaciones paso a paso de problemas matemáticos y científicos.
- Búsqueda de respuestas en lenguaje natural con baja alucinación controlada: aunque SimpleQA TotalAcc es del 12,10 %, la mejora frente a 3.1 (10,43 %) y la reducción de repeticiones lo hacen más fiable en resúmenes y FAQ.
- Generación de contenido en español y otras lenguas europeas: el soporte multilingüe y la licencia Apache 2.0 permiten uso comercial directo en productos editoriales o de marketing, con temperatura recomendada de 0,15 y system prompt explícito.
- Evaluación de imágenes combinada con razonamiento: Mathvista (67,09 %) y MMMU (62,5 %) lo habilitan para tareas de resolución visual-geométrica o interpretación de diagramas.

## Benchmarks y rendimiento
Los datos publicados comparan Small 3.2 con Small 3.1 en la misma familia:

| Benchmark | Small 3.1 24B Instruct | Small 3.2 24B Instruct |
|---|---|---|
| Wildbench v2 | 55,6 % | 65,33 % |
| Arena Hard v2 | 19,56 % | 43,1 % |
| IF (interno, accuracy) | 82,75 % | 84,78 % |
| Infinite Generations (menor es mejor) | 2,11 % | 1,29 % |
| MMLU | 80,62 % | 80,50 % |
| MMLU Pro (5-shot CoT) | 66,76 % | 69,06 % |
| MATH | 69,30 % | 69,42 % |
| GPQA Main (5-shot CoT) | 44,42 % | 44,22 % |
| GPQA Diamond (5-shot CoT) | 45,96 % | 46,13 % |
| MBPP Plus – Pass@5 | 74,63 % | 78,33 % |
| HumanEval Plus – Pass@5 | 88,99 % | 92,90 % |
| SimpleQA (TotalAcc) | 10,43 % | 12,10 % |

| Vision Benchmark | Small 3.1 24B Instruct | Small 3.2 24B Instruct |
|---|---|---|
| MMMU | 64,00 % | 62,50 % |
| Mathvista | 68,91 % | 67,09 % |
| ChartQA | 86,24 % | 87,4 % |
| DocVQA | 94,08 % | 94,86 % |
| AI2D | 93,72 % | 92,91 % |

## Requisitos de hardware
- VRAM estimada: aproximadamente 55 GB en bf16 o fp16 según la model card; el repo en safetensors ocupa 48,0 GB.
- GPU recomendadas: dos GPU con tensor parallelism (`--tensor-parallel-size 2`), por ejemplo 2 x A100 40 GB, 2 x L40S o 1 x H100 80 GB / A100 80 GB en una sola tarjeta.
- Cabe en consumer GPU: no en una sola RTX 4090 (24 GB) en bf16; requeriría cuantización agresiva no documentada en la información proporcionada.
- Opciones de despliegue: vLLM >= 0.9.1 con `mistral-common >= 1.6.2` (recomendado, incluye imagen Docker oficial) y Transformers; no se documenta soporte para llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.
- Configuración de ejemplo documentada: `vllm serve ... --tokenizer_mode mistral --config_format mistral --load_format mistral --tool-call-parser mistral --enable-auto-tool-choice --limit-mm-per-prompt '{"image":10}' --tensor-parallel-size 2`.
- Parámetros de inferencia recomendados: `temperature=0.15` y system prompt explícito (el archivo `SYSTEM_PROMPT.txt` del repositorio oficial).

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506 | 24B | no disponible | Sí (visión) | Apache 2.0 | Hugging Face (repo `tuteliq`, 0 descargas) |
| Mistral-Small-3.1-24B-Instruct-2503 | 24B | no disponible | Sí (visión) | Apache 2.0 | Hugging Face (repositorio oficial Mistral) |
| Mistral-Small-3.1-24B-Base-2503 | 24B | no disponible | no disponible | Apache 2.0 | Hugging Face (base del modelo) |
| Otros modelos en el entorno de 24B-30B | no disponible | no disponible | no disponible | no disponible | no disponible |

El principal competidor directo documentado es Small 3.1, que queda por detrás en Wildbench v2 (55,6 % vs 65,33 %), Arena Hard v2 (19,56 % vs 43,1 %) y código; a cambio, 3.1 supera ligeramente a 3.2 en MMMU y Mathvista.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo multilingüe entrenado sobre datos web, es esperable sesgo cultural e idiomático.
- Riesgo de alucinación: SimpleQA TotalAcc se sitúa en el 12,10 %, lo que indica baja fiabilidad en preguntas factuales cerradas; conviene verificar hechos críticos y evitar uso como fuente única de verdad.
- Limitaciones de idioma y contexto: la longitud de contexto no está indicada en el repositorio del autor ni en la model card proporcionada; conviene consultar la ficha oficial de Small 3.1 antes de configurar ventanas muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio de terceros `tuteliq/` debe verificarse frente al original `mistralai/` para asegurar que los pesos y la configuración coinciden.
- Caveats de producción: la model card del autor recomienda baja temperatura (0,15) y system prompt explícito; sin ellos, el modelo puede desviarse del rol asignado. El repositorio tiene 0 descargas y 0 likes, lo que implica ausencia de validación comunitaria y de issues recientes.
- El campo `pipeline` no está disponible y el repositorio está marcado con `inference: false` en la model card original, por lo que no funcionará en el widget de inferencia de Hugging Face.
- Los metadatos indican biblioteca `vllm` y formato `mistral-common`; cargarlo en Transformers requiere versiones compatibles de `mistral_common >= 1.6.2` y vLLM >= 0.9.1.

## Enlaces
- Hugging Face (repositorio consultado): https://huggingface.co/tuteliq/Mistral-Small-3.2-24B-Instruct-2506
- Mistral-Small-3.1-24B-Instruct-2503: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- SYSTEM_PROMPT.txt: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506/blob/main/SYSTEM_PROMPT.txt
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Release vLLM >= 0.9.1: https://github.com/vllm-project/vllm/releases/tag/v0.9.1
- Dockerfile vLLM: https://github.com/vllm-project/vllm/blob/main/Dockerfile
- Imagen vLLM OpenAI en Docker Hub: https://hub.docker.com/layers/vllm/vllm-openai/latest/images/sha256-de9032a92ffea7b5c007dad80b38fd44aac11eddc31c435f8e52f3b7404bbf39
- Transformers: https://github.com/huggingface/transformers
- mistral-common: https://github.com/mistralai/mistral-common
- Release mistral-common >= 1.6.2: https://github.com/mistralai/mistral-common/releases/tag/v1.6.2
- Plantilla de instrucciones en mistral-common: https://github.com/mistralai/mistral-common/blob/535b4d0a0fc94674ea17db6cf8dc2079b81cbcfa/src/mistral_common/tokens/tokenizers/instruct.py#L778
- Política de privacidad de Mistral AI: https://mistral.ai/terms/

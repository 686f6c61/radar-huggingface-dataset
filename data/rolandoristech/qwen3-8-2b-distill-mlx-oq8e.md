# RolanDorisTech/Qwen3.8-2B-Distill-MLX-oQ8e

## Resumen

Qwen3.8-2B-Distill-MLX-oQ8e es una versión cuantizada en formato MLX de Qwen3.8-2B-Distill, un modelo de lenguaje de aproximadamente 1.880 millones de parámetros distribuido por el usuario RolanDorisTech. El modelo base (empero-ai/Qwen3.8-2B-Distill) es una destilación comunitaria de Qwen/Qwen3.8-2.4T-A95B sobre la arquitectura Qwen3.5-2B, es decir, no se trata de un lanzamiento oficial de Alibaba. Esta variante aplica la cuantización dinámica mixta oQe de oMLX, que asigna bits por capa según su sensibilidad medida y añade ponderación por importancia de activaciones (imatrix).

El resultado es un artefacto de 1,9 GB en safetensors MLX compatible con mlx-lm, oMLX, LM Studio y mlx-swift, pensado para inferencia local en silicio de Apple. El modelo conserva la ventana de contexto nativa de 262.144 tokens de la arquitectura Qwen3.5-2B y está orientado a tareas de razonamiento, con plantilla de chat Qwen3 basada en etiquetas think.

Es relevante porque demuestra el estado del arte de la cuantización no uniforme aplicada a modelos pequeños: en lugar de un presupuesto de bits plano, mide la sensibilidad real de cada capa y protege `lm_head`, embeddings y los bloques inicial y final. La licencia Apache-2.0 facilita su uso comercial, aunque el ecosistema está limitado al runtime MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura Qwen3.5-2B, tag `qwen3_5`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | oQ8e (mixta de 8 bits con ponderacion por importancia de activaciones); familia disponible en oQ4e, oQ5e, oQ6e y oQ8e |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors MLX (mlx-lm, oMLX, LM Studio, mlx-swift) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 2B parámetros construido sobre la arquitectura Qwen3.5-2B, según indica la model card. La destilación se realizó a partir de Qwen/Qwen3.8-2.4T-A95B, un modelo de mezcla de expertos de gran escala, generando aproximadamente 30.000 trazas de razonamiento para la variante de 2B. Se trata, por tanto, de una destilación de trazas de razonamiento y no de un entrenamiento desde cero; la model card no detalla la composición del dataset, el número total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

La innovación técnica principal de esta variante es la cuantización oQe de oMLX. El método ejecuta datos de calibración a través del modelo para medir la sensibilidad real de cada capa al error de cuantización y reparte el presupuesto de bits en consecuencia, protegiendo capas críticas como `lm_head`, los embeddings de tokens y el primer y último bloque del transformer. La variante oQe añade además una pasada de calibración de importancia de activaciones que pondera el error por canal según estadísticas de activación (imatrix). La model card cita como base metodológica SqueezeLLM (arXiv:2306.07629) y el observer `imatrix_mse` de LLM Compressor de vLLM.

## Capacidades

- Generación de texto y razonamiento multi-paso, con plantilla de chat Qwen3 que emplea etiquetas think para separar el razonamiento de la respuesta final.
- Razonamiento destilado a partir de trazas de un modelo mayor (Qwen3.8-2.4T-A95B), orientado a problemas de lógica y matemáticas de complejidad media.
- Generación de código y explicación de fragmentos, como capacidad heredada del modelo base; la model card no aporta evaluaciones específicas.
- Soporte de conversaciones multi-turno con contexto muy largo gracias a la ventana nativa de 262.144 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente más allá del modo de razonamiento con etiquetas think.
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Asistente de razonamiento en local para desarrolladores: el modelo puede resolver problemas de lógica y matemáticas de complejidad media en un portátil con Apple Silicon, con un consumo de memoria pico medido de 2,131 GB en un M1 Max, lo que permite mantenerlo cargado junto a otras herramientas.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, es adecuado para resumir o extraer información de contratos, informes o bases de código extensas en una sola pasada, sin necesidad de fragmentación.
- Prototipado rápido de aplicaciones de chat: la integración con LM Studio y mlx-lm permite desplegar un endpoint de generación de texto en minutos, útil para validar prompts y flujos conversacionales antes de migrar a modelos mayores.
- Generación de código en entornos con restricciones de conectividad: al ejecutarse íntegramente en local, permite autocompletar y explicar código en equipos sin acceso a la nube, con la salvedad de que no hay evaluaciones HumanEval publicadas para este checkpoint.
- Educación y experimentación con cuantización: el modelo sirve como caso de estudio práctico de cuantización mixta sensible a capas, ya que la model card documenta la metodología oQ/oQe y permite comparar la variante oQ8e con las de 4, 5 y 6 bits de la misma familia.
- Inferencia en dispositivos Apple con memoria unificada limitada: con 1,9 GB de pesos, cabe holgadamente en equipos de 16 GB y deja espacio para el contexto KV, lo que lo hace apto para aplicaciones de escritorio integradas mediante mlx-swift.
- Filtrado y clasificación de texto por lotes: su bajo coste de memoria permite ejecutar varias instancias en paralelo en una sola máquina para tareas de etiquetado o moderación, aunque la ausencia de benchmarks de precisión exige validación previa.

## Benchmarks y rendimiento

La model card indica explícitamente que los benchmarks de precisión (MMLU, GSM8K, HumanEval, etc.) se publicarán en una futura actualización. Los únicos datos medidos disponibles son de rendimiento en inferencia local por el autor en un M1 Max de 64 GB:

| Metrica | Valor |
|---|---|
| Throughput | 97,5 tok/s |
| Memoria pico | 2,131 GB |
| Tamano de pesos | 1,9 GB |

La model card incluye además una tabla comparativa de oQ frente a cuantización uniforme de mlx-lm sobre Qwen3.5-35B-A3B (MMLU, 300 muestras), que documenta la metodología pero no evalúa este modelo:

| Bits | Uniforme (mlx-lm) | oQ |
|---:|---:|---:|
| 2-bit | 14,0 % | 64,0 % |
| 3-bit | 76,3 % | 85,0 % |
| 4-bit | 79,7 % | 83,3 % |

No se han publicado resultados de benchmarks de calidad en la información disponible para este checkpoint.

## Requisitos de hardware

- VRAM/memoria estimada: 1,9 GB de pesos más la caché KV; el autor reporta 2,131 GB de pico en un M1 Max de 64 GB con la configuración de prueba.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX; no es ejecutable en GPU NVIDIA o AMD sin reconversión.
- Cabe en cualquier Mac con memoria unificada de 8 GB o superior; con 16 GB se dispone de margen amplio para contextos largos.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX, LM Studio y mlx-swift.
- Latencia y throughput: 97,5 tok/s medidos en M1 Max de 64 GB con `--max-tokens 250 --temp 0.6 --top-p 0.95 --top-k 20`; no hay mediciones en otros chips.
- No compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual, al estar en safetensors MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-2B-Distill-MLX-oQ8e (este) | ~1,88 B | 262.144 | Safetensors MLX | Apache-2.0 | 1,9 GB, 97,5 tok/s en M1 Max |
| Qwen3.8-2B-Distill-MLX-oQ4e | ~1,88 B | 262.144 | Safetensors MLX | Apache-2.0 | 1,1 GB, misma familia, menor precision nominal |
| empero-ai/Qwen3.8-2B-Distill | ~1,88 B | 262.144 | No disponible | No disponible | Modelo base sin cuantizar del que deriva este checkpoint |
| Qwen/Qwen3.5-2B | ~2 B | No disponible | No disponible | No disponible | Arquitectura sobre la que se construye la destilación |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una destilación comunitaria, no un lanzamiento oficial de Alibaba/Qwen; la calidad puede diferir de los modelos Qwen publicados.
- No hay benchmarks de precisión publicados (MMLU, GSM8K, HumanEval); no debe asumirse un nivel de calidad concreto sin evaluación propia.
- Riesgo de alucinación inherente a los modelos de 2B parámetros, especialmente en dominios especializados y en contextos muy largos.
- Idiomas soportados no documentados; la cobertura multilingüe más allá del inglés y el chino no está garantizada.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estándar para CUDA en este repositorio.
- La ventana de 262.144 tokens es la nativa de la arquitectura, pero no se documenta la degradación de calidad en contextos extremos ni el coste de memoria de la caché KV en esas longitudes.
- El benchmark de oQ frente a cuantización uniforme se realizó sobre Qwen3.5-35B-A3B y no constituye una evaluación de calidad de este checkpoint.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de un modelo base comunitario conviene verificar las condiciones del repositorio empero-ai/Qwen3.8-2B-Distill.
- La compatibilidad de runtime debe verificarse contra la versión concreta de mlx-lm, oMLX, LM Studio o mlx-swift empleada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RolanDorisTech/Qwen3.8-2B-Distill-MLX-oQ8e
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill
- Documentación de la metodología oQ: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- SqueezeLLM (arXiv:2306.07629): https://arxiv.org/abs/2306.07629
- LLM Compressor, observer imatrix: https://docs.vllm.ai/projects/llm-compressor/en/latest/examples/imatrix/
- Canal del autor: https://www.youtube.com/@RolanDorisTech

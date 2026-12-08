# pamohlyakov-work/bench-qwen3-32b-fork

## Resumen

Qwen3-32B es un modelo de lenguaje causal de tipo denso desarrollado por el equipo Qwen de Alibaba, presentado como parte de la tercera generación de la familia Qwen. Este repositorio concreto (`pamohlyakov-work/bench-qwen3-32b-fork`) es un fork de evaluación del modelo original `Qwen/Qwen3-32B`, publicado bajo licencia Apache 2.0 y con pesos en formato safetensors compatibles con la librería transformers. El modelo original cuenta con 32.800 millones de parámetros (31.200 millones excluyendo embeddings), 64 capas y atención con GQA (64 cabezas para consultas y 8 para claves/valores).

La propuesta central de Qwen3 es la capacidad de alternar entre un modo de razonamiento explícito (thinking mode) y un modo de respuesta directa (non-thinking mode) dentro del mismo modelo, controlable mediante el parámetro `enable_thinking` en la plantilla de chat. Esto permite usar un único checkpoint tanto para tareas de razonamiento complejo (matemáticas, código, lógica) como para diálogo general de baja latencia, sin necesidad de desplegar dos modelos distintos.

El contexto nativo es de 32.768 tokens, ampliable hasta 131.072 tokens mediante la técnica YaRN. El modelo está orientado a instrucciones, soporta más de 100 idiomas y está diseñado para integración con herramientas externas (function calling) y flujos agénticos. Es relevante para desarrolladores que buscan un modelo denso de tamaño medio-grande con licencia permisiva y buen equilibrio entre capacidades de razonamiento y coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (decoder-only) con GQA |
| Parametros totales | 32.762.123.264 (32,8B); 31,2B sin embeddings |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativo; 131.072 tokens con YaRN |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (soporte comunitario habitual: GGUF, AWQ, GPTQ en el modelo original) |
| Idiomas soportados | mas de 100 idiomas y dialectos segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 64 |
| Cabezas de atencion | 64 para Q, 8 para KV (GQA) |
| Tamano del repo | 65,5 GB |
| Libreria | transformers (>= 4.51.0) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Qwen3-32B es un transformer causal decoder-only denso con 64 capas y atención con grouped-query attention (64 cabezas de consulta y 8 de clave/valor), lo que reduce el coste de memoria del KV cache frente a una atención multi-cabeza completa. El modelo pasa por dos etapas: preentrenamiento y postentrenamiento. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset; tampoco especifica si se emplearon RLHF, DPO u otras técnicas de alineación concretas, por lo que esos datos deben considerarse no disponibles en la información proporcionada.

La innovación técnica más destacable es el soporte nativo de dos modos de operación en un único modelo: thinking mode, en el que el modelo genera contenido de razonamiento envuelto en etiquetas think antes de la respuesta final, y non-thinking mode, para diálogo directo. El modo se controla con `enable_thinking` en `apply_chat_template`. La model card recomienda para thinking mode `Temperature=0.6`, `TopP=0.95`, `TopK=20` y `MinP=0`, y advierte explícitamente contra la decodificación greedy por riesgo de degradación y repeticiones infinitas. Para contexto largo, la extensión a 131.072 tokens se realiza mediante YaRN.

## Capacidades

- Generación de texto y diálogo multi-turno con alineación orientada a preferencias humanas.
- Razonamiento explícito en modo thinking para matemáticas, lógica y código.
- Generación y comprensión de código, con soporte para tareas de programación complejas.
- Razonamiento matemático y resolución de problemas de sentido común.
- Cambio dinámico entre thinking y non-thinking mode en el mismo checkpoint.
- Soporte de tool calling y function calling en ambos modos, orientado a integración con herramientas externas.
- Capacidades agénticas para tareas de múltiples pasos con herramientas.
- Multilingüe: más de 100 idiomas y dialectos, con instrucciones y traducción.
- Escritura creativa, role-playing y seguimiento de instrucciones.
- Contexto largo de hasta 131.072 tokens mediante YaRN (32.768 nativo).

## Casos de uso

- Razonamiento matemático asistido: usar thinking mode para resolver problemas paso a paso, con la traza de razonamiento separada de la respuesta final, útil en herramientas educativas o de verificación.
- Generación de código en producción: integrar el modelo en pipelines de CI/CD para revisión, generación de tests o corrección de errores, aprovechando el modo non-thinking para baja latencia y el thinking para casos complejos.
- Agentes con herramientas: construir asistentes que llamen a APIs externas mediante function calling, con capacidad de planificación multi-paso en modo thinking.
- Atención al cliente automatizada: gestionar conversaciones multi-turno en varios idiomas con un contexto de hasta 32.768 tokens nativos, suficiente para historiales largos sin truncar.
- Análisis de documentos extensos: procesar contratos, informes o artículos de hasta 131.072 tokens con YaRN para extracción de información y resumen.
- Traducción y localización multilingüe: aprovechar el soporte de más de 100 idiomas para traducción automática y adaptación de contenido.
- Asistente de investigación: combinar razonamiento explícito y búsqueda de información para síntesis de literatura técnica.
- Despliegue de API compatible con OpenAI: servir el modelo con vLLM o SGLang para exponer un endpoint compatible con clientes existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog y la documentación oficiales de Qwen para datos de evaluación, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 65 GB solo para pesos, más overhead de KV cache; requiere GPUs de 80 GB (A100, H100) o múltiples GPUs.
- Cuantización a 8 bits: alrededor de 33-35 GB, viable en una A100 40 GB o en dos RTX 4090.
- Cuantización a 4 bits: alrededor de 17-20 GB, viable en una RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: A100 80 GB, H100 80 GB para precisión completa; RTX 4090/3090 para cuantización 4-8 bits.
- Cabe en GPU de consumo solo con cuantización (4 bits holgado en 24 GB; 8 bits ajustado).
- Opciones de despliegue: vLLM (>= 0.8.5) y SGLang (>= 0.4.6.post1) para servidores OpenAI-compatibles; llama.cpp, Ollama, LM Studio, MLX-LM y KTransformers para uso local.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-32B (este fork) | 32,8B denso | 32.768 nativo / 131.072 YaRN | Apache 2.0 | Thinking + non-thinking en un solo modelo |
| QwQ-32B | 32,8B denso | 131.072 | Apache 2.0 | Predecesor centrado en razonamiento; Qwen3 lo supera en thinking mode segun la model card |
| Qwen2.5-32B-Instruct | 32,8B denso | 131.072 | Apache 2.0 | Generación anterior; Qwen3 lo supera en non-thinking mode segun la model card |
| Modelos MoE de la familia Qwen3 | variable | variable | Apache 2.0 | Alternativa con menos parámetros activos y mayor eficiencia de inferencia |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada; las afirmaciones de superioridad proceden de la propia model card.

## Limitaciones y advertencias

- La decodificación greedy en thinking mode puede provocar degradación de rendimiento y repeticiones sin fin; se recomienda sampling con los parámetros indicados.
- Riesgo de alucinación inherente a los modelos de lenguaje; no verificado con datos específicos en la información disponible.
- Sesgos de entrenamiento no documentados en la model card proporcionada.
- El contexto nativo es de 32.768 tokens; superar esa longitud requiere configurar YaRN y puede degradar la calidad.
- La model card no detalla la composición del dataset ni las técnicas de alineación, lo que dificulta evaluar sesgos y limitaciones idiomáticas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el enlace de licencia del modelo original.
- Este repositorio es un fork de evaluación con 0 descargas y 0 likes; no es el checkpoint oficial y su integridad no está verificada por el autor original.
- Requiere transformers >= 4.51.0; versiones anteriores fallan con `KeyError: 'qwen3'`.

## Enlaces

- Hugging Face (este fork): https://huggingface.co/pamohlyakov-work/bench-qwen3-32b-fork
- Modelo original: https://huggingface.co/Qwen/Qwen3-32B
- Licencia original: https://huggingface.co/Qwen/Qwen3-32B/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat: https://chat.qwen.ai/
- Paper referenciado (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388

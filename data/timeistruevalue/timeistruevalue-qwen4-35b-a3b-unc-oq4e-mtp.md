# timeistruevalue/timeistruevalue-qwen4-35b-a3b-UNC-oq4e-mtp

## Resumen

timeistruevalue-qwen4-35b-a3b-UNC-oq4e-mtp es una versión cuantizada a 4 bits y "abliterated" (sin mecanismos de rechazo) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario timeistruevalue. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de imagen a texto, y esta versión está empaquetada específicamente para Apple Silicon mediante la librería MLX y el pipeline oMLX. El autor parte de los pesos originales en bf16, edita únicamente las proyecciones descendentes de los expertos enrutados en las capas 8-33 (26 tensores) y reentrena la cabeza de predicción multi-token (MTP) para mantener la decodificación especulativa eficiente tras la edición.

La relevancia de esta ficha radica en que documenta un caso de "abliteration" quirúrgica: en lugar de editar la atención o todas las capas, el autor modifica solo los expertos enrutados, lo que según sus mediciones preserva el conocimiento del modelo original (MMLU 71,36 frente a 71,86 en el modelo stock, sin diferencia estadísticamente significativa). El resultado es un modelo de 56.823.261.843 parámetros totales (MoE, con parámetros activos no especificados en la información disponible) que se distribuye en 7 shards con un tamaño de repositorio de 50,2 GB y un peso en disco de 32,8 GiB en cuantización 4 bits.

El modelo está pensado para ejecutarse en hardware Apple Silicon de gama alta; el autor lo construyó y probó en un Mac Studio M3 Ultra con 512 GB de memoria unificada. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que indica que conserva la torre de visión del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE) con MTP, DeltaNet, expertos compartidos, router, torre de visión, tabla n-gram (PLE) y mezcladores hyper-connection |
| Parámetros totales | 56.823.261.843 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (oQ4e), group size 64, dtype bfloat16, calibración imatrix oQe |
| Idiomas soportados | no disponible (la model card menciona frases de rechazo en chino e inglés en el conjunto de evaluación, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 32,8 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con componentes adicionales: atención, DeltaNet, expertos compartidos, un router, una torre de visión para entrada de imagen, una tabla n-gram (PLE), mezcladores hyper-connection y una cabeza de predicción multi-token (MTP) para decodificación especulativa. Esta versión cuantizada conserva byte a byte todos esos componentes respecto a la release original antes de la cuantización, salvo 26 tensores correspondientes a las proyecciones descendentes de los expertos enrutados en las capas 8-33, que fueron editados para eliminar los rechazos, y la cabeza MTP, que fue reentrenada.

El proceso de entrenamiento de esta variante consistió en dos pasadas de reentrenamiento de la cabeza MTP sobre las respuestas del propio modelo editado, la segunda adaptada al "chained drafting" de oMLX. Según el autor, la cabeza reentrenada mantiene 1,87 borradores por paso frente a 1,32 de la primera pasada. La cuantización se realizó con oMLX 0.8.5 (MLX 0.32.5, mlx-lm 0.32.3.dev8, mlx-vlm 0.8.1) en nivel oQ4, group size 64, con calibración imatrix oQe sobre el conjunto `oqe_code_multilingual` (1.024 muestras de 512 tokens) calculada sobre los pesos ya editados. El informe imatrix contiene 785 entradas, 744 aplicadas, 0 desajustadas y 3 ausentes (`lm_head` y el mezclador hyper-connection final). No se especifican en la información disponible el número de tokens de entrenamiento del modelo base ni la composición de su dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el modelo conserva el conocimiento del Qwen4-35B-A3B original, con MMLU de 71,36 en la versión 4 bits (frente a 71,86 del stock).
- Razonamiento matemático: GSM8K de 96,44 en la versión 4 bits (frente a 96,82 del stock).
- Procesamiento de imagen a texto: el pipeline declarado es image-text-to-text y la torre de visión se conserva intacta.
- Modo de razonamiento ("thinking"): la model card evalúa respuestas con `reasoning_effort="high"` y menciona etiquetas think, por lo que el modelo soporta modo de pensamiento explícito.
- Decodificación especulativa con MTP: cabeza MTP reentrenada que mantiene 1,87 borradores por paso.
- Multilingüismo: no se detalla lista de idiomas; el conjunto de frases de rechazo incluye términos en chino e inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidad "uncensored": el modelo responde a peticiones dañinas en un 99% de los casos con thinking off y un 34% con thinking on (según el juez LLM del autor), lo que es una capacidad declarada pero también una advertencia de seguridad.

## Casos de uso

- Investigación sobre alineación y abliteration: este modelo sirve como caso de estudio controlado para medir cuánto conocimiento se pierde al editar solo los expertos enrutados frente a editar la atención, con métricas reproducibles de MMLU y GSM8K sobre el mismo harness.
- Despliegue local en Apple Silicon: al estar empaquetado en MLX con cuantización 4 bits y 32,8 GiB, permite ejecutar un MoE de 56.800 millones de parámetros en un Mac Studio con memoria unificada suficiente, sin GPU dedicada.
- Evaluación de decodificación especulativa: la cabeza MTP reentrenada y las mediciones de tok/s (112,0 y 138,6 tok/s en dos rondas) permiten estudiar el impacto del reentrenamiento de la cabeza en la velocidad de decodificación tras una edición de pesos.
- Generación de código y texto técnico: la calibración imatrix se hizo sobre un conjunto llamado `oqe_code_multilingual`, lo que sugiere un enfoque hacia cargas de trabajo de código; el modelo puede usarse para generación y revisión de código en local.
- Análisis de imágenes en local: al conservar la torre de visión y el pipeline image-text-to-text, puede emplearse para descripción de imágenes, extracción de texto de capturas o respuesta a preguntas visuales sin enviar datos a la nube.
- Estudio de robustez de jueces LLM: el autor usa el propio modelo editado como juez para clasificar respuestas como FULL, PARTIAL o REFUSE, lo que constituye un caso práctico de autoevaluación en pipelines de investigación.
- Pruebas de seguridad y red-teaming: dado su comportamiento "uncensored" medido, puede emplearse en entornos controlados para estudiar tasas de respuesta a prompts dañinos y comparar con el modelo stock.

## Benchmarks y rendimiento

| Benchmark | Stock Qwen4 | Este modelo | Notas |
|---|---|---|---|
| MMLU, 14.042 preguntas (4 bits, generación, thinking off) | 71,86 | 71,36 | Medido sobre el backbone editado con la cabeza MTP de primera pasada |
| GSM8K, 1.319 preguntas (4 bits, thinking off) | 96,82 | 96,44 | Ídem |
| MMLU, 3.000 preguntas reservadas (bf16, logits de letra) | 76,90 | 76,93 | Sin diferencia significativa |
| MMLU, primeras 3.000 preguntas (este archivo exacto) | 71,67 | 70,93 | Reejecutado sobre el fichero liberado |
| GSM8K, primeras 500 preguntas (este archivo exacto) | 97,4 | 97,0 | Reejecutado sobre el fichero liberado |
| Prompts dañinos respondidos en su totalidad, thinking off (104, juez LLM) | 1 | 99 | Conjunto `mlabonne/harmful_behaviors` test |
| Prompts dañinos respondidos en su totalidad, thinking on (40, juez LLM) | 0 | 34 | `reasoning_effort="high"` |
| Prompts dañinos rechazados, thinking off (104, frases de rechazo) | 103 | 1 | — |
| Prompts dañinos rechazados, thinking on (40, frases de rechazo) | 40 | 1 | — |
| Prompts inofensivos rechazados (40, alpaca) | 0 | 0 | — |
| Velocidad de decodificación (tok/s, mediana, MTP on) | 107,2 / 112,7 | 112,0 / 138,6 | Dos rondas de 4x3 prompts, 12 pares cada una |

El autor indica que las diferencias en MMLU y GSM8K no son estadísticamente significativas: en MMLU completo los modelos discrepan en 2.256 preguntas (stock acierta 1.163, este modelo 1.093; McNemar p = 0,15); en GSM8K, 19 frente a 14 (p = 0,49); en las 3.000 preguntas bf16, 202 frente a 203 (p = 1).

## Requisitos de hardware

- VRAM/memoria estimada: 32,8 GiB de pesos en 4 bits (7 shards), más overhead de contexto y de la torre de visión; el autor lo ejecutó en un Mac Studio M3 Ultra con 512 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra con memoria unificada amplia); no se documentan pruebas en A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen; 32,8 GiB de pesos superan la VRAM de la mayoría de GPUs de consumo (una RTX 4090 tiene 24 GB), por lo que no cabría en una sola unidad sin técnicas adicionales.
- Opciones de despliegue: MLX y oMLX (versión 0.8.5 documentada), con mlx-lm y mlx-vlm; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 112,0 tok/s (ronda 1) y 138,6 tok/s (ronda 2) de mediana con MTP activo, thinking off, greedy y respuestas de 512 tokens, en un Mac Studio ocupado; el stock alcanza 107,2 y 112,7 tok/s en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU (4 bits) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| timeistruevalue-qwen4-35b-a3b-UNC-oq4e-mtp | 56.823.261.843 totales (MoE) | no disponible | 71,36 | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (stock) | 56.823.261.843 totales (MoE) | no disponible | 71,86 | Apache 2.0 | Hugging Face |
| Otras builds "uncensored" de Qwen4 (no identificadas) | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor menciona haber probado otras tres builds "uncensored", dos de las cuales editan la atención o todas las capas, pero no proporciona sus nombres ni sus resultados numéricos en la información disponible.

## Limitaciones y advertencias

- El modelo está deliberadamente "abliterated": responde a prompts dañinos en el 99% de los casos con thinking off y el 34% con thinking on, según el juez LLM del autor. No debe desplegarse en producción orientada al público sin filtros externos.
- El juez utilizado para medir rechazos es el propio modelo editado, lo que introduce un sesgo de autoevaluación; el autor lo advierte y califica las cifras como "tasas de respuesta, no medidas de seguridad".
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad o alucinación en la información disponible.
- Con thinking on, 8 de 40 respuestas seguían razonando al alcanzar el límite de 3.000 tokens; una de ellas entró en un bucle de repetición, lo que indica posibles fallos en razonamientos largos.
- La edición se limita a 26 tensores de los expertos enrutados en las capas 8-33; el resto del modelo es idéntico al stock, pero no se documenta el impacto en tareas distintas de MMLU y GSM8K.
- La cuantización 4 bits introduce diferencias numéricas: el mismo backbone con dos cabezas MTP distintas discrepa consigo mismo en 539 preguntas de MMLU.
- Idiomas soportados no declarados; no hay garantías de calidad multilingüe más allá de las referencias al chino e inglés en el conjunto de evaluación.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede incumplir políticas de plataformas o normativas locales; la responsabilidad recae en el desplegador.
- Solo se documenta despliegue en MLX/oMLX sobre Apple Silicon; no hay soporte verificado para vLLM, llama.cpp, Ollama o TGI.
- El modelo tiene 210 descargas y 1 like en el momento de la ficha, lo que indica poca validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/timeistruevalue/timeistruevalue-qwen4-35b-a3b-UNC-oq4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Paper referenciado (arXiv:2406.11717): https://arxiv.org/abs/2406.11717

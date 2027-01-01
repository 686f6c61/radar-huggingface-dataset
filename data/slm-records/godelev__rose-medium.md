# SLM-Records/GODELEV__Rose-Medium

## Resumen
Rose-Medium es un modelo de lenguaje causal de 97,82 millones de parámetros desarrollado por SLM-Records (autor GODELEV) bajo la arquitectura propietaria Rose X1. Es el hermano mayor de Rose-Mini (~49,4M de parámetros) y amplía tanto la capacidad como el entrenamiento: 24 capas, 512 dimensiones ocultas, 8 cabezas de atención con 2 cabezas KV, vocabulario de 32.768 tokens y una ventana de contexto nativa de 2.048 tokens. Se entrenó con aproximadamente 80,06B de tokens y está orientado exclusivamente al inglés.

El modelo se publica como experimento de escalado de la familia Rose X1: el propio autor lo presenta como una validación de que el diseño escala, pero también como un caso de estudio de cuellos de botella (sospecha que 512 dimensiones ocultas son demasiado estrechas para 24 capas). Su relevancia actual es limitada fuera del ámbito de investigación: es un checkpoint pequeño, con licencia Apache 2.0, pesos en safetensors y código personalizado (`custom_code`), pensado para inspección arquitectónica y experimentación con modelos sub-100M.

El rendimiento publicado es modesto y coherente con su tamaño: MMLU 23,98%, HellaSwag 35,29%, PIQA 62,95% y perplejidad de palabra en WikiText-2 de 27,67. No dispone de resultados de benchmarks de código, matemáticas o tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, arquitectura propietaria Rose X1 (24 capas, 512 dim. ocultas, 8 cabezas de atencion, 2 cabezas KV) |
| Parametros totales | 97.820.160 (~97,82M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens nativos |
| Tipos de cuantizacion | No disponible (el repo solo publica pesos safetensors en precision completa; se podria cuantizar a FP16, INT8 o GGUF de forma externa, pero no hay artefactos publicados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 0,4 GB), con `custom_code` que requiere `trust_remote_code` |

## Arquitectura y entrenamiento
Rose-Medium emplea un transformer causal decoder-only con la arquitectura Rose X1: 24 capas, 512 dimensiones ocultas, 8 cabezas de atencion y 2 cabezas KV (atencion grouped-query), con un vocabulario de 32.768 tokens y un maximo de posiciones de 2.048. La configuracion completa se incluye en el repositorio. La arquitectura no es estandar de `transformers`: el repositorio usa `custom_code`, por lo que es necesario cargar el modelo con `trust_remote_code=True`. El autor cita como referencia a Rose-Mini (~49,4M de parametros, contexto 1.024) como base del experimento de escalado.

El entrenamiento cubre aproximadamente 80,06B de tokens (la model card menciona "80B Tokens"), lo que supone un ratio de unos 818 tokens por parametro. La model card no detalla la composicion del dataset, si hubo RLHF/DPO o instrucciones, ni innovaciones como decodificacion especulativa. El propio autor senala como hipotesis que la dimension oculta de 512 puede ser insuficiente para 24 capas, lo que explicaria la brecha entre benchmarks de conocimiento y los que exigen razonamiento (por ejemplo, ARC-Easy 44,19% frente a ARC-Challenge 26,19%).

## Capacidades
- Generacion de texto autoregresiva en ingles con contexto nativo de 2.048 tokens.
- Completado y modelado de lenguaje general; evaluacion 0-shot publicada en 17 benchmarks.
- Comprension de sentido comun y frases (PIQA 62,95%, COPA 69,00%, SWAG 52,79%).
- Conocimiento general limitado (MMLU 23,98%, OpenBookQA 32,60%, CommonsenseQA 21,21%).
- Razonamiento aritmetico muy basico: ArithMark 3 con 38,30%.
- Juicio gramatical en ingles relativamente solido para su tamano (BLiMP 79,30%).
- No dispone de tool calling / function calling documentado.
- No dispone de modo de razonamiento explicito, ni capacidades de vision, audio o agentes.
- Soporte multilingue: solo ingles.
- Evaluacion agregada en BananaMind Base Bench 1.1: 1098,7 Elo (Rose-Mini: 1037 Elo).

## Casos de uso
- Investigacion de arquitecturas sub-100M: analizar el diseño Rose X1 (GQA con 2 cabezas KV en 512 dimensiones) para estudiar el compromiso profundidad/anchura en modelos pequenos.
- Experimentos de escalado controlado: comparar directamente Rose-Mini (49,4M, 1.024 de contexto) con Rose-Medium (97,82M, 2.048) para aislar el efecto de doblar parametros y contexto.
- Generacion de texto en ingles con requisitos de recursos minimos: completados, parafrasis y continuaciones cortas con un modelo de 0,4 GB en disco desplegable en CPU.
- Base para ajuste fino (fine-tuning) academico: su licencia Apache 2.0 y tamano permiten entrenar adapters LoRA en una unica GPU consumer para tareas de clasificacion o generacion especificas en ingles.
- Suite de evaluacion de tokenizadores y checkpoints: servir de linea base para medir perplejidad en WikiText-2 (27,67 word_perplexity; 1,86 byte_perplexity) frente a otros modelos de su rango.
- Prototipado educativo de modelos de lenguaje: inspeccionar pesos, atencion y grafo de arquitectura (la model card enlaza un visor de grafo) en cursos o talleres de IA.
- Filtrado o scoring de texto en ingles de baja latencia en entornos sin GPU, recurriendo a cuantizacion externa del checkpoint safetensors.

## Benchmarks y rendimiento
Evaluacion publicada en modo 0-shot en la model card:

| Benchmark | Metrica | Rose-Medium | Rose-Mini |
|---|---|---:|---:|
| Parametros | - | 97,82M | ~49,4M |
| Contexto nativo | tokens | 2.048 | 1.024 |
| ArithMark 3 | score | 38,30% | 36,50% |
| BananaMind Base Bench 1.1 | Elo | 1.098,7 | 1.037 |
| HellaSwag | acc_norm | 35,2918% | no disponible |
| PIQA | acc_norm | 62,9489% | no disponible |
| ARC-Easy | acc_norm | 44,1919% | no disponible |
| ARC-Challenge | acc_norm | 26,1945% | no disponible |
| WinoGrande | acc | 49,8027% | no disponible |
| BoolQ | acc | 55,6575% | no disponible |
| OpenBookQA | acc_norm | 32,6000% | no disponible |
| CommonsenseQA | acc | 21,2121% | no disponible |
| LAMBADA | acc | 31,7097% | no disponible |
| BLiMP | acc | 79,2970% | no disponible |
| MMLU | acc | 23,9781% | no disponible |
| WikiText-2 | word_perplexity | 27,6658 | no disponible |
| WikiText-2 | byte_perplexity | 1,8606 | no disponible |
| SciQ | acc_norm | 67,1000% | no disponible |
| COPA | acc | 69,0000% | no disponible |
| RACE | acc | 29,0909% | no disponible |
| SWAG | acc_norm | 52,7942% | no disponible |
| TruthfulQA MC2 | acc | 41,8316% | no disponible |

No se han publicado resultados de HumanEval, GSM8K, MBPP ni benchmarks de tool calling en la informacion disponible.

## Requisitos de hardware
- Memoria del repo: 0,4 GB en safetensors. Inferencia en FP32: ~0,39 GB de pesos (97,82M x 4 bytes) mas estados de atencion y KV cache; con 2.048 tokens y 2 cabezas KV de 512 dimensiones, el KV cache es del orden de unos 4-8 MB en FP16 por secuencia, por lo que la huella total es inferior a 1 GB.
- Cabe en CPU y en cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4090). No se requiere GPU dedicada.
- GPUs recomendadas: para desarrollo, RTX 4090 o A100/H100 son excesivas; sirven para entrenamiento y fine-tuning. Para inferencia real, cualquier GPU consumer reciente es suficiente.
- Despliegue: libreria `transformers` con `trust_remote_code=True` (la arquitectura es personalizada, no soportada de serie). No hay confirmacion en la informacion disponible de soporte en vLLM, llama.cpp, Ollama o TGI; al ser una arquitectura `custom_code`, la conversion a GGUF requeriria implementar el mapeo de la arquitectura Rose X1.
- Latencia y throughput: no disponibles en la documentacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Referencia de rendimiento |
|---|---|---|---|---|---|
| Rose-Medium | 97,82M | 2.048 | Apache 2.0 | Hugging Face (repo propio) | MMLU 23,98%; PIQA 62,95%; WikiText-2 ppl 27,67 |
| Rose-Mini | ~49,4M | 1.024 | Apache 2.0 (segun repo del autor) | Hugging Face (repo propio) | ArithMark 3 36,50%; BananaMind 1.037 Elo |
| GPT-2 small (OpenAI) | 124M | 1.024 | MIT | Hugging Face, amplia difusion | Benchmark no disponible en la informacion proporcionada |
| Pythia-160M (EleutherAI) | 160M | 2.048 | Apache 2.0 | Hugging Face, amplia difusion | Benchmark no disponible en la informacion proporcionada |

Para GPT-2 small y Pythia-160M no se han incluido cifras comparativas de benchmarks porque la informacion proporcionada solo contiene los resultados de la familia Rose. La comparativa valida con datos es frontamente dentro de la familia Rose: Rose-Medium mejora a Rose-Mini en contexto (2.048 frente a 1.024) y en los dos agregados publicados (BananaMind 1.098,7 frente a 1.037 Elo; ArithMark 3 38,30% frente a 36,50%).

## Limitaciones y advertencias
- Solo ingles: no esta entrenado ni evaluado para otros idiomas.
- Contexto nativo de 2.048 tokens: insuficiente para tareas de contexto largo (documentos extensos, analisis de repositorios, conversaciones prolongadas).
- Rendimiento bajo en conocimiento y razonamiento: MMLU 23,98%, ARC-Easy 44,19%, CommonsenseQA 21,21%; no es apto como asistente general ni para tareas que requieran razonamiento complejo.
- Riesgo alto de alucinacion en preguntas factuales: el modelo tiene 97,82M de parametros y no consta alineamiento (RLHF/DPO) en la informacion disponible.
- El autor documenta un posible cuello de botella estructural: la dimension oculta de 512 podria ser demasiado estrecha para 24 capas, con una brecha notable entre ARC-Easy (44,19%) y ARC-Challenge (26,19%).
- No hay soporte documentado de tool calling, agentes, modo de razonamiento, vision ni audio.
- Carga no estandar: requiere `trust_remote_code=True` por el uso de arquitectura y configuracion personalizadas; auditar el codigo remoto antes de desplegar.
- Sin cuantizaciones publicadas ni integracion verificada en runtimes de inferencia populares (vLLM, llama.cpp, Ollama, TGI).
- Licencia Apache 2.0 permite uso comercial, pero no se publica informacion sobre composicion del dataset de entrenamiento, con el riesgo de copyright o contaminacion que ello implica.
- Modelo recien publicado (creado el 31 de diciembre de 2026) sin descargas ni validacion externa de terceros.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/SLM-Records/GODELEV__Rose-Medium
- Model card original de GODELEV/Rose-Medium (referenciada): https://huggingface.co/GODELEV/Rose-Medium
- Visor de grafo de arquitectura (hfviewer): https://hfviewer.com/GODELEV/Rose-Medium?utm_source=huggingface&utm_medium=embedded_model_card&utm_campaign=GODELEV_Rose-Medium_card
- API de grafo de arquitectura: https://hfviewer.com/api/card.svg?source=GODELEV%2FRose-Medium&granularity=0
- Rose-Mini (modelo predecesor): no disponible en la informacion proporcionada
- Paper, blog o repositorio de codigo adicional: no disponibles en la informacion proporcionada

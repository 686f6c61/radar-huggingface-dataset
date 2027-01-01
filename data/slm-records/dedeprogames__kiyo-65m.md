# SLM-Records/DedeProGames__Kiyo-65M

## Resumen
Kiyo-65M es un modelo de lenguaje causal de tipo decoder-only desarrollado por SLM-Records (publicado en el Hub bajo el usuario DedeProGames). Es el miembro mas pequeno de la familia Kiyo y esta disenado como modelo base preentrenado desde cero sobre 80.000 millones de tokens extraidos de FineWeb-Edu, DCLM-Baseline, FineMath y Stack-v3-train.

El modelo sigue la arquitectura Llama de estilo SmolLM2 (atencion con query agrupada, RMSNorm, SwiGLU y embeddings de entrada/salida compartidos) y reutiliza el vocabulario de 49.152 tokens de SmolLM2, pero reduce la profundidad a 15 capas y la dimension oculta a 512, lo que da un total de 64.994.816 parametros. La ventana de contexto es de 2.048 tokens.

Su relevancia radica en que demuestra que un modelo de menos de 65M de parametros, entrenado con el mismo mezcla de datos y codigo que modelos mayores de la familia, puede alcanzar resultados competitivos frente a otros modelos de ~50M en tareas de comprension de lenguaje de sentido comun (ARC-Easy, PIQA, ARC-Challenge, HellaSwag). Es util como referencia para investigacion sobre escalado de modelos pequenos y como base para fine-tuning ligero en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-style decoder (estilo SmolLM2), decoder-only causal |
| Parametros totales | 64.994.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 15 |
| Dimension oculta | 512 |
| Dimension intermedia (FFN) | 1.216 |
| Cabezas de atencion | 8 |
| Cabezas KV | 4 |
| Dimension por cabeza | 64 |
| Tipo de atencion | Grouped query attention |
| Activacion | SwiGLU |
| Normalizacion | RMSNorm |
| Codificacion posicional | RoPE (theta 10.000) |
| Vocabulario | 49.152 tokens |
| Embeddings | Tied input/output embeddings |

## Arquitectura y entrenamiento
Kiyo-65M emplea una arquitectura transformer decoder-only de inspiracion Llama, siguiendo la receta arquitectonica de SmolLM2-135M. En concreto utiliza 15 capas, dimension residual de 512, dimension intermedia de 1.216, 8 cabezas de atencion y 4 cabezas KV (grouped query attention con dimension de cabeza 64), RMSNorm como normalizacion, SwiGLU como activacion, RoPE con theta 10.000 como codificacion posicional y embeddings de entrada/salida compartidos. El vocabulario de 49.152 tokens es el mismo que el de SmolLM2. No es un modelo destilado ni podado de Kiyo-135M: se entreno de forma independiente desde una inicializacion aleatoria.

El entrenamiento consumio 79.999.533.056 tokens (~80B) distribuidos en cuatro fuentes: FineWeb-Edu (45,0%, texto web educativamente filtrado), DCLM-Baseline (30,0%, texto web de alta calidad), Stack-v3-train (17,5%, codigo fuente) y FineMath (7,5%, razonamiento matematico). Se realizaron 152.587 pasos de optimizador con 524.288 tokens por paso, con tasa de aprendizaje maxima de 2,0e-3 y un schedule warmup-stable-decay en 1/sqrt. La model card no indica el uso de RLHF, DPO ni tecnicas de post-entrenamiento; el modelo se presenta como base.

## Capacidades
- Generacion de texto autoregresiva en ingles (completado de texto, continuacion de prompts).
- Comprension de lenguaje de sentido comun y conocimiento general a nivel basico (evaluado en ARC-Easy, ARC-Challenge, PIQA y HellaSwag).
- Generacion de codigo y texto tecnico, dado que el 17,5% del corpus de entrenamiento proviene de Stack-v3-train.
- Razonamiento matematico elemental, con un 7,5% de FineMath en la mezcla.
- Modelo base: no sigue instrucciones al estilo de un sistema conversacional; produce continuaciones de texto.
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning, vision, audio ni modo thinking.
- Monolingue en ingles.

## Casos de uso
- Completado de texto en ingles para autocompletar, generacion asistida de parrafos o continuaciones de frases en aplicaciones de escritura: el modelo esta entrenado como causal LM sobre mezcla web educativa y tecnica, por lo que es adecuado para prose continuacion aunque con calidad limitada por su tamano.
- Fine-tuning ligero para tareas especificas de dominio con recursos minimos: al tener 65M de parametros y 49k de vocabulario compartido con SmolLM2, se puede adaptar en una GPU consumer (por ejemplo una RTX 3060 o similar) para clasificacion, extraccion o generacion restringida en ingles.
- Prototipado y ablations en investigacion sobre escalado: sirve como punto de referencia pequeno para comparar recetas de datos, schedules de aprendizaje o cambios arquitectonicos frente a modelos similares de ~50M y a SmolLM2-135M.
- Generacion de fragmentos de codigo o completado en entornos de desarrollo con restricciones de memoria: el 17,5% de Stack-v3-train le da cierta capacidad para continuar codigo, aunque sin seguir instrucciones ni ejecutar razonamiento profundo.
- Evaluacion comparativa en el Open SLM Leaderboard: puede usarse como baseline para modelos muy pequenos en benchmarks de sentido comun y comprension basica.
- Despliegue en CPU o dispositivos edge como modelo de juguete o componente de un pipeline de bajo consumo: el tamano (~0,1 GB en bfloat16) permite inferencia rapida en entornos sin GPU, aunque con calidad de generacion acotada.
- Demo educativa de entrenamiento de LLM: la model card documenta optimizador, tokens, pasos y mezcla de datos, por lo que es un ejemplo reproducible para cursos o talleres sobre preentrenamiento de modelos pequenos.

## Benchmarks y rendimiento

Precision zero-shot (%) en los mismos cuatro benchmarks usados para Kiyo-230M-Preview, tomados del Open SLM Leaderboard segun la model card:

| Benchmark | Kiyo-65M | Veyra2-Apricot-50M-Base | Supra-50M-Base | BananaMind-2-Medium |
|---|---:|---:|---:|---:|
| ARC-Easy | 46,51 | 42,47 | 45,88 | 43,81 |
| PIQA | 62,30 | 62,13 | 62,51 | 61,86 |
| ARC-Challenge | 23,29 | 23,29 | 25,00 | 25,34 |
| HellaSwag | 31,98 | 31,28 | 31,83 | 32,43 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware
- VRAM estimada para inferencia: en bfloat16/float16 los 64,99M de parametros ocupan aproximadamente 0,13 GB solo en pesos; con activaciones y KV cache para 2.048 tokens la huella practica es de menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una GTX 1660, RTX 3060 o superior ya alberga el modelo. En entornos profesionales, A100, H100 o L4 son redundantes por sobredimensionadas, aunque viables.
- Compatible con GPU consumer: si, incluida cualquier GPU con >=2 GB de VRAM y capacidad bfloat16 o float16 (o incluso CPU).
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference` en el Hub) y endpoints compatibles; llama.cpp, Ollama o vLLM no estan documentados en los metadatos, pero por arquitectura Llama y safetensors son integrables aunque no se haya publicado variante GGUF.
- Latencia y throughput estimados: no disponibles. Por tamano (~65M), el throughput esperado en GPU consumer es alto y la latencia baja, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento (segun benchmarks anteriores) |
|---|---:|---:|---|---|---|
| Kiyo-65M | 64.994.816 | 2.048 | Apache 2.0 | Hugging Face (SLM-Records/DedeProGames__Kiyo-65M) | ARC-Easy 46,51; PIQA 62,30; ARC-Challenge 23,29; HellaSwag 31,98 |
| Veyra2-Apricot-50M-Base | ~50M (segun nombre) | no disponible | no disponible | no disponible | ARC-Easy 42,47; PIQA 62,13; ARC-Challenge 23,29; HellaSwag 31,28 |
| Supra-50M-Base | ~50M (segun nombre) | no disponible | no disponible | no disponible | ARC-Easy 45,88; PIQA 62,51; ARC-Challenge 25,00; HellaSwag 31,83 |
| BananaMind-2-Medium | no disponible | no disponible | no disponible | no disponible | ARC-Easy 43,81; PIQA 61,86; ARC-Challenge 25,34; HellaSwag 32,43 |
| SmolLM2-135M | 135M | 8.192 (segun model card de SmolLM2) | no disponible en la informacion aqui | HuggingFaceTB/SmolLM2-135M | no disponible en la informacion de esta ficha |

Nota: Kiyo-65M supera a los tres modelos de ~50M en ARC-Easy y PIQA segun la tabla de la model card, pero queda por detras de Supra-50M-Base y BananaMind-2-Medium en ARC-Challenge, y es cercano al resto en HellaSwag. No hay datos publicados de comparacion con Kiyo-230M-Preview en esta ficha.

## Limitaciones y advertencias
- Modelo base: no esta entrenado para seguir instrucciones ni para conversacion; hay que usarlo como generador de continuaciones.
- Con 65M de parametros y 80B tokens, la precision cae drasticamente en razonamiento cuantitativo, logica multi-paso y seguimiento de contexto largo; segun el autor, se acerca a aleatorio en tareas dificiles.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o tareas que requieran memoria extensa.
- Solo ingles; no se garantiza soporte de otros idiomas.
- Puede generar hechos incorrectos y no debe emplearse en decisiones de alto riesgo sin verificacion.
- Riesgo de repeticion o deriva en salidas largas: hay que fijar un limite finito de generacion.
- No se documentan sesgos especificos, pero al estar entrenado sobre texto web filtrado puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero la condicion de modelo base no instruido limita su aplicabilidad directa en productos sin post-entrenamiento o fine-tuning.
- No se han documentado variantes cuantizadas oficiales (GGUF, AWQ, GPTQ, etc.), lo que obliga a cuantizar manualmente si se requiere.
- El modelo se publico el 31 de diciembre de 2026 y tiene 0 descargas y 0 likes en el momento consultado: no existen metricas de comunidad ni evaluaciones independientes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/DedeProGames__Kiyo-65M
- ID en la model card para uso en transformers: `DedeProGames/Kiyo-65M`
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- DCLM-Baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Stack-v3-train: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- SmolLM2-135M (arquitectura de referencia): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- No se han proporcionado enlaces a paper, blog, repositorio GitHub ni demo adicionales en la informacion disponible.

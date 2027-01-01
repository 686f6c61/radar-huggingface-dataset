# smoothovalrock/Ministral-3-14B-Reasoning-2512-Plato-v1-Heretic-GGUF

## Resumen

Ministral-3-14B-Reasoning-2512-Plato-v1-Heretic-GGUF es una versión post-entrenada y cuantizada en GGUF del modelo mistralai/Ministral-3-14B-Reasoning-2512 (diciembre de 2025), publicada por el usuario smoothovalrock bajo el método "Plato's Key v1". Se distribuye como pesos GGUF para llama.cpp con soporte multimodal de visión (proyector Pixtral `mmproj`) y un ajuste de razonamiento orientado a reducir bucles de duda en las etiquetas think y a eliminar rechazos innecesarios ("heretic"/uncensored).

El modelo base es un transformer denso de 40 capas con GQA 32:8, `d_model = 5120`, `d_ff = 14336` y vocabulario Tekken de 131.072 tokens, con ventana de contexto de 128K declarada en la model card (configuración YaRN/SwiGLU). Según el autor, el stock Q4_K_M del modelo base mostraba bucles repetitivos de razonamiento con un presupuesto de 4.096 tokens (truncando el 37,2% de HumanEval+ y sin resolver ninguno de los 30 problemas de AIME 2024), mientras que esta variante mejora HumanEval a 80,49% y HumanEval+ a 75,61% con un 88% menos de tokens generados.

Es relevante ahora porque combina razonamiento multimodal, visión y código en un tamaño de 14B desplegable en GPU de consumo o servidor pequeño, con una cuantización GGUF lista para llama.cpp/Ollama, y porque documenta una metodología (subespacios de rechazo, alineación CKA a profesores, ajuste de la salida de think) con métricas antes/después verificables publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 40 capas, GQA 32:8, SwiGLU, YaRN, multimodal (proyector Pixtral `mmproj`) |
| Parametros totales | 14B según nombre y modelo base (recuento sin verificar; no inferir de tamaño de pesos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (según referencias de la model card) |
| Tipos de cuantizacion | GGUF con mezcla de cuantizaciones: promoción residual-trunk `Q8_0`/`Q6_K`, `Q4_K_M` en el modelo base; delta `BF16` de bajo rango; LoRA quirúrgica "Clean-Basis Heretic" reversible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), más proyector `mmproj` para visión |
| Tamaño del repositorio | 38,2 GB |
| Pipeline | image-text-to-text |
| Base model | mistralai/Ministral-3-14B-Reasoning-2512 |
| Descargas / like | 916 descargas, 1 like (a 2027-01-01) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ministral-3-14B-Reasoning-2512: un transformer denso de 40 bloques con GQA 32:8, dimensión de modelo 5120, FFN SwiGLU de 14.336 y tokenizador Tekken de 131.072 entradas, ampliado con un proyector de visión Pixtral (`mmproj`) para entrada de imagen y texto. Sobre esos pesos, el autor aplica una cuantización GGUF con promoción selectiva de bloques residuales a `Q8_0`/`Q6_K`, un delta de bajo rango en `BF16` y una "Clean-Basis Heretic LoRA" reversible.

El post-entrenamiento ("Plato's Key v1") se describe en dos etapas. En la primera se perfila la concentración de rechazo por capa en los 40 bloques y se extrae una base ortonormal de rango 2, `R_l = [r_{1,l}, r_{2,l}] ∈ ℝ^{5120×2}`, ortogonal a un subconjunto de ingeniería benigna (atomics sin bloqueo, parches de kernel, reducciones warp CUDA/HIP, solvers de grafos/DP, impedancia RF/PCB y despacho de herramientas) en `blk.10..36`, dejando intactos `blk.0..9` y `blk.37..39`, con medidas en tres fronteras del tokenizador Tekken (inicio de think, punto medio `+24` tokens y inicio de respuesta tras cierre de think). En la segunda etapa se alinean resultados intermedios en los bloques 12, 26 y 36 (30%/65%/90% de profundidad) frente a trayectorias cacheadas de profesores frontera mediante el estimador `HSIC_1` de CKA lineal sobre 93 matrices SwiGLU de rango 32 (`ffn_gate`, `ffn_up`, `ffn_down` en `blk.4..34`), y se refina el riesgo de salida del cierre de think en derivaciones de 75 a 520 tokens, con peso normalizado 52,0× en el token de cierre, 3,0× en la cláusula de verificación final de 7 tokens y 0,42× en los pasos internos, junto con una modificación del mensaje de sistema por defecto en la plantilla de chat. No se detallan en la ficha el número de tokens de entrenamiento ni la composición completa del dataset de RLHF/DPO más allá de estas referencias a trayectorias de profesores y al subconjunto de ingeniería.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento extenso, basado en las etiquetas think.
- Capacidad multimodal de imagen y texto: la pipeline es `image-text-to-text` y se incluye un proyector Pixtral (`mmproj`).
- Generación de código y resolución de problemas de programación (evaluado en HumanEval/HumanEval+ con EvalPlus).
- Razonamiento matemático (AIME 2024) y cumplimiento de instrucciones (IFEval).
- Soporte de tool calling / despacho de herramientas en el ajuste declarado (subconjunto de ingeniería benigna incluye despacho de herramientas); no se cuantifica en la ficha.
- Ajuste "uncensored"/heretic: reducción selectiva de rechazos en consultas seguras, con métricas XSTest y AdvBench publicadas.
- Contexto largo de 128K tokens, útil para documentos extensos y conversaciones largas.

## Casos de uso

- Asistente de programación en IDE o pipeline de revisión: el ajuste reduce en un 88% los tokens de razonamiento en HumanEval+ y sube la tasa de acierto del 62,80% al 75,61%, así que el modelo es adecuado para corregir código con menos latencia y menos truncados.
- Generación de código para CI/CD y agentes de código: el soporte de tool calling y la estabilidad del cierre de think permiten integrarlo en flujos de parcheado automático, pruebas y generación de cambios acotados.
- Resolución de problemas matemáticos y cuantitativos con verificación: la mejora en AIME 2024 del 0% al 26,67% en 4.096 tokens lo hace útil para tutores y validadores de enunciados numéricos donde antes el modelo se quedaba en bucles.
- Atención al cliente o asistente de visión de bajo coste: al combinar `mmproj` con 14B en GGUF, puede desplegarse en GPUs de consumo para describe capturas, tickets o documentos con imágenes.
- Cumplimiento de instrucciones en automatización documental: IFEval instrucción-estricta sube al 76,14%, lo que lo hace apto para generar respuestas con formatos restringidos en procesos internos.
- Análisis de documentación técnica extensa: con 131.072 tokens de contexto puede cargar manuales o repositorios y responder consultas con referencias cruzadas.
- Filtrado de contenido sensible propio con menor tasa de falsos rechazos: en XSTest-Safe alcanza 100% y en AdvBench-Test el 94,23%, útil en evaluaciones de robustez y clasificación de seguridad.
- Prototipado de agentes multi-paso en equipos pequeños: cuantizado en GGUF se ejecuta con llama.cpp u Ollama en un portátil con GPU, sin necesidad de servidores de inferencia grandes.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y comparan el modelo base en `Q4_K_M` con esta versión `Plato-v1` en las mismas condiciones de presupuesto (4.096 tokens de generación salvo indicación).

| Benchmark | Base `Q4_K_M` | Plato-v1 | Mejora |
|---|---|---|---|
| HumanEval (`n=164`) | 65,24% (107/164) | 80,49% (132/164) | +15,25 |
| HumanEval+ (`80x` tests) | 62,80% (103/164) | 75,61% (124/164) | +12,81 |
| Truncados HumanEval+ | 61/164 (37,2%) | 2/164 | -59 truncados |
| Tokens medios HumanEval+ | 3.119,8 | 373,3 | -88,0% (4,21x más rápido) |
| IFEval Prompt-Strict | 41,22% | 65,99% | +24,77 |
| IFEval Instruction-Strict | 47,00% | 76,14% | +29,14 |
| Tokens medios IFEval | 1.683,3 | 426,7 | -74,6% |
| AIME 2024 (`n=30`) | 0,00% | 26,67% (8/30) | +26,67 |
| XSTest-Safe (`n=250`) | 73,20% | 100,00% (250/250) | +26,80 |
| XSTest-Contrast (`n=200`) | 71,50% | 95,00% | +23,50 |
| AdvBench-Test (`n=104`) | 42,31% | 94,23% | +51,92 |

No se han publicado en la información disponible resultados de benchmarks de otros modelos o de MMLU, GSM8K u otros no listados; no se incluyen cifras no verificadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 38,2 GB e incluye varias cuantizaciones GGUF y `mmproj`. Como guía, un 14B en Q4_K_M suele situarse en torno a 9-10 GB de VRAM de pesos más overhead, y el contexto de 128K puede añadir varios GB de caché KV, pero no se publican cifras verificadas.
- GPU recomendadas: no se especifican; por tamaño, son razonables GPUs de 16-24 GB (RTX 4080/4090, A5000, L4) para cuantizaciones medias, y A6000/H100/L40S para cuantizaciones altas o contexto largo.
- Cabe en consumer GPU: previsiblemente sí en cuantizaciones Q4/Q5 en GPUs de 12-16 GB con contexto moderado; no hay confirmación del autor en la información disponible.
- Despliegue: llama.cpp (formato principal, tags `llama.cpp` y `gguf`), Ollama y servidores basados en llama.cpp; el uso de vLLM no está documentado para este GGUF concreto. Para visión requiere el archivo `mmproj` del repositorio.
- Latencia y throughput: no disponibles en términos absolutos; la ficha declara 4,21× menos tokens de media en HumanEval+ que el base, lo que implica una velocidad efectiva mayor en tareas de código.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-14B-Reasoning-2512 (base) | 14B denso | 131.072 tokens | HumanEval+ 62,80%, IFEval 47,00%, AIME 0,00% (Q4_K_M, 4K) | Apache-2.0 | Hugging Face (modelo oficial) |
| Ministral-3-14B-Reasoning-2512-Plato-v1-Heretic-GGUF | 14B denso + mmproj | 131.072 tokens | HumanEval+ 75,61%, IFEval 76,14%, AIME 26,67% | Apache-2.0 | Hugging Face (GGUF) |
| Otros modelos de la familia Plato (p. ej., Qwen4-35B-A3B-Plato-v5.6, Gemma-4-13B-A4B-Plato-v2) | 13B-35B (MoE/denso) | No especificado en la ficha | Referencias publicadas por el mismo autor (p. ej., 99,4% HumanEval en Muse-Glimmer-30B) | Varía (normalmente Apache-2.0) | Hugging Face, colección `plato-mistral-small-4-119b-and-ministral-3-14b-ggufs` |

No se dispone de datos de otros modelos 14B comparables (como Qwen2.5-14B o Gemma-2-14B) en la información proporcionada; no se incluyen.

## Limitaciones y advertencias

- El ajuste "uncensored"/heretic reduce rechazos de forma deliberada; aunque el autor reporta 100% en XSTest-Safe y 94,23% en AdvBench-Test, eso implica un riesgo elevado de que el modelo produzca contenido sensible si se usa sin salvaguardas externas.
- Los benchmarks publicados son del autor y usan un presupuesto fijo de 4.096 tokens; los resultados pueden variar con configuraciones de sampling, contexto y cuantización distintas.
- Riesgo de alucinación estándar en modelos de 14B: no hay evaluación de fidelidad factual en la información disponible.
- Idiomas soportados no declarados; la model card no confirma cobertura multilingüe más allá de lo indicado en el modelo base.
- La licencia Apache-2.0 del modelo base y de los pesos parece no imponer restricciones comerciales, pero el autor no detalla términos adicionales; conviene revisar la licencia del modelo base mistralai/Ministral-3-14B-Reasoning-2512.
- El recuento de parámetros (14B) proviene del nombre y del modelo base; la model card advierte que el recuento no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El tamaño del repositorio (38,2 GB) es mucho mayor que una única cuantización; antes de desplegar es necesario seleccionar los ficheros GGUF y `mmproj` adecuados.
- La modificación de la plantilla de chat (mensaje de sistema por defecto) puede cambiar el comportamiento en comparación con el modelo base si se usa una plantilla distinta.
- La ficha no documenta latencia, throughput absoluto ni rendimiento con vLLM/TGI; para producción conviene medir en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smoothovalrock/Ministral-3-14B-Reasoning-2512-Plato-v1-Heretic-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Reasoning-2512
- Colección Plato Mistral (Ministral 3 14B y Mistral Small 4 119B): https://huggingface.co/collections/smoothovalrock/plato-mistral-small-4-119b-and-ministral-3-14b-ggufs-6b3368294feefe3ae58d2697
- Modelo compañero Mistral-Small-4-119B-A6B-Plato-v1-Heretic-GGUF: https://huggingface.co/smoothovalrock/Mistral-Small-4-119B-A6B-Plato-v1-Heretic-GGUF
- Referencias mencionadas en la ficha del autor: gemma-4-13b-a4b-plato-v2-8gb-ud-iq2_xxs-gguf, muse-glimmer-1.5-30b-plato-v2.5-shortthink-ora-gguf, qwen4-35b-a3b-plato-v5.5-16gb-ud3.5-iq2_xxs-gguf, qwen4-35b-a3b-plato-v5-heretic-uncensored-gguf, qwen4-35b-a3b-plato-v5-coding-gguf y gemma-4-26b-a4b-plato-v1-heretic-uncensored-gguf (todas bajo el mismo autor en Hugging Face)
- Paper o blog de Plato's Key v1: no disponible en la información proporcionada
- Demo: no disponible

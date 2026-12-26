# sylvestris/coherent-base-models

## Resumen

Coherent Base Models (char-slots v1-v8) es un repositorio unificado de adaptadores PEFT/LoRA desarrollado por sylvestris que convierte modelos base preentrenados (Llama-3.1-8B, Llama-3.1-70B, Qwen3-8B-Base e Inkling-2-Mini-Base) en generadores de narrativa multi-personaje con coherencia a largo plazo, sin recurrir a SFT/RLHF de tipo asistente. El problema que aborda es la degradacion de coherencia en generaciones largas (repeticiones en bucle, deriva de personaje y fugas de formato HTML) que sufren los modelos base al continuar textos extensos.

La propuesta tecnica combina objetivos de coherencia atencional parametro-eficientes con rango fijo (r=16 y r=64), tokens latentes de planificacion `<|beat|>`, un ciclo de "unlikelihood training" sobre dialogos de 1.408 tokens en dos rondas y fases de "gusto literario" confinadas a capas tardias (L56-L79 en 70B, L22-L31 en 8B) con sellado de frontera. El repositorio principal contiene adaptadores LoRA (2,7 GB) sobre cuatro backbones, con variantes "Arm A" (tronco general) y "Arm D" (especialista literario) y versiones fusionadas en bfloat16 publicadas en repositorios independientes para carga directa con transformers, vLLM o llama.cpp.

Su relevancia actual radica en que documenta una alternativa al post-entrenamiento asistente clasico para tareas de generacion creativa y continuacion de texto, con evaluaciones ciegas contrapesadas (orden A/B y B/A) y metricas de bucle y fugas de formato publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.1 y Qwen3) con adaptadores LoRA/PEFT sobre atencion QKVO y MLP; token latente `<|beat|>` de planificacion |
| Parametros totales | No disponible de forma agregada; el repo contiene adaptadores sobre backbones de 8B y 70B. El adaptador r=64 QKVO del 8B tiene 54,5 M de parametros entrenables y el r=16, 13,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; los backbones Llama-3.1 soportan hasta 128.256 tokens de vocabulario BPE y la evaluacion usa continuaciones de 1.000 tokens |
| Tipos de cuantizacion | No disponible en la model card; el backbone 70B parte de una version bnb-4bit (unsloth) y existen pesos fusionados en bfloat16 |
| Idiomas soportados | No disponibles (no declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); pesos fusionados bfloat16 en repositorios independientes |

## Arquitectura y entrenamiento

El programa parte de backbones preentrenados sin post-entrenamiento asistente: Llama-3.1-70B (80 capas, KV global), Llama-3.1-8B (32 capas, KV global), Qwen3-8B-Base e Inkling-2-Mini-Base. Sobre ellos se aplican adaptadores LoRA de rango fijo (r=16 y r=64, con alpha fijo de 32) sobre las matrices QKVO de atencion, acompanados de tokens latentes `<|beat|>` que actuan como planificacion de beats narrativos. El entrenamiento sigue un esquema en dos fases: primero una etapa de coherencia con KL pacing (KL-0.06, 29 pares) y despues un ciclo de unlikelihood training sobre dialogos de 1.408 tokens en dos rondas, con el objetivo de penalizar bucles y perdida de coherencia entre turnos.

La variante literaria ("Arm D") anade una etapa de gusto literario pre-1931 sobre un MLP en capas tardias (L56-L79 en 70B, L22-L31 en 8B, r=16, alpha=16, 36 pasos con KL-0.25) seguida de un sellado de frontera de 32 pasos que solo actualiza QKVO y el delta del beat LM en esas capas tardias, con deriva nula declarada en L0-L55 y en el taste MLP. El tronco general ("Arm A") mantiene el 100% de los MLP congelados (0% de ediciones). Segun el autor, el modelo 70B Arm A obtiene 0,0% de bucles tanto en distribucion como fuera de distribucion, y el 8B v8 r=64 alcanza un 4,2% en ID y un 5,0% en OOD con 0/20 fugas OOD.

## Capacidades

- Generacion de texto narrativo de formato largo con continuaciones de 1.000 tokens evaluadas y control de bucles a horizonte largo (loop10 y loop14 medidos).
- Generacion multi-personaje con consistencia de voces y turnos de dialogo (denominado "char-slots").
- Planificacion latente mediante el token `<|beat|>`, que permite estructurar beats narrativos dentro de la generacion.
- Continuacion de texto sin modo asistente, orientada a mantener el estilo del texto fuente en lugar de responder como chatbot.
- Especializacion literaria e historica (prosa pre-1931) en las variantes Arm D, con mejoras medidas de NLL literario (2,3493 en 70B Arm D frente a 2,3557 en Arm A).
- Reduccion de fugas de formato: 0/44 fugas HTML o de copyright en el 70B Arm D sellado, frente a 4/44 en la version sin sellar.
- Compatibilidad con vocabulario Llama-3 BPE de 128.256 tokens tanto en 70B como en 8B.
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de ficcion serializada por capitulos: el modelo mantiene coherencia de personajes y trama a lo largo de continuaciones de 1.000 tokens con tasas de bucle cercanas a cero, lo que lo hace adecuado para web-serial y LitRPG (la variante 8B r=16 se evaluo especificamente en RoyalRoad LitRPG con 29-19 frente a r=64).
- Continuacion de manuscritos literarios de estilo clasico: la variante Arm D con gusto pre-1931 y sellado de frontera produce prosa historica con 0/44 fugas de formato, util para editoriales que necesitan imitar registros de epoca.
- Prototipado de motores de narrativa interactiva: los tokens `<|beat|>` permiten insertar puntos de planificacion en el prompt y controlar la estructura de la escena sin fine-tuning adicional.
- Investigacion sobre post-entrenamiento sin colapso asistente: el repositorio documenta recetas reproducibles (KL pacing, unlikelihood de ciclo de dialogo, sellado de capas tardias) para comparar con pipelines SFT/RLHF clasicos.
- Evaluacion de coherencia a largo plazo: las metricas publicadas (loop10, loop14, Mean5, 2p-Swap BCal) sirven como referencia para disenar benchmarks propios de deriva narrativa.
- Despliegue en una sola GPU consumer: el 8B fusionado en bfloat16 ocupa 16,1 GB, lo que permite inferencia local en GPU de 24 GB para generacion creativa sin infraestructura de servidor.
- Generacion de dialogos multi-personaje para guiones o audiolibros: el entrenamiento con unlikelihood sobre ciclos de dialogo de 1.408 tokens esta orientado a mantener voces diferenciadas entre turnos.

## Benchmarks y rendimiento

Los datos siguientes provienen de la evaluacion ciega del autor con el juez "Opus 5.5", orden contrapesado O1/O2 y continuaciones de 1.000 tokens. Las cifras entre parentesis indican victorias-derrotas en comparaciones por pares.

| Modelo | Backbone | Resultado principal | Loop14 ID / OOD | Metricas adicionales |
|---|---|---|---|---|
| Llama70B_v74_full_ul (Arm A) | Llama-3.1-70B | 40-0 (100%) vs 70B Base OOD; 44-4 (91,7%) vs 8B ID | 0,0% / 0,0% | Lit NLL 2,3557; 2f Raw 80,9%; 2v PMI 75,5%; 2p-Swap BCal 88,2% |
| Llama70B_v75_ul_taste_late_seal (Arm D) | Llama-3.1-70B | 7-5 (58,3%) vs Arm C ID; 20-18-2 OOD Prose vs Arm C | 0,0% / 0,0% | Lit NLL 2,3493; 2f Raw 81,8%; 2v PMI 78,2%; 0/44 fugas |
| Llama8B_v8_r64_full_ul | Meta-Llama-3.1-8B | 23-17 (57,5%) vs v8 r=16 OOD; 24-16 (60,0%) vs r=64 Arm D OOD; 44-44 vs V6 | 4,2% / 5,0% | Mean5 79,95%; 2p-KV 94,7%; 2p-Swap 96,1% |
| Llama8B_v8_r16_full_ul | Meta-Llama-3.1-8B | 45-43 (51,1%) vs V6; 29-19 (60,4%) vs r=64 en RoyalRoad ID | 4,2% / 15,0% | Mean5 77,55%; Eval 1 NLL 2,2619 |
| Llama8B_v8_r64_taste_late_seal | Meta-Llama-3.1-8B | 51-37 (58,0%) vs r=16 Arm D; 11-9 (55%) vs r=64 Arm A en OOD 1a persona | 4,2% / 10,0% | Mean5 74,12%; Lit NLL 2,5839 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; todas las cifras son evaluaciones por pares del propio autor.

## Requisitos de hardware

- 8B en bfloat16 fusionado: 16,1 GB de VRAM segun el autor; cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) y en GPUs de datacenter (A100 40 GB, H100).
- 8B con adaptadores PEFT: requiere cargar el backbone Llama-3.1-8B (aproximadamente 16 GB en bf16) mas los adaptadores de 13,6 M (r=16) o 54,5 M (r=64) de parametros entrenables.
- 70B: el backbone de referencia parte de una version bnb-4bit (unsloth) y existen fusionados bfloat16; no se especifica la VRAM exacta. En bf16 requeriria aproximadamente 140 GB, lo que implica multiples GPUs (2x H100 80 GB o 4x A100 40 GB); en 4 bits cabria alrededor de 40-45 GB.
- Opciones de despliegue declaradas: transformers, vLLM y llama.cpp para los fusionados bfloat16; peft para los adaptadores. No se mencionan Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coherent Base Models (este repo) | 8B y 70B (backbones) | No disponible (vocab 128.256 BPE) | Evaluacion por pares del autor: 40-0 vs 70B Base OOD; Mean5 79,95% en 8B | Apache-2.0 | Hugging Face (adaptadores y fusionados) |
| Meta-Llama-3.1-8B / 70B | 8B / 70B | 128.000 tokens | Base sin post-entrenamiento; sirve de linea base en las evaluaciones del autor | Llama 3.1 Community License | Hugging Face, ampliamente desplegado |
| Qwen3-8B-Base | 8B | No disponible | Es uno de los backbones del repo; sin resultados propios publicados aqui | Apache-2.0 | Hugging Face |
| Inkling-2-Mini-Base | No disponible | No disponible | Es uno de los backbones del repo; sin resultados propios publicados aqui | No disponible | Hugging Face |

La comparativa con alternativas de la misma tarea (generacion narrativa coherente a largo plazo) no esta disponible en la informacion suministrada.

## Limitaciones y advertencias

- Las evaluaciones son ciegas pero realizadas por el propio autor con un juez LLM ("Opus 5.5") sobre conjuntos propios; no hay resultados de benchmarks independientes ni revision por terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- Los modelos no han pasado por RLHF/SFT asistente: no son adecuados como asistentes conversacionales ni para seguir instrucciones generales.
- Los adaptadores requieren parcheo del token `<|beat|>` y carga con peft, salvo que se usen los fusionados bfloat16; esto anade complejidad de integracion.
- La model card esta truncada en la informacion disponible; no se declaran idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion y sesgos: no documentado; los modelos heredan los sesgos y el conocimiento de los backbones Llama-3.1 y Qwen3.
- Las cifras de reduccion de bucles y fugas dependen del recipe concreto (rango, KL, sellado); cambiar de rango o quitar el sellado altera notablemente los resultados reportados.
- Licencia Apache-2.0 para los adaptadores, pero los pesos derivados de Llama-3.1 estan sujetos ademas a la licencia comunitaria de Llama 3.1, que impone restricciones adicionales para uso comercial y requiere atribucion.
- Uso comercial permitido con Apache-2.0 en los componentes propios; verificar el cumplimiento de la licencia del backbone antes de desplegar en produccion.

## Enlaces

- Repositorio principal: https://huggingface.co/sylvestris/coherent-base-models
- Llama-3.1-70B-Coherent (fusionado bfloat16): https://huggingface.co/sylvestris/Llama-3.1-70B-Coherent
- Llama-3.1-70B-Coherent-Literary (fusionado bfloat16): https://huggingface.co/sylvestris/Llama-3.1-70B-Coherent-Literary
- Llama-3.1-8B-Coherent (fusionado bfloat16): https://huggingface.co/sylvestris/Llama-3.1-8B-Coherent
- Backbone Llama-3.1-8B: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Backbone Llama-3.1-70B (bnb-4bit): https://huggingface.co/unsloth/Meta-Llama-3.1-70B-bnb-4bit
- Backbone Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Backbone Inkling-2-Mini-Base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base

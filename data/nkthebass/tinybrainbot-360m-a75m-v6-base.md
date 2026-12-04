# nkthebass/tinybrainbot-360m-a75m-v6-base

## Resumen

TinyBrainBot-360M-A75M-v6-Base es un modelo de lenguaje de tipo mezcla de expertos (MoE) entrenado desde cero por el desarrollador independiente nkthebass. Con 383,4 millones de parametros totales y 75,7 millones activos por token, emplea 24 expertos SwiGLU por capa con enrutamiento top-4, lo que le permite mantener un coste de inferencia cercano al de un modelo denso de 75M mientras almacena conocimiento de un modelo tres veces mayor. Se carga como un `MixtralForCausalLM` estandar de Transformers, sin codigo personalizado, y se distribuye tambien en formato GGUF.

El modelo es la continuacion de TinyBrainBot-360M-A75M-v5.1-Base, sobre el que anade 8,9 mil millones de tokens adicionales hasta alcanzar 26,8 mil millones de tokens de entrenamiento totales. Segun el autor, mejora a su predecesor en HellaSwag (+5,3), ARC-Easy (+4,4), ARC-Challenge (+2,3) y PIQA (+4,5). Su relevancia actual reside en ser un ejemplo de modelo pequeno entrenado integramente desde cero, con licencia Apache 2.0 y pesos abiertos en safetensors y GGUF, lo que facilita su uso en entornos con recursos limitados y su inspeccion academica.

Se trata de un modelo base, no afinado para instrucciones ni para conversacion: completa texto y no mantiene dialogos. Su ventana de contexto es de 2.048 tokens y esta entrenado unicamente en ingles. Con casi 1.000 descargas en Hugging Face y dos likes, es un proyecto de nicho orientado a la experimentacion con arquitecturas MoE de muy bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE), estilo Mixtral |
| Parametros totales | 383.429.376 |
| Parametros activos | 75,7M no-embedding por token + 24,6M de embedding atado |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); safetensors en precision original |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Detalles adicionales de arquitectura: hidden de 768, 12 capas, 12 cabezas de consulta de 64 dimensiones con 4 cabezas KV (GQA), RMSNorm, RoPE, 24 expertos SwiGLU de anchura 512 por capa con enrutamiento top-4, vocabulario de 32.000 tokens SentencePiece (el salto de linea es un token propio).

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con mezcla de expertos: 12 capas con atencion de consultas agrupadas (GQA, 12 cabezas de consulta y 4 de clave-valor), normalizacion RMSNorm y embeddings rotatorios (RoPE). Cada capa contiene 24 expertos SwiGLU de anchura 512, de los que se activan 4 por token mediante enrutamiento top-4. El modelo se carga como `MixtralForCausalLM` sin necesidad de codigo especifico, lo que simplifica su integracion en el ecosistema Transformers y en herramientas compatibles.

El entrenamiento cubre 26,8 mil millones de tokens en tres fases: los 17,9B de la version v5.1, una continuacion de 8,7B y un ajuste cientifico de 0,20B sobre algunos de los expertos. En la continuacion se recalentó la tasa de aprendizaje durante 300 pasos hasta 6e-4, se mantuvo durante 7,5B tokens de texto masivo y se decayo sobre una mezcla densa en conocimiento. La mezcla de texto masivo (6,5B tokens) incluye ClimbMix (38%), DCLM-Ultra (27%), FineWeb-Edu (6%), libros de Gutenberg y BookCorpus (6%), textos escolares de Cosmopedia y WikiHow (6%), matematicas de OpenMathInstruct-2, UltraData-Math, FineMath y Orca-Math (5%), preguntas y respuestas de GooAQ, FactBase-DCLM y finephrase (5%), Wikipedia (4%) y practica aritmetica sintetica propia (3%). La extension de 1,0B tokens incorpora transcripciones de lenguaje hablado de YouTube-Commons. El autor declara que no se uso ningun dato de entrenamiento ni de test de los benchmarks.

## Capacidades

- Generacion de texto en ingles: completado de texto libre con coherencia local, orientado a tareas de continuacion.
- Razonamiento basico y sentido comun: resolucion de preguntas de opcion multiple de nivel escolar (ARC-Easy 62,54; HellaSwag 43,20).
- Aritmetica y matematicas elementales: 46,7 sobre 1.380 problemas aritmeticos retenidos con habilidades y formulaciones no vistas, y 44,70 en ArithMark-3.0.
- Conocimiento factual de nivel enciclopedico: entrenado con Wikipedia, DCLM y FactBase-DCLM.
- Capacidades multilingues: limitadas al ingles; no se declara soporte de otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; al ser un modelo base no esta alineado para seguir instrucciones ni para planificar.
- Modo thinking, vision o audio: no disponible.
- No es un modelo de chat: no mantiene dialogos ni sigue instrucciones de sistema.

## Casos de uso

- Completado de texto y autocompletado en editores: el modelo continua fragmentos de texto en ingles con coherencia local, adecuado para sugerencias de escritura o relleno de plantillas donde no se requiere dialogo.
- Generacion de preguntas de opcion multiple para evaluacion: su rendimiento en ARC y PIQA sugiere utilidad para crear items de test de nivel escolar a partir de material de referencia, siempre con revision humana.
- Prototipado de investigacion sobre MoE: al cargarse como `MixtralForCausalLM` y entrenarse desde cero, sirve para estudiar enrutamiento de expertos, balanceo de carga y eficiencia de parametros activos en un modelo que cabe en una sola GPU de consumo.
- Clasificacion y puntuacion de texto por perplejidad: util para filtrar o priorizar documentos en ingles en pipelines de curacion de datos, comparando la verosimilitud asignada a cada texto.
- Generacion de practicas aritmeticas: con un rendimiento del 46,7 en problemas retenidos, puede generar ejercicios de aritmetica basica para entornos educativos, con validacion automatica posterior.
- Experimentos de destilacion y ajuste fino: su tamano reducido y su licencia Apache 2.0 lo hacen idoneo como modelo de laboratorio para probar tecnicas de ajuste (LoRA, QLoRA) o como alumno en destilacion desde modelos mayores.
- Despliegue en dispositivos con recursos muy limitados: las versiones GGUF Q4_K_M (239 MB) y Q8_0 (409 MB) permiten ejecutarlo en CPU, portatiles modestos o sistemas embebidos para tareas de generacion de texto sin conexion.

## Benchmarks y rendimiento

Resultados declarados por el autor, zero-shot, conjuntos de test completos, metrica acc_norm (entre parentesis, acc bruta cuando se indica):

| Modelo | Parametros | Int. Index | HellaSwag | ARC-E | ARC-C | PIQA |
|---|--:|--:|--:|--:|--:|--:|
| TinyBrainBot-360M-A75M-v6-Base | 383M (75M activos) | 32,64 | 43,20 | 62,54 | 38,05 | 72,03 |
| (acc bruta) | | 29,83 | 35,10 | 69,11 | 36,09 | 70,95 |
| TinyBrainBot-360M-A75M-v5.1-Base | 383M (75M activos) | 25,96 | 37,90 | 58,12 | 35,75 | 67,57 |
| SmolLM2-360M | 362M | 41,86 | 56,30 | 68,48 | 38,31 | 71,60 |
| MobileLLM-R1-360M-base | 359M | 38,65 | 44,20 | 61,32 | 34,56 | 68,44 |
| KLM-1.6 | 99,0M | 33,95 | 45,28 | 61,07 | 33,53 | 70,18 |
| GPT-X3-150M | 149M | 33,05 | 46,16 | 59,64 | 31,31 | 71,33 |
| Rambley-V3-350M | 343M | 31,54 | 49,11 | 58,96 | 31,66 | 71,65 |
| LFM-2.5-350M-Base | 355M | 30,62 | 45,16 | 68,86 | 41,13 | 67,63 |
| SmolLM2-135M | 135M | 27,13 | 43,22 | 58,63 | 29,69 | 68,44 |

Resultado adicional: 46,7 sobre 1.380 problemas aritmeticos retenidos con habilidades y formulaciones no vistas (declarado por el autor). El Intelligence Index es el definido por el Open SLM Leaderboard de AxiomicLabs, que tambien incluye ArithMark-3. Los numeros de los demas modelos provienen de ese leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en F16 ocupa aproximadamente 768 MB en GGUF (y alrededor de 0,77 GB en safetensors); Q8_0 unos 409 MB; Q4_K_M unos 239 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque en estas ultimas el modelo esta muy infrautilizado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y Jan mediante los GGUF; Transformers (con `MixtralForCausalLM`) y text-generation-inference para los safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el reducido numero de parametros activos (75,7M) y la ventana de 2.048 tokens, se espera una latencia muy baja en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Int. Index | Licencia | Formato |
|---|---|--:|--:|--:|---|---|
| TinyBrainBot-360M-A75M-v6-Base | 383M | 75M | 2.048 | 32,64 | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M | 362M | denso | no disponible | 41,86 | Apache 2.0 | safetensors, GGUF |
| MobileLLM-R1-360M-base | 359M | denso | no disponible | 38,65 | no disponible | safetensors |
| LFM-2.5-350M-Base | 355M | denso | no disponible | 30,62 | no disponible | no disponible |

SmolLM2-360M, de Hugging Face, supera a este modelo en el Intelligence Index (41,86 frente a 32,64) y en HellaSwag (56,30 frente a 43,20), aunque TinyBrainBot obtiene mejor PIQA (72,03 frente a 71,60). MobileLLM-R1-360M-base, de Meta, tambien supera al modelo en indice global pero queda por debajo en PIQA (68,44 frente a 72,03). La ventaja diferencial de TinyBrainBot es su naturaleza MoE con solo 75M parametros activos, lo que reduce el coste de inferencia frente a los modelos densos comparables, a cambio de un peor rendimiento global y de una ventana de contexto mas corta.

## Limitaciones y advertencias

- Es un modelo base: no esta afinado para instrucciones, no mantiene conversaciones y no responde a preguntas de forma directa; solo completa texto.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado unicamente en ingles; el rendimiento en castellano u otros idiomas sera muy deficiente.
- Riesgo elevado de alucinacion: con 75M parametros activos y 26,8B tokens de entrenamiento, su conocimiento factual es limitado y puede generar afirmaciones incorrectas con fluidez.
- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad en la informacion disponible; al entrenarse con datos web, es probable que herede sesgos de esas fuentes.
- Rendimiento inferior a modelos densos del mismo tamano en benchmarks generales (SmolLM2-360M lo supera en el indice global).
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).
- En despliegue con llama.cpp conviene iniciar el prompt con un espacio para que la salida codiciosa coincida con la de Transformers, segun indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-base
- Version anterior v5.1: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v5.1-base
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset DCLM-Ultra: https://huggingface.co/datasets/ArrowLabs/DCLM-Ultra
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k

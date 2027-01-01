# SLM-Records/nkthebass__tinybrainbot-360m-a75m-v5.1-base

## Resumen

TinyBrainBot-360M-A75M-v5.1-Base es un modelo de lenguaje de tipo *mixture-of-experts* (MoE) entrenado desde cero por el autor independiente nkthebass y distribuido a traves de la organizacion SLM-Records en Hugging Face. Cuenta con 383,4 millones de parametros totales, de los cuales solo 75,7 millones estan activos por token, gracias a una arquitectura de 24 expertos por capa con enrutamiento top-4. Se carga como un `MixtralForCausalLM` estandar de la libreria transformers, sin codigo personalizado.

El modelo resuelve un caso concreto del ecosistema de modelos pequenos: ofrecer una base de lenguaje de muy bajo coste de inferencia, entrenada integramente desde cero sobre 17,9 mil millones de tokens de corpus publicos (FineWeb-Edu, DCLM, Wikipedia, libros, matematicas, codigo y datos de tipo escolar), con una ventana de contexto de 2.048 tokens. Su relevancia actual reside en que sustituye a la version v4.1 del mismo autor mejorando HellaSwag, ARC y PIQA, y en que se publica con pesos en safetensors y GGUF listos para llama.cpp, LM Studio, Ollama y Jan.

Es importante senalar que se trata de un modelo **base**: continua texto y no mantiene conversacion. Para uso conversacional existe una version Instruct separada, dentro de la coleccion TinyBrainBot v5.1. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Mixtral (MoE, capa `MixtralForCausalLM`) |
| Parametros totales | 383,4 M (383.429.376 segun metadatos del Hub) |
| Parametros activos | 75,7 M no-embedding por token + 24,6 M de embedding compartido |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp y derivados) |

Detalles adicionales de arquitectura declarados por el autor:

| Componente | Valor |
|---|---|
| Dimension oculta | 768 |
| Capas | 12 |
| Cabezas de atencion | 12 cabezas de consulta de 64 dimensiones, 4 cabezas KV (GQA) |
| Normalizacion y posicion | RMSNorm y RoPE |
| Expertos | 24 expertos SwiGLU de anchura 512 por capa, top-4 |
| Vocabulario | 32.000 tokens SentencePiece (conserva saltos de linea) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atencion por grupos (GQA de 12 cabezas de consulta y 4 de clave-valor, 64 dimensiones por cabeza), RMSNorm y RoPE, en el que cada una de las 12 capas sustituye la capa MLP densa por un bloque de 24 expertos SwiGLU de anchura 512 con enrutamiento top-4. El resultado es un ratio de activacion de aproximadamente el 19,7 % de los parametros por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. El vocabulario es de 32.000 tokens SentencePiece y, a diferencia de versiones anteriores del autor sobre el mismo tokenizador, esta version conserva los saltos de linea.

El entrenamiento cubre 17,9 mil millones de tokens desde cero, sin inicializacion a partir de otro modelo: 16,7 mil millones en preentrenamiento con tasa de aprendizaje constante y 1,2 mil millones en una fase final de decaimiento centrada en conocimiento de nivel escolar. La mezcla de preentrenamiento se compone de web educativa (FineWeb-Edu, DCLM, finepdfs-edu) al 44 %, Wikipedia al 13 %, libros e historias (Gutenberg, BookCorpus, TinyStories) al 11 %, matematicas (MegaMath, FineMath, Orca-Math) al 9 %, codigo (the-stack-smol) al 9 %, Cosmopedia al 7 % y conjuntos destilados propios de preguntas, hechos y razonamiento al 7 %. Los datos citados en los metadatos del Hub incluyen tambien SmolLM-Corpus, ClimbMix-400B-shuffle, gooaq, eli5, FactBase-DCLM, finephrase, Orca-Math-Word-Problems-200k, UltraData-Math y `nkthebass/tinybrainbot-3m-math-data`. No se documenta uso de RLHF ni DPO, coherente con una ficha de modelo base.

Un caveat relevante de reproducibilidad: el autor indica que los pesos se reemplazaron el 27 de noviembre de 2026. La primera subida puntuaba 53,0 en ArithMark-3, pero los conjuntos aritmeticos ocultos del Open SLM Leaderboard no confirmaron esa cifra; la version actual elimina el efecto de los ejercicios aritmeticos y baja ArithMark-3 a 40,2, mientras el resto de benchmarks se mueve 0,8 puntos o menos.

## Capacidades

- Generacion de texto en ingles mediante continuacion de prompt (modelo base, sin formato de chat).
- Razonamiento basico de sentido comun y preguntas de opcion multiple, evaluado en ARC-Easy, ARC-Challenge, HellaSwag y PIQA.
- Aritmetica de nivel elemental: 40,2 en ArithMark-3 publico y 44,4 en 1.380 problemas aritmeticos no vistos durante el entrenamiento.
- Conocimiento factual y educativo de tipo escolar, favorecido por la composicion del corpus y la fase final de decaimiento.
- Generacion de codigo como capacidad secundaria: el 9 % del preentrenamiento proviene de `the-stack-smol`, aunque no se publican benchmarks de codigo.
- Multilingue: no soportado. Solo ingles.
- Tool calling, function calling y uso de agentes: no documentados en la informacion disponible.
- Modo de razonamiento o etiquetas think: no disponible.
- Vision y audio: no disponibles.
- Decodificacion especulativa y atencion lineal: no documentadas.

## Casos de uso

- Generacion de texto continuada en ingles: el modelo acepta un prompt de hasta 2.048 tokens y lo continua de forma coherente; es adecuado para tareas de *autocomplete* de parrafos en corpus tecnicos o divulgativos, donde la baja latencia derivada de los 75,7 M de parametros activos importa mas que la calidad punta.
- Prototipado rapido de pipelines de NLP: al cargar como `MixtralForCausalLM` estandar, se integra en transformers sin codigo propio, lo que permite usarlo como modelo de referencia en pruebas de tokenizacion, cuantizacion o despliegue antes de pasar a modelos mayores.
- Generacion de material educativo de nivel escolar: la mezcla de datos (Cosmopedia, textos escolares, Wikipedia) y la fase final de decaimiento favorecen explicaciones y resumenes de contenidos de ciencia basica, utiles como generador de borradores en herramientas de estudio.
- Razonamiento aritmetico sencillo en entornos sin GPU: con 44,4 sobre problemas aritmeticos no vistos, puede resolver ejercicios de suma, resta y porcentajes basicos en cuadernos de trabajo o aplicaciones de refuerzo educativo que se ejecutan en local.
- Evaluacion y *sanity check* de infraestructura de inferencia: su formato GGUF (F16, Q8_0, Q4_K_M) con salida greedy identica token a token respecto a transformers lo convierte en una referencia util para validar cuantizaciones y motores (llama.cpp, LM Studio, Ollama, Jan) antes de desplegar modelos de mayor tamano.
- Investigacion sobre mezclas de expertos en regimen de pequeno presupuesto: con 24 expertos por capa, top-4 y 12 capas, es un objeto de estudio economico para experimentar con enrutamiento, balanceo de expertos y mezclas de datos sin requerir clusteres de GPU.
- Fine-tuning y destilacion posteriores: al ser un modelo base con licencia Apache 2.0 y 383 M de parametros totales, es viable ajustarlo en una unica GPU de consumo como punto de partida para dominios especificos en ingles.
- Generacion de codigo trivial en herramientas locales: puede completar fragmentos cortos y patrones repetitivos de codigo, util en editores ligeros que no pueden permitirse modelos grandes, aunque la ausencia de benchmarks de codigo obliga a validar la calidad por dominio.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (zero-shot, conjuntos de test completos, `acc_norm`; entre parentesis, `acc` sin normalizar cuando el autor lo publica):

| Benchmark | Metric | TinyBrainBot v5.1-Base | acc (sin normalizar) |
|---|---|---:|---:|
| ARC-Easy | acc_norm (0-shot) | 58,12 | 65,36 |
| ARC-Challenge | acc_norm (0-shot) | 35,75 | 33,02 |
| HellaSwag (val) | acc_norm (0-shot) | 37,90 | 32,46 |
| PIQA (val) | acc_norm (0-shot) | 67,57 | 65,83 |
| ArithMark-3.0 (test) | acc_norm (0-shot) | 40,20 | 40,00 |

Comparativa publicada por el autor con modelos similares (los numeros de los otros modelos provienen del Open SLM Leaderboard):

| Modelo | Parametros | Intelligence Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| TinyBrainBot-360M-A75M-v5.1-Base | 383M (75M activos) | 25,96 | 37,90 | 58,12 | 35,75 | 67,57 | 40,20 |
| TinyBrainBot-360M-A75M-v4.1-MoE-Base | 383M (75M activos) | 24,40 | 37,27 | 55,64 | 32,34 | 66,32 | 42,00 |
| GPT-X3-150M | 149M | 33,05 | 46,2 | 59,6 | 31,3 | 71,3 | 50,9 |
| Boris-2-Preview-2 | 144M | 30,58 | 46,6 | 59,1 | 30,2 | 70,8 | 42,2 |
| KLM-1.5 | 99M | 30,26 | 43,7 | 59,7 | 32,7 | 68,5 | 48,2 |
| Sol Pro | 138M | 28,60 | 46,7 | 54,0 | 31,8 | 71,0 | 36,0 |

Observacion: el modelo supera a su predecesor v4.1 en HellaSwag, ARC-E, ARC-C y PIQA, pero queda por debajo de modelos densos mucho mas pequenos (99M a 149M) en Intelligence Index y aritmetica, lo que sugiere que el ahorro de parametros activos no se traduce en mejor calidad por token en esta escala.

## Requisitos de hardware

- VRAM estimada en F16: en torno a 0,77 GB solo para pesos; con cache KV y overhead de ejecucion, entre 1 y 2 GB para el contexto completo de 2.048 tokens.
- VRAM estimada en Q8_0: aproximadamente 409 MB de pesos; cabe en cualquier GPU con 1 GB o mas.
- VRAM estimada en Q4_K_M: aproximadamente 239 MB de pesos; cabe incluso en CPU con RAM modesta.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) con enormes margenes; tambien es viable en GPU de datacenter (A100, H100) aunque no es su nicho.
- Cabe en GPU de consumo: si, en practicamente todas, incluidas GPUs integradas con memoria unificada.
- Opciones de despliegue: transformers, llama.cpp, LM Studio, Ollama, Jan y Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub).
- Latencia y throughput estimados: no disponibles. El autor solo indica que la salida greedy en GGUF coincide token a token con transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TinyBrainBot-360M-A75M-v5.1-Base | 383M totales / 75,7M activos | 2.048 | Apache 2.0 | Hugging Face (safetensors y GGUF) | MoE desde cero, solo ingles |
| TinyBrainBot-360M-A75M-v4.1-MoE-Base | 383M / 75M activos | no disponible | Apache 2.0 (segun coleccion del autor) | Hugging Face | Version anterior; peor en HellaSwag, ARC y PIQA |
| GPT-X3-150M | 149M | no disponible | no disponible | Open SLM Leaderboard | Mejor Intelligence Index (33,05) y ArithMark-3 (50,9) |
| Boris-2-Preview-2 | 144M | no disponible | no disponible | Open SLM Leaderboard | Mejor HellaSwag (46,6) que el modelo analizado |
| KLM-1.5 | 99M | no disponible | no disponible | Open SLM Leaderboard | ArithMark-3 de 48,2 con solo 99M de parametros |
| Sol Pro | 138M | no disponible | no disponible | Open SLM Leaderboard | Rendimiento intermedio; ArithMark-3 de 36,0 |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato de chat. Para conversacion hay que usar TinyBrainBot-360M-A75M-v5.1-Instruct.
- Solo ingles: no hay soporte multilingue declarado, por lo que su uso en castellano producira resultados degradados.
- Ventana de contexto corta (2.048 tokens): no apto para tareas de contexto largo, RAG con muchos documentos ni conversaciones extensas.
- Calidad limitada para su categoria: con un Intelligence Index de 25,96 queda por debajo de modelos densos de 99M a 149M en los mismos benchmarks del leaderboard.
- Riesgo de alucinacion alto en un modelo de 383M entrenado sobre 17,9B tokens; el conocimiento factual sera superficial y poco fiable fuera de temas escolares basicos.
- Sesgos: el corpus es mayoritariamente web educativa en ingles, con sobrerrepresentacion de fuentes anglosajonas; no se documenta evaluacion de sesgos.
- Caveat de reproducibilidad: los pesos se reemplazaron el 27 de noviembre de 2026 tras no confirmarse la puntuacion inicial de 53,0 en ArithMark-3, por lo que descargas y resultados antiguos pueden no coincidir.
- Licencia Apache 2.0: permite uso comercial con atribucion; no obstante, los datasets de origen tienen sus propias condiciones que conviene revisar antes de redistribuir derivados.
- No hay evidencia publicada de tool calling, agentes ni decodificacion especulativa; no asumir esas capacidades en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/nkthebass__tinybrainbot-360m-a75m-v5.1-base
- Repositorio del autor: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v5.1-base
- Version posterior v6: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-base
- Coleccion TinyBrainBot v5.1 (incluye Instruct): https://huggingface.co/collections/nkthebass/tinybrainbot-v51-6ae62c352c75b96d0106e2fd
- Version anterior v4.1: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v4.1-moe-base
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0

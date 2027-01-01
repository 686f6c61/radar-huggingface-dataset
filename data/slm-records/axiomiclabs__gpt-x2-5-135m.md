# SLM-Records/AxiomicLabs__GPT-X2.5-135M

## Resumen

GPT-X2.5-135M es un modelo de linguaje de 135.032.256 parametros desarrollado por Axiomic Labs (publicado en el Hub bajo el namespace SLM-Records), perteneciente a la familia GPT-X y construido sobre la arquitectura propietaria TX-3. Es un modelo denso tipo transformer decoder-only orientado a generacion de texto en ingles, entrenado desde cero con 75.000 millones de tokens y un tokenizador BPE propio de 32.770 entradas. Su relevancia radica en la eficiencia de entrenamiento: alcanza un indice de inteligencia de 25,17 puntos, a 1,96 puntos de SmolLM2-135M, empleando aproximadamente 27 veces menos tokens de entrenamiento.

La version 2.5 introduce cambios sustanciales respecto a GPT-X2-125M: la anchura de las capas feed-forward pasa de 1.536 a 1.728 (ratio 3x sobre el flujo residual de 576), el contexto maximo se amplia de 1.024 a 8.192 tokens y la atencion sustituye QK-Norm por una proyeccion XSA que elimina la componente de la salida de cada cabeza de atencion paralela al vector de valor del token actual. Ademas, incorpora tokens nativos de frontera de chat (ChatML) sin reemplazar el tokenizador base.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors con codigo personalizado (`custom_code`), lo que exige confiar en la implementacion de la arquitectura TX-3 incluida en el repositorio. El autor ha marcado como nueva version el modelo AxiomicLabs/GPT-X3-150M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only TX-3 (RoPE, RMSNorm, SwiGLU, atencion XGQA con proyeccion XSA, sin bias) |
| Parametros totales | 135.032.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (entrenado inicialmente a 2K y extendido a 8K tras 60B tokens) |
| Tipos de cuantizacion | No disponible (el repo solo publica pesos safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers con `custom_code`) |
| Vocabulario | 32.770 tokens (BPE propio de 32K + tokens de inicio/fin ChatML) |
| Capas / dimension | 30 capas x 576 de dimension oculta |
| Cabezas | 9 cabezas de consulta / 3 de clave-valor (GQA 3:1), head_dim 64 |
| Intermedio FFN | 1.728 (SwiGLU, ratio 3x) |
| rope_theta | 100.000 |
| Tamano del repo | 0,5 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 30 bloques con flujo residual de 576 dimensiones. Emplea codificacion posicional RoPE con theta de 100.000, normalizacion RMSNorm con upcast a float32, y un MLP SwiGLU de tres matrices con anchura intermedia de 1.728 (3x). La atencion es XGQA con 9 cabezas de consulta y 3 de clave-valor, sin bias en ninguna capa y con weight tying entre embeddings y LM head (el LM head aporta 0 parametros). El desglose de parametros es: 18.875.520 en embeddings de token (32.770 x 576), 116.156.160 en los 30 bloques (3.871.872 por bloque) y 576 en la RMSNorm final. La innovacion de la version 2.5 es la proyeccion XSA, que proyecta fuera la componente de la salida de cada cabeza paralela al vector de valor del token actual, en lugar de aplicar QK-Norm.

El entrenamiento consume 75.000 millones de tokens desde cero con un curriculo progresivo de once fuentes mezcladas en cada paso del optimizador. La mezcla original de cuatro fuentes (FineWeb-Edu, NPset-2-Python-Edu, FineMath y DCLM-baseline) se amplia con Cosmopedia, SmolTalk y cuatro subconjuntos de FinePhrase. El curriculo comienza con texto educativo y web general, incrementa progresivamente matematicas y codigo, introduce datos sinteticos educativos y conversacionales, y en la etapa final (a partir de 58B tokens) pasa a una mezcla dominada por FinePhrase. La card indica que el entrenamiento se realiza con curriculum learning y normalizacion de codigo, pero no detalla si hubo RLHF, DPO o SFT posterior; la inclusion de SmolTalk (dataset conversacional) sugiere una fase de ajuste instruccional, aunque no se documenta explicitamente.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de hasta 8.192 tokens.
- Razonamiento matematico basico y aritmetico: el modelo se evalua en el benchmark ArithMark-3 (38,40%), orientado a razonamiento aritmetico.
- Capacidades de sentido comun y comprension linguistica evaluadas en HellaSwag, ARC-Easy, ARC-Challenge y PIQA.
- Formateo conversacional nativo mediante tokens ChatML de inicio y fin integrados en el tokenizador.
- Sin capacidades documentadas de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento extendido.
- Multilinguee: solo ingles.
- No se documenta soporte de decodificacion especulativa ni atencion lineal.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: con 135M de parametros y 0,5 GB de pesos en safetensors, el modelo cabe en cualquier GPU consumer y permite iterar sobre prompts, tokenizacion y formateo sin coste de infraestructura significativo.
- Clasificacion y etiquetado de texto en ingles: la ventana de 8.192 tokens permite procesar documentos medianos completos para tareas de categorization, analisis de sentimiento o extraccion de informacion en un unico paso.
- Generacion asistida de codigo y texto tecnico en ingles: el entrenamiento incluye NPset-2-Python-Edu y datos de codigo, lo que lo hace util para autocompletado o generacion de fragmentos en entornos de desarrollo con requisitos de baja latencia.
- Educacion interactiva y tutoria: la mezcla de datos con FineWeb-Edu, Cosmopedia, FineMath y ArithMark-3 lo orienta a explicaciones educativas y resolucion de problemas matematicos basicos en ingles, con los tokens ChatML facilitando la integracion en interfaces de chat.
- Investigacion en eficiencia de entrenamiento: es un caso de referencia para estudiar curriculos de datos y arquitecturas compactas, dado que alcanza 25,17 de indice de inteligencia con 75B tokens frente a los 600B-2T de SmolLM.
- Evaluacion comparativa de arquitecturas (benchmarking de SLM): util como linea base en experimentos academicos sobre GQA, RoPE, SwiGLU y proyecciones de atencion en modelos sub-150M.
- Despliegue en entornos con recursos limitados (edge, CPU, Raspberry Pi): el tamano de 135M permite inferencia en CPU con latencias aceptables para tareas de generacion corta, siempre que el entorno soporte `transformers` con `custom_code`.

## Benchmarks y rendimiento

Resultados publicados por el autor en la card del modelo (Indice de Inteligencia segun la metodologia de la Open SLM Leaderboard, con pesos 1,00 / 1,00 / 1,00 / 0,65 para HellaSwag, ARC combinado, PIQA y ArithMark-3):

| Rango | Organizacion | Modelo | Parametros | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 | Int Index | Tokens |
|--:|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 1 | HuggingFace | SmolLM2-135M | 135M | 43,22% | 58,63% | 29,69% | 68,44% | 39,20% | 27,13 | 2T |
| 2 | HuggingFace | SmolLM-135M | 135M | 42,70% | 56,31% | 29,01% | 68,28% | 36,80% | 25,74 | 600B |
| 3 | Axiomic Labs | GPT-X2.5-135M | 135M | 40,57% | 51,81% | 29,18% | 69,42% | 38,40% | 25,17 | 75B |
| 4 | Facebook | MobileLLM-R1-140M-base | 140M | 33,84% | 49,92% | 24,74% | 63,22% | 65,70% | 24,64 | 4,2T |
| 5 | Axiomic Labs | GPT-X2-125M | 125M | 40,41% | 51,47% | 27,82% | 67,30% | 37,20% | 23,36 | 75B |
| 6 | BananaMind | BananaMind-2-Pro-Preview | 139M | 39,83% | 51,01% | 27,13% | 66,76% | 38,90% | 23,04 | 52B |
| 7 | Axiomic Labs | GPT-X-125M | 125M | 36,57% | 50,76% | 26,62% | 64,96% | 35,60% | 19,94 | 15B |
| 8 | SupraLabs | Supra2-100M-Base | 100,7M | 35,98% | 47,81% | 24,83% | 65,40% | 36,90% | 19,41 | 30B |
| 9 | Facebook | OPT-125M | 125M | 31,31% | 40,28% | 22,70% | 62,24% | 35,20% | 13,80 | 180B |
| 10 | OpenAI | GPT-2 (124M) | 124M | 31,26% | 39,35% | 22,35% | 62,08% | 35,70% | 13,58 | 10B |

Adicionalmente, la card reporta un Elo global de 1.104 en Bananamind-Base-Bench-1.1. El computo de entrenamiento se estima como 6 x parametros x tokens. El indice normaliza por azar las metricas y combina HellaSwag, ARC, PIQA y ArithMark-3. `no disponible`: MMLU, HumanEval, GSM8K y cualquier benchmark de codigo o matematicas estandar fuera de ArithMark-3.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en float32 el modelo ocupa aproximadamente 540 MB; en float16/bfloat16 unos 270 MB; en int8 unos 135 MB. El repo (0,5 GB) sugiere pesos en float32 o bfloat16. La KV cache a 8.192 tokens con 3 cabezas KV de dimension 64 y 30 capas es pequena (del orden de decenas de MB), por lo que el overhead es minimo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; funciona sin problema en RTX 4090, RTX 3090, A100 y H100, aunque el modelo esta sobredimensionado para estas GPUs.
- GPU consumer: si, cabe en practicamente cualquier GPU consumer, incluidas GTX 1660, RTX 3050 o incluso iGPU con memoria compartida.
- Despliegue: al usar `custom_code`, es necesario `trust_remote_code=True` en `transformers`. No se documentan recetas para vLLM, llama.cpp, Ollama, TGI ni conversion a GGUF; la compatibilidad con decodificacion especulativa de otros motores no esta verificada.
- Latencia y throughput: `no disponible` (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Int Index | Licencia | Disponibilidad |
|---|--:|--:|--:|---|---|
| GPT-X2.5-135M | 135M | 8.192 | 25,17 | Apache 2.0 | Hugging Face (repo con custom_code) |
| SmolLM2-135M | 135M | 8.192 | 27,13 | Apache 2.0 | Hugging Face, ampliamente soportado |
| SmolLM-135M | 135M | 2.048 | 25,74 | Apache 2.0 | Hugging Face |
| MobileLLM-R1-140M-base | 140M | no disponible | 24,64 | no disponible en la info | Hugging Face |
| GPT-X2-125M | 125M | 1.024 | 23,36 | no disponible en la info | Hugging Face |
| BananaMind-2-Pro-Preview | 139M | no disponible | 23,04 | no disponible en la info | Hugging Face |

Frente a SmolLM2-135M, GPT-X2.5-135M iguala el contexto de 8.192 tokens pero queda 1,96 puntos por debajo en el Indice de Inteligencia con 27 veces menos tokens de entrenamiento. Destaca en PIQA (69,42% frente a 68,44%) y supera a SmolLM2 en ArithMark-3 solo marginalmente (38,40% frente a 39,20%, por debajo en realidad). MobileLLM-R1-140M-base obtiene un ArithMark-3 muy superior (65,70%) pero peor rendimiento general, lo que indica un sesgo hacia matematicas en su entrenamiento.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera bajo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y un unico commit de creado/actualizado con 3 segundos de diferencia; el modelo no tiene validacion independiente de la comunidad.
- Requiere `custom_code`: la arquitectura TX-3 se distribuye como codigo Python dentro del repo, por lo que existe riesgo de ejecucion de codigo no auditado al cargarlo con `trust_remote_code=True`.
- La metodologia del Indice de Inteligencia y del benchmark ArithMark-3 es propia del autor (Axiomic Labs), no un benchmark estandar de la industria; los resultados no son directamente comparables con MMLU, HumanEval o GSM8K.
- Riesgo de alucinacion alto por el tamano (135M parametros) y por tratarse de un modelo base orientado a generacion libre sin RLHF documentado.
- No se documentan capacidades de instrucciones, tool calling ni moderacion; no es apto para produccion en atencion al cliente o tareas criticas sin ajuste adicional.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin alineamiento de seguridad, el usuario asume la responsabilidad del contenido generado.
- La ventana de 8.192 tokens solo se alcanza tras la extension de contexto a partir de 60B tokens; la calidad en los extremos del contexto no esta validada con benchmarks de contexto largo.
- La card indica como nueva version AxiomicLabs/GPT-X3-150M, lo que sugiere que GPT-X2.5-135M es una version intermedia y potencialmente efimera en la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/AxiomicLabs__GPT-X2.5-135M
- Version sucesora mencionada en la card: https://huggingface.co/AxiomicLabs/GPT-X3-150M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset Bananamind-Base-Bench-1.1: https://huggingface.co/datasets/BananaMind/BananaMind-Base-Bench-1.1
- BananaMindBench Leaderboard: https://huggingface.co/spaces/BananaMind/BananaMindBench-Leaderboard
- Repositorio de la organizacion AxiomicLabs (no verificado en la informacion): https://huggingface.co/AxiomicLabs
- Datasets de entrenamiento citados: HuggingFaceFW/fineweb-edu, AxiomicLabs/NPset-2-Python-Edu, HuggingFaceTB/finemath, mlfoundations/dclm-baseline-1.0, HuggingFaceTB/cosmopedia, AxiomicLabs/ArithMark-2.0, HuggingFaceTB/smol-smoltalk, HuggingFaceFW/finephrase
- Paper, blog o demo adicional: no disponible

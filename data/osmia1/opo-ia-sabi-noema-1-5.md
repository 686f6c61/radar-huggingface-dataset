# OSMIA1/OPO-IA-sabi-noema-1.5

## Resumen
OPO-IA-sabi-noema-1.5 es una republicación (reupload) del modelo Sabi-Noema-1.5, un modelo de lenguaje de 27.000 millones de parámetros publicado por OSMIA1 a partir del trabajo original de sabicap (Aryan Seth, Siddhant Kharbanda y Atmadeep Banerjee). Se distribuye como pesos BF16 en formato safetensors bajo licencia Apache 2.0 y está construido como un finetune de Qwen3.8-27B, que actúa como modelo base.

El modelo está orientado a tareas agénticas, generación de código, uso de herramientas (tool calling) y conversación multi-turno. Su rasgo técnico distintivo es la incorporación de LoopRes (R=2), una segunda pasada enrutada a través de las capas medias de la red, junto con una adherencia de contexto nativa de 256K tokens heredada del modelo base. La propuesta principal es la eficiencia en tokens y la disciplina de verificación en ejecuciones largas y autónomas.

Su relevancia actual radica en que compite directamente con modelos fronterizos de código y agentes (Terminal-Bench 2.1, τ²-bench, MCPMark), manteniendo pesos abiertos y una arquitectura de atención híbrida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrida (atención híbrida + Gated DeltaNet) con LoopRes R=2 |
| Parametros totales | 27B (según modelo base Qwen3.8-27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens nativa |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF disponible en el repo original (sabicap/sabi-noema-1.5-GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 54.8 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.8-27B, un transformer de 64 capas con atención híbrida y estados de Gated DeltaNet. Sobre esa base se aplica LoopRes (arXiv:2611.31094) con R=2: una segunda pasada enrutada por las capas intermedias que mantiene caché KV y estados separados por pasada. Los 23 tensores del router se distribuyen en FP32 dentro del directorio `loopres_adapter/`.

El proceso de post-entrenamiento empezó desde el checkpoint Sabi-Noema (sabi-noema): se entrenó el router, se ejecutó un supervised fine-tuning sobre datos de código abierto y datos sintéticos internos, y finalmente se realizó un merge de modelos. El énfasis metodológico se sitúa en la verificación y el testing: escribir tests, comprobar salidas e iterar sobre la retroalimentación, lo que en la práctica alarga las ejecuciones agénticas autónomas. No se documenta en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

Admite decodificación especulativa usando el draft model incoai/Qwen3.8-27B-DFlash2 sin reentrenamiento.

## Capacidades
- Generación de texto y conversación multi-turno con ventana de 256K tokens.
- Generación de código para repositorios reales y tareas de ingeniería de software (SWE-bench Multilingual, DeepSWE, Terminal-Bench).
- Uso intensivo de herramientas (tool calling / function calling), incluyendo llamadas en paralelo y multi-turno (BFCL v4 parallel y multi-turn) y tareas MCP (MCPMark).
- Razonamiento agéntico de larga duración con leanings hacia la verificación: escribir tests, ejecutarlos, iterar.
- Razonamiento de contexto largo (AA-LCR).
- Capacidad de abstención autónoma y control de esfuerzo (referenciado como "autonomous abstention research" en el blog).
- Razonamiento científico y preguntas de conocimiento general (GPQA-Diamond).
- Adherencia a instrucciones (IFBench).
- Reducción medible de propaganda estatal y mejora de factualidad según el Nous Research Propaganda Eval.
- Capacidad de compilar y verificar código de larga duración (casos documentados: CompCert en 5,45 horas / 193 episodios; `make-doom-for-mips` en 9,73 horas / 209 episodios).

## Casos de uso
- Agente de ingeniería de software autónomo: el modelo puede ejecutar tareas tipo Terminal-Bench con resultados de 78,7, lo que lo hace adecuado para agentes que compilan, depuran y verifican código en repositorios reales de varias horas.
- Integración CI/CD con verificación: su inclinación a escribir tests y ejecutarlos encaja en pipelines que requieren que el agente compruebe sus propios cambios antes de hacer commit.
- Atención al cliente multi-turno con tool calling: la ventana de 256K tokens y su rendimiento en τ²-bench (92,1) permiten gestionar conversaciones largas con invocación de APIs de negocio (reservas, consultas de pedidos, escalado).
- Orquestación de agentes MCP: con 76,4 en MCPMark, es adecuado como planificador central que coordina servidores MCP locales para tareas de facto: lectura de ficheros, consultas a bases de datos, ejecución de comandos.
- Análisis de código sobre repositorios completos: 77,3 en SWE-bench Multilingual permite revisar y parchear código en varios lenguajes dentro de la ventana nativa de 256K tokens sin trocear el repositorio.
- Razonamiento científico asistido: 90,9 en GPQA-Diamond lo hace válido para asistencia a investigadores en preguntas de dominio científico con revisión humana posterior.
- Generación de respuestas factuales con bajo sesgo geopolítico: la puntuación de 0,07 % en propaganda y factualidad 59,3 lo sitúan como opción para sistemas de contenido donde el sesgo estatal sea un riesgo.
- Aceleración de inferencia con decodificación especulativa: desplegado con DFlash2, encaja en entornos de producción donde se necesita reducir latencia sin reentrenar.

## Benchmarks y rendimiento

| Benchmark | Sabi-Noema-1.5 | Qwen3.8-27B | Qwen4 35B-A3B | Inkling 2 Mini | Gemma 4 31B | Beam 1.0 (501B) | GPT-6 Luna | Claude Haiku 5.5 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Terminal-Bench 2.1 | 78.7 | 73.0 | 68.5 | 71.6 | 43.4 | **80.1** | 71.9 | 70.8 |
| DeepSWE | 50.4 | 42.5 | 52.7 | 48.2 | 0.3 | 44.4 | **62.0** | 51.3 |
| SWE-bench Multilingual | 77.3 | 70.0 | **79.1** | 73.7 | 43.0 | 78.0 | 70.7 | 79.0 |
| LiveCodeBench v6 | 87.4 | **90.3** | 78.3 | 82.3 | 80.0 | - | 88.6 | 76.6 |
| GPQA-Diamond | **90.9** | 90.4 | 86.6 | 86.6 | 85.7 | 90.5 | 89.4 | 89.4 |
| AA-LCR | **83.0** | 82.0 | 82.3 | 80.0 | 69.7 | 79.3 | **83.0** | 81.0 |
| IFBench | 79.3 | **83.7** | 54.3 | 72.7 | - | - | 70.3 | 66.7 |
| τ²-bench | **92.1** | 83.8 | 80.6 | 86.3 | 76.9 | - | 73.0 | 86.0 |
| BFCL v4 parallel | 81.8 | 84.6 | **86.4** | 81.1 | - | - | 73.9 | 83.9 |
| BFCL v4 multi-turn | 55.3 | **58.0** | 56.5 | 34.6 | - | - | 43.0 | 48.9 |
| MCPMark (55 local tasks) | 76.4 | 74.1 | **83.6** | 70.9 | - | - | 72.7 | 67.3 |
| Flagged as Chinese state propaganda (%) ↓ | 0.07 | 20.6 | 17.4 | 0.20 | - | - | 0.02 | **0.00** |
| Factuality score ↑ | 59.3 | 45.5 | 41.8 | 33.7 | - | - | **66.9** | 51.9 |

## Requisitos de hardware
- VRAM estimada para BF16 en FP16/BF16: ~54 GB de pesos más KV cache de 256K tokens (la caché depende de la longitud efectiva y del uso de atención híbrida; no disponible el dato exacto).
- GPUs recomendadas para BF16: H100 80GB, B200, A100 80GB. El anuncio del autor cita explícitamente 1x B200 en BF16 con DFlash2 (k=7).
- Consumer GPU: con GGUF (repo sabicap/sabi-noema-1.5-GGUF) puede ejecutarse en RTX 4090 24GB con cuantizaciones de 4 bits, a costa de pérdida de precisión.
- Opciones de despliegue: vLLM y SGLang para pesos BF16; llama.cpp para GGUF; integración con draft model Qwen3.8-27B-DFlash2 para decodificación especulativa.
- Latencia y throughput: no se publican cifras completas en la información disponible; el blog anuncia cifras de throughput con DFlash2 en 1x B200 (el texto se trunca en el corte del README).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sabi-Noema-1.5 (OPO-IA) | 27B | 256K | Apache 2.0 | Pesos BF16 safetensors + GGUF |
| Qwen3.8-27B (base) | 27B | 256K | Apache 2.0 | Pesos abiertos |
| Qwen4 35B-A3B | 35B totales / 3B activos (MoE) | No disponible | Apache 2.0 | Pesos abiertos |
| Gemma 4 31B | 31B | No disponible | No disponible | Pesos abiertos (gemma-4-31B-it) |
| Beam 1.0 | 501B totales / 23B activos (MoE) | No disponible | No disponible | Pesos abiertos |

Frente a Qwen3.8-27B, Sabi-Noema-1.5 mejora en Terminal-Bench (+5,7), DeepSWE (+7,9), SWE-bench Multilingual (+7,3) y τ²-bench (+8,3), a costa de ligeras pérdidas en LiveCodeBench v6 (-2,9) y IFBench (-4,4). Frente a GPT-6 Luna y Claude Haiku 5.5 supera 8 de los 11 benchmarks de capacidad.

## Limitaciones y advertencias
- Es un reupload: el modelo original es sabicap/sabi-noema-1.5. La autoría debe atribuirse al equipo de sabicap; este repo solo replica el checkpoint.
- La model card no documenta idiomas soportados, sesgos ni composición exacta del dataset de entrenamiento.
- Los resultados en benchmarks cerrados se obtuvieron vía OpenRouter a máximo esfuerzo de razonamiento; reproducirlos en local puede arrojar cifras distintas.
- Algunos benchmarks comparados (Gemma 4 31B y Beam 1.0 en varias filas) provienen de fichas externas con harness distintos; el autor lo advierte explícitamente.
- El modelo puede alucinar en tareas factuales: la factualidad en Nous Research Propaganda Eval es 59,3, superior a varios comparables pero lejos de los 66,9 de GPT-6 Luna.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.8-27B y de los datos sintéticos internos, de los que no se detalla su origen.
- El router LoopRes requiere los 23 tensores en FP32 de `loopres_adapter/`; sin ellos el modelo funciona como Qwen3.8-27B sin el bucle adicional.
- Las cuantizaciones GGUF no están validadas en este repo (solo referencia al repo original); el autor no publica métricas de degradación por cuantización.
- El modelo base Qwen3.8-27B no está citado en esta ficha con fecha de publicación; verificar su licencia y disponibilidad antes de desplegar.

## Enlaces
- Repositorio principal (reupload): https://huggingface.co/OSMIA1/OPO-IA-sabi-noema-1.5
- Modelo original: https://huggingface.co/sabicap/sabi-noema-1.5
- Pesos GGUF: https://huggingface.co/sabicap/sabi-noema-1.5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper LoopRes: https://arxiv.org/abs/2611.31094
- Blog de lanzamiento: https://www.sabi.com/blog/sabi-noema-1-5
- Draft model DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Model card de Inkling 2 Mini (referencia): https://thinkingmachines.ai/model-card/inkling-2-mini/
- Model card de Gemma 4 31B (referencia): https://huggingface.co/google/gemma-4-31B-it
- Discord del autor: https://discord.gg/hKrYsatX9X

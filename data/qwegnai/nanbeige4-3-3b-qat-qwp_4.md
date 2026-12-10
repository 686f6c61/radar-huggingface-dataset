# qwegnai/Nanbeige4.3-3B-QAT-QWP_4

## Resumen

Nanbeige4.3-3B-QAT-QWP_4 es un checkpoint cuantizado con entrenamiento consciente de cuantizacion (QAT) del modelo Nanbeige4.3-3B, desarrollado originalmente por Nanbeige y adaptado por el usuario qwegnai. El modelo base es un transformer denso con arquitectura "looped": 22 capas fisicas que se ejecutan en 2 pasadas recurrentes, dando lugar a 44 capas virtuales, con 3.000 millones de parametros, atencion GQA (48 cabezas Q, 8 KV) y un contexto nativo de 524.288 tokens. El checkpoint resultante esta empaquetado en el formato propietario QWP1 de Qwegn, pensado para ejecutarse en Apple Silicon (M1-M5+) sin dependencias de runtime en Python o C.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una receta de cuantizacion a 4 bits (SHVQ4_G64, 4,25 bits por peso) entrenada con Qwegn-Gym sobre el modelo base en BF16. El autor reporta mejoras medibles frente a la cuantizacion post-entrenamiento (PTQ) del mismo modelo: perplexity de 2,469 frente a 2,962, precision estricta en IFEval del 72,83% frente al 53,97%, y disciplina de JSON del 100% frente al 0%. El checkpoint ocupa 2,76 GiB y esta pensado para inferencia local en Mac con memoria unificada.

El modelo conserva las capacidades del base (generacion de texto, razonamiento con modo thinking, matematicas, algo de codigo y soporte de tool calling), pero con un sesgo deliberado hacia el cumplimiento de instrucciones y el formato de salida, a costa de un ligero aumento de la divergencia KL respecto al BF16 original. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucle recurrente (looped): 22 capas fisicas, 2 pasadas, 44 capas virtuales |
| Parametros totales | 3.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 524.288 tokens nativos |
| Tipos de cuantizacion | SHVQ4_G64 (4,25 bits por peso, grupo de 64); tensores BF16 para embeddings, norm y RMSNorm |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (contenedor propietario de Qwegn); no es safetensors, GGUF ni MLX |
| Hidden size | 3072 |
| Intermediate size | 10752 (SiLU) |
| Cabezas de atencion | 48 Q / 8 KV (GQA), head_dim = 128 |
| Vocabulario | 166.144 tokens |
| rope_theta | 120.000.000 |
| Tamano del checkpoint | 2,76 GiB (model.qwp); 3,11 GiB de admision UMA con cache KV q4 a 8K de contexto |
| Tensores | 201 (155 cuantizados + 46 en BF16) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer denso con un mecanismo de bucle: 22 capas fisicas se ejecutan en dos pasadas recurrentes, lo que produce 44 capas virtuales efectivas. Entre pasadas se aplica la normalizacion final sin rotar (`skip_loop_final_norm = false`). La atencion usa GQA con 48 cabezas de consulta y 8 de clave-valor, head_dim de 128, y un rope_theta de 120 millones que habilita el contexto nativo de 524.288 tokens. El modelo tiene 3072 dimensiones ocultas y 10752 en la capa intermedia con activacion SiLU.

El proceso de cuantizacion QAT se realizo con Qwegn-Gym en una sola pasada de 600 pasos (82,4 minutos, 32,51 GiB de pico de memoria unificada en Metal), con LoRA de rango 16 y alpha 32 (23.969.792 parametros entrenables sobre las 22 capas fisicas). Se usaron 2.227 filas compiladas y descontaminadas, incluyendo 766 trayectorias privilegiadas de OPSD y cero filas con JSON delimitado. La receta combina autodestilacion con forward KL, entropia cruzada (peso 0,25), stop_guard (peso 0,05) y micro-pasos de anclaje en modo Direct. La exportacion se hizo directamente desde BF16 original mas deltas LoRA en FP32, con una alineacion de delta de `dot = 0.9932` frente al repack ingenuo de 0,0306.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso con modo thinking (trazas de razonamiento) y modo Direct sin thinking.
- Matematicas y razonamiento aritmetico basico, con mejora reportada del 72,22% al 77,78% en precision pareada A/B frente al PTQ.
- Generacion de codigo limitada: 63/100 en Code-100 (HumanEval 50 + MBPP 50) en modo greedy, con 35 en HumanEval y 28 en MBPP.
- Soporte de tool calling y funciones: 55/88 tareas en el suite agentico de llmprobe (62,5%).
- Cumplimiento estricto de instrucciones y formato: 72,83% en prompt strict de IFEval y 80,70% en instruction strict.
- Disciplina de JSON: 6/6 en pruebas de JSON sin delimitadores y anidado.
- Conformidad de API: 291/291 en llmprobe (chat, responses, messages).
- Contexto largo nativo de hasta 524.288 tokens, aunque el checkpoint esta validado a 8K de contexto en las pruebas de admision UMA.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional local en Mac: el checkpoint de 2,76 GiB cabe en memoria unificada de un M1 con 16 GB o superior, permitiendo un chatbot privado sin conexion con contexto de 8K a 524K tokens segun configuracion.
- Generacion de JSON estructurado para APIs: la disciplina de JSON del 100% en llmprobe lo hace adecuado para producir respuestas de API sin delimitadores ni texto extra, integrable en pipelines que parsean salida directamente.
- Razonamiento matematico y aritmetico en dispositivo: con modo thinking y 708 tokens de media por respuesta, sirve para resolver problemas paso a paso en entornos sin GPU dedicada.
- Automatizacion de tareas con tool calling: las 55/88 tareas agenticas superadas permiten encadenar llamadas a funciones en flujos de automatizacion domestica o de escritorio.
- Evaluacion y prototipado de tecnicas QAT: el checkpoint y sus metricas de fidelidad (KL, PPL, coseno de pesos) sirven como referencia reproducible para investigar cuantizacion a 4 bits en Apple Silicon.
- Generacion de codigo asistida en local: con 63/100 en Code-100, es util para autocompletado y snippets en editores sobre Mac, aunque no para tareas de ingenieria complejas.
- Procesamiento de documentos largos en chino e ingles: el contexto nativo de 524.288 tokens permite resumir o extraer informacion de textos extensos, siempre que la memoria unificada lo permita.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M5 Max, 128 GB UMA, Qwegn v0.51.0, con `--kv-mode q4 --temperature 0`:

| Benchmark / metrica | Base PTQ | QAT | Delta |
|---|---|---|---|
| Precision pareada A/B (24 x 2 rondas) | 72,22% | 77,78% | +5,56 pp |
| Tokens de thinking medios | 780,17 | 708,33 | -9,21% |
| Tiempo de razonamiento pareado | 209,53 s | 199,24 s | -4,91% |
| Modo Direct (enable_thinking=false) | 50,00% (10,55 s) | 83,33% (6,10 s) | +33,33 pp / -42,2% |
| Pico de admision UMA (8K ctx) | 3,1056 GiB | 3,1052 GiB | Paridad |
| IFEval prompt strict (N=541) | 53,97% | 72,83% | +18,86 pp |
| IFEval instruction strict (N=834) | 65,71% | 80,70% | +14,99 pp |
| llmprobe API conformance | 285/291 (97,9%) | 291/291 (100%) | +2,1 pp |
| llmprobe capability score | 81,1% | 94,6% | +13,5 pp |
| llmprobe JSON discipline | 0/6 | 6/6 | +100 pp |
| llmprobe agentic tool suite (88) | 53/88 (60,2%) | 55/88 (62,5%) | +2,3 pp |
| llmprobe Code-100 | 63/100 (40 HE / 23 MBPP) | 63/100 (35 HE / 28 MBPP) | Igual |

Fidelidad frente al BF16 original (155 tensores cuantizados, 24 secuencias, 8.929 tokens):

| Metrica | BF16 | Base PTQ | QAT |
|---|---|---|---|
| Forward KL vs BF16 | 0,0000 | 0,1051 | 0,1483 |
| Reverse KL vs BF16 | 0,0000 | 0,1132 | 0,2029 |
| NLL held-out | 1,0577 | 1,0858 | 0,9039 |
| Perplexity held-out | 2,880 | 2,962 | 2,469 |
| Coseno de estado oculto final | 1,0000 | 0,9891 | 0,9802 |
| Acuerdo Top-1 / Top-5 | 100% / 100% | 88,9% / 99,5% | 86,8% / 99,1% |
| Coseno de pesos | 1,0000 | 0,9967 | 0,9965 |
| SQNR / MSE / Rel-L2 | infinito / 0 / 0 | 21,82 dB / 5,16e-6 / 0,0811 | 21,58 dB / 5,46e-6 / 0,0834 |

## Requisitos de hardware

- VRAM/UMA estimada: 2,76 GiB para los pesos; 3,11 GiB de admision UMA con cache KV q4 a 8K de contexto.
- Plataforma objetivo: Apple Silicon M1-M5+, con memoria unificada. El autor declara cero dependencias de runtime en Python o C.
- GPU dedicadas (NVIDIA/AMD): no soportadas por el formato QWP1; el checkpoint solo carga en Qwegn.
- Cabe en consumer GPU: no aplica en el sentido habitual; cabe en Mac con memoria unificada de 8 GB o superior (3,11 GiB de admision).
- Opciones de despliegue: exclusivamente Qwegn v0.51.0 o superior. No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: modo Direct con 6,10 s de media por respuesta y 50% de precision en la prueba pareada; modo thinking con 199,24 s de media para 24 x 2 rondas y 708 tokens de thinking por respuesta. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-QAT-QWP_4 | 3B (denso, 22 capas fisicas / 44 virtuales) | 524.288 | QWP1 (solo Qwegn) | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B-QWP_4 (PTQ) | 3B | 524.288 | QWP1 | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (BF16) | 3B | 524.288 | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para una comparativa cuantitativa. La comparacion directa disponible es la del propio autor entre el checkpoint QAT y el PTQ del mismo modelo base, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- El checkpoint solo carga en Qwegn v0.51.0 o superior; no es utilizable con safetensors, GGUF, MLX, vLLM, llama.cpp ni Ollama.
- Dependencia de plataforma: disenado para Apple Silicon; no hay soporte declarado para GPU NVIDIA o AMD.
- El QAT aumenta la divergencia respecto al BF16 original: forward KL de 0,1483 frente a 0,1051 del PTQ, y acuerdo Top-1 del 86,8% frente al 88,9%.
- El autor reconoce que el QAT desplaza deliberadamente los logits hacia el cumplimiento de instrucciones y el formato, lo que puede reducir la fidelidad en generacion libre.
- Riesgo de alucinacion inherente a un modelo de 3B, especialmente en tareas de conocimiento factual y matematicas complejas.
- Rendimiento en codigo limitado: 63/100 en Code-100 y 35/50 en HumanEval, insuficiente para tareas de ingenieria de produccion.
- Solo idiomas ingles y chino; no hay soporte declarado para castellano.
- La validacion de contexto se realizo a 8K en las pruebas de admision UMA, aunque el modelo declara 524.288 tokens nativos; el rendimiento a contextos muy largos no esta verificado en la informacion disponible.
- Sesgos conocidos: no se documentan en la model card; al derivar de un modelo base chino-ingles, es previsible un sesgo cultural y linguistico hacia esos idiomas.
- Uso comercial permitido por Apache 2.0, pero la dependencia del runtime propietario Qwegn puede condicionar el despliegue en produccion.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/qwegnai/Nanbeige4.3-3B-QAT-QWP_4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio Qwegn: https://github.com/qwegnai/qwegn
- Documentacion de cuantizacion Qwegn: https://github.com/qwegnai/qwegn/blob/main/docs/quantization.md

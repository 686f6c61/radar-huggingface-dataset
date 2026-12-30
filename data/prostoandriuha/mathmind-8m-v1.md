# prostoandriuha/MathMind-8M-v1

## Resumen

MathMind-8M-v1 es un modelo Transformer "looped" de 8,06 millones de parámetros entrenado desde cero por el usuario prostoandriuha para realizar aritmética entera exacta paso a paso. Su entrenamiento se completó en una única GPU de consumo RTX 4060 Laptop (8 GB de VRAM), lo que lo convierte en un caso de estudio poco habitual: un modelo especializado con vocabulario reducido (23 tokens) que compite en precisión con LLM de 1,5 a 3 mil millones de parámetros en tareas de suma, resta, multiplicación y división con paréntesis.

Según la model card, el modelo alcanza un 91,5 % de precisión greedy en un benchmark estándar de 12 modelos, generando una media de 294 tokens por problema (frente a los 3.237–5.051 tokens de los LLM "thinking" de mayor tamaño). Incorpora innovaciones técnicas como Abacus Embeddings (offset aleatorio por ejemplo), NoPE con máscara causal, dígitos invertidos en orden LSB-first y un modo de razonamiento delimitado por etiquetas think. Se distribuye con licencia MIT en PyTorch y ONNX (FP32 e INT8).

Es relevante porque demuestra que un modelo de menos de 10 millones de parámetros, entrenado con RL con verificación (GRPO/DAPO) y amalgamación de modelos, puede igualar o superar a modelos 74×–382× más grandes en un dominio simbólico muy acotado. Sus artefactos más pequeños (8,04 MB en INT8 ONNX) permiten inferencia en CPU a 342,7 tok/s en 4 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Looped Transformer (`MathTransformer`) |
| Parametros totales | 8.057.088 (10 capas fisicas x 2 bucles = 20 capas efectivas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa max_seq_len de hasta 1280 en la etapa v5.1) |
| Tipos de cuantizacion | FP32, INT8 (ONNX deduplicado de 8,04 MB) |
| Idiomas soportados | Ingles y ruso (vocabulario de 23 tokens orientado a simbolos aritmeticos) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`soup_v5.pt`, 30,8 MB), ONNX FP32 (30,98 MB), ONNX INT8 (8,04 MB) |

Otras especificaciones: `d_model=256`, `n_heads=4`, `ffn_dim=704` con SwiGLU, embeddings de token y `lm_head` compartidos (tied), normalizacion Pre-norm RMSNorm con QK-Norm.

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con pesos recurrentes: 10 capas fisicas que se ejecutan en 2 bucles, produciendo 20 capas efectivas. No usa codificacion posicional rotatoria ni absoluta (NoPE) y en su lugar aplica una mascara causal junto con Abacus Embeddings (arXiv:2405.17399) con un desplazamiento de digitos aleatorio por ejemplo (offset=16 en la etapa v2). El vocabulario es de 23 tokens y los digitos se representan en orden invertido (LSB-first) dentro de las etiquetas think, lo que alinea el algoritmo de suma con generacion autoregresiva.

El entrenamiento se realizo íntegramente desde cero en una RTX 4060 Laptop de 8 GB, en etapas sucesivas: v1 (6,45M) con digitos invertidos, Abacus y Muon; v2 (8,06M) con 10 capas y Dr. GRPO/DAPO (reforzamiento con recompensas verificables, RLVR); v3 con scratchpad de multiplicacion y replay de errores (las fallas en multiplicacion bajaron de 265 a 4); v4/v4.1 con scratchpad de division, ponderacion de respuesta y RL por buckets dificiles; v5-SFT con 10 capas x 2 bucles, NoPE y EMA; v5.1-SFT con mineria de errores y max_seq_len=1280; y finalmente `soup_v5` combinando Dr. GRPO con credit assignment por paso y model soup (0,4/0,6). La precision paso de 18,5 % en v1 a 91,5 % en `soup_v5`.

## Capacidades

- Aritmetica entera exacta paso a paso: suma, resta, multiplicacion y division con numeros enteros y parentesis.
- Razonamiento simbolico de multiples pasos con scratchpad interno (suma/resta, multiplicacion y division).
- Modo de razonamiento delimitado por etiquetas think con digitos en orden LSB-first.
- Generacion de texto limitada al formato de expresiones aritmeticas y respuestas (vocabulario de 23 tokens).
- Capacidades multilingues restringidas a etiquetas e instrucciones en ingles y ruso.
- No soporta tool calling, function calling, agentes, vision, audio ni lenguaje natural general (fuera del ambito simbolico).
- Inferencia optimizada: ONNX con cache KV y variante INT8 para despliegue en CPU.

## Casos de uso

- Calculo aritmetico determinista en pipelines de datos: el modelo puede usarse como oraculo de operaciones enteras exactas (suma, resta, multiplicacion, division) en procesos de validacion o generacion de datasets sinteticos, dado su 91,5 % de precision greedy en 294 tokens por problema.
- Enseñanza de algoritmos de calculo: al ser un modelo looped de 8M con scratchpad, sirve para investigar como aprende un transformer los algoritmos de carry y division; el benchmark MathIQ-Bench permite medir carry, nesting, zero-division y precision.
- Demo educativa en dispositivo de bajo coste: la variante INT8 ONNX de 8,04 MB corre a 342,7 tok/s en una CPU de 4 hilos, lo que permite desplegarlo en un portatil o Raspberry Pi para demostrar razonamiento aritmetico en tiempo real.
- Investigacion en RLVR y GRPO: el repositorio incluye codigo completo de entrenamiento, test suite y runners de benchmark, lo que lo convierte en una base para replicar entrenamiento con recompensas verificables en una sola GPU de consumo.
- Evaluacion comparativa de modelos matematicos: su leaderboard de 12 modelos con semillas fijas (seed=1234, seed=2027) facilita contrastar LLM de 1,5B–3B contra un especialista simbólico en esquemas de evaluacion justos.
- Integracion en sistemas de verificacion de respuestas: al tener un formato de salida fijo con etiquetas think y un vocabulario cerrado, puede emplearse como comprobador de resultados aritmeticos generados por otros modelos antes de aceptarlos en produccion.

## Benchmarks y rendimiento

Leaderboard estandar de 12 modelos (n=40 por split, seed=1234):

| Modelo | Parametros | Tokens medios | Trunc | id | ood_digits | ood_ops | ood_both | ood_long | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nemotron-Reas-1.5B | 1.777M | 4.637 | 0,5 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 97,5 % | 99,5 % |
| Qwen3-1.7B | 1.721M | 3.237 | 4,5 % | 100,0 % | 90,0 % | 100,0 % | 97,5 % | 90,0 % | 95,5 % |
| VibeThinker-1.5B | 1.544M | 5.051 | 7,5 % | 100,0 % | 92,5 % | 100,0 % | 85,0 % | 95,0 % | 94,5 % |
| MathMind-8M-v1 | 8,06M | 294 | 0,0 % | 97,5 % | 87,5 % | 97,5 % | 85,0 % | 90,0 % | 91,5 % |
| DeepScaleR-1.5B | 1.777M | 1.858 | 1,5 % | 92,5 % | 85,0 % | 87,5 % | 80,0 % | 85,0 % | 86,0 % |
| Qwen2.5-Math-1.5B | 1.544M | 365 | 1,0 % | 95,0 % | 92,5 % | 77,5 % | 87,5 % | 55,0 % | 81,5 % |
| SmolLM3-3B | 3.080M | 2.353 | 11,0 % | 95,0 % | 70,0 % | 95,0 % | 75,0 % | 70,0 % | 81,0 % |
| Qwen3-0.6B | 596M | 2.640 | 10,0 % | 95,0 % | 90,0 % | 85,0 % | 70,0 % | 65,0 % | 81,0 % |
| AceMath-1.5B | 1.544M | 361 | 0,0 % | 97,5 % | 75,0 % | 77,5 % | 80,0 % | 57,5 % | 77,5 % |
| DeepSeek-R1-1.5B | 1.777M | 854 | 2,0 % | 85,0 % | 70,0 % | 72,5 % | 52,5 % | 32,5 % | 62,5 % |
| Qwen2.5-1.5B | 1.544M | 350 | 0,0 % | 80,0 % | 70,0 % | 45,0 % | 45,0 % | 17,5 % | 51,5 % |
| Arithmetic-SLM-32M | 19,4M | 12 | 0,0 % | 2,5 % | 0,0 % | 0,0 % | 2,5 % | 0,0 % | 1,0 % |

MathIQ-Bench, suite cognitiva de 225 tareas (seed=2027):

| Modelo | Tokens medios | Trunc | carry | nest | zdiv | prec | canc | eqAcc | inv3 | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nemotron-Reas-1.5B | 2.562 | 1,8 % | 93,3 % | 93,3 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 97,8 % |
| AceMath-1.5B | 314 | 0,9 % | 96,7 % | 96,7 % | 83,3 % | 90,0 % | 100,0 % | 97,3 % | 92,0 % | 94,0 % |
| Qwen3-1.7B | 2.902 | 6,7 % | 80,0 % | 90,0 % | 96,7 % | 100,0 % | 96,7 % | 97,3 % | 92,0 % | 93,4 % |
| VibeThinker-1.5B | 3.291 | 8,0 % | 80,0 % | 80,0 % | 96,7 % | 100,0 % | 96,7 % | 97,3 % | 92,0 % | 91,8 % |
| SmolLM3-3B | 2.020 | 8,0 % | 70,0 % | 93,3 % | 83,3 % | 96,7 % | 96,7 % | 98,7 % | 96,0 % | 89,8 % |
| Qwen2.5-Math-1.5B | 310 | 0,0 % | 90,0 % | 86,7 % | 66,7 % | 96,7 % | 100,0 % | 92,0 % | 80,0 % | 88,7 % |
| Qwen3-0.6B | 2.151 | 6,2 % | 63,3 % | 63,3 % | 90,0 % | 93,3 % | 100,0 % | 100,0 % | 100,0 % | 85,0 % |
| DeepScaleR-1.5B | 483 | 0,0 % | 73,3 % | 83,3 % | 86,7 % | 76,7 % | 100,0 % | 88,0 % | 68,0 % | 84,7 % |
| DeepSeek-R1-1.5B | 414 | 0,4 % | 60,0 % | 53,3 % | 73,3 % | 83,3 % | 90,0 % | 80,0 % | 44,0 % | 73,3 % |
| MathMind-8M-v1 (fmt=100 %) | — | 0,0 % | 66,7 % | 70,0 % | 10,0 % | 96,7 % | 60,0 % | 89,3 % | 76,0 % | 65,4 % |

Progresion por etapas de entrenamiento (8M):

| Etapa | Tecnica añadida | Media estandar | IQ Base-5 |
|---|---|---:|---:|
| v1 (6,45M) | reverse_digits + Abacus + Muon + Dr. GRPO | 18,5 % | — |
| v2 (8,06M) | 10L + Abacus(offset=16) + Dr. GRPO / DAPO | 67,5 % | 24,4 % |
| v3 | scratchpad_mul + errors_v2 replay (mul: 265 -> 4) | 85,8 % | 39,2 % |
| v4 / v4.1 | scratchpad_div + ans_weight=2.5 + hard-buckets RL | 87,6 % | 50,0 % |
| v5-SFT | 10L x 2 loops + NoPE + scratchpad_addsub + EMA | 88,7 % | 44,8 % |
| v5.1-SFT | Error mining replay (max_seq_len=1280) | 89,7 % | 56,8 % |
| soup_v5 (v1) | Dr. GRPO --step-credit + Model Soup (0,4/0,6) | 91,5 % | 57,2 % |

La model card menciona una seccion 4 de "Unseen OOD Stress Suite (seed=20..." pero los datos estan truncados y no estan completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,06M parametros en FP32 requieren unos 32 MB (checkpoint de 30,8 MB); en INT8, 8,04 MB de artefacto ONNX; el modelo cabe ampliamente en GPUs integradas y CPUs.
- GPU recomendadas: cualquiera con soporte PyTorch ONNX runtime; una RTX 4060 Laptop (8 GB) es suficiente no solo para inferencia sino para el entrenamiento completo.
- Compatibilidad con GPU de consumo: si, cualquier GPU con al menos 1 GB de VRAM o CPU moderna. La variante INT8 ONNX alcanza 342,7 tok/s en una CPU de 4 hilos.
- Opciones de despliegue: PyTorch (`soup_v5.pt`), ONNX Runtime con FP32 (`soup_v5_fp32.onnx`, diferencia de prefill maxima 2,38e-5) y ONNX Runtime con INT8 (`soup_v5_int8.onnx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: 342,7 tok/s de media en CPU de 4 hilos con INT8; la latencia por problema depende del numero de tokens de scratchpad (media de 294 tokens en el leaderboard estandar).
- Entrenamiento: GPU de consumo de 8 GB (RTX 4060 Laptop).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Formato | Precisión media (standard) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| MathMind-8M-v1 | 8,06M | Aritmetica simbolica, vocabulario de 23 tokens | 91,5 % | MIT | HF/ONNX/GitHub |
| Arithmetic-SLM-32M | 19,4M | Aritmetica simbolica | 1,0 % | No disponible | No disponible |
| Qwen2.5-Math-1.5B | 1.544M | Lenguaje natural + matematicas | 81,5 % | No disponible en la ficha | HF |
| DeepScaleR-1.5B | 1.777M | Lenguaje natural + razonamiento | 86,0 % | No disponible en la ficha | HF |
| Qwen3-1.7B | 1.721M | Lenguaje natural + thinking | 95,5 % | No disponible en la ficha | HF |

Observacion: el benchmark no es directamente comparable fuera del esquema de la model card; en entorno generalista, los LLM de mayor tamano superan a MathMind en tareas de lenguaje, algebra, pruebas y codigo, pero consumen 11×–17× mas tokens por problema.

## Limitaciones y advertencias

- Ambito muy estrecho: solo aritmetica entera exacta (+ - * /) y parentesis; no maneja lenguaje natural, algebra, demostraciones, codigo ni geometria.
- En MathIQ-Bench obtiene 65,4 % de media, por debajo de AceMath-1.5B (94,0 %) y Qwen3-1.7B (93,4 %); sus puntos debiles son `zdiv` (10,0 %), `canc` (60,0 %) y `carry` (66,7 %).
- Vocabulario de 23 tokens y salida altamente estructurada: no debe ofrecerse como chatbot generalista ni para dialogo.
- Formato de salida obligatorio: digitos LSB-first dentro de etiquetas think; usar fuera de ese formato degrada la precision (fmt=100 % en MathIQ).
- Idiomas nominales en/ru; cualquier entrada fuera del formato esperado probablemente produzca resultados invalidos.
- Riesgo de alucinacion aritmetica en casos fuera de distribucion: `ood_long` cae a 90,0 % y `ood_digits` a 87,5 %, por debajo de los mejores LLM thinking.
- Licencia MIT permite uso comercial sin restricciones conocidas, pero se recomienda verificar el fichero LICENSE del repositorio y validar en dominio propio antes de produccion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha; documentacion y benchmarks son del autor, no validados por terceros.
- La model card recomienda explicitamente no usar el modelo como sustituto de LLM generales para tareas fuera de la aritmetica simbolica.

## Enlaces

- Hugging Face: https://huggingface.co/prostoandriuha/MathMind-8M-v1
- GitHub del proyecto: https://github.com/ProstoAndriuha/MathMind-8M-v1
- Paper de Abacus Embeddings: https://arxiv.org/abs/2405.17399
- Licencia MIT: https://huggingface.co/prostoandriuha/MathMind-8M-v1/blob/main/LICENSE

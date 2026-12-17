# Tiiny/ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT

## Resumen

ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT es una variante del modelo Qwen4-35B-A3B (arquitectura MoE, 35B de parametros totales con 3B activos) que combina dos tecnicas: la capacidad de razonamiento conciso de bottlecapai/ThinkingCap-Qwen4-35B-A3B y el entrenamiento con cuantizacion (QAT) de Tiiny/Qwen4-35B-A3B-Q4_0-QAT. El resultado es un modelo que mantiene la calidad de la cuantizacion estricta Pure-Q4_0 (sin precision mixta Q6_K/Q8_0 en ninguna capa) mientras conserva la brevedad de las cadenas de razonamiento de ThinkingCap.

La fusion de pesos se realizo sin entrenamiento adicional (training-free weight merging), lo que permite transferir el comportamiento de ThinkingCap sobre el modelo QAT ya existente. El modelo esta pensado para despliegues con requisitos estrictos de memoria: todos los 391 tensores lineales, expertos MoE y `lm_head` usan Q4_0 simetrico con `group_size=32`. La relevancia actual radica en que resuelve el problema de "PTQ token bloat": la cuantizacion post-entrenamiento naive infla la longitud de salida de ThinkingCap entre un 20,5% y un 51,5%, mientras que este modelo elimina entre el 65% y el 93% de ese exceso.

Los pesos se distribuyen en safetensors BF16 sin cuantizar (con el encoder de vision multimodal y QSA nativos), listos para conversion directa a GGUF Pure-Q4_0 o para serving con cuantizacion weight-only estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con encoder de vision multimodal y QSA |
| Parametros totales | 55.964.637.075 (~56B segun metadatos del Hub; el nombre indica 35B) |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible (las evaluaciones usan truncamiento a 32K tokens) |
| Tipos de cuantizacion | Pure-Q4_0 (group_size=32, 4-bit simetrico weight-only); pesos publicados en BF16 safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF Pure-Q4_0 disponible en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con encoder de vision (pipeline image-text-to-text) y atencion QSA nativa. Sobre esa base, Tiiny/Qwen4-35B-A3B-Q4_0-QAT aplica quantization-aware training para que el modelo funcione correctamente bajo cuantizacion Pure-Q4_0 estricta, sin recurrir a capas de respaldo en Q6_K o Q8_0.

La capa ThinkingCap se incorpora mediante fusion de pesos sin entrenamiento (training-free weight merging) desde bottlecapai/ThinkingCap-Qwen4-35B-A3B. Esta fusion transfiere el comportamiento de razonamiento conciso (etiquetas think con longitud reducida) al modelo QAT. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La innovacion tecnica principal es la preservacion conjunta de dos propiedades: cuantizacion Pure-Q4_0 uniforme en los 391 tensores (lineales, expertos MoE y `lm_head`) y control de la longitud de razonamiento. Segun la model card, esto reduce la divergencia KL de vocabulario completo (248K) frente a BF16 en un 35,0% (forward) y un 41,1% (reverse), y elimina el 76,4% del sobrecoste de perplejidad de Pure-Q4_0.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento conciso (etiquetas think), con niveles de esfuerzo configurables (`high`, `xhigh`).
- Razonamiento matematico avanzado: evaluado en AIME 2024 y AIME 2025 con precisiones superiores al 82%.
- Razonamiento cientifico de nivel doctoral: evaluado en GPQA-Diamond (83,46%).
- Conocimiento multidisciplinar: evaluado en MMLU-Pro en 14 materias (83,86% en `xhigh`).
- Capacidades multimodales de entrada: pipeline image-text-to-text con encoder de vision preservado.
- Generacion de codigo: incluido en el conjunto de validacion de alineacion (razonamiento + codigo).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en hardware con VRAM limitada: al estar disenado para Pure-Q4_0 estricto (4 bits por peso), permite servir un MoE de ~56B parametros totales con solo 3B activos por token, reduciendo tanto memoria como computo por inferencia.
- Razonamiento matematico en produccion: con un 90,83% en AIME 2024 y un 82,50% en AIME 2025 bajo Pure-Q4_0, es adecuado para sistemas de resolucion de problemas matematicos donde el presupuesto de memoria impide usar BF16.
- Evaluacion cientifica automatizada: su 83,46% en GPQA-Diamond (paridad exacta con BF16) lo hace apto para pipelines de preguntas y respuestas de nivel experto en fisica, quimica y biologia.
- Sistemas con presupuesto estricto de tokens de salida: la reduccion del 65%-93% del exceso de tokens frente a PTQ naive lo hace idoneo para entornos donde la latencia y el coste por token importan, como APIs de razonamiento con limite de longitud.
- Clasificacion y analisis de imagenes con texto: el encoder de vision preservado permite tareas image-text-to-text en el mismo modelo cuantizado.
- Serving con llama.cpp: la disponibilidad de GGUF Pure-Q4_0 preconvertido facilita el despliegue en entornos CPU/GPU heterogeneos sin pasos de cuantizacion adicionales.
- Investigacion sobre cuantizacion: sirve como referencia reproducible de QAT + fusion de pesos para estudiar el equilibrio entre compresion y calidad de razonamiento.

## Benchmarks y rendimiento

Evaluaciones con muestreo identico (`temperature=1.0`, `top_p=0.95`, `top_k=20`, 0-shot) bajo Pure-Q4_0 estricto:

| Benchmark | Esfuerzo / Semillas | BF16 Acc (tokens) | PTQ Pure-Q4_0 Acc (tokens) | QAT Pure-Q4_0 Acc (tokens) | Delta vs BF16 | Exceso PTQ eliminado |
|---|---|---:|---:|---:|---:|---:|
| MMLU-Pro (1.400 preguntas) | `xhigh` (1 semilla) | 84,43% (991) | 82,64% (1.300, +31,2%) | 83,86% (1.034, +4,3%) | -0,57 pp | 86,1% (-266 tok) |
| MMLU-Pro (1.400 preguntas) | `high` (1 semilla) | 83,79% (911) | 82,00% (1.161, +27,5%) | 82,36% (970, +6,5%) | -1,43 pp | 76,2% (-191 tok) |
| GPQA-Diamond (198 preguntas) | `xhigh` (4 semillas, 792) | 83,46% ± 1,33 (4.380) | 84,34% ± 1,43 (6.635, +51,5%) | 83,46% ± 1,45 (5.162, +17,8%) | 0,00 pp | 65,3% (-1.473 tok) |
| AIME 2024 (30 preguntas) | `xhigh` (4 semillas, 120) | 90,83% ± 4,19 (5.953) | 90,83% ± 3,19 (7.172, +20,5%) | 90,83% ± 3,19 (6.331, +6,3%) | 0,00 pp | 69,0% (-841 tok) |
| AIME 2025 (30 preguntas) | `xhigh` (4 semillas, 120) | 89,17% ± 1,67 (8.151) | 84,17% ± 1,67 (10.099, +23,9%) | 82,50% ± 7,88 (8.296, +1,8%) | -6,67 pp | 92,6% (-1.804 tok) |

Truncamientos a 32K tokens (`xhigh`): GPQA-Diamond 25 (BF16) / 67 (PTQ) / 37 (QAT, -45% frente a PTQ); AIME 2025 7 (BF16) / 16 (PTQ) / 10 (QAT, -38% frente a PTQ).

Alineacion de vocabulario completo (248K) sobre 15.361 tokens de validacion de razonamiento y codigo:

| Modelo bajo Pure-Q4_0 estricto | KL forward (BF16 vs Q4_0) | KL reverse (Q4_0 vs BF16) | Acuerdo top-1 | PPL (BF16 = 2,2527) |
|---|---:|---:|---:|---:|
| ThinkingCap PTQ Pure-Q4_0 | 0,0797 | 0,0836 | 89,23% | 2,3270 (+0,0743) |
| ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT | no disponible (dato truncado en la model card) | no disponible | no disponible | no disponible |

Desglose por materia de MMLU-Pro (`xhigh`, 14 materias x 100 preguntas, QAT vs BF16): Biologia 91,0% vs 91,0%; Empresa 90,0% vs 88,0%; Quimica 88,0% vs 89,0%; Informatica 89,0% vs 91,0%; Economia 93,0% vs 90,0%; Ingenieria 80,0% vs 83,0%; Salud 78,0% vs 81,0%; Historia 71,0% vs 73,0%; Derecho 65,0% vs 68,0%; Matematicas 94,0% vs 94,0%; Otros 77,0% vs 72,0%; Filosofia 79,0% vs 84,0%; Fisica 98,0% vs 95,0%; Psicologia 81,0% vs 83,0%.

## Requisitos de hardware

- VRAM estimada para inferencia: con Pure-Q4_0 (~4 bits por peso), los ~56B parametros totales ocupan aproximadamente 28-30 GB de pesos; al ser MoE con 3B activos, el computo por token es bajo pero la memoria debe alojar todos los expertos.
- GPU recomendadas: A100 40GB, H100 80GB o configuraciones multi-GPU para servir el modelo completo en Q4_0; no disponible informacion sobre GPUs concretas recomendadas por el autor.
- GPU de consumo: no cabe en GPUs de consumo de 24GB (RTX 4090) en Pure-Q4_0 completo; requeriria offload a CPU o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (GGUF Pure-Q4_0 preconvertido disponible), conversion directa desde safetensors BF16; no disponible informacion sobre vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT (este modelo) | ~56B totales / 3B activos | no disponible (eval. a 32K) | MMLU-Pro 83,86%, GPQA 83,46%, AIME 2024 90,83% (Pure-Q4_0) | apache-2.0 | Hugging Face (safetensors BF16 + GGUF Q4_0) |
| Qwen/Qwen4-35B-A3B | 35B (segun nombre) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | no disponible | no disponible | BF16: MMLU-Pro 84,43%, GPQA 83,46%, AIME 2024 90,83% | no disponible | Hugging Face |
| Tiiny/Qwen4-35B-A3B-Q4_0-QAT | no disponible | no disponible | no disponible | no disponible | Hugging Face (base QAT) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los benchmarks presentados son de respuesta cerrada (opcion multiple y matematicas), no de generacion abierta.
- Variabilidad en AIME 2025: la precision cae 6,67 pp respecto a BF16 con alta varianza (±7,88 pp en 4 semillas de 30 preguntas), lo que indica inestabilidad en ese benchmark concreto.
- MMLU-Pro `high`: la recuperacion frente a PTQ es menor (-1,43 pp vs BF16) que en `xhigh` (-0,57 pp).
- Contexto: las evaluaciones usan truncamiento a 32K tokens; la longitud de contexto nativa no esta documentada y los truncamientos en GPQA (37 frente a 25 en BF16) indican que el razonamiento extendido puede agotar el presupuesto.
- Idiomas: no se documenta el soporte multilingue.
- Licencia: apache-2.0, sin restricciones conocidas para uso comercial, pero las licencias del modelo base y de ThinkingCap deben verificarse por separado.
- El modelo esta pensado para Pure-Q4_0 estricto; usarlo con otras cuantizaciones no esta validado.
- Los pesos se publican en BF16 (repo de 111,9 GB), por lo que la conversion a Q4_0 es un paso obligatorio para aprovechar la reduccion de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiiny/ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT
- GGUF Pure-Q4_0 preconvertido: https://huggingface.co/Tiiny/ThinkingCap-Qwen4-35B-A3B-Q4_0-QAT-GGUF
- Base QAT Pure-Q4_0 (BF16): https://huggingface.co/Tiiny/Qwen4-35B-A3B-Q4_0-QAT
- ThinkingCap original: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B

# TernaryNet/T-Qwen4-35B-A3B-GGUF

## Resumen

T-Qwen4-35B-A3B-GGUF es una cuantización ternaria del modelo Qwen4-35B-A3B del equipo Qwen, publicada por TernaryNet y optimizada para llama.cpp. El modelo comprime los pesos del original a 2,1 bits por peso (9,21 GB de pesos principales frente a los aproximadamente 70 GB en BF16), manteniendo una arquitectura MoE con 56.376.973.696 parámetros totales y 35B activos por token. La relevancia principal radica en que permite ejecutar un modelo de gran tamaño en hardware relativamente modesto, con una pérdida de precisión media de 9,1 puntos frente al original en seis benchmarks de razonamiento, código y conocimiento.

El autor reporta que este fichero supera a la cuantización UD-IQ1_S de Unsloth en 6,0 puntos de media en los mismos seis benchmarks (8,7 puntos con un límite de salida de 32k tokens) y que genera entre 1,3 y 1,6 veces más rápido con los kernels de su fork de llama.cpp. Los expertos enrutados se almacenan en formatos empaquetados exactos de pesos ternarios y de cinco niveles, lo que requiere el fork TernaryNet/llama.cpp (rama `qwen4`) para su ejecución.

El modelo está pensado para desarrolladores que necesitan desplegar un MoE de 35B activos en GPUs de consumo o de gama profesional sin renunciar a capacidades de razonamiento avanzado, matemáticas y generación de código. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), cuantizado ternario para llama.cpp |
| Parametros totales | 56.376.973.696 |
| Parametros activos | 35B (A3B) |
| Longitud de contexto | Hasta 262k tokens de salida medidos en benchmarks; contexto de entrada soporta al menos 128k (LongBench v2 trunca a 64k+64k) |
| Tipos de cuantizacion | Ternario y cinco niveles empaquetados, 2,10 bits por peso (9,21 GB de pesos principales) |
| Idiomas soportados | No disponible (el modelo base Qwen4 es multilingüe, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts (MoE) de 56.376.973.696 parámetros totales y 35B activos por token. La cuantización de TernaryNet no reentrena el modelo: comprime los pesos del original a formatos empaquetados de 2,10 bits por peso, almacenando los expertos enrutados como pesos ternarios y de cinco niveles en formatos exactos. Esto se ejecuta mediante kernels específicos del fork TernaryNet/llama.cpp (rama `qwen4`, release `t-qwen4-v1-086ac61`).

La model card menciona que el fichero incluye una "draft head" para decodificación especulativa (un token borrador por paso, con aproximadamente el 85% de tokens aceptados) y una "engram table" compartida. Los benchmarks se ejecutaron con llama-server, temperatura 1.0, top-p 0.95, top-k 20, min-p 0, y la misma tabla engram para las tres variantes comparadas. No se detallan los datos de entrenamiento del modelo base ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento avanzado: los benchmarks GPQA-Diamond (81,9), AIME 2025 (78,3) y AIME 2026 (77,1) indican capacidad sólida en ciencia y matemáticas competitivas.
- Generación de código: HumanEval+ (88,3), MBPP+ (71,1), LiveCodeBench v6 (66,3) y BigCodeBench (43,3) muestran competencia en código, aunque con mayor degradación en tareas que dependen de librerías.
- Matemáticas: HMMT February 2026 (85,6) y OlympiadBench (90,3) reflejan buen rendimiento en problemas de olimpiada.
- Seguimiento de instrucciones: IFEval (77,4) e IFBench (40,5).
- Conocimiento general: MMLU-Pro (81,5 en subconjunto de 1.203 preguntas) y MMLU-Redux (90,1).
- Documentos largos: LongBench v2 (61,6), con prompts truncados a 64k+64k tokens según los scripts oficiales.
- Decodificación especulativa con draft head: acelera la generación (hasta 382 tokens/s en RTX PRO 6000).
- Tool calling / function calling: no disponible en la model card.
- Capacidades multilingües: no disponible en la model card.
- Modo thinking: no disponible en la model card.

## Casos de uso

- Razonamiento matemático y científico en producción: el modelo obtiene 85,6 en HMMT February 2026 y 90,3 en OlympiadBench, por lo que puede emplearse en tutores automáticos, verificación de soluciones o generación de problemas con solución en entornos educativos.
- Generación de código en pipelines de CI/CD: con HumanEval+ de 88,3 y soporte de llama.cpp, puede integrarse en herramientas de revisión automática, generación de tests o autocompletado en entornos con GPUs de gama profesional (L40S, A100).
- Despliegue en GPUs de consumo: los 9,21 GB de pesos principales permiten ejecutar el modelo en GPUs con 12-16 GB de VRAM, algo inviable con el original en BF16 (~70 GB), lo que habilita asistentes locales de razonamiento.
- Análisis de documentos largos: con soporte de contexto extendido y LongBench v2 de 61,6, puede procesar informes extensos, contratos o documentación técnica en una sola pasada.
- Atención al cliente con razonamiento multi-turno: la ventana de contexto amplia y el buen seguimiento de instrucciones (IFEval 77,4) permiten gestionar conversaciones largas con contexto acumulado.
- Investigación en cuantización extrema: sirve como referencia para estudiar el compromiso entre compresión ternaria (2,10 bits por peso) y precisión, con datos comparativos frente a UD-IQ1_S y el original BF16.
- Evaluación de modelos en entornos con recursos limitados: al caber en una sola GPU de 40 GB (A100) con decodificación de 165 tokens/s, es adecuado para laboratorios que necesitan ejecutar benchmarks de razonamiento sin clústeres grandes.

## Benchmarks y rendimiento

Resultados con hasta 262k tokens de salida, comparados con UD-IQ1_S y el original BF16:

| Benchmark | Muestras | T-Qwen4 | UD-IQ1_S | vs UD-IQ1_S | Original | vs original |
|---|---|---|---|---|---|---|
| GPQA-Diamond | 4 | 81,9 | 77,1 | +4,8 (1,8) | 88,1 | −6,2 (1,5) |
| AIME 2025 | 8 | 78,3 | 61,7 | +16,7 (3,9) | 94,2 | −15,8 (4,5) |
| AIME 2026 | 8 | 77,1 | 70,4 | +6,7 (3,3) | 89,6 | −12,5 (4,2) |
| LiveCodeBench v6 | 1 | 66,3 | 54,9 | +11,4 (4,2) | 76,6 | −10,3 (3,9) |
| IFEval | 1 | 77,4 | 78,7 | −1,3 (2,1) | 81,2 | −3,7 (2,0) |
| MMLU-Pro (subconjunto 1.203) | 1 | 81,5 | 83,9 | −2,4 (1,0) | 87,3 | −5,8 (0,9) |
| Media de 6 | | 77,1 | 71,1 | +6,0 (1,2) | 86,2 | −9,1 |

Con límite de salida de 32k tokens:

| Benchmark | T-Qwen4 | UD-IQ1_S | vs UD-IQ1_S | Original | vs original |
|---|---|---|---|---|---|
| GPQA-Diamond | 74,4 | 67,4 | +6,9 (2,0) | 83,5 | −9,1 (1,9) |
| AIME 2025 | 78,3 | 51,7 | +26,7 (4,7) | 91,3 | −12,9 (3,5) |
| AIME 2026 | 77,1 | 58,8 | +18,3 (4,0) | 85,0 | −7,9 (2,8) |
| LiveCodeBench v6 | 47,4 | 44,6 | +2,9 (3,3) | 57,7 | −10,3 (3,6) |
| IFEval | 77,1 | 78,0 | −0,9 (2,1) | 80,8 | −3,7 (2,0) |
| MMLU-Pro (subconjunto 1.203) | 80,6 | 82,0 | −1,4 (1,0) | 87,0 | −6,3 (0,9) |
| Media de 6 | 72,5 | 63,8 | +8,7 (1,3) | 80,9 | −8,4 |

Benchmarks adicionales (hasta 262k tokens de salida):

| Benchmark | Muestras | T-Qwen4 | UD-IQ1_S | vs UD-IQ1_S |
|---|---|---|---|---|
| HumanEval+ | 4 | 88,3 | 81,6 | +6,7 (1,7) |
| MBPP+ | 4 | 71,1 | 66,5 | +4,6 (1,4) |
| IFBench | 2 | 40,5 | 38,5 | +2,0 (1,8) |
| MMLU-Redux | 1 | 90,1 | 90,4 | −0,4 (0,4) |
| Media de 4 | | 72,5 | 69,2 | +3,2 |

Benchmarks más recientes:

| Benchmark | Muestras | T-Qwen4 | UD-IQ1_S | vs UD-IQ1_S |
|---|---|---|---|---|
| HMMT February 2026 | 8 | 85,6 | 68,2 | +17,4 (4,7) |
| OlympiadBench (matemáticas, inglés, abierto) | 1 | 90,3 | 83,5 | +6,9 (1,4) |
| LongBench v2 | 1 | 61,6 | 61,6 | 0,0 (1,8) |
| BigCodeBench (instruct) | 1 | 43,3 | 45,5 | −2,3 (1,4) |
| Media de 4 | | 70,2 | 64,7 | +5,5 |

Velocidad (tokens/s, llama-bench con prompt de 512 tokens y 128 generados):

| Dispositivo | Prompt: T-Qwen4 / UD-IQ1_S | Decode: T-Qwen4 / UD-IQ1_S | Con draft head: T-Qwen4 / UD-IQ1_S |
|---|---|---|---|
| NVIDIA RTX PRO 6000 | 8.610 / 5.939 | 286 / 201 | 382 / 256 |
| NVIDIA H100 | 6.700 / 4.525 | 282 / 178 | 334 / 216 |
| NVIDIA L40S | 5.876 / 4.409 | 185 / 138 | 238 / 181 |
| NVIDIA A100 (40 GB) | 3.493 / 2.680 | 165 / no disponible | no disponible / no disponible |

## Requisitos de hardware

- VRAM estimada: los pesos principales ocupan 9,21 GB; el repositorio completo pesa 31,9 GB (incluye otros tensores y metadatos). Para inferencia se necesita al menos la VRAM de los pesos más el contexto KV cache, que crece con la longitud de contexto.
- GPU recomendadas: H100 (282 tokens/s en decodificación), RTX PRO 6000 (286 tokens/s), L40S (185 tokens/s), A100 40 GB (165 tokens/s).
- GPU de consumo: los 9,21 GB de pesos permiten ejecución en GPUs con 12-16 GB de VRAM, aunque la model card no lista mediciones en RTX 4090 u otras consumer.
- Despliegue: requiere el fork TernaryNet/llama.cpp (rama `qwen4`, release `t-qwen4-v1-086ac61`); no funciona con llama.cpp oficial ni con vLLM, TGI u Ollama según la información disponible.
- Latencia y throughput: ver tabla de velocidad; la draft head añade aproximadamente un 15-35% de mejora en decodificación (por ejemplo, 282 a 334 tokens/s en H100).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media (6 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Qwen4-35B-A3B-GGUF | 56,4B totales / 35B activos | Hasta 262k salida | 77,1 | Apache 2.0 | GGUF, fork TernaryNet |
| Unsloth UD-IQ1_S (Qwen4-35B-A3B) | 56,4B totales / 35B activos | Hasta 262k salida | 71,1 | Apache 2.0 | GGUF, llama.cpp oficial |
| Qwen4-35B-A3B original (BF16) | 56,4B totales / 35B activos | Hasta 262k salida | 86,2 | Apache 2.0 | Safetensors |

## Limitaciones y advertencias

- Pérdida de precisión frente al original: −9,1 puntos de media en seis benchmarks, con caídas notables en AIME 2025 (−15,8) y AIME 2026 (−12,5).
- Requiere un fork específico de llama.cpp (TernaryNet, rama `qwen4`); no es compatible con llama.cpp oficial, vLLM, TGI ni Ollama según la información disponible.
- Rendimiento inferior a UD-IQ1_S en MMLU-Pro (−2,4) y BigCodeBench (−2,3), por lo que tareas de conocimiento general y código con librerías pueden degradarse.
- La model card no documenta sesgos, riesgos de alucinación ni comportamiento multilingüe; se desconoce el impacto de la cuantización ternaria en idiomas distintos del inglés.
- LongBench v2 trunca prompts largos a los primeros y últimos 64k tokens, lo que limita la evaluación real de contextos muy extensos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener términos adicionales no detallados en la información proporcionada.
- La fecha de HMMT February 2026 podría ser anterior al lanzamiento del modelo original, lo que afectaría a ambas variantes por igual según el autor.
- No se dispone de información sobre tool calling, modo thinking ni capacidades de visión en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/TernaryNet/T-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Fork de llama.cpp: no disponible como URL directa (referencia: TernaryNet/llama.cpp, rama `qwen4`, release `t-qwen4-v1-086ac61`)
- Paper: no disponible
- Blog o demo: no disponible

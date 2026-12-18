# rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX

## Resumen
Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX es una variante adaptada del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen) cuantizada a 4 bits en formato MLX para Apple Silicon, publicada por el usuario rapid-mlx. Sobre los pesos base congelados incorpora un adaptador de bucle de 23,9 MB que aplica "Hyper-Connection" de 4 flujos sobre el núcleo de razonamiento de 16 capas centrales (L12-L27), permitiendo repetir ese bloque hasta tres veces (T_max = 3) y escalar la profundidad efectiva de 40 a 72 capas en tiempo de inferencia.

La propuesta técnica es el "test-time latent depth scaling": en modo adaptativo se calcula un síndrome de residuo por pares en la capa 27 y se decide dinámicamente si un token sale tras 1, 2 o 3 pasadas, de modo que los tokens fáciles no pagan el coste de las pasadas extra mientras los de razonamiento difícil sí lo hacen. El modelo está orientado a código algorítmico, ingeniería de software, STEM de frontera y uso de herramientas por agentes, y se distribuye como pesos 4-bit MLX autocontenidos con caché de 1x (34,12 GB de memoria unificada en Apple Silicon).

Es relevante porque demuestra una vía de aumento de capacidad en inferencia sin reentrenar los pesos base y sin aumentar el tamaño del modelo, con resultados A/B medidos frente al base sin bucle en benchmarks de código, matemáticas y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con adaptador de bucle tipo Hyper-Connection de 4 flujos sobre las capas L12-L27 |
| Parametros totales | 35B (según el nombre del modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, según el nombre del modelo base) |
| Longitud de contexto | Hasta 32k tokens en los benchmarks publicados (el modelo base declara contexto mayor, no disponible aquí) |
| Tipos de cuantizacion | 4-bit MLX (pesos base congelados) más adaptador de bucle de 23,9 MB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (repo de 31,3 GB) |

## Arquitectura y entrenamiento
El modelo parte de los pesos congelados de Qwen4-35B-A3B cuantizados a 4 bits en MLX, sin deriva en los pesos base y sin parámetros LoRA activos. Sobre esa base se añade un adaptador de bucle de 23,9 MB con Hyper-Connection de 4 flujos (hc_count=4) aplicado al núcleo de razonamiento de 16 capas centrales (L12 a L27). El adaptador permite ejecutar ese bloque hasta T_max = 3 veces, pasando de 40 capas efectivas (T=1) a 56 (T=2) y 72 (T=3).

En el modo adaptativo (por defecto), en la capa 27 se calcula en float32 un síndrome de residuo unitario por pares entre los 4 flujos, s = 4 - (1/4)||sum u_a||_2^2, en el rango [0, 4], con exactamente una llamada a lm_head por token. Los tokens de sintaxis sencilla o de recuerdo de dominio salen con T=1 o T=2; los de razonamiento difícil escalan a T=3. En el modo de profundidad máxima (--no-loop-adaptive) se ejecutan las 3 pasadas completas, pero solo se compromete el estado KV y recurrente de la pasada 1 (commit_p1) y las pasadas 2 y 3 operan sobre vistas sombra de solo lectura sin asignación, reduciendo la caché de capas intermedias un 66,7% (40 capas de caché en lugar de 72) y manteniendo 34,12 GB de caché 1x.

No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si el adaptador de bucle se calibró con datos específicos; la model card solo indica que el adaptador está "calibrado".

## Capacidades
- Generación de texto y razonamiento de múltiples pasos, con profundidad efectiva escalable de 40 a 72 capas.
- Código competitivo y algorítmico (LiveCodeBench v6), con mejora notable en problemas difíciles (+15,0 pp en LCB-Hard con T=3).
- Matemáticas de olimpiada (AIME 2024) con modo de pensamiento largo, etiquetas think y ahorro de tokens en modo adaptativo.
- STEM de nivel doctorado (GPQA-Diamond) y razonamiento no-STEM (MMLU-Pro Non-STEM, Filosofía y Lógica Formal).
- Uso de herramientas y llamadas a función en agentes (BFCL v3, con planificación multi-herramienta en paralelo).
- Seguimiento de instrucciones estricto (IFEval, en variantes Prompt-Strict e Instruction-Strict).
- Modo adaptativo de cómputo en tiempo de inferencia con dos "marchas" en tiempo de ejecución (Auto y Max-Depth).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso
- Generación de código algorítmico en local sobre Apple Silicon: con el modo Max-Depth (T=3) se obtiene un 60,0% en problemas Hard de LiveCodeBench v6 frente al 45,0% del base, útil para asistencia offline en equipos con M3 Ultra sin GPU NVIDIA.
- Asistentes de razonamiento matemático con presupuesto de tokens ajustado: el modo Auto reduce un 12,1% los tokens think en LiveCodeBench y un 21,4% en AIME 2024 a 12k, lo que encaja en entornos con límite de contexto o coste por token.
- Agentes con uso de herramientas en paralelo: BFCL v3 con 90,0% en paralelo y 91,90% global en T=3 permite orquestar llamadas múltiples a APIs en pipelines de automatización.
- Atención al cliente y asistentes conversacionales de dominio: el modo adaptativo sale en T=1 para el 45,1% de los tokens (sintaxis y recuerdo de dominio), manteniendo 60-65 tok/s en M3 Ultra y reduciendo latencia en consultas sencillas.
- Razonamiento jurídico, filosófico o humanístico multi-restricción: MMLU-Pro Non-STEM sube +4,16 pp y Filosofía/Lógica Formal +20,00 pp con T=3, adecuado para análisis normativo con múltiples condiciones.
- Investigación STEM asistida: GPQA-Diamond al 81,31% permite usar el modelo como apoyo en revisión de literatura científica o generación de hipótesis con verificación posterior.
- Despliegue en estaciones de trabajo Mac sin conexión: los pesos 4-bit MLX y la caché 1x de 34,12 GB permiten servir el modelo en un solo equipo con memoria unificada alta, sin infraestructura GPU.

## Benchmarks y rendimiento

| Benchmark (max_tokens) | Base T=1 (40L) | Adaptive Auto | Max-Depth T=3 (72L) | Delta vs. base |
|---|---|---|---|---|
| LiveCodeBench v6, 32k sin límite | 73,33% (44/60), 9.891 tok think, 12 trunc, Hard 45,0% | 78,33% (47/60), 8.695 tok (-12,1%), 9 trunc, Easy 100%, Med 91,7% | 78,33% (47/60), 10.430 tok, 11 trunc, Hard 60,0% | +5,00 pp global; +15,00 pp Hard |
| LiveCodeBench v6, 8k | No disponible en el extracto | No disponible en el extracto | 68,33% | +6,66 pp |
| AIME 2024, 32k sin límite (avg@3) | 90,00% (81/90), 4.995 tok, 6 trunc, 94,05% no trunc | 91,11% (82/90), 97,62% CoT completado | No disponible en el extracto | +1,11 pp (Auto) |
| AIME 2024, 12k | No disponible en el extracto | No disponible en el extracto | 87,78% | +4,45 pp, -21,4% tokens think |
| AIME 2024, 8k | No disponible en el extracto | +7,78 pp | No disponible en el extracto | +7,78 pp (Auto) |
| GPQA-Diamond | No disponible en el extracto | 81,31% | No disponible en el extracto | No disponible |
| IFEval | No disponible en el extracto | 84,00% Prompt-Strict / 89,39% Instruction-Strict | No disponible en el extracto | No disponible |
| BFCL v3 | No disponible en el extracto | No disponible en el extracto | 91,90% global / 90,00% paralelo | No disponible |
| MMLU-Pro Non-STEM | No disponible en el extracto | No disponible en el extracto | 79,58%; Filosofía/Formal Logic 93,33% | +4,16 pp; +20,00 pp |

Latencia media por tarea frente al base: 1,12x en MLX y 1,70x en vLLM en modo Auto. Throughput declarado: 60-65 tok/s en Apple M3 Ultra con el modo Auto (T medio aproximado 1,80-1,92).

## Requisitos de hardware
- VRAM/memoria unificada: 34,12 GB de caché 1x en Apple Silicon (pesos 4-bit MLX más adaptador de 23,9 MB); el repo ocupa 31,3 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (la model card cita Apple M3 Ultra como referencia de rendimiento); para NVIDIA existe la variante hermana rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B con sidecar FP8/BF16 y plugins para vLLM y SGLang.
- GPU de consumo: no se indica compatibilidad con RTX 4090 u otras GPU NVIDIA de consumo para esta variante MLX; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: rapid-mlx (serve adaptive-looped-qwen4-35b-4bit), con flags --no-loop-adaptive (T=3) y --loop 1 (control base); también se puede acoplar el adaptador de 23,9 MB a una caché local existente de mlx-community/Qwen4-35B-A3B-4bit-text mediante --loop-adapter.
- Latencia y throughput: 60-65 tok/s en M3 Ultra en modo Auto; sobrecoste de latencia por tarea de 1,12x en MLX y 1,70x en vLLM frente al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX | 35B totales / ~3B activos (MoE) | 32k en benchmarks | LCB v6 78,33%, AIME 2024 91,11% (Auto), GPQA-D 81,31% | Apache 2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B (base, T=1) | 35B totales / ~3B activos (MoE) | No disponible | LCB v6 73,33%, AIME 2024 90,00% | Apache 2.0 | Hugging Face |
| Adaptive-Looped-Qwen4-35B-A3B (sidecar NVIDIA) | 35B totales / ~3B activos (MoE) | No disponible | Mismos benchmarks, orientado a vLLM/SGLang/Transformers | Apache 2.0 | Hugging Face |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa más relevante es frente al propio modelo base sin bucle: la variante adaptativa mejora entre +1,11 pp y +5,00 pp según benchmark y presupuesto de tokens, con menor número de truncamientos a 32k.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar del modelo base Qwen4-35B-A3B, hereda los sesgos de ese modelo, que no se detallan aquí.
- Riesgo de alucinación: no se han publicado métricas específicas de calibración o tasa de alucinación; el modo de razonamiento largo con etiquetas think no elimina el riesgo de respuestas plausibles pero incorrectas.
- Limitaciones de contexto: los benchmarks se han medido con topes de 32k, 12k, 8k y 6k; el truncamiento a 32k sigue produciéndose (9 truncamientos en modo Auto y 11 en T=3 sobre 60 tareas de LiveCodeBench v6).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia del modelo base Qwen4-35B-A3B.
- Caveats de producción: el modo Max-Depth incrementa la latencia (1,70x en vLLM) y el consumo de tokens think; el modo Auto depende de un umbral calibrado sobre el síndrome de residuo en L27, cuyo comportamiento fuera de los dominios evaluados no está documentado.
- Formato: los pesos son MLX 4-bit, no compatibles directamente con vLLM, llama.cpp o TGI en GPU NVIDIA; para esos entornos hay que usar la variante sidecar.
- Idiomas: no se especifican los idiomas soportados; no asumir cobertura multilingüe sin verificar con el modelo base.

## Enlaces
- Repositorio Hugging Face (4-bit MLX): https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX
- Variante NVIDIA (vLLM/SGLang/Transformers): https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Caché MLX base para acoplar el adaptador: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text

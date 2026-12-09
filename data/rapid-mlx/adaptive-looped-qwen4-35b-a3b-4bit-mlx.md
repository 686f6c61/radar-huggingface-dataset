# rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX

## Resumen

Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX es una adaptación del modelo Qwen4-35B-A3B de Alibaba (arquitectura MoE) desarrollada por rapid-mlx, que añade un mecanismo de profundidad latente adaptativa en tiempo de inferencia sobre los pesos base congelados en 4 bits. La innovación principal es un adaptador de bucle de 23,9 MB que permite repetir el núcleo de razonamiento (capas 12 a 27) hasta tres veces, escalando dinámicamente el cómputo según la dificultad del token generado, sin modificar los pesos originales.

El modelo está empaquetado específicamente para Apple Silicon mediante MLX, ocupando 34,12 GB de memoria unificada en una única caché, y está orientado a tareas de código algorítmico, ingeniería de software y STEM de nivel avanzado. Incluye dos modos de funcionamiento: un modo adaptativo por defecto que decide el número de pasadas por token (entre 1 y 3) y un modo de profundidad máxima que ejecuta siempre las tres pasadas.

Su relevancia radica en que consigue mejoras medibles en benchmarks de razonamiento (AIME 2024, LiveCodeBench v6, GPQA-Diamond) manteniendo el mismo consumo de memoria que el modelo base, lo que lo convierte en una opción atractiva para despliegue local en hardware de Apple con presupuesto de memoria ajustado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle latente adaptativo (looped transformer) sobre Qwen4-35B-A3B |
| Parámetros totales | 55.518.000.128 (55,5 mil millones) |
| Parámetros activos | no disponible (el modelo base es MoE con 35B-A3B, pero no se detalla el reparto exacto en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de los pesos congelados de Qwen4-35B-A3B en cuantización 4-bit MLX, sin deriva de pesos base ni parámetros LoRA activos. Sobre esa base se añade un adaptador de bucle de 23,9 MB que implementa un mecanismo de Hyper-Connection de 4 flujos (hc_count=4) sobre las capas 12 a 27 (16 capas centrales de razonamiento), con un número máximo de pasadas T_max = 3. El adaptador calcula un síndrome de residuo unitario por pares de flujos en la capa 27 en float32, lo que permite decidir por token si detenerse tras 1, 2 o 3 pasadas. Los tokens fáciles (sintaxis, recuperación de dominio) salen tras T=1 (40 capas efectivas), mientras que los tokens de razonamiento difícil escalan a T=3 (72 capas efectivas).

El entrenamiento del adaptador no se detalla en la información disponible (no se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO). La innovación técnica destacable es el uso de "shadow views" de solo lectura para las pasadas 2 y 3, que evitan duplicar la caché KV del núcleo central: solo se compromete el estado de la pasada 1 (commit_p1), reduciendo la memoria de caché de capas intermedias en un 66,7% (40 capas de caché en lugar de 72). El modelo base emplea GatedDeltaNet y QSA (atención con estado cuántico, presumiblemente), según se deduce de las referencias a estados recurrentes y caché KV.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con profundidad de cómputo adaptativa por token.
- Razonamiento matemático de nivel olimpiada (AIME 2024) y científico de nivel doctorado (GPQA-Diamond).
- Generación de código y síntesis de algoritmos competitivos (LiveCodeBench v6, HumanEval+).
- Ingeniería de software con múltiples bibliotecas (BigCodeBench-Hard).
- Modo de razonamiento explícito con etiquetas think, con reducción del 21,4% en tokens de pensamiento en el modo de profundidad máxima.
- Dos modos de inferencia seleccionables: adaptativo (por defecto) y profundidad máxima (T=3).
- Capacidad de control del número de pasadas mediante flags de CLI (--no-loop-adaptive, --loop 1).
- Soporte de tool calling y function calling: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Capacidades de visión o audio: no disponible en la información.

## Casos de uso

- Síntesis de algoritmos competitivos: el modo de profundidad máxima alcanza un 68,33% en LiveCodeBench v6, 6,66 puntos porcentuales por encima del base, lo que lo hace adecuado para generar soluciones a problemas algorítmicos complejos en entornos de evaluación automática.
- Razonamiento matemático de alto nivel: con un 87,78% en AIME 2024 en modo de profundidad máxima, puede emplearse en tutores automáticos o sistemas de resolución de problemas de olimpiada, con la ventaja de reducir un 21,4% los tokens de pensamiento.
- Asistencia en investigación STEM: el 81,31% en GPQA-Diamond en modo adaptativo permite usar el modelo como asistente para preguntas de física, química y biología de nivel doctorado, con menor latencia que el modo de profundidad máxima.
- Agentes de código en local para desarrolladores: el modo adaptativo sostenido a 60-65 tok/s en M3 Ultra permite integrar el modelo en flujos de trabajo diarios de programación sobre Apple Silicon, sin necesidad de GPU dedicada.
- Generación de código en producción con verificación estricta: el 89,02% en HumanEval+ (164 suites de test estrictas) lo hace viable para pipelines de generación de código con tests automatizados, aunque con cautela en tareas de múltiples bibliotecas (BigCodeBench-Hard cae al 22-24%).
- Despliegue en estaciones de trabajo Apple con memoria unificada limitada: al ocupar 34,12 GB en una única caché, cabe en equipos con 64 GB o más de memoria unificada, permitiendo servir el modelo localmente sin infraestructura de GPU.
- Evaluación comparativa de técnicas de test-time compute: el adaptador de 23,9 MB puede acoplarse a una caché local existente de Qwen4-35B-A3B-4bit-text, lo que facilita experimentos A/B sobre el mismo modelo base.

## Benchmarks y rendimiento

| Benchmark | Dominio | Base Qwen4-35B-A3B (T=1, 40L) | Adaptive Gear (T∈{1,2,3}) | Max-Depth Gear (T=3, 72L) |
|---|---|---|---|---|
| AIME 2024 (avg@3, 12k cap) | Matemáticas olimpiada | 83,33% (4.795 tok think) | 85,56% (T̄=2,05; 4.437 tok) | 87,78% (3.769 tok, -21,4%) |
| AIME 2024 (avg@3, 8k cap) | Matemáticas presupuesto ajustado | 73,33% | 81,11% | 77,78% |
| LiveCodeBench v6 (dev60, 8k cap) | Algoritmos competitivos | 61,67% (37/60) | 63,33% (38/60; T̄=2,19) | 68,33% (41/60) |
| GPQA-Diamond (198 items, 8k cap) | Física/química/biología PhD | 80,30% (159/198; 1.161 tok) | 81,31% (161/198; 1.042 tok, -10,2%) | 76,77% (152/198) |
| HumanEval+ (164 suites) | Generación de código | 88,41% (145/164) | 89,02% (146/164) | 89,02% (146/164) |
| MATH-500 (dev100) | Razonamiento matemático | 74,00% (851 tok) | 74,00% (660 tok, -22,4%) | 74,00% (-22,4% tok) |
| BigCodeBench-Hard (148 tareas) | SWE multi-biblioteca | 24,32% (36/148; 2.480 tok) | 22,30% (33/148; 2.477 tok) | 22,97% (34/148; 2.335 tok, -5,8%) |

Rendimiento en Apple M3 Ultra (256 GB memoria unificada, 4-bit MLX, greedy temp=0):

| Configuración | Capas de caché | Decode corto (94→128 tok) | Prefill 2048 ctx (TTFT) | Decode 2048 ctx | Memoria Metal pico 2048 ctx |
|---|---|---|---|---|---|
| Base T=1 (40L) | 40 (1x) | 82,43 tok/s | 1,053 s | 69,82 tok/s | 34,13 GB |
| Multi-Pass T=3 naïve (3x caché) | 72 (3x) | 47,45 tok/s | 1,871 s | 41,90 tok/s | 35,00 GB |
| Adaptive Gear (1x caché) | 40 (1x) | no disponible en el extracto | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 34,12 GB para los pesos 4-bit MLX más la caché unificada (1x). El adaptador de bucle añade 23,9 MB.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 48-64 GB. El benchmark se realizó en un Apple M3 Ultra con 256 GB.
- Cabe en GPU de consumo: no en GPUs NVIDIA de consumo típicas (24 GB o menos). Requiere Apple Silicon de gama alta (M3 Ultra, M2 Ultra, o M4 Max con 64 GB o más).
- Opciones de despliegue: rapid-mlx (librería propietaria del autor) para Apple Silicon; para NVIDIA se ofrece el repositorio hermano rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B con plugins para vLLM, SGLang y Transformers.
- Latencia y throughput: en M3 Ultra, modo adaptativo a 60-65 tok/s sostenidos; base T=1 a 82,43 tok/s en decode corto y 69,82 tok/s en decode 2048 ctx; multi-pass naïve T=3 a 47,45 tok/s (decode corto) y 41,90 tok/s (2048 ctx). El modo adaptativo no presenta cifras completas en el extracto disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX (este) | 55,5B totales (MoE) | no disponible | Apache 2.0 | Hugging Face, MLX | Añade bucle adaptativo sobre Qwen4-35B-A3B |
| Qwen4-35B-A3B (base) | 35B-A3B (MoE) | no disponible | Apache 2.0 | Hugging Face | Modelo base sin bucle; referencia de benchmarks |
| mlx-community/Qwen4-35B-A3B-4bit-text | no disponible | no disponible | no disponible | Hugging Face, MLX | Cuantización 4-bit del base para MLX |

No se dispone de datos de benchmarks de modelos comparables de otros autores (por ejemplo, variantes de Qwen4 con técnicas de test-time compute) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está empaquetado exclusivamente para MLX y Apple Silicon; no es directamente utilizable en GPUs NVIDIA sin recurrir al repositorio hermano con plugins de vLLM/SGLang.
- El adaptador de bucle se ha calibrado sobre el modelo base Qwen4-35B-A3B; su comportamiento con otras variantes o cuantizaciones no está documentado.
- En BigCodeBench-Hard el modelo pierde entre 1,35 y 2,02 puntos porcentuales respecto al base, lo que indica que en tareas de ingeniería de software con múltiples bibliotecas el bucle puede degradar ligeramente el rendimiento.
- En GPQA-Diamond el modo de profundidad máxima rinde peor que el base (76,77% frente a 80,30%), por lo que el modo adaptativo es preferible para tareas científicas.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones adicionales de licencia más allá de Apache 2.0.
- El número de descargas y likes es cero en el momento de la consulta, lo que sugiere un modelo recién publicado y sin validación comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta términos adicionales sobre el adaptador de bucle.
- El rendimiento medido corresponde a un Apple M3 Ultra con 256 GB; en equipos con menos memoria unificada el rendimiento y la viabilidad pueden variar.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX
- Repositorio hermano para NVIDIA (vLLM/SGLang/Transformers): https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización 4-bit MLX del base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text

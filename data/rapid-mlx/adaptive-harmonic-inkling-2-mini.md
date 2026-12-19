# rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini

## Resumen

Adaptive-Harmonic-Inkling-2-Mini es un adaptador ligero (sidecar de 4,04 MB) publicado por rapid-mlx sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE de 26,4B parametros totales y 5,4B activos con 24 capas fisicas y un nucleo central (L6..L17) que se itera T=3 veces, dando 48 visitas efectivas de capa. El adaptador introduce un puente SwiGLU de 2.068.994 parametros en L17→L18 que permite escalar en tiempo de inferencia la profundidad efectiva de 48 a 84 capas (T=6) sin modificar los pesos base (0,0 de deriva, sin LoRA).

El objetivo es mejorar el rendimiento en razonamiento algoritmico, matematicas, codigo, STEM y uso de herramientas de agente sin aumentar el consumo de memoria, reutilizando los pesos existentes del modelo base. Es relevante porque demuestra que el escalado adaptativo de computo en tiempo de test (test-time compute) puede aplicarse a un modelo de 5,4B activos para competir con modelos abiertos de 12x-21x mas parametros en benchmarks como AIME, LiveCodeBench o BFCL.

La licencia es Apache 2.0 y se distribuye con plugins out-of-tree para SGLang, vLLM y Transformers, ademas de una variante cuantizada a 4 bits en MLX para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo iterado (looped transformer), 24 capas fisicas, capas 48 efectivas (T=3) u 84 efectivas (T=6) |
| Parametros totales | 26,4B (modelo base) + 2.068.994 del adaptador (4,04 MB) |
| Parametros activos | 5,4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (variante turnkey); no disponible el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador sidecar de 4,04 MB sobre pesos base de thinkingmachines/Inkling-2-Mini; variante 4-bit MLX |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE con atencion con reinicio (AttnRes) cada 6 capas y un filtro temporal de convolucion corta causal de 4 taps (ShortConvolution) en cada bloque de ventana deslizante. Su nucleo central L6..L17 se itera T=3 veces de forma nativa, lo que produce un ciclo limite de fase bloqueada de periodo 3 (T ≡ 0 mod 3).

El adaptador de rapid-mlx no entrena los pesos base: inserta un puente SwiGLU de 2.068.994 parametros entre L17 y L18, con una divergencia KL de validacion de 0,002388 nats, que habilita modos de ejecucion en tiempo de test: phase_latch (latcheo monotono a Orbit-2 T=6 cuando la divergencia EMA del residual de frontera de periodo 3 supera tau3 = 1,457849), cascada armonica en dos etapas sin etiquetas, modo adaptive (T por token en {3,6}) y fixed_t6 (84 capas en cada token). El adaptador conserva salidas bit-exactas de Orbit-1 cuando no se activa el escalado.

## Capacidades

- Generacion de texto con razonamiento extendido y modo de pensamiento (etiquetas think).
- Razonamiento matematico de competicion (AIME 2024/2025).
- Generacion de codigo algoritmico (LiveCodeBench v6, HumanEval+).
- Razonamiento STEM y cientifico de frontera.
- Soporte de tool calling y function calling (evaluado en BFCL v3).
- Uso en agentes con razonamiento multi-paso.
- Escalado adaptativo de computo en tiempo de test: profundidad efectiva de 48 a 84 capas segun la dificultad del token.
- Cascada armonica en dos etapas con escalado solo en prompts que no convergen en la primera pasada.

## Casos de uso

- Razonamiento matematico de competicion: el modo fixed_t6 o la cascada armonica elevan AIME 2024 de 76,7% a 90,0%, adecuado para tutoria o generacion de soluciones paso a paso en problemas de olimpiada.
- Generacion de codigo algoritmico en produccion: con 66,9% en LiveCodeBench v6 en cascada, puede integrarse en pipelines que resuelven problemas de programacion competitiva o generan funciones con verificacion posterior.
- Agentes con tool calling: el modo adaptive mejora BFCL v3 en +1,43 pp en una sola pasada, util para asistentes que encadenan llamadas a funciones y APIs.
- Servicio local en Apple Silicon: la variante 4-bit MLX permite servir el modelo en 15,7 GB de memoria unificada a 74,2 tok/s, adecuado para entornos de desarrollo sin GPU NVIDIA.
- Evaluacion de tecnicas de test-time compute: el adaptador sirve como banco de pruebas para investigar latcheo de fase, cascadas sin etiquetas y escalado adaptativo de profundidad.
- Despliegue en vLLM o SGLang: los plugins out-of-tree permiten servir el modelo con los pesos base existentes sin re-descarga, util para equipos que ya tienen Inkling-2-Mini en produccion.
- Razonamiento STEM de frontera: el escalado a 84 capas mejora tareas de razonamiento cientifico donde el modelo base se queda corto en profundidad.

## Benchmarks y rendimiento

| Benchmark (N = 1.675 total) | Inkling-2-Mini stock 48L | Single-Pass (phase_latch / Auto / T=6) | Cascada armonica 48→84L | DeepSeek-V4.1-Flash (552B/16B) | GLM-5.3-Flash (320B/18B) |
|---|---|---|---|---|---|
| Huella (activos · memoria) | 5,4B · 15,7 GB | 5,4B · 15,7 GB | 5,4B · 15,7 GB | 16B · 280 GB+ | 18B · 165 GB+ |
| AIME 2024 (N=30) | 76,7% (23/30) | 83,3% (+6,7 pp) | 90,0% (27/30, +13,3 pp) | 59,4% (Std) | 89,0% (Max) |
| AIME 2025 (N=30) | 76,7% (23/30) | 83,3% (+6,7 pp) | 86,7% (26/30, +10,0 pp) | no disponible | no disponible |
| AIME 24+25 agrupado (N=60) | 76,7% (46/60) | 83,3% (50/60) | 88,3% (53/60, +11,7 pp, p=0,0156) | no disponible | no disponible |
| LiveCodeBench v6 (N=175) | 61,1% (53,7% @8k) | 58,9% (phase_latch) | 66,9% (117/175, +5,7 pp, p=0,002) | 49,2% (Std) | no disponible |

En el conjunto de 11 benchmarks (N=1.675), la cascada armonica sin etiquetas logra +42 victorias frente a 0 regresiones (McNemar bilateral exacto, p = 4,55 × 10^-13) y gana 5 de 8 comparaciones directas frente a modelos abiertos 12x-21x mas grandes. En MMLU-Pro Non-STEM, el rescate por sobre-iteracion supone +5,42 pp frente a forzar T=6 (p=0,0072). En HumanEval+ el modo fixed_t6 alcanza 90,9% en una sola pasada. La cascada en dos etapas solo escala el 12,3% de los prompts que no convergen en la primera pasada.

## Requisitos de hardware

- VRAM estimada: 15,7 GB en el modelo base de 5,4B activos; la variante 4-bit MLX requiere 15,7 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: NVIDIA con soporte para SGLang, vLLM o Transformers (A100, H100, RTX 4090 no confirmadas en la informacion disponible).
- Cabe en GPU de consumo: la variante 4-bit MLX esta pensada para Apple Silicon; no se confirma compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: SGLang, vLLM, Transformers (plugins out-of-tree) y rapid-mlx para MLX en Apple Silicon.
- Latencia y throughput: 74,2 tok/s en Apple Silicon con la variante 4-bit MLX; no disponible para GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Memoria | AIME 2024 | LiveCodeBench v6 | Licencia |
|---|---|---|---|---|---|
| Adaptive-Harmonic-Inkling-2-Mini | 26,4B / 5,4B | 15,7 GB | 90,0% (cascada) | 66,9% (cascada) | Apache 2.0 |
| Inkling-2-Mini (stock) | 26,4B / 5,4B | 15,7 GB | 76,7% | 61,1% | no disponible |
| DeepSeek-V4.1-Flash | 552B / 16B | 280 GB+ | 59,4% (Std) | 49,2% (Std) | no disponible |
| GLM-5.3-Flash | 320B / 18B | 165 GB+ | 89,0% (Max) | no disponible | no disponible |

El adaptador iguala o supera en AIME 2024 y LiveCodeBench v6 a modelos con 12x-21x mas parametros activos y un orden de magnitud mas de memoria, manteniendo una huella de 15,7 GB.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y fue creado en diciembre de 2026; es un adaptador experimental sin validacion independiente conocida.
- El adaptador depende completamente de los pesos base de thinkingmachines/Inkling-2-Mini; no es un modelo autonomo.
- Los benchmarks se han evaluado con temperatura 0 y plantilla de chat oficial de Inkling-2; el rendimiento puede variar con otras configuraciones.
- La cascada armonica requiere dos pasadas en el 12,3% de los prompts, lo que aumenta la latencia en esos casos.
- No hay datos disponibles sobre sesgos, idiomas soportados ni longitud de contexto.
- El modo phase_latch depende de umbrales calibrados (tau3 = 1,457849, alpha = 0,08) que pueden no generalizar a dominios distintos de los evaluados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no especificadas en la informacion disponible.
- El riesgo de alucinacion no esta cuantificado en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini
- Variante 4-bit MLX: https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini-4bit-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini

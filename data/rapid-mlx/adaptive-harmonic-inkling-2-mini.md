# rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini

## Resumen

Adaptive-Harmonic-Inkling-2-Mini es un adaptador de inferencia publicado por rapid-mlx sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE de 26,4B parámetros totales y 5,4B activos. No se trata de un modelo entrenado desde cero ni de un fine-tuning con pesos nuevos: el repositorio contiene un sidecar de 4,04 MB (2.068.994 parámetros) que actúa como puente SwiGLU entre las capas L17 y L18 del modelo base, junto con plugins para SGLang, vLLM y Transformers. El objetivo es escalar el cómputo en tiempo de test sin modificar los pesos originales (deriva de pesos 0.0, cero parámetros LoRA).

La propuesta técnica se apoya en la estructura del Inkling-2-Mini: 24 capas físicas con un núcleo central (L6..L17) que se repite T=3 veces, dando 48 visitas efectivas de capa. El adaptador introduce modos de ejecución que elevan ese bucle hasta T=6 (84 capas efectivas) de forma selectiva, activándolo solo cuando la convergencia del razonamiento se estanca. Se ofrecen así tres modos: phase_latch (monotónico, por defecto en una pasada), cascada armónica en dos etapas sin etiquetas y modos adaptive / fixed_t6.

Es relevante ahora porque propone una vía de mejorar el razonamiento algorítmico y matemático en inferencia sin reentrenar ni duplicar pesos, manteniendo la huella de memoria del modelo base (15,7 GB en 4 bits). El autor reporta ganancias emparejadas sobre 1.675 ítems de 11 suites, con +42 victorias y 0 regresiones (McNemar p = 4,55e-13). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo central en bucle (looped transformer); adaptador SwiGLU Manifold Bridge entre L17 y L18 |
| Parametros totales | 26,4B (modelo base); 2.068.994 en el sidecar adaptador |
| Parametros activos | 5,4B (MoE del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (variante turnkey para Apple Silicon); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo base); sidecar de 4,04 MB; plugins out-of-tree para SGLang, vLLM y Transformers; variante MLX 4-bit |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE de 26,4B parámetros totales con 5,4B activos y 24 capas físicas. Su núcleo central (L6..L17) se ejecuta en bucle T=3 veces, lo que equivale a 48 visitas efectivas de capa. Cada 6 capas reinicia AttnRes y cada bloque de ventana deslizante incorpora un filtro temporal ShortConvolution causal de 4 taps. Según el autor, esa combinación genera un ciclo límite con bloqueo de fase de periodo 3 (T ≡ 0 mod 3).

El adaptador no reentrena el modelo base: inserta un puente SwiGLU de 2.068.994 parámetros con KL de validación de 0,002388 nats y deriva de pesos 0.0. Sobre esa base se definen los modos de cómputo en test. En phase_latch se ejecuta Orbit-1 puro (T=3, 48 capas) durante el prefill, los primeros 768 tokens dentro de las etiquetas think y todos los tokens de respuesta final, XML y tool-call; se monitoriza el residuo de convergencia de frontera de periodo 3 (s₃ = ||h⁽³⁾ − h⁽²⁾||₂ / (||h⁽²⁾||₂ + 1e-6)) y, cuando la divergencia EMA supera τ₃ = 1,457849 (α = 0,08) tras el warmup o el bloque de pensamiento supera 2.048 tokens, se enclava de forma monotónica en Orbit-2 (T=6, 84 capas) durante el resto del bloque. La cascada armónica de dos etapas ejecuta primero Orbit-1 completo y escala a Orbit-2 solo las peticiones que terminan por longitud (finish_reason == "length"). El modo adaptive usa τ₃_fast = 1,522414 con continuación de caché de punto fijo causal de 1 paso; fixed_t6 aplica las 84 capas a todos los tokens.

## Capacidades

- Generación de texto y razonamiento de varios pasos con cómputo adaptativo en tiempo de test.
- Razonamiento matemático de competición (AIME 2024 y 2025) y problemas STEM de nivel avanzado.
- Generación de código algorítmico y tareas de ingeniería de software (LiveCodeBench, HumanEval+).
- Tool calling y function calling, con soporte de tokens XML específicos (200004, 200024, 200049, 200057, 200006, 200010).
- Uso como agente con razonamiento multi-paso y llamadas a herramientas (evaluado en BFCL v3).
- Modo de pensamiento explícito mediante etiquetas think, con presupuesto de tokens configurable (warmup de 768 tokens, umbral de 2.048).
- Tres modos de ejecución seleccionables: phase_latch, cascada armónica de dos etapas y adaptive / fixed_t6.
- Compatibilidad con SGLang, vLLM y Transformers; variante MLX 4-bit para Apple Silicon.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Razonamiento matemático en producción: el modo fixed_t6 aplica 84 capas efectivas a cada token y alcanza el 90,0% en AIME 2024 según el autor, útil para sistemas de resolución de problemas con verificación posterior.
- Generación de código algorítmico: con 66,9% en LiveCodeBench v6 en cascada armónica, encaja en pipelines de generación de funciones y parches donde la latencia adicional del modo T=6 es aceptable.
- Agentes con tool calling: el soporte de tokens XML y la mejora reportada de +1,43 pp en BFCL v3 en modo adaptive permiten integrarlo en orquestadores de agentes que alternan razonamiento y llamadas a herramientas.
- Servicio de chat con razonamiento adaptativo: phase_latch mantiene el 100% de Orbit-1 en respuestas directas y solo escala cuando el bloque de pensamiento se estanca, lo que reduce coste en consultas sencillas.
- Despliegue en Apple Silicon: la variante 4-bit MLX sirve en 15,7 GB de memoria unificada a 74,2 tok/s, adecuada para prototipado local en portátiles y estaciones Mac.
- Evaluación e investigación de cómputo adaptativo: los plugins out-of-tree y los modos conmutables permiten experimentar con escalado de profundidad en tiempo de test sin reentrenar.
- Procesamiento por lotes tolerante a latencia: la cascada de dos etapas ejecuta primero el modo rápido y solo reintenta las peticiones truncadas, lo que abarata el coste medio en colas de evaluación.

## Benchmarks y rendimiento

Datos reportados por el autor, emparejados por uid sobre las mismas prompts (temperatura 0, plantilla de chat oficial de Inkling-2). N = 1.675 ítems en 11 suites; cascada armónica con +42 victorias y 0 regresiones (McNemar bilateral exacto p = 4,55e-13).

| Benchmark | Inkling-2-Mini (48L) | Single-Pass (phase_latch / T=6) | Cascada armónica (48→84L) | DeepSeek-V4.1-Flash (552B/16B) | GLM-5.3-Flash (320B/18B) |
|---|---|---|---|---|---|
| Huella (activos · memoria) | 5,4B · 15,7 GB | 5,4B · 15,7 GB | 5,4B · 15,7 GB | 16B · 280 GB+ | 18B · 165 GB+ |
| AIME 2024 (N=30) | 76,7% | 83,3% | 90,0% | 59,4% | 89,0% |
| AIME 2025 (N=30) | 76,7% | 83,3% | 86,7% | no disponible | no disponible |
| AIME 24+25 agrupado (N=60) | 76,7% | 83,3% | 88,3% (p=0,0156) | no disponible | no disponible |
| LiveCodeBench v6 (N=175) | 61,1% (53,7% @8k) | 58,9% | 66,9% (p=0,002) | 49,2% | 80,5% |
| GPQA | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible |

El autor indica además +5,42 pp de rescate por sobre-iteración frente a T=6 forzado en MMLU-Pro Non-STEM (p = 0,0072) y 90,9% en HumanEval+ en modo fixed_t6. El resto de filas de la tabla original no están incluidas en el extracto disponible.

## Requisitos de hardware

- Inferencia en precisión completa del modelo base: no disponible el dato exacto; el autor cita 15,7 GB como huella de referencia en la comparativa.
- Variante 4-bit MLX: 15,7 GB de memoria unificada en Apple Silicon, 74,2 tok/s.
- GPU recomendadas: no especificadas por el autor; el soporte declarado es SGLang, vLLM y Transformers sobre NVIDIA GPU.
- Cabe en GPU de consumo: la variante MLX 4-bit está pensada para Apple Silicon; no se confirma compatibilidad con GPUs de consumo NVIDIA en la información disponible.
- Despliegue: SGLang, vLLM, Transformers y rapid-mlx (MLX 4-bit). El sidecar reutiliza los pesos existentes de thinkingmachines/Inkling-2-Mini sin re-descarga.
- Latencia y throughput: 74,2 tok/s en la variante MLX 4-bit; sin datos de throughput para el resto de backends.

## Comparativa con modelos similares

| Modelo | Parámetros (total / activos) | Memoria | Contexto | AIME 2024 | LiveCodeBench v6 | Licencia |
|---|---|---|---|---|---|---|
| Adaptive-Harmonic-Inkling-2-Mini (cascada) | 26,4B / 5,4B | 15,7 GB | no disponible | 90,0% | 66,9% | Apache 2.0 |
| Inkling-2-Mini (base, 48L) | 26,4B / 5,4B | 15,7 GB | no disponible | 76,7% | 61,1% | Apache 2.0 (según repo) |
| DeepSeek-V4.1-Flash | 552B / 16B | 280 GB+ | no disponible | 59,4% | 49,2% | no disponible |
| GLM-5.3-Flash | 320B / 18B | 165 GB+ | no disponible | 89,0% | 80,5% | no disponible |

## Limitaciones y advertencias

- Los benchmarks proceden del propio autor y de su evaluación emparejada; no hay verificación independiente en la información disponible.
- El tamaño muestral de AIME es muy reducido (N=30 por año, N=60 agrupado), lo que limita la significación práctica de las diferencias.
- El adaptador depende del comportamiento interno exacto del modelo base (reinicio de AttnRes cada 6 capas, filtro ShortConvolution de 4 taps); cambios en los pesos base invalidarían los umbrales calibrados (τ₃ = 1,457849, τ₃_fast = 1,522414).
- El modo fixed_t6 aplica 84 capas a todos los tokens y multiplica el coste computacional por token; no es adecuado para cargas de baja latencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB (el sidecar pesa 4,04 MB); conviene validar la integridad de los artefactos antes de usarlos en producción.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe fuera del inglés sin evaluación propia.
- Longitud de contexto no disponible; el presupuesto de pensamiento se limita a 2.048 tokens antes de forzar el enclave en Orbit-2.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información proporcionada.
- Licencia Apache 2.0 declarada, pero la cadena de modelos base y la procedencia de los pesos conviene verificarlas antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini
- Variante MLX 4-bit: https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini-4bit-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini

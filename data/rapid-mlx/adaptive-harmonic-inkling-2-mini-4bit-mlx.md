# rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini-4bit-MLX

## Resumen

Adaptive-Harmonic-Inkling-2-Mini-4bit-MLX es una adaptación del modelo base Inkling-2-Mini (desarrollado por Thinking Machines), publicada por el usuario rapid-mlx. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) con 26,4 mil millones de parámetros totales y 5,4 mil millones activos, cuantizado a 4 bits en formato MLX para su ejecución en Apple Silicon. La modificación principal consiste en un adaptador de 4,04 MB (2.068.994 parámetros) que se inserta entre las capas L17 y L18 del modelo base, permitiendo escalar dinámicamente la profundidad efectiva en tiempo de inferencia.

El modelo base emplea una arquitectura de transformer con bucles (looped transformer): 24 capas físicas donde el núcleo central (L6-L17) se ejecuta tres veces, dando lugar a 48 visitas de capa efectivas. El adaptador armónico permite, bajo ciertas condiciones, extender ese bucle a seis iteraciones (84 visitas de capa) durante la fase de razonamiento, sin modificar los pesos originales (deriva de pesos base de 0,0). Esta técnica de escalado de profundidad latente en tiempo de prueba (test-time latent depth scaling) busca mejorar el rendimiento en tareas de código algorítmico, matemáticas, STEM y uso de herramientas, manteniendo la huella de memoria en 15,7 GB.

La relevancia actual del modelo radica en su enfoque de "computación adaptativa": en lugar de aumentar el tamaño del modelo, incrementa selectivamente el cómputo en la fase de pensamiento cuando detecta estancamiento, preservando la velocidad en generación normal. Está publicado bajo licencia Apache 2.0 y orientado a despliegue en Apple Silicon mediante la librería rapid-mlx, con una variante para GPU NVIDIA (SGLang, vLLM, Transformers) disponible como sidecar BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped transformer), núcleo central L6-L17 iterado T=3 (48 visitas de capa), extensible a T=6 (84 visitas) mediante adaptador armónico |
| Parametros totales | 6.896.142.848 (6,9B según safetensors); la model card declara 26,4B totales para el modelo base |
| Parametros activos | 5,4B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el adaptador armónico es BF16 (4,04 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit) + adaptador armónico BF16 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE con 24 capas físicas, donde el núcleo central (capas L6 a L17) se ejecuta de forma iterada tres veces, resultando en 48 visitas de capa efectivas. Los pesos base están congelados en cuantización 4-bit MLX. Sobre esta base, rapid-mlx introduce un "SwiGLU Manifold Bridge" de tipo 0-LoRA de 2.068.994 parámetros (4,04 MB) situado en la transición L17 → L18, calibrado con una divergencia KL de 0,002388 nats. Este adaptador permite activar una segunda órbita armónica (T=6, 84 visitas de capa) sin alterar los pesos originales.

La innovación principal es el mecanismo de "Thinking-Phase Monotonic Stall-Latch": durante la fase de pensamiento (tokens dentro de las etiquetas think), el modelo evalúa un residuo de convergencia de frontera de período 3 en float32. Cuando la divergencia EMA supera un umbral τ₃ = 1,457849 (con α = 0,08) tras el warmup, o cuando el pensamiento excede 2.048 pasos, el modelo se bloquea monotónicamente en la órbita T=6 para el resto del razonamiento. Esto elimina el jitter de fase del ShortConvolution de 4 taps y utiliza una continuación causal de doble caché sin coste FLOP adicional. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Razonamiento matemático avanzado (AIME 2024/2025) y resolución de problemas STEM.
- Generación de código algorítmico y software engineering (LiveCodeBench, HumanEval+).
- Soporte de tool calling y function calling (BFCL v3, Live AST Tools).
- Uso de agentes con razonamiento multi-paso y llamadas a herramientas en formato XML.
- Escalado adaptativo de cómputo en tiempo de prueba: tres modos de funcionamiento (phase_latch por defecto, adaptive_fast y fixed_t6).
- Cascada armónica sin etiquetas: emite la órbita 1 (T=3) en generaciones que terminan normalmente y escala a órbita 2 (T=6) solo en prompts que se estancan.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático de competición: el modelo puede resolver problemas de tipo AIME con un 90,0% de acierto en modo cascada armónica, adecuado para sistemas de tutoría avanzada o verificación de soluciones matemáticas donde se requiere precisión y se tolera mayor latencia en la fase de pensamiento.
- Generación de código algorítmico en producción: con un 66,9% en LiveCodeBench v6 y 92,1% en HumanEval+ estricto, puede integrarse en pipelines de CI/CD para generación de tests, parches o funciones algorítmicas, aprovechando el tool calling para interactuar con repositorios y linters.
- Agentes autónomos con uso de herramientas: el soporte de BFCL v3 (90,0% en Live AST Tools) y el formato XML de llamadas a herramientas permiten construir agentes que consulten APIs, ejecuten código y encadenen pasos multi-etapa con contexto de razonamiento extendido.
- Asistencia en investigación STEM: el modelo alcanza 79,3% en GPQA-Diamond, lo que lo hace útil para responder preguntas de nivel doctorado en física, química y biología, con la ventaja de ejecutarse localmente en Apple Silicon sin enviar datos sensibles a la nube.
- Despliegue local en estaciones de trabajo Apple Silicon: con 15,7 GB de memoria unificada y 74,2 tok/s en M3 Ultra, es adecuado para entornos de desarrollo donde se requiere privacidad, baja latencia y ausencia de dependencia de servicios externos.
- Prototipado rápido de aplicaciones de razonamiento: gracias a los tres modos de cómputo (stock 48L, adaptive_fast y fixed_t6), los desarrolladores pueden ajustar el equilibrio entre velocidad y profundidad de razonamiento según la tarea, sin reentrenar ni cambiar de modelo.
- Evaluación comparativa de técnicas de test-time compute: el modelo sirve como banco de pruebas para investigar escalado de profundidad latente, ya que expone métricas de convergencia y modos conmutables mediante variables de entorno.

## Benchmarks y rendimiento

Resultados publicados en la model card (N = 1.675 ítems emparejados en 11 suites). Se comparan el modelo base stock (48L), la variante de un solo pase (phase_latch / Auto / T=6) y la cascada armónica (48→84L) frente a DeepSeek-V4.1-Flash y GLM-5.3-Flash.

| Benchmark | Inkling-2-Mini stock (48L) | Ours single-pass (T=6) | Ours cascada (48→84L) | DeepSeek-V4.1-Flash | GLM-5.3-Flash |
|---|---|---|---|---|---|
| AIME 2024 (N=30) | 76,7% | 83,3% | 90,0% | 59,4% | 89,0% |
| AIME 2025 (N=30) | 76,7% | 83,3% | 86,7% | — | — |
| AIME 24+25 agrupado (N=60) | 76,7% | 83,3% | 88,3% | — | — |
| LiveCodeBench v6 (N=175) | 61,1% | 58,9% | 66,9% | 49,2% | 80,5% |
| GPQA-Diamond (N=198) | 76,3% | 76,8% | 79,3% | 90,9% | 86,4% |
| HumanEval+ estricto (N=164) | 89,0% | 90,9% | 92,1% | 79,4% | 92,0% |
| MMLU-Pro Non-STEM (N=240) | 75,0% | 75,4% | 76,3% | 86,2% | 86,1% |
| MMLU-Pro Formal Logic (N=30) | 73,3% | 73,3% | 76,7% | 86,2% | 86,1% |
| BFCL v3 Live AST Tools (N=210) | 88,6% | 90,0% | 90,0% | — | — |

La cascada armónica logra +42 victorias frente a 0 regresiones (McNemar exacto bilateral p = 4,55 × 10⁻¹³) y gana 5 de 8 filas comparativas frente a modelos 12×–21× más grandes.

## Requisitos de hardware

- VRAM/memoria unificada: 15,7 GB para la versión 4-bit MLX completa (pesos + adaptador armónico de 4,04 MB).
- GPU recomendadas: Apple Silicon (M-series) con al menos 16 GB de memoria unificada; el rendimiento reportado es de 74,2 tok/s en M3 Ultra para la órbita 1 (T=3) y 50,7–54,2 tok/s para los modos adaptive_fast y fixed_t6.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 16 GB o más de memoria unificada. Para GPU NVIDIA se ofrece una variante sidecar BF16 de 4,04 MB compatible con SGLang, vLLM y Transformers.
- Opciones de despliegue: librería rapid-mlx (nativa para Apple Silicon, sin flags de CLI por defecto); para NVIDIA, plugins out-of-tree de SGLang, vLLM y Transformers. No se menciona soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 74,2 tok/s en M3 Ultra (órbita 1, T=3); 50,7–54,2 tok/s en modos adaptive_fast y fixed_t6. No se dispone de datos de latencia para GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activos) | Memoria | Licencia | Contexto | AIME 2024 | LiveCodeBench v6 | GPQA-Diamond |
|---|---|---|---|---|---|---|---|
| Adaptive-Harmonic-Inkling-2-Mini (cascada) | 26,4B / 5,4B | 15,7 GB | Apache 2.0 | no disponible | 90,0% | 66,9% | 79,3% |
| DeepSeek-V4.1-Flash | 552B / 16B | 280 GB+ | no disponible | no disponible | 59,4% | 49,2% | 90,9% |
| GLM-5.3-Flash | 320B / 18B | 165 GB+ | no disponible | no disponible | 89,0% | 80,5% | 86,4% |
| Inkling-2-Mini (stock) | 26,4B / 5,4B | 15,7 GB | Apache 2.0 | no disponible | 76,7% | 61,1% | 76,3% |

La ventaja principal del modelo adaptado es su huella de memoria (15,7 GB frente a 165–280 GB de los competidores) con rendimiento competitivo en matemáticas y código, aunque inferior en GPQA-Diamond y MMLU-Pro frente a los modelos de mayor tamaño.

## Limitaciones y advertencias

- El modelo es una adaptación de terceros (rapid-mlx) sobre el base Inkling-2-Mini de Thinking Machines; la responsabilidad sobre sesgos y calidad del modelo original recae en el desarrollador original.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- La longitud de contexto no está especificada; el mecanismo de stall-latch asume un límite de 2.048 pasos de pensamiento antes de forzar la órbita 2, lo que puede afectar a tareas que requieran razonamientos más largos.
- Los benchmarks publicados por el autor (N = 1.675 ítems) no han sido verificados de forma independiente; los resultados deben interpretarse con cautela.
- El despliegue por defecto está optimizado para Apple Silicon mediante la librería rapid-mlx; el soporte para NVIDIA requiere plugins out-of-tree (SGLang, vLLM, Transformers) que pueden no estar tan maduros.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base original (thinkingmachines/Inkling-2-Mini) por si existieran restricciones adicionales.
- Los idiomas soportados no están documentados; no se garantiza un rendimiento multilingüe homogéneo.
- El modo de cascada armónica introduce una latencia variable (50,7–54,2 tok/s frente a 74,2 tok/s en órbita 1), lo que puede ser problemático en aplicaciones de tiempo real estricto.

## Enlaces

- Repositorio Hugging Face (MLX 4-bit): https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini-4bit-MLX
- Variante NVIDIA (sidecar BF16): https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base cuantizado MLX: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit

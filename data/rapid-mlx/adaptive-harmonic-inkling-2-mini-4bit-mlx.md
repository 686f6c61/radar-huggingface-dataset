# rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini-4bit-MLX

## Resumen

Adaptive-Harmonic-Inkling-2-Mini-4bit-MLX es una variante cuantizada a 4 bits en formato MLX del modelo Inkling-2-Mini de Thinking Machines, publicada por rapid-mlx para ejecución en Apple Silicon. El modelo base es un transformer con mezcla de expertos (MoE) de 26.400 millones de parámetros totales y 5.400 millones activos, con 24 capas físicas donde el núcleo central (L6..L17) se recorre tres veces de forma nativa, lo que da 48 visitas de capa efectivas.

La aportación de esta ficha no es el modelo base, sino un adaptador de 4,04 MB (2.068.994 parámetros) denominado Orbit-2 Harmonic Adapter, insertado en el puente L17 → L18, que permite escalar en tiempo de inferencia la profundidad efectiva de 48 a 84 visitas de capa (T = 3 → T = 6). El adaptador se activa de forma adaptativa según la fase de generación: durante el prefill y la respuesta final se mantiene el comportamiento original, y solo se activa el bucle extendido cuando la fase de razonamiento muestra estancamiento.

El interés actual reside en que consigue mejoras medibles en benchmarks de matemáticas, código y uso de herramientas sin aumentar la huella de memoria (15,7 GB en memoria unificada de Apple Silicon) ni los parámetros activos, lo que lo convierte en una opción práctica para inferencia local en Mac con chip M-series.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle nativo en capas centrales (looped transformer), más adaptador SwiGLU sin LoRA |
| Parámetros totales | 26.400 millones (modelo base) |
| Parámetros activos | 5.400 millones (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (MLX); el adaptador se distribuye en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 24 capas físicas, de las cuales el núcleo central (capas L6 a L17) se ejecuta tres veces de forma nativa, dando lugar a 48 visitas de capa efectivas con 5.400 millones de parámetros activos sobre 26.400 millones totales. Los pesos base se mantienen congelados (deriva 0,0 respecto al modelo original) y cuantizados a 4 bits en formato MLX.

Sobre esa base, rapid-mlx inserta un adaptador de 4,04 MB (2.068.994 parámetros, KL = 0,002388 nats) en el puente L17 → L18, descrito como SwiGLU Manifold Bridge sin LoRA. Este adaptador habilita la órbita armónica 2 (T ∈ {3, 6}, de 48 a 84 visitas de capa efectivas) mediante tres modos de operación: un modo por defecto con latch de estancamiento que evalúa un residuo de convergencia de frontera de periodo 3 (s₃ = ‖h⁽³⁾ − h⁽²⁾‖₂ / (‖h⁽²⁾‖₂ + 10⁻⁶)) en float32 y activa el bucle extendido cuando la divergencia EMA supera τ₃ = 1,457849 (α = 0,08) tras el warmup o cuando el razonamiento excede los 2.048 pasos; un modo adaptive_fast; y un modo fixed_t6 de profundidad máxima. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional con modo de razonamiento (etiquetas think).
- Razonamiento matemático avanzado (AIME 2024 y 2025) y resolución de problemas STEM.
- Generación de código algorítmico y tareas de ingeniería de software (LiveCodeBench, HumanEval+).
- Uso de herramientas y function calling (BFCL v3 con evaluación AST en vivo).
- Razonamiento agéntico multi-paso con escalado adaptativo de cómputo en tiempo de prueba.
- Escalado de profundidad en tiempo de inferencia de 48 a 84 visitas de capa mediante el adaptador armónico.
- Cascada armónica de dos etapas sin etiquetas: emite órbita 1 cuando la generación termina de forma normal y escala a órbita 2 cuando se detecta estancamiento.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Mac con chip Apple Silicon: el modelo completo cabe en 15,7 GB de memoria unificada, por lo que puede ejecutarse en equipos M-series con 32 GB o más sin GPU dedicada, usando el runtime rapid-mlx con el adaptador ya incluido.
- Resolución de problemas matemáticos competitivos: el escalado adaptativo a 84 visitas de capa mejora los resultados en AIME 2024 y 2025 (de 76,7 % a 88,3 % en el conjunto combinado), lo que lo hace adecuado para asistentes de razonamiento matemático donde la precisión prima sobre la latencia.
- Generación de código algorítmico: con LiveCodeBench v6 al 66,9 % en modo cascada, puede integrarse en pipelines de revisión o generación de código donde se requiera ejecución local sin enviar código a servicios externos.
- Agentes con uso de herramientas: el soporte de function calling (BFCL v3 al 90,0 %) permite construir agentes que invocan APIs y ejecutan flujos multi-paso en local.
- Asistente de razonamiento STEM: para consultas de física, química o lógica formal (MMLU-Pro Formal Logic al 76,7 %), el modo de profundidad adaptativa ofrece un equilibrio entre velocidad y precisión.
- Prototipado de investigación sobre cómputo en tiempo de prueba: el modelo expone tres modos de operación (phase_latch, adaptive_fast, fixed_t6) y variables de entorno para desactivar el adaptador, lo que facilita experimentos comparativos sobre escalado de profundidad en inferencia.
- Servicio de chat conversacional con contexto de razonamiento largo: el modo phase_latch mantiene la velocidad original (74,2 tok/s en M3 Ultra) durante la respuesta final y solo escala la profundidad durante el razonamiento, lo que reduce la latencia percibida por el usuario.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (N = 1.675 elementos emparejados en 11 suites). Las cifras comparan el modelo base en 48 capas, la variante con adaptador en modo single-pass y la cascada armónica.

| Benchmark | Inkling-2-Mini (48L) | Single-pass (phase_latch / T=6) | Cascada armónica (48→84L) | DeepSeek-V4.1-Flash (552B/16B) | GLM-5.3-Flash (320B/18B) |
|---|---|---|---|---|---|
| AIME 2024 (N=30) | 76,7 % | 83,3 % | 90,0 % | 59,4 % (Std) | 89,0 % (Max) |
| AIME 2025 (N=30) | 76,7 % | 83,3 % | 86,7 % | — | — |
| AIME 24+25 combinado (N=60) | 76,7 % | 83,3 % | 88,3 % | — | — |
| LiveCodeBench v6 (N=175) | 61,1 % (53,7 % @8k) | 58,9 % | 66,9 % | 49,2 % (Std) | 80,5 % (Max) |
| GPQA-Diamond (N=198) | 76,3 % (70,2 % @8k) | 76,8 % (T=6) | 79,3 % | 90,9 % | 86,4 % (Max) |
| HumanEval+ Strict (N=164) | 89,0 % | 90,9 % (T=6) | 92,1 % | 79,4 % | 92,0 % |
| MMLU-Pro Non-STEM (N=240) | 75,0 % | 75,4 % | 76,3 % | 86,2 % | 86,1 % |
| MMLU-Pro Formal Logic (N=30) | 73,3 % | 73,3 % | 76,7 % | 86,2 % | 86,1 % |
| BFCL v3 Live AST Tools (N=210) | 88,6 % | 90,0 % | 90,0 % | — | — |

El autor reporta +42 victorias frente a 0 regresiones (McNemar bilateral exacto, p = 4,55 × 10⁻¹³) y 5 de 8 filas ganadas frente a modelos de pesos abiertos entre 12 y 21 veces más grandes. No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,7 GB para los pesos cuantizados a 4 bits en MLX, más el adaptador de 4,04 MB.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el autor reporta 74,2 tok/s en M3 Ultra en modo órbita 1 y 50,7–54,2 tok/s en modo adaptive_fast.
- Cabe en GPU de consumo: sí, en chips Apple Silicon con 32 GB o más de memoria unificada. Para GPU NVIDIA se ofrece una variante separada (rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini) con sidecar BF16 de 4,04 MB y plugins para SGLang, vLLM y Transformers.
- Opciones de despliegue: runtime rapid-mlx (con el adaptador incluido para servicio sin flags), y para NVIDIA, SGLang, vLLM y Transformers mediante plugins fuera del árbol.
- Latencia y throughput: 74,2 tok/s en M3 Ultra (órbita 1, T=3) y 50,7–54,2 tok/s en modo adaptive_fast, según el autor. No se dispone de datos de latencia para GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activo) | Memoria | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| Adaptive-Harmonic-Inkling-2-Mini-4bit-MLX | 26,4B / 5,4B | 15,7 GB | Apache 2.0 | AIME 24+25: 88,3 %; LiveCodeBench v6: 66,9 %; BFCL v3: 90,0 % |
| Inkling-2-Mini (base, 48L) | 26,4B / 5,4B | 15,7 GB | Apache 2.0 | AIME 24+25: 76,7 %; LiveCodeBench v6: 61,1 %; BFCL v3: 88,6 % |
| DeepSeek-V4.1-Flash | 552B / 16B | 280 GB+ | No disponible | AIME 2024: 59,4 %; GPQA-Diamond: 90,9 %; MMLU-Pro Non-STEM: 86,2 % |
| GLM-5.3-Flash | 320B / 18B | 165 GB+ | No disponible | AIME 2024: 89,0 %; LiveCodeBench v6: 80,5 %; GPQA-Diamond: 86,4 % |

La comparativa se basa en los datos de la model card del autor; no se dispone de evaluaciones independientes que confirmen estas cifras.

## Limitaciones y advertencias

- Los benchmarks reportados proceden del propio autor del adaptador y no han sido verificados de forma independiente.
- El modelo base es de terceros (Thinking Machines); la ficha cubre una cuantización y un adaptador, no el entrenamiento original.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni idiomas soportados.
- Riesgo de alucinación: no cuantificado en la información disponible.
- El modo de profundidad extendida (T=6) reduce el throughput (50,7–54,2 tok/s frente a 74,2 tok/s en órbita 1), por lo que en cargas sensibles a latencia conviene usar el modo phase_latch o desactivar el adaptador.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de desplegar en producción.
- La cuantización a 4 bits puede degradar la precisión frente a los pesos originales en BF16; no se dispone de una comparación directa publicada.
- El adaptador está calibrado para el modelo base concreto; aplicar el mismo adaptador a otras variantes o cuantizaciones no está garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini-4bit-MLX
- Variante para NVIDIA GPU: https://huggingface.co/rapid-mlx/Adaptive-Harmonic-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización base MLX: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit

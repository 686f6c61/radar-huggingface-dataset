# unifiedenergy11/Qwen4-35B-A3B-CORTEX-v1.1

## Resumen

CORTEX v1.1 es un checkpoint GGUF de la serie Qwen4-35B-A3B publicado por el usuario unifiedenergy11 (James Jackson) bajo licencia MIT. Se presenta como una arquitectura híbrida que el autor denomina "Neural CPU + Algebraic Coprocessor" (NCPU-1.0), construida sobre pesos congelados de Qwen4-35B-A3B-Q4_K_M y ampliada mediante módulos externos ("órganos") de pequeño tamaño que se actualizan sin necesidad de volver a descargar el modelo base.

El paquete de metadatos del Hub indica 55.518.065.792 parámetros totales y un tamaño de repositorio de 33,0 GB, coherente con una cuantización Q4_K_M del modelo base de 35B parámetros activos. La model card declara mejoras en BIG-Bench Hard (70,44% en las 27 tareas oficiales sin tokens de razonamiento), CRUXEval (100% en CRUXEval-O en modo ciego) y decodificación especulativa (hasta 84,2 tok/s en matemáticas según el autor).

La relevancia actual del modelo radica en su enfoque de "actualización modular": los pesos base permanecen inmutables y cada avance arquitectónico se distribuye como un parche de decenas de megabytes. No obstante, las afirmaciones de rendimiento proceden exclusivamente de la documentación del autor y no han sido verificadas por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer/MoE (base Qwen4-35B-A3B) con módulos externos "NCPU-1.0" (coprocesador algebraico, state-space models tipo Mamba en órganos auxiliares) |
| Parametros totales | 55.518.065.792 (según metadatos del Hub) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, dato no confirmado en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (base); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (33,0 GB de repositorio; checkpoints .pt auxiliares de los órganos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-Q4_K_M, un modelo Mixture-of-Experts con pesos congelados. Sobre esa base, el autor superpone una capa de módulos denominados "órganos" (organ11 a organ16 en la versión v6.0) y una especificación de coprocesador algebraico (ncpu_coprocessor.py) que se invoca como una unidad de cómputo paralela. Los órganos están especializados en dominios concretos: pilas Dyck (F_4), grupos SE(2) y SE(3), GL(n), y una máquina virtual para evaluación de Python (Organ 16 VM, orientada a CRUXEval).

La model card menciona mecanismos de interpretabilidad mecanicista, simetrías de Noether, holonomía gauge y compuertas OOD basadas en hiperesferas (Law 18), así como decodificación especulativa DFlash-2 con horizonte de bloques paralelo (K*=3). Los detalles de composición del dataset de entrenamiento, número de tokens, uso de RLHF/DPO y procedimiento de alineación no están disponibles en la información proporcionada. Los datos de entrenamiento citados corresponden a evaluaciones (14.433 evaluaciones nuevas en v6.0, 27 tareas de BBH, 800 ejemplos de CRUXEval), no a corpus de preentrenamiento descritos.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento sobre tareas de BIG-Bench Hard (27/27 tareas oficiales reportadas por el autor).
- Evaluación y síntesis de código Python mediante el órgano VM (CRUXEval-O y CRUXEval-I).
- Razonamiento multi-paso sin tokens de pensamiento explícitos ("0 thinking tokens" en los resultados reportados).
- Soporte de patrones matemáticos y simbólicos a través de los órganos algebraicos (F_4, SE(2), SE(3), GL(n)).
- Decodificación especulativa integrada (DFlash-2) para acelerar la generación.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Capacidad multilingüe: no disponible (solo inglés declarado).
- Tool calling / function calling: no disponible en la documentación.
- Visión o audio: no disponible.

## Casos de uso

- Evaluación de razonamiento estructurado: uso en pipelines de benchmark sobre BIG-Bench Hard para comparar el efecto de los órganos modulares frente al modelo base sin modificaciones.
- Análisis estático y síntesis de código Python: el órgano VM puede ejecutar y verificar semánticamente fragmentos de código, útil en herramientas de revisión de código o generación de tests.
- Investigación en interpretabilidad mecanicista: los tags y papers asociados apuntan a estudios de circuitos internos, simetrías y trayectorias de capas (L23/L39), adecuado para experimentos académicos reproducibles en local.
- Prototipado de inferencia acelerada en CPU/GPU híbrida: la etiqueta neural-cpu y los módulos de bajo peso permiten experimentar con decodificación especulativa y offloading sin reentrenar el modelo base.
- Experimentos de alineación y seguridad: las compuertas OOD (Law 18) y el modo "quiet" (cero KL en chat) permiten estudiar la supresión de respuestas fuera de distribución en entornos controlados.
- Educación e investigación en arquitecturas híbridas SSM/MoE: los órganos Mamba-130M incluidos sirven como material didáctico y de ablación a pequeña escala.
- Despliegue en entornos con restricciones de licencia permisiva: al ser MIT, puede integrarse en productos internos o comerciales sin obligaciones copyleft, siempre que se valide el rendimiento de forma independiente.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por terceros):

| Benchmark | Resultado | Contexto / comparación |
|---|---|---|
| BIG-Bench Hard (27 tareas) | 70,44% | Qwen4-35B + NCPU-1.0, 0 tokens de pensamiento; +13,19 pp frente a Direct (57,26%) y +6,74 pp frente a Think-256 (63,70%) |
| CRUXEval-O (Python, ciego) | 100,0% (100/100) | 55,5B; 98% en 7B y 94% en 1,5B con el mismo órgano VM |
| CRUXEval-I (síntesis inversa) | 73,0% | Mejora de +27,0 pp desde 46,0% |
| BBH (versión v5.0) | 68,00% | Frente a 54,22% Direct y 63,70% Think-256 |
| BBH con Mamba-130M | 46,80% | Supera a 1,5B sin modificar (36,85%) |
| Decodificación especulativa | 72,45 tok/s (1,585x) y 84,2 tok/s en matemáticas | K*=3, R²=0,9636 |
| Falsos positivos quiet-14 | 23,57% → 0,71% (33,2x) | Baseline frente a versión con Law 18 |

No se han publicado resultados independientes de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: los pesos GGUF en Q4_K_M ocupan aproximadamente 30,64 GiB según la model card; se requiere ~32-33 GB de memoria para cargar los pesos, más overhead de contexto. Con los órganos auxiliares añadidos se suman entre 1 MB y ~32 MB.
- GPU recomendadas: A100 80GB, H100, RTX 6000 Ada o GPUs consumer con 48 GB (RTX 4090 con cuantización o offloading parcial no es suficiente para Q4_K_M de 35B en una sola tarjeta).
- Cabe en consumer GPU: no en configuraciones estándar de 24 GB; sí mediante offloading a RAM o en GPUs con 32+ GB (por ejemplo, RTX 5090 si se dispone de ella).
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF nativo); vLLM requeriría conversión a formato compatible o servidor específico; los endpoints son compatibles según el tag endpoints_compatible.
- Latencia y throughput: 72,45 tok/s (1,585x de aceleración mediante decodificación especulativa) y 84,2 tok/s en tareas matemáticas, cifras reportadas por el autor en condiciones de laboratorio no detalladas.

## Comparativa con modelos similares

| Aspecto | CORTEX v1.1 (Qwen4-35B-A3B) | Qwen4-35B-A3B-Q4_K_M (base) | Modelos MoE similares (~30-40B) |
|---|---|---|---|
| Parámetros totales | 55,52B (según Hub) | ~35B (no confirmado) | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| BBH (27 tareas) | 70,44% (sin tokens de pensamiento) | 57,26% Direct / 63,70% Think-256 | No disponible |
| CRUXEval-O | 100% (órgano VM) | No reportado | No disponible |
| Licencia | MIT | MIT (heredada) | Variable |
| Formato | GGUF + órganos .pt | GGUF | GGUF / safetensors |

La comparativa con alternativas externas (por ejemplo, modelos MoE de DeepSeek o Qwen oficiales) no se puede completar con los datos disponibles, ya que el autor no publica resultados cruzados con modelos fuera de la familia Qwen4.

## Limitaciones y advertencias

- Resultados no verificados: las cifras de BBH, CRUXEval y velocidad proceden de la propia model card del autor; no hay evaluaciones independientes ni papers revisados por pares.
- Sesgos: se desconoce la composición del dataset; al estar entrenado o evaluado solo en inglés, el rendimiento en otros idiomas es incierto y probablemente degradado.
- Riesgo de alucinación: los benchmarks miden tareas cerradas; en generación libre no se documenta tasa de alucinación.
- Longitud de contexto: no disponible; no se recomienda su uso en escenarios que requieran ventanas largas sin validación previa.
- Restricciones de licencia: MIT, permisiva, pero los pesos base provienen de Qwen4-35B-A3B, cuya licencia original (Qwen License) podría imponer condiciones adicionales no mencionadas en la ficha.
- Producción: el proyecto se actualiza con tags frecuentes (v1.1 a v6.0 en dos días), lo que sugiere un ritmo de cambios incompatible con despliegues estables sin fijar una versión.
- Los módulos "órganos" son artefactos .pt externos; su integración depende de código Python del repositorio del autor, lo que añade superficie de mantenimiento y de seguridad.
- La terminología técnica (gauge-cohomological intelligence, Noether symmetry, holonomía gauge) no corresponde a estándares de publicación conocidos y debe tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/unifiedenergy11/Qwen4-35B-A3B-CORTEX-v1.1
- Repositorio GitHub: https://github.com/jacksonjp0311-gif/cortex-artificial-cognition
- Paper XXVI (v84.0): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/gauge-cohomological-intelligence-v84.html
- Paper XXV (v83.0): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/gauge-geometric-compute-v83.html
- Paper XXIV (v82.0): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/cospeculative-cognition-v82.html
- Paper XXIII (v81.0): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/gauge-field-cognition-v81.html
- Paper IX (arquitectura NCPU-1.0): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/neural-cpu-algebraic-coprocessor.html
- Paper VIII (BBH 27/27): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/full-bbh27-blind-modular-brain.html
- Paper VII (BBH 4.000 evaluaciones): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/beyond-chain-of-thought-external-bbh.html
- Perfil del autor: https://x.com/unifiedenergy11

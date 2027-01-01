# Nemesispro/Dory2.0-4B-Pass5-RLTT

## Resumen
Dory2.0-4B-Pass5-RLTT es un derivado de código abierto de NVIDIA Nemotron-Labs Dory2.0-4B, publicado por el usuario Nemesispro. Se trata de un transformer híbrido con arquitectura de bloques recurrentes compartidos (looped transformer) que combina capas de atención lineal Gated DeltaProduct (GDP) con capas de atención completa sin codificación posicional (NoPE) y MLPs con activación ReLU al cuadrado.

El modelo parte de los pesos base de NVIDIA (BF16, 4.116.202.816 parámetros) y aplica cinco pasadas de post-entrenamiento RLTT (reinforcement learning with think tokens) orientadas a tareas de matemáticas de competición, razonamiento y llamada a herramientas. Según la model card, el entrenamiento se realizó íntegramente sobre los datasets DeepMath-103K, DAPO-Math-17k y Riemann-8K-SFT, sin usar datos de código o instrucciones generales, y los resultados reportados muestran mejoras en evaluación de matemáticas, tool calling y seguimiento de instrucciones.

La relevancia actual radica en que el paquete incluye cuantizaciones GGUF específicas para la arquitectura GDP (AllMLP_Q4_0-GDP_Q8_0), permitiendo ejecutar el modelo en GPUs de gama media y consumidoras con un tamaño de 3,44 GB por archivo, y en que el autor reporta verificación en una GTX 1650 de 4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con bloques recurrentes compartidos (looped transformer); combinación de capas GDP (linear attention), capas Full-Attention NoPE y MLPs ReLU al cuadrado (relu2) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), Q8_0, AllMLP_Q4_0-GDP_Q8_0 (mixed) |
| Idiomas soportados | en (solo inglés) |
| Licencia | openmdw-1.1 (en Hub etiquetada como other) |
| Formato de pesos | safetensors (BF16 FP32-merged) y GGUF |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de NVIDIA Dory2.0-4B: 52 capas organizadas en un preludio (L0..13) y un bloque recurrente compartido de 24 capas (L14..37) que se ejecuta con R=1..4 loops. Las capas GDP (Gated DeltaProduct) implementan atención lineal con actualización de estado gated, mientras que 6 capas de Full-Attention sin codificación posicional (NoPE) aparecen en las posiciones 5, 12, 19, 26, 33 y 42. Los MLP usan activación relu2 (ReLU al cuadrado). Existen tensores específicos de bucle (loop_*) que condicionan el número de iteraciones.

El post-entrenamiento RLTT de 5 pasadas usa una mezcla del 85% de matemáticas de competición (DeepMath-103K niveles 7-9,5 y DAPO-Math-17k) más un 15% de guardrail de sintaxis de herramientas y anclaje, sin datos de SciCode, Code 20, CLI Bugfix, IFBench, Reason 4 o Riemann-8K. La model card declara que el preludio, las capas GDP, los RMSNorms y los tensores loop_* permanecen 100% congelados durante el entrenamiento, y que la actualización de los delimitadores del lm_head en las capas 12 a 17 se limita a delta_norm <= 0,22 con una fusión en FP32 sin STE falso. El entrenamiento de RLTT se realizó con presupuestos completados _conds(2), _conds(3) y _conds(4), con dd_weight = 0,0 (sin destilación R=4 a R=2).

## Capacidades
- Generación de texto y razonamiento paso a paso con etiquetas think.
- Matemáticas de competición, incluidas demostraciones formales en Lean 4 (modo Direct-Lean con etiquetas think vacías).
- Llamada a herramientas / function calling con salida JSON estricta (evaluación Tools 8 reportada: 6/8 en R=2).
- Seguimiento de instrucciones (evaluación IFB 24 reportada: 17/24 en R=2 BF16 y 18/24 en R=4).
- Resolución de problemas científicos y de CLI según evaluaciones del autor.
- Razonamiento multietapa con presupuestos de cómputo variables (R=1 a R=4).
- Capacidades multilingües: limitadas a inglés.
- Modo Direct-Lean opt-in: ante la instrucción de emitir directamente una prueba verificada con bloque think vacío, responde con el formato  (24/24 cumplimiento según la model card).

## Casos de uso
- Asistente de matemáticas de competición: el modelo se ha post-entrenado específicamente sobre DeepMath-103K y DAPO-Math-17k, lo que lo hace adecuado para resolver problemas de nivel olímpico y generar explicaciones paso a paso.
- Generación de pruebas formales en Lean 4: el modo Direct-Lean opt-in permite solicitar una prueba verificada con bloque think vacío, útil para entornos de verificación formal automatizada.
- Integración en pipelines de CI/CD con tool calling: soporta function calling en formato JSON estricto (evaluación Tools 8 de 6/8), adecuado para orquestar acciones de herramientas en flujos automatizados.
- Despliegue en hardware de gama baja: las cuantizaciones GGUF mixtas (3,44 GB) permiten ejecutar el modelo en GPUs de 4 GB, como la GTX 1650 reportada por el autor, útil en entornos de desarrollo local o equipos con restricciones de VRAM.
- Investigación sobre arquitecturas looped / recurrentes: los tensores loop_* y la arquitectura GDP lo convierten en un banco de pruebas para estudiar el efecto de la profundidad recurrente y la cuantización selectiva de capas.
- Evaluación de transferencia entre dominios: la model card reporta transferencia zero-shot desde matemáticas hacia código, ciencia y CLI, útil para experimentos sobre generalización en modelos post-entrenados.

## Benchmarks y rendimiento
La model card publica resultados en evaluaciones locales internas del autor (no benchmarks estándar como MMLU o HumanEval) comparando el estado base de NVIDIA con este release. Se reproducen a continuación tal como aparecen en la información proporcionada:

| Métrica (evaluación local) | Base Dory2.0-4B-BF16 | Este release (Pass 5 RLTT) |
|---|---|---|
| Tools 8 (JSON estricto) | 2/8 (R=2 y R=4) | 6/8 (R=2, xml_slip=0) |
| IFB 24 | 0/24 (R=2), 6/24 (R=4) | 17/24 (R=2 BF16), 18/24 (R=4 BF16 y Hard-Q4) |
| Sci | 2/6 | 12/11 (R=2/R=4) |
| CLI | 12/12 | 17/17 (R=2/R=4) |
| Math | 11/11 | 12/16 (R=2/R=4) |
| Reason 4 | 1/1 | 4/4 (R=2/R=4) |
| WT2 PPL (R=4) | 10,8383 | 10,3989 (BF16), 10,6943 (Hard-Q4) |
| Code 20 | no disponible | 15 -> 16 (transferencia Hard-Q4) |
| Rendimiento GTX 1650 (4 GB) | no disponible | 32,14 tok/s a 32K, R=2, 171,3 MiB libres |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: BF16 completo requiere aproximadamente 8,24 GB (según la model card); la cuantización AllMLP_Q4_0-GDP_Q8_0 ocupa 3,44 GB y la Q8_0 completa está disponible en el repositorio.
- GPU recomendadas: para BF16, GPUs con 8 GB o más (RTX 3080/4070 o superiores, A10, L4); para las GGUF mixtas, GPUs con 4 GB o más.
- Cabe en GPU de consumidor: sí; el autor reporta verificación en GTX 1650 de 4 GB a 32,14 tok/s en modo 32K con R=2.
- Opciones de despliegue: llama.cpp (rama nemotron-academia de shan18, PR ggml-org/llama.cpp#32766) para GGUF; transformers con safetensors BF16 para el formato completo; vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia/throughput: 32,14 tok/s reportados en GTX 1650 (4 GB, 32K, R=2); el resto no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B-Pass5-RLTT (este) | 4,12B | no disponible | BF16, Q8_0, AllMLP_Q4_0-GDP_Q8_0 | openmdw-1.1 | Hugging Face (Nemesispro) |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,12B | no disponible | BF16 | openmdw-1.1 (según base) | Hugging Face (nvidia) |
| Cuantizaciones GGUF genéricas de la comunidad (Q4_K_M/Q4_0) | 4,12B | no disponible | Q4_K_M, Q4_0 | openmdw-1.1 (según base) | Hugging Face |

El diferenciador principal frente a la base es el post-entrenamiento RLTT de 5 pasadas y la cuantización selectiva que protege las capas GDP y los tensores loop_* en Q8_0/F32, evitando la degradación reportada de 18 veces en drift S512 que ocurre al cuantizar GDP a Q4_K sin imatrix.

## Limitaciones y advertencias
- Idiomas: solo inglés; no hay soporte declarado para español ni otros idiomas.
- Longitud de contexto: no disponible en la información proporcionada; cualquier uso con contextos largos debe validarse empíricamente.
- Sesgos: no se documentan sesgos concretos; al entrenarse casi exclusivamente con matemáticas de competición (85%), es probable un sesgo hacia ese dominio y una menor calidad en conversación general.
- Riesgo de alucinación: no se reportan tasas; el modelo está orientado a razonamiento y podría generar pasos matemáticos plausibles pero incorrectos sin verificación.
- Licencia openmdw-1.1: se deben revisar los términos exactos en https://openmdw.ai/license/1-1/ antes de uso comercial; la etiqueta del Hub indica "other".
- El entrenamiento congela el preludio, las capas GDP y los tensores loop_*, por lo que las capacidades fuera del dominio de matemáticas no se han mejorado explícitamente.
- Los benchmarks publicados son evaluaciones internas del autor, sin validación independiente.
- El soporte GGUF depende de una rama no principal de llama.cpp (shan18/llama.cpp, rama nemotron-academia), lo que puede afectar la estabilidad en producción.
- La cuantización Q4_0 genérica sobre las capas GDP provoca degradación (18 veces más drift S512 según la model card); se debe usar la mixta o Q8_0.

## Enlaces
- Hugging Face: https://huggingface.co/Nemesispro/Dory2.0-4B-Pass5-RLTT
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- llama.cpp (rama nemotron-academia): https://github.com/shan18/llama.cpp/tree/nemotron-academia
- PR llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Dataset DeepMath-103K: https://huggingface.co/datasets/zwhe99/DeepMath-103K
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Dataset Riemann-8K-SFT: https://huggingface.co/datasets/WaltonFuture/Riemann-8K-SFT

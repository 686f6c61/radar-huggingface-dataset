# Rayu/Dory2.0-4B-Pass5-RLTT

## Resumen

Dory2.0-4B-Pass5-RLTT es un ajuste fino posterior al entrenamiento (post-training) del modelo base NVIDIA Nemotron-Labs-Dory2.0-4B-BF16, publicado por el usuario Rayu en Hugging Face. Se trata de un transformer híbrido "looped" de 52 capas que combina capas de atención lineal Gated DeltaProduct (GDP), seis capas de atención completa NoPE y MLPs con activación squared-ReLU (relu2), con un bloque recurrente compartido de 24 capas (L14..37) que puede ejecutarse entre 1 y 4 veces (R = 1..4). El modelo tiene 4.116.202.816 parámetros en pesos BF16.

La aportación principal de esta release es un proceso de cinco pasadas de Reinforcement Learning Test-Time Training (RLTT) orientado a matemáticas de competición de alta dificultad, complementado con mejoras de tool calling, Lean 4 y seguimiento de instrucciones. El autor documenta un "transfer firewall test": las pasadas finales se entrenan exclusivamente con matemáticas duras (85% DeepMath-103K niveles 7-9.5 y DAPO-Math-17k) más un 15% de anclaje y guardrails de sintaxis de herramientas, sin ejemplos de SciCode, IFBench, CLI bugfix ni Riemann-8K, y aun así se observan mejoras en evaluaciones locales no entrenadas.

Es relevante porque demuestra que el ajuste fino selectivo sobre un transformer recurrente con capas lineales de atención puede producir mejoras medibles en razonamiento formal y uso de herramientas sin degradar el comportamiento del modelo base, y porque incluye cuantizaciones GGUF específicas que preservan las capas GDP y los tensores `loop_*` en Q8_0/FP32 para no romper la arquitectura recurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido recurrente ("looped"): capas Gated DeltaProduct (atención lineal), 6 capas de atención completa NoPE y MLPs relu2; bloque recurrente compartido L14..37 con R = 1..4 bucles |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), Q8_0 GGUF, GGUF mixto AllMLP_Q4_0-GDP_Q8_0 (6,68 BPW) |
| Idiomas soportados | inglés (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (BF16, 2 shards), GGUF (Q8_0 y mixto Q4_0/Q8_0) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 52 capas con un preludio congelado (L0..13), 23 capas GDP de atención lineal, 6 capas de atención completa NoPE (L5, 12, 19, 26, 33, 42) y un bloque recurrente compartido de 24 capas (L14..37) que se ejecuta de 1 a 4 veces. Los MLPs usan activación relu2 (squared-ReLU). El ajuste fino mantiene invariantes de congelación estrictas: preludio, todas las capas GDP, todas las RMSNorm y todos los tensores de condicionamiento `loop_*`, seam y state_update permanecen congelados al 100%. Solo se entrenan, mediante LoRA (r=16, LoRA-Muon con backward k-WTA al 35%, kwta_balance=0.5 y Waking CLS con aux=0 en evaluación), las 50 matrices no-GDP de MLP relu2 y atención completa NoPE en L14..51. Todos los merges se hacen en FP32 sin Fake-Q4_0 STE, y `lm_head` tiene actualizaciones de delimitadores en los índices [12..17] con tope acumulativo (delta_norm <= 0.22, total_norm <= base_norm + 0.04).

El entrenamiento se organiza en cinco pasadas. Las pasadas 1 y 2 combinan IFBench, SciCode, código algorítmico, CLI bugfix, tool-call replay y Riemann-8K, con filtrado Goldilocks (1/8 <= pass@8 <= 4/8) y muestreo de k en {1,2,3,4} en L14..51. La pasada 3 realiza un pulido dirigido en L4 con 132 tareas de cribado y 60 de rescate (25 ganadores: 3 scicode, 13 ifbench, 3 cli_bugfix, 6 scicode_rc). La pasada 4 entrena pruebas Lean 4 condicionales con bloque think vacío usando filas de Riemann-8K-SFT gated por una instrucción explícita de sistema. La pasada 5 es RLTT progresivo con R=4 sobre 240 prompts de matemáticas duras (160 DeepMath-103K niveles 7-9.5 y 80 DAPO-Math-17k, 32 de validación, 0 coincidencias de contaminación por 13-gramas). Los datasets declarados son zwhe99/DeepMath-103K, BytedTsinghua-SIA/DAPO-Math-17k y WaltonFuture/Riemann-8K-SFT.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de razonamiento mediante etiquetas think.
- Razonamiento matemático de competición de alta dificultad (niveles 7-9.5 de DeepMath-103K y DAPO-Math-17k).
- Generación de pruebas formales en Lean 4, incluyendo formato condicional con bloque think vacío cuando el prompt lo solicita.
- Tool calling / function calling con sintaxis XML; el autor reporta Tools 8 = 6/8 con xml_slip = 0 en R=2.
- Tareas de código algorítmico, SciCode y diagnóstico de errores en CLI (stderr).
- Seguimiento de instrucciones programáticas estilo IFBench.
- Capacidad de ejecución recursiva con número variable de bucles (R = 1..4), lo que permite intercambiar latencia y calidad.
- Capacidad multilingüe limitada: solo inglés declarado.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está específicamente entrenado con RLTT en R=4 sobre DeepMath-103K y DAPO-Math-17k, por lo que resulta adecuado para demostración automática de teoremas y problemas olimpiada en producción con verificación previa de corrección.
- Generación de pruebas Lean 4 con formato controlado: admite un prompt de sistema que fuerza bloque think vacío y salida directa de la prueba verificada, lo que simplifica el parseo en pipelines de verificación formal.
- Asistentes de razonamiento con tool calling: la sintaxis XML estable (xml_slip = 0) y el soporte de replayer de llamadas permiten integrar el modelo en orquestadores de agentes que necesitan invocar funciones y procesar resultados intermedios.
- Diagnóstico de errores en CLI: entrenado en tareas de CLI bugfix, puede recibir trazas de stderr y proponer correcciones, útil en herramientas de desarrollo y CI/CD.
- Evaluación de transferencia de dominio: al combinar RLTT matemático con un pequeño porcentaje de anclaje, sirve como banco de pruebas para investigar cero olvido catastrófico y transferencia cruzada entre dominios.
- Reproducción de experimentos sobre transformers recurrentes: la arquitectura looped con GDP y NoPE, junto con las cuantizaciones GGUF que preservan los tensores críticos, permite experimentar con número de bucles R en hardware de gama media.
- Generación de código algorítmico y SciCode: el ajuste incluye ejemplos de código algorítmico y SciCode, lo que lo hace útil para prototipado de scripts científicos con verificación posterior.

## Benchmarks y rendimiento

El autor reporta evaluaciones locales en Hard-Q4 (AllMLP_Q4 + LMHeadQ8) y BF16, principalmente comparando la pasada 5 frente a la pasada 4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Resultado |
|---|---|
| Code 20 (Pass 4 -> Pass 5) | 15 -> 16 |
| SciCode | 8 -> 11 |
| CLI bugfix | 16 -> 17 |
| IFBench | 16 -> 18 |
| Reason 4 | 4/4 |
| WT2 perplexity (BF16, R=4) | 10,3989 |
| WT2 perplexity (Hard-Q4, R=4) | 10,6943 |
| Tools 8 (R=2) | 6/8 (xml_slip = 0) |
| Lean directo con think vacío | 24/24 |

## Requisitos de hardware

- VRAM estimada: los safetensors BF16 ocupan 16,1 GB en el repositorio; la inferencia en BF16 requiere aproximadamente 8-9 GB de VRAM más overhead de contexto y KV cache.
- GGUF Q8_0: fichero de 4,39 GB, apto para GPU con 8-12 GB de VRAM.
- GGUF mixto AllMLP_Q4_0-GDP_Q8_0: fichero de 3,44 GB (6,68 BPW), opción compacta para 4-6 GB de VRAM.
- GPU recomendadas: A100/H100 para experimentos de entrenamiento o inferencia a gran contexto; RTX 4090 (24 GB) para inferencia BF16 o Q8_0 con holgura; RTX 3060/4060 (8-12 GB) para cuantizaciones GGUF.
- Cabe en GPU consumer en formato GGUF Q8_0 y en el mixto Q4_0/Q8_0.
- Despliegue: transformers (BF16), llama.cpp con la rama `nemotron-academia` de shan18 (PR ggml-org/llama.cpp#32766) para los GGUF; vLLM, Ollama y TGI no están confirmados para esta arquitectura.
- Latencia y throughput: no disponibles. Al ser un modelo recurrente con hasta 4 pasadas del bloque L14..37, el coste computacional aumentará con R.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dory2.0-4B-Pass5-RLTT | 4,1 B | no disponible | openmdw-1.1 | Hugging Face, safetensors y GGUF | Ajuste RLTT sobre Nemotron Dory2.0 4B; foco en matematicas duras, Lean 4 y tool calling |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | ~4 B | no disponible | no disponible | Hugging Face | Modelo base sin las cinco pasadas de post-training; sin datos de benchmarks publicados en esta ficha |
| Alternativas de 4 B para razonamiento | no disponible | no disponible | no disponible | no disponible | No se dispone de modelos comparables con datos verificados en la información proporcionada |

## Limitaciones y advertencias

- El único idioma declarado es inglés; no hay garantía de calidad multilingüe.
- La licencia openmdw-1.1 (marcada como "other" en el Hub) debe revisarse antes de uso comercial; el autor enlaza la licencia en openmdw.ai.
- El modelo hereda los sesgos y la tendencia a la alucinación del modelo base NVIDIA Nemotron-Labs-Dory2.0-4B-BF16; no se han publicado evaluaciones de seguridad.
- La arquitectura recurrente (R = 1..4) y las capas GDP introducen dependencias de `loop_*` y tensores GDP que pueden corromperse con cuantizaciones agresivas; solo las GGUF distribuidas por el autor preservan esas capas en Q8_0/FP32.
- Los benchmarks presentados son evaluaciones locales del autor sobre conjuntos pequeños (por ejemplo, Tools 8 con 8 ítems), sin comparación externa ni datos estándar como MMLU o HumanEval.
- El entrenamiento de la pasada 5 usa 240 prompts; el tamaño reducido de esa fase puede limitar la generalización más allá de matemáticas de competición.
- La longitud de contexto y el formato de chat (`chat_template.jinja`) provienen del modelo base; no hay mediciones específicas de este ajuste para contextos largos.
- El modelo requiere la rama `nemotron-academia` de llama.cpp para las GGUF; otras herramientas de inferencia pueden no soportar las capas GDP y los tensores `loop_*`.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Rayu/Dory2.0-4B-Pass5-RLTT)
- [Modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)
- [Licencia openmdw-1.1](https://openmdw.ai/license/1-1/)
- [Rama nemotron-academia de llama.cpp (shan18)](https://github.com/shan18/llama.cpp/tree/nemotron-academia)
- [PR ggml-org/llama.cpp#32766](https://github.com/ggml-org/llama.cpp/pull/32766)
- [Dataset zwhe99/DeepMath-103K](https://huggingface.co/datasets/zwhe99/DeepMath-103K)
- [Dataset BytedTsinghua-SIA/DAPO-Math-17k](https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k)
- [Dataset WaltonFuture/Riemann-8K-SFT](https://huggingface.co/datasets/WaltonFuture/Riemann-8K-SFT)

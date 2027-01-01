# TernaryNet/T-Qwen4-35B-A3B-GGUF

## Resumen
T-Qwen4-35B-A3B-GGUF es una cuantización ternaria del modelo Qwen/Qwen4-35B-A3B distribuida por TernaryNet en formato GGUF para su uso con llama.cpp. El modelo original tiene 35B de parámetros totales en arquitectura MoE (Mixture of Experts), de los cuales 3B están activos por token según la nomenclatura A3B del nombre, y se comprime a pesos ternarios (2,10 y 2,31 bits por peso) con el objetivo de reducir drásticamente el espacio necesario para el despliegue en GPU sin pérdida sustancial de capacidad respecto a cuantizaciones de un bit de otros fabricantes. Se ofrece en dos variantes: 8,9 GB y 9,8 GB de pesos en GPU, ambas con soporte de visión a través del codificador visual original sin cuantizar. La relevancia actual radica en que permite ejecutar un modelo de 35B MoE en GPUs consumer y profesionales con velocidad superior a las alternativas de cuantización extrema (UD-IQ1_S de Unsloth) gracias a los kernels de TernaryNet, con un registro de 64.367 descargas y 23 likes en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (no detallada en la información disponible) |
| Parámetros totales | 20.480.458.752 (según metadatos del Hub); el nombre indica 35B-A3B |
| Parámetros activos | 3B (según nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternario (2,10 bits/weight y 2,31 bits/weight); pesos ternarios y de cinco niveles en formatos empaquetados exactos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE de 35B parámetros totales y 3B activos por token. Los expertos enrutados han sido cuantizados a pesos ternarios y de cinco niveles en formatos empaquetados exactos, ejecutados mediante el fork de llama.cpp de TernaryNet. El codificador visual se mantiene sin cuantizar en un fichero separado, lo que permite capacidades multimodales con imágenes. Se incluye un draft head opcional (0,91 GB adicionales) que se carga con `--spec-type draft-mtp` para decodificación especulativa.

Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, proceso de RLHF/DPO) no están disponibles en la información proporcionada. La cuantización preserve la bimodalidad de la distribución de pesos de los expertos activos: la divergencia KL respecto al original en conversaciones held-out es de 0,315 para la variante de 8,9 GB y de 0,271 para la de 9,8 GB, frente a 0,319 de UD-IQ1_S. La variante de 9,8 GB tiene un 13,9 % menos de divergencia KL que la de 8,9 GB.

## Capacidades
- Generación de texto con razonamiento avanzado: obtiene 81,8 puntos de media en seis benchmarks de razonamiento (GPQA-Diamond, AIME, LiveCodeBench, IFEval, MMLU-Pro).
- Razonamiento matemático: AIME 2025 (92,5 en 8,9 GB; 93,8 en 9,8 GB), AIME 2026 (91,3 / 92,9) y OlympiadBench.
- Generación de código: LiveCodeBench v6 (66,3 / 67,4), HumanEval+, MBPP+ y BigCodeBench.
- Capacidades de conocimiento: MMLU-Pro (81,5 / 82,9 en subconjunto de 1.203 preguntas), GPQA-Diamond (81,9 / 83,8).
- Seguimiento de instrucciones: IFEval (77,4 / 80,8) e IFBench.
- Visión multimodal: lectura de imágenes mediante el codificador visual original sin cuantizar; MMMU (val, 900 preguntas) 75,0 y 76,7.
- Procesamiento de contextos largos: LongBench v2 sin pérdida significativa respecto a la cuantización de referencia.
- Decodificación especulativa mediante draft head opcional (`--spec-type draft-mtp`) que aporta un 3,5 %-5,3 % de velocidad adicional en H100.
- Soporte de tool calling y agentes: no disponible en la información proporcionada (se asume heredado del modelo base).
- Capacidades multilingües: no disponible.

## Casos de uso
- Despliegue de razonamiento matemático en entornos con GPU limitada: las variantes de 8,9 GB y 9,8 GB permiten ejecutar un modelo de 35B MoE que obtiene medias superiores a 81 puntos en benchmarks de razonamiento en GPUs de 24 GB, siendo adecuado para sistemas de resolución de problemas matemáticos (AIME, OlympiadBench).
- Generación de código en producción: el modelo mantiene 66,3-67,4 en LiveCodeBench v6, lo que lo hace válido para asistentes de programación integrados en entornos con presupuesto de memoria restringido, especialmente con soporte de tool calling del modelo base.
- Análisis multimodal de documentos: el codificador visual sin cuantizar permite procesar imágenes en pipelines de extracción de información con una puntuación MMMU de 75-76,7, adecuado para la revisión de capturas, formularios o diagramas técnicos.
- Atención al cliente automatizada: el modelo base de 35B con 3B activos balancea calidad y latencia; la cuantización GGUF permite ejecutarlo en instancias GPU de coste moderado gestionando conversaciones multi-turno (KL de 0,315-0,271 frente al original en conversaciones held-out).
- Investigación en cuantización extrema: T-Qwen4 sirve como referencia reproducible para comparar metodologías de cuantización (ternaria frente a IQ1_S) en entornos donde la memoria de GPU es el cuello de botella, con métricas publicadas de divergencia KL y velocidad.
- Despliegue con decodificación especulativa en entornos de alto throughput: la opción de draft head (`--spec-type draft-mtp`) añade 0,91 GB y eleva las velocidades de decodificación a 291-299 tokens/s en H100.
- Evaluación comparativa de modelos cuantizados: el model card publica tablas detalladas con seis benchmarks principales y comparaciones con UD-IQ1_S y el original BF16, útil como referencia para equipos que deban seleccionar cuantización para Qwen4-35B-A3B.

## Benchmarks y rendimiento

Resultados a 262k tokens de salida (continuación tras el primer límite hasta 262.144 tokens; diferencias emparejadas por pregunta, con error estándar entre paréntesis):

| Benchmark | Muestras | T-Qwen4 8,9 GB | T-Qwen4 9,8 GB | UD-IQ1_S | vs UD-IQ1_S (8,9 GB) | Original BF16 | vs original (8,9 GB) |
|---|---|---|---|---|---|---|---|
| GPQA-Diamond | 4 | 81,9 | 83,8 | 77,1 | +4,8 (1,8) | 88,1 | −6,2 (1,5) |
| AIME 2025 | 8 | 92,5 | 93,8 | 80,0 | +12,5 (3,1) | 96,7 | −4,2 (2,0) |
| AIME 2026 | 8 | 91,3 | 92,9 | 83,3 | +7,9 (2,4) | 95,8 | −4,6 (2,7) |
| LiveCodeBench v6 | 1 | 66,3 | 67,4 | 54,9 | +11,4 (4,2) | 76,6 | −10,3 (3,9) |
| IFEval | 1 | 77,4 | 80,8 | 78,7 | −1,3 (2,1) | 81,2 | −3,7 (2,0) |
| MMLU-Pro (subconjunto 1.203) | 1 | 81,5 | 82,9 | 83,9 | −2,4 (1,0) | 87,3 | −5,8 (0,9) |
| **Media de los 6** | | **81,8** | **83,6** | 76,3 | **+5,5 (1,1)** | 87,6 | −5,8 |

A 32k tokens de salida, la media cae a 72,5 (8,9 GB) y 74,7 (9,8 GB) frente a 63,8 de UD-IQ1_S y 80,9 del original.

Comparativa de modelos y velocidad en NVIDIA H100:

| Métrica | T-Qwen4 8,9 GB | T-Qwen4 9,8 GB | UD-IQ1_S | Original BF16 |
|---|---|---|---|---|
| Pesos en GPU | 9,21 GB (2,10 bpp) | 10,13 GB (2,31 bpp) | 9,25 GB | ~70 GB |
| Divergencia KL (held-out) | 0,315 | 0,271 | 0,319 | — |
| Media 6 benchmarks | 81,8 | 83,6 | 76,3 | 87,6 |
| Media a 32k | 72,5 | 74,7 | 63,8 | 80,9 |
| Velocidad decodificación H100 | 281 tok/s | 284 tok/s | 178 tok/s | — |
| Velocidad con draft head H100 | 291 tok/s | 299 tok/s | 216 tok/s | — |
| MMMU (val, 900 preguntas) | 75,0 | 76,7 | — | 79,1 |

## Requisitos de hardware
- VRAM estimada para inferencia: 8,92 GB y 9,81 GB de pesos en GPU para las dos variantes (el embedding del token y la tabla engrama se mantienen en memoria host), más 0,91 GB adicionales si se usa el draft head (`--spec-type draft-mtp`).
- GPU recomendadas: NVIDIA H100 para la mayor velocidad medida (281-299 tokens/s); la información menciona también mediciones en A100.
- GPU consumer: cabe en GPUs de 24 GB (p. ej. RTX 4090) siempre que el resto del sistema disponga de RAM suficiente para el embedding y la tabla engrama en host.
- Opciones de despliegue: llama.cpp (requiere el fork de TernaryNet para los kernels ternarios); formato GGUF compatible con Ollama si el fork/núcleo lo soporta.
- Latencia y throughput: 281-284 tokens/s de decodificación en H100 sin draft head; 291-299 tokens/s con draft head. La versión 8,9 GB es 1,3-1,6 veces más rápida que UD-IQ1_S en llama.cpp oficial según el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos core | Media 6 benchmarks | Velocidad H100 (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| T-Qwen4 8,9 GB | Cuantización ternaria GGUF | 9,21 GB | 81,8 | 281 | Apache 2.0 | Hub HF (TernaryNet) |
| T-Qwen4 9,8 GB | Cuantización ternaria GGUF | 10,13 GB | 83,6 | 284 | Apache 2.0 | Hub HF (TernaryNet) |
| UD-IQ1_S (Unsloth) | Cuantización IQ1_S GGUF | 9,25 GB (antes del 28-12-2026) | 76,3 | 178 | Apache 2.0 | Hub HF (unsloth) |
| Qwen4-35B-A3B (BF16) | Transformer MoE original | ~70 GB | 87,6 | — | Apache 2.0 | Hub HF (Qwen) |

## Limitaciones y advertencias
- La información disponible no detalla sesgos conocidos del modelo ni del proceso de cuantización.
- Riesgo de alucinación inherente a modelos de 35B; en AIME y LiveCodeBench las diferencias frente al original (−4,2 y −10,3) indican pérdida de precisión apreciable en razonamiento largo y generación de código.
- El promedio de seis benchmarks cae notablemente al limitar la salida a 32k tokens (72,5 y 74,7 en las variantes ternarias frente a 80,9 del original), lo que debe tenerse en cuenta en flujos con límites de longitud.
- Requiere el fork de llama.cpp de TernaryNet para aprovechar los kernels ternarios; los pesos en formato estándar GGUF no son intercambiables con llama.cpp oficial sin revisar compatibilidad.
- La versión UD-IQ1_S de referencia fue reemplazada por Unsloth el 28 de diciembre de 2026; las comparativas publicadas no cubren la nueva versión.
- El fichero de codificador visual se distribuye sin cuantizar por separado: la inferencia multimodal requiere ese componente adicional.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen4.
- La nomenclatura "35B" del nombre frente a los 20.480.458.752 parámetros reportados en el Hub puede indicar una discrepancia en la especificación de tamaño.

## Enlaces
- Hugging Face: https://huggingface.co/TernaryNet/T-Qwen4-35B-A3B-GGUF
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Unsloth Qwen4-35B-A3B-GGUF (referencia comparativa): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revisión concreta de UD-IQ1_S citada: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3260a77d6f04ad2a5b227b1915b6a1d148140fad/UD-IQ1_S
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper o blog de TernaryNet sobre la cuantización ternaria: no disponible
- Repositorio del fork de llama.cpp de TernaryNet: no disponible en la información proporcionada

# YTan2000/Qwen4-35B-A3B-TQX

## Resumen

Qwen4-35B-A3B-TQX es una cuantización del modelo MoE Qwen4-35B-A3B (Qwen) realizada por YTan2000, publicada el 25 de diciembre de 2026 en Hugging Face. Emplea el formato propietario TQX de tqLLM basado en TurboQuant, con el objetivo de reducir el modelo original hasta unos 7,82-15,88 GiB de pesos para que pueda ejecutarse en GPU de consumo (8-16 GB) sin renunciar a buena parte de la calidad del modelo base.

El repositorio publica dos variantes: TQX_M (3,89 bits por peso, 15,88 GiB, para GPU de 16 GB o más) y TQX_mini (1,92 bpw, 7,82 GiB, orientada a GPU de 8 GB). Ambas incluyen una tabla de palabras de 21,76 GB que reside en memoria del sistema, recomendándose 32 GB de RAM. El modelo conserva la licencia Apache 2.0 del original.

Es relevante porque muestra una cuantización extrema (por debajo de 2 bits por peso) para un MoE de ~35B parámetros efectivos, con números de rendimiento publicados por el autor (92,1% en HumanEval+, 87,8% en BFCL v3, 80,7% en MMLU-Pro para TQX_M) y velocidades de más de 400 tokens/s en una RTX 3090. La contrapartida es la dependencia estricta de tqLLM 3.8.0 o superior y de GPU NVIDIA; no funciona en Mac, llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Qwen4-35B-A3B); cuantizacion TQX sobre TurboQuant |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | ~3B (según el nombre del modelo base, no confirmado en la información disponible) |
| Longitud de contexto | Hasta 65.536 en TQX_M y 32.768 en TQX_mini según los comandos de ejemplo del autor |
| Tipos de cuantizacion | TQX_M (3,89 bpw, 15,88 GiB) y TQX_mini (1,92 bpw, 7,82 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos partes por variante, librería tqllm) |

## Arquitectura y entrenamiento

Se trata de una cuantización del modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura mixture-of-experts. El proceso de cuantización utiliza TurboQuant en el formato TQX de tqLLM: los pesos se comprimen a 3,89 bpw en TQX_M y a 1,92 bpw en TQX_mini. Según la model card, tras la cuantización el autor ajustó ("tuned") partes de ambos modelos contra el original, sin emplear texto de QuantMark ni para el ajuste ni para la calibración.

La tabla de palabras ("word table", 21,76 GB) proviene sin modificar de ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF y reside en memoria del sistema. La segunda parte del fichero es idéntica para TQX_M y TQX_mini. No se detalla en la información disponible el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO), que corresponde a Qwen.

## Capacidades

- Generación de texto con soporte conversacional (pipeline text-generation).
- Referencia a un modo "thinking" que se puede desactivar; la model card mide velocidad con "thinking off".
- Codificación: evaluado en HumanEval+ (164 preguntas).
- Uso de herramientas: evaluado en BFCL v3 (800 preguntas), con soporte de agentes y tool-use según la tabla de calidad.
- Conocimiento: evaluado en MMLU-Pro (1.400 preguntas).
- Decodificación especulativa mediante dos mecanismos: capa MTP incorporada (`--mtp`) y drafter externo DFlash2 (Q8_0), que el autor reporta más rápido para código, matemáticas, historias y JSON, mientras que `--mtp` es más rápido para resúmenes de textos largos.
- Multilingüe: no disponible.
- Visión: no incluida (la model card indica explícitamente "Vision is not included").

## Casos de uso

- Generación de código en producción: con 92,1% en HumanEval+ y 411 tokens/s en una RTX 3090, la variante TQX_M es adecuada para autocompletado y generación de funciones en estaciones de trabajo con 16 GB de VRAM o más.
- Asistentes con tool calling y flujos de agentes: el 87,8% en BFCL v3 permite usar el modelo como backend de agentes con llamadas a funciones en entornos con GPU de consumo.
- Procesado de documentos largos: con contexto de hasta 65.536 tokens y una velocidad de lectura de 6.315 tokens/s en RTX 3090, es viable para resúmenes y extracción sobre textos extensos (el autor señala que `--mtp` rinde mejor en esta tarea).
- Aplicaciones JSON estructuradas: el rendimiento de 488 tokens/s en JSON en RTX 3090 lo hace apto para pipelines de extracción estructurada y clasificación.
- Despliegue en equipos de gama media: TQX_M en RTX 5060 Ti 16 GB produce 171 tokens/s en código y 206 en JSON, lo que permite servir asistentes locales a un usuario.
- Inferencia en GPU de 8 GB: TQX_mini ofrece 157 tokens/s en código con 7.600 MiB libres en RTX 5060 Ti, pensado para equipos de baja VRAM (aunque el autor no lo ha probado en una GPU real de 8 GB).
- Evaluación e investigación de cuantizaciones extremas: útil para comparar el impacto de 1,92-3,89 bpw en un MoE frente a formatos como FITQ2 o GSQ-RCO.

## Benchmarks y rendimiento

Resultados de calidad publicados por el autor (porcentaje de respuestas correctas; HumanEval+ 164 preguntas, BFCL v3 800, MMLU-Pro 1.400):

| Fichero | Tamaño | Código (HumanEval+) | Herramientas (BFCL v3) | Conocimiento (MMLU-Pro) |
|---|---|---|---|---|
| TQX_M | 15,88 GiB (3,89 bpw) | 92,1 | 87,8 | 80,7 |
| FITQ2 3.75 | ~3,75 bpw | 90,9 | 86,8 | 80,4 |
| GSQ-RCO IQ3_S | ~8 GiB | 89,6 | 88,4 | 79,8 |
| TQX_mini | 7,82 GiB (1,92 bpw) | 90,9 | 85,9 | 76,1 |
| FITQ2 1.75 | ~1,75 bpw | 87,8 | 87,9 | 75,5 |
| UD-IQ1_S | ~8 GiB | 89,0 | 86,5 | 75,0 |

Velocidad (tqLLM 3.8, un usuario, thinking off, mediana de 5-10 respuestas):

| Hardware | Variante | Código (tok/s) | JSON (tok/s) | Historia (tok/s) | Lectura (tok/s) |
|---|---|---|---|---|---|
| RTX 3090 + drafter DFlash2 | TQX_M | 411 | 488 | 209 | 6.315 |
| RTX 5060 Ti 16 GB + MTP | TQX_M | 171 | 206 | 116 | 2.644 |
| RTX 5060 Ti 16 GB + MTP (7.600 MiB libres) | TQX_mini | 157 | 173 | 114 | 2.594 |

El autor advierte que GSQ-RCO IQ3_S escribe un 2-14% más rápido en la misma prueba y que TQX_mini es más lento que UD-IQ1_S (157 frente a 173 tok/s en código en RTX 5060 Ti, y aproximadamente la mitad en RTX 3090). Todas las cifras son ejecuciones propias del autor, no entradas del QuantMark board.

## Requisitos de hardware

- GPU NVIDIA obligatoria; no funciona en Mac.
- VRAM: TQX_M requiere 16 GB o más (pesos de 15,88 GiB); TQX_mini está orientada a 8 GB (pesos de 7,82 GiB), aunque el autor solo la probó con ~7.600 MiB libres en una tarjeta de 16 GB.
- Memoria del sistema: tabla de palabras de 21,76 GB que reside en RAM; el autor recomienda 32 GB de RAM. TQX_mini llegó a usar hasta 15,1 GB de memoria del sistema en un equipo de 32 GB y falló una vez por out-of-memory con un prompt muy largo en una prueba que imitaba un PC de 16 GB.
- GPU mencionadas: RTX 3090, RTX 5060 Ti 16 GB. No se reportan cifras para A100/H100.
- Despliegue: exclusivamente con tqLLM 3.8.0 o superior (`tqserve`). No es compatible con llama.cpp, Ollama, LM Studio ni vLLM.
- Decodificación especulativa: `--mtp` (capa MTP incorporada) o drafter DFlash2 Q8_0 (recomendado en GPU de 24 GB para código, matemáticas, historias y JSON).
- Latencia y throughput: ver tabla de la sección anterior.

## Comparativa con modelos similares

| Modelo | Formato / bpw | Tamaño | Código | Herramientas | Conocimiento | Licencia | Compatibilidad |
|---|---|---|---|---|---|---|---|
| TQX_M | TQX / 3,89 bpw | 15,88 GiB | 92,1 | 87,8 | 80,7 | Apache 2.0 | Solo tqLLM + NVIDIA |
| TQX_mini | TQX / 1,92 bpw | 7,82 GiB | 90,9 | 85,9 | 76,1 | Apache 2.0 | Solo tqLLM + NVIDIA |
| GSQ-RCO IQ3_S | GGUF | ~8 GiB | 89,6 | 88,4 | 79,8 | no disponible | GGUF estándar |
| FITQ2 1.75 | GGUF | ~8 GiB | 87,8 | 87,9 | 75,5 | no disponible | No cargable en tqLLM 3.8.0 (test build) |
| UD-IQ1_S | GGUF | ~8 GiB | 89,0 | 86,5 | 75,0 | no disponible | GGUF estándar |

## Limitaciones y advertencias

- Dependencia estricta de tqLLM 3.8.0 o superior y de GPU NVIDIA; no hay soporte para Mac, llama.cpp, Ollama, LM Studio ni vLLM.
- La tabla de palabras de 21,76 GB se carga en memoria del sistema; sin suficiente RAM los expertos se quedan allí y hay riesgo de out-of-memory con prompts largos (observado en TQX_mini).
- TQX_mini no ha sido probado en una GPU real de 8 GB por el autor.
- La visión del modelo base no está incluida.
- Todos los benchmarks son ejecuciones propias del autor, no están verificados en QuantMark; el propio autor indica que a igual tamaño los resultados quedan dentro del margen de aleatoriedad.
- TQX_mini rinde peor en herramientas (85,9) y conocimiento (76,1) que alternativas de tamaño similar (GSQ-RCO IQ3_S: 88,4 y 79,8), y es más lento generando.
- No se han publicado datos sobre idiomas soportados, sesgos ni tasas de alucinación específicas de este modelo.
- La licencia Apache 2.0 hereda del modelo base, pero el uso comercial está condicionado a la disponibilidad y condiciones del runtime tqLLM.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000/Qwen4-35B-A3B-TQX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime tqLLM: https://tqllm.com
- Tabla de palabras original: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

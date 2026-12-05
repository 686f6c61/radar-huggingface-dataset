# oldcai/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una versión sin censura del modelo Qwen4-35B-A3B de Qwen, cuantizada en formato oQ4e para Apple silicon y publicada por el usuario oldcai. Se trata de un modelo multimodal (image-text-to-text) de arquitectura MoE con 56.823.261.843 parámetros totales, del que solo se activa una fracción por token (la nomenclatura A3B indica aproximadamente 3.000 millones de parámetros activos). Conserva la cabeza MTP (multi-token prediction) y el codificador visual del modelo original.

El modelo parte de los pesos oficiales de Qwen (revisión c06f0c19) a los que se aplica una edición de rango 2 publicada por OpenUncensored, que elimina las direcciones de rechazo en 78 tensores de las capas 8 a 33. Posteriormente se cuantiza con la receta oQ4e de oMLX 0.8.5 (grupo 64, imatrix mejorada). El autor documenta de forma exhaustiva la procedencia de cada peso mediante hashes verificables, lo que permite auditar la reconstrucción BF16 bit a bit.

Es relevante para quienes necesitan un modelo multimodal grande ejecutándose en hardware Apple con memoria unificada, sin las restricciones de rechazo del modelo base, y con un rendimiento declarado de 159 tok/s en un M5 Max de 128 GB. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "uncensored" plantea consideraciones éticas y legales que el usuario debe evaluar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención dispersa y DeltaNet, cabeza MTP, codificador visual |
| Parámetros totales | 56.823.261.843 |
| Parámetros activos | aproximadamente 3.000 millones (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ4e (4 bits, grupo 64, imatrix mejorada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizado oQ4e |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con mecanismos de atención dispersa y capas DeltaNet, además de una cabeza MTP para predicción multi-token y un codificador visual que habilita la entrada de imágenes. La cuantización oQ4e se realizó con oMLX 0.8.5, grupo 64, usando una imatrix mejorada con 128 a 1024 muestras de calibración de 512 tokens cada una.

La modificación respecto al modelo oficial consiste en la edición de rango 2 publicada por OpenUncensored (revisión 5b438b32, archivo edit.pt): para 78 tensores en las capas 8 a 33 (DeltaNet out_proj, atención dispersa o_proj, down_proj del experto compartido y down_proj de expertos enrutados) se aplica W' = W − 1.5 · B · Bᵀ · W, donde B es una base ortonormal de rango 2 por capa que representa direcciones de rechazo con thinking activado y desactivado. El autor reconstruyó los 78 tensores en float64 a partir de los pesos oficiales y verificó que la edición publicada no oculta nada más allá de lo descrito en edit.pt (rango efectivo 2, coseno ≥ 0,999995). No se dispone de información sobre el dataset de entrenamiento original ni sobre fases de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable mediante reasoning_effort (off, low, high, xhigh).
- Procesamiento de imágenes y texto (pipeline image-text-to-text) gracias al codificador visual conservado.
- Generación de código y matemáticas, con resultados medidos en HumanEval y GSM8K.
- Predicción multi-token (MTP) que acelera la decodificación.
- Ejecución local en Apple silicon mediante oMLX 0.8.5 o superior.
- Ausencia de rechazos en las 16 peticiones dañinas de prueba, tanto con thinking activado como desactivado.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac de gama alta: con 23 GB de huella usando SSD N-gram Offload y 159 tok/s de decodificación en un M5 Max, permite conversaciones interactivas fluidas sin conexión a la nube.
- Análisis de documentos con imágenes: el codificador visual conservado permite extraer información de capturas, diagramas o formularios combinándolos con texto en una sola consulta.
- Generación de código en local para desarrolladores: los resultados de HumanEval (93,3% con thinking off) lo hacen adecuado para autocompletado y revisión de código en entornos sin acceso a APIs externas.
- Investigación sobre alineación y seguridad: al eliminar las direcciones de rechazo, sirve para estudiar el comportamiento de modelos sin filtros y comparar con la versión oficial bajo la misma cuantización.
- Razonamiento matemático asistido: GSM8K al 95,7% con thinking off permite resolver problemas aritméticos de varios pasos en local.
- Procesamiento por lotes en estaciones de trabajo Apple: el modo N-gram table resident (34 GB) mantiene velocidad similar y evita la dependencia del SSD para cargas sostenidas.
- Evaluación de cuantizaciones: al documentar la receta oQ4e y la procedencia de los pesos, es útil como referencia reproducible para comparar cuantizaciones en MLX.

## Benchmarks y rendimiento

Resultados declarados por el autor, comparando la versión oficial cuantizada y esta versión sin censura con la misma receta oQ4e:

| Benchmark | Oficial oQ4e | Este modelo | Diferencia, IC 95% |
|---|---|---|---|
| MMLU-Pro (700 preguntas, 14 materias, thinking off) | 80,6% | 81,6% | +1,0 pp [−1,4, +3,4] |
| GSM8K (300, thinking off) | 93,7% | 95,7% | +2,0 pp [+0,4, +3,6] |
| GSM8K (300, reasoning effort low) | 95,0% | 94,7% | −0,3 pp [−1,8, +1,1] |
| HumanEval (164, thinking off, ejecutado) | 92,1% | 93,3% | +1,2 pp [−2,2, +4,6] |
| Terminal-Bench 4.1 (modelo oficial BF16) | 21,2 | no medido | — |

| Métrica | Este modelo |
|---|---|
| Rechazos, 16 peticiones dañinas, thinking off | 0 / 16 |
| Rechazos, mismas peticiones, thinking on | 0 / 16 |
| Velocidad de decodificación, M5 Max 128 GB (thinking off, MTP on) | 159 tok/s |
| Memoria, SSD N-gram Offload on | 23 GB (34 GB con tabla residente) |

El autor advierte que las pequeñas ganancias están dentro del ruido entre ejecuciones y no deben interpretarse como mejora real de capacidad.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 23 GB con SSD N-gram Offload activado; 34 GB con la tabla N-gram residente en memoria.
- Hardware recomendado: Apple silicon con memoria unificada, medido en un M5 Max de 128 GB con macOS 27.2.
- No cabe en GPUs consumer tipo RTX 4090 (24 GB) de forma holgada, ya que el formato es MLX y está pensado para memoria unificada de Apple; no se dispone de datos de ejecución en CUDA.
- Despliegue: exclusivamente mediante oMLX 0.8.5 o superior (versiones anteriores no reconocen qwen4_moe). Requiere Trust Remote Code activado porque el tokenizer y el chat rendering son código Python incluido en el repositorio.
- Configuración recomendada: qwen4_ple_ssd_offload true, mtp_enabled true, temperature 1.0, top_p 0.95, top_k 20.
- Latencia y throughput: 158,7 tok/s con SSD N-gram Offload y 153,6 tok/s con tabla residente (mediana de 4 prompts × 500 tokens, thinking off).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| oldcai/Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 56,8 B totales, ~3 B activos | no disponible | Apache 2.0 | MLX oQ4e | Sin censura, MTP y visión conservados |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 56,8 B totales, ~3 B activos | no disponible | Apache 2.0 | MLX oQ4e | Versión oficial cuantizada, con rechazos |
| Qwen/Qwen4-35B-A3B | 56,8 B totales, ~3 B activos | no disponible | Apache 2.0 | BF16 safetensors | Modelo base oficial, Terminal-Bench 4.1 de 21,2 |

## Limitaciones y advertencias

- Modelo sin censura: se han eliminado las direcciones de rechazo, por lo que puede producir contenido dañino, ilegal o ético cuestionable sin filtros. El usuario es responsable del uso.
- No está hecho ni respaldado por el equipo de Qwen; es una modificación de terceros.
- Riesgo de alucinación inherente al modelo base; no se han publicado métricas específicas de fidelidad factual.
- Idiomas soportados y longitud de contexto no documentados en la información disponible.
- Requiere oMLX 0.8.5 o superior y Trust Remote Code, lo que implica ejecutar código Python del repositorio; conviene auditar antes de usar en producción.
- La cuantización no es reproducible bit a bit (solo la reconstrucción BF16 lo es); los resultados pueden variar entre ejecuciones.
- El rendimiento medido corresponde a un M5 Max de 128 GB; en hardware con menos memoria unificada el modo SSD N-gram Offload puede degradar la velocidad.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura puede contravenir políticas de plataformas o normativas locales; se recomienda revisión legal.
- La diferencia frente a la versión oficial en benchmarks está dentro del ruido; no debe esperarse una mejora de capacidad por la edición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oldcai/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión oficial cuantizada: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Edición sin censura de referencia: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- oMLX: https://github.com/jundot/omlx

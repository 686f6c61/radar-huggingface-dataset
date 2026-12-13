# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable es una compilación cuantizada del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token. La publica el usuario shinmegamiboson, autor del compilador de cuantización LookAtMyQuant, y su objetivo es reducir el peso de los tensores del transformer de 69,06 GB a 14,02 GB en memoria de GPU manteniendo intacta en BF16 de 16 bits la tabla de n-gramas de 40,96 GB que actúa como memoria factual del modelo.

La innovación principal es el uso de decodificadores trellis periódicos personalizados (versión 0.6.2 o superior de lookatmyquant) que comprimen las matrices del transformer mientras preservan la tabla de hechos sin tocar, algo que las cuantizaciones convencionales degradan. Según la model card, esta estrategia reduce la divergencia KL de recuperación factual en 300 ítems estrictamente reservados de 0,5209 a 0,4839 nats por token frente a la variante Compact, y sitúa la precisión global en el 29,00%, frente al 29,67% del modelo BF16 sin tocar y al 28,00% de la variante Compact.

El modelo es relevante porque permite ejecutar un MoE de 35B con calidad cercana al original en una sola GPU de 16 GB, con soporte tanto para Apple Silicon (MLX) como para NVIDIA CUDA, y con un rendimiento en tareas de razonamiento largo (AIME 2025, GPQA Diamond, LiveCodeBench v6) que promedia el 83,30%, en línea con alternativas como IQ3_XXS de ISTA-DASLab (84,59%) o UD-Q2_K_XL de Unsloth (83,02%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con tabla de n-gramas de 160 millones de filas |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LookAtMyQuant v4 con trellis periódico (decodificadores personalizados); tabla de n-gramas en BF16 de 16 bits sin tocar |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors y formato propio de lookatmyquant; repo de 15,1 GB |
| Tamano en disco | 56,03 GB total (14,02 GB de pesos del transformer + 40,96 GB de tabla n-grama BF16 compartida + 1,02 GB de embedding de entrada) |
| Memoria de GPU en inferencia | 14,02 GB (15,06 GB pico medido con KV cache y drafter en H100) |
| Runtime requerido | lookatmyquant >= 0.6.2 (MLX en Apple Silicon, CUDA en NVIDIA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste computacional por paso de decodificación. La contribución de esta ficha no es el entrenamiento del modelo base, sino el proceso de compresión: LookAtMyQuant v4 aplica decodificadores trellis periódicos sobre los tensores del transformer para reducirlos de 69,06 GB a 14,02 GB, mientras mantiene en BF16 de 16 bits la tabla de n-gramas de 40,96 GB y el embedding de entrada de 1,02 GB. La tabla compartida se descarga y cachea una sola vez para todos los niveles `-FullTable`.

La decisión de no cuantizar la tabla de n-gramas es la clave técnica: según la model card, mantenerla intacta reduce la KL de recuperación factual en ítems reservados de 0,5209 a 0,4839 nats por token (-7,1%) y eleva la precisión en PopQA del 40,50% al 42,00% (PopQA raro del 24,44% al 25,56%). El modelo admite decodificación especulativa mediante el drafter Qwen4-35B-A3B-LookAtMyQuant-drafter, que preserva la paridad exacta de tokens greedy con 1,42 tokens por paso de verificación. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de razonamiento multi-paso.
- Razonamiento matemático de competición (evaluado en AIME 2025).
- Razonamiento científico de nivel posgrado (evaluado en GPQA Diamond).
- Generación de código (evaluado en LiveCodeBench v6).
- Recuperación factual de cola larga mediante la tabla de n-gramas de 160 millones de filas.
- Modo de razonamiento extendido con etiquetas think, con soporte de hasta 128.000 tokens de generación en las evaluaciones.
- Decodificación especulativa mediante drafter externo con paridad greedy exacta.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido en entornos educativos: el modelo resuelve problemas de competición (94,00% en AIME 2025) y puede desplegarse en una GPU de 16 GB, lo que permite integrarlo en plataformas de tutoría sin infraestructura de centro de datos.
- Respuesta a preguntas factuales de cola larga: la tabla de n-gramas intacta en BF16 permite recuperar hechos poco frecuentes (PopQA raro al 25,56%) en asistentes de conocimiento especializado donde la precisión factual es crítica.
- Generación de código en pipelines de desarrollo: con un 68,19% en LiveCodeBench v6 y soporte de razonamiento extendido, puede emplearse para autocompletar, revisar o explicar código en herramientas internas de CI/CD.
- Evaluación científica automatizada: su rendimiento en GPQA Diamond (87,71%) lo hace adecuado para asistentes de investigación que requieren razonamiento de nivel posgrado en física, química y biología.
- Despliegue en estaciones de trabajo Apple Silicon: al soportar MLX, puede ejecutarse en Macs con memoria unificada suficiente para los 14,02 GB de pesos más la tabla cacheada, sin GPU dedicada.
- Prototipado de agentes conversacionales multi-turno: la ventana de generación de hasta 128.000 tokens y el modo de razonamiento permiten mantener contexto extenso en diálogos largos, aunque la longitud de contexto total no está documentada.
- Servicio de inferencia de bajo coste: con 60,8 tokens/s medidos en una H100 y 15,06 GB de pico, permite atender cargas moderadas en una sola GPU consumer de gama alta o en una GPU de centro de datos compartida.

## Benchmarks y rendimiento

### Recuperación factual reservada (300 ítems: 200 PopQA + 100 SimpleQA)

| Modelo | Tabla n-grama en disco | KL reservada (nats/tok) | PopQA raro (90) | PopQA total (200) | SimpleQA (100) | Global (300) |
|---|---|---:|---:|---:|---:|---:|
| BF16 sin tocar | 40,96 GB BF16 | 0,0000 | 26,67% | 41,50% | 6,00% | 29,67% |
| **14.0 GB FullTable (este repo)** | **40,96 GB BF16 (compartida)** | **0,4839** | **25,56%** | **42,00%** | 3,00% | **29,00%** |
| 14.0 GB Compact | 6,88 GB v2 (2,66 bits/peso) | 0,5209 | 24,44% | 40,50% | 3,00% | 28,00% |

### Razonamiento largo (GSQ-RCO-eval xhigh, 1.419 completions por tirada, límite de 128.000 tokens)

| Modelo | VRAM (GB) | Disco total (GB) | AIME 2025 (% avg@10) | GPQA Diamond (% pass@1) | LiveCodeBench v6 (% pass@1) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 sin tocar (eval propia) | 69,06 | 111,04 | 96,67% | 87,37% | 71,81% | 85,28% |
| **LookAtMyQuant v4 14.0 GB FullTable (este repo)** | **14,02** | **56,03** | **94,00%** | **87,71%** | **68,19%** | **83,30%** |
| LookAtMyQuant v4 14.0 GB Compact | 14,02 | 21,94 | 95,33% | 87,88% | 72,00% | 85,07% |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 14,03 | 56,50 | 95,00% | 87,54% | 71,24% | 84,59% |
| Unsloth Dynamic 2.0 UD-Q2_K_XL | 16,16 | 27,67 | 93,33% | 86,03% | 69,71% | 83,02% |

### Memoria y velocidad medidas

| Hardware | Backend | VRAM pico (GB) | Velocidad de decodificación (tokens/s) |
|---|---|---:|---:|
| NVIDIA H100 80 GB | CUDA (runtime_cuda, con KV cache, drafter de 51,9 MB y tabla BF16 compartida) | 15,06 | 60,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: 14,02 GB de pesos del transformer; 15,06 GB de pico medidos en H100 incluyendo KV cache, drafter de 51,9 MB y tabla n-grama compartida.
- La tabla n-grama de 40,96 GB se cachea en disco y se transmite con 0 MB de VRAM adicional según la model card, aunque conviene verificar el comportamiento exacto en el runtime.
- GPU recomendadas: NVIDIA H100 80 GB (medido); cualquier GPU CUDA con al menos 16 GB de VRAM debería alojar los pesos, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU consumer de gama alta con 16 GB o más (por ejemplo, RTX 4080/4090), si bien no hay cifras publicadas para estas tarjetas.
- Apple Silicon: soportado mediante MLX, requiere memoria unificada suficiente para los pesos y la caché de la tabla.
- Opciones de despliegue: runtime propio de lookatmyquant (CLI `lamq generate` y API Python `runtime_cuda` / `runtime_mlx`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 60,8 tokens/s de decodificación en H100 80 GB con CUDA; con drafter acoplado se logran 1,42 tokens por paso de verificación manteniendo paridad greedy exacta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM (GB) | Disco (GB) | Media 3 tareas (%) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| **Qwen4-35B-A3B-LookAtMyQuant 14.0 GB FullTable** | 35B totales / 3B activos | no disponible | 14,02 | 56,03 | 83,30 | no disponible | Hugging Face |
| Qwen4-35B-A3B-LookAtMyQuant 14.0 GB Compact | 35B / 3B activos | no disponible | 14,02 | 21,94 | 85,07 | no disponible | Hugging Face |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 35B / 3B activos | no disponible | 14,03 | 56,50 | 84,59 | no disponible | Hugging Face |
| Unsloth Dynamic 2.0 UD-Q2_K_XL | 35B / 3B activos | no disponible | 16,16 | 27,67 | 83,02 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar despliegues con ventanas largas.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial sin consultar el modelo base Qwen/Qwen4-35B-A3B.
- El modelo requiere el runtime lookatmyquant >= 0.6.2; no es compatible con ecosistemas estándar como transformers, vLLM o llama.cpp, lo que limita su integración en producción.
- La tabla n-grama de 40,96 GB debe descargarse y cachearse en disco, elevando el requisito de almacenamiento a 56,03 GB totales.
- La precisión factual global (29,00%) es ligeramente inferior a la del BF16 sin tocar (29,67%), y SimpleQA cae del 6,00% al 3,00%.
- El rendimiento en LiveCodeBench v6 (68,19%) está por debajo del BF16 sin tocar (71,81%) y del Compact (72,00%), con una diferencia pareada de -1,77 ± 1,12 puntos porcentuales, dentro de la varianza de muestreo según la model card.
- Riesgo de alucinación inherente al modelo base; la tabla de n-gramas mitiga pero no elimina los errores factuales.
- No se han publicado datos sobre sesgos, seguridad o robustez adversarial.
- El repositorio tiene 823 descargas y 0 likes, con fecha de creación en diciembre de 2026, lo que sugiere validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Compact (21,94 GB): https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Tabla n-grama BF16 compartida: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16
- Drafter para decodificación especulativa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Repositorio del compilador LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant

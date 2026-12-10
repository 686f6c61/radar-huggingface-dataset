# omko-ai/Inkling-2-Mini-llama_cpp-GGUF

## Resumen

Inkling-2-Mini es un modelo de razonamiento de 26.070 millones de parámetros desarrollado por Thinking Machines Lab, publicado originalmente en formato nativo con soporte de entrada de texto e imagen. Esta ficha corresponde a la compilación GGUF realizada por omko-ai para su ejecución en llama.cpp estándar, una cuantización de baja precisión (2 y 3 bits) pensada para reducir el peso del modelo desde los 20,2 GB del original hasta 9,1 GB sin degradar en exceso la precisión.

La relevancia de esta publicación radica en que demuestra que un modelo de razonamiento de 26B puede ejecutarse en hardware de consumo con pérdidas de precisión medidas y acotadas. El autor reporta que su build IQ2_XXS de 10,1 GB conserva el 83,5 % de la precisión media del modelo original (86,9 %), medida como promedio de seis benchmarks: GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026 y LiveCodeBench v6.

El modelo base soporta una ventana de contexto de 1.048.576 tokens según la configuración de llama.cpp documentada, incluye un codificador de imagen (mmproj en Q8_0) y mantiene capacidades multimodales en la versión cuantizada, con resultados reportados de MMMU-Pro del 66,0 % y ChartQA del 81,0 % para el build IQ2_XXS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de razonamiento; el autor no detalla la arquitectura interna) |
| Parámetros totales | 26.070.385.152 (26,07 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (máximo del modelo en llama.cpp) |
| Tipos de cuantización | IQ2_XXS (10,1 GB), Q2_K (9,1 GB), Q3_K_M (14,5 GB); codificador de imagen en Q8_0 (0,35 GB) |
| Idiomas soportados | no disponible |
| Licencia | OOML (Omko Open Model License) v1.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. El modelo se presenta como un "modelo de razonamiento" de 26B parámetros con capacidad multimodal (texto e imagen), lo que implica la presencia de un codificador visual independiente empaquetado como `mmproj-Inkling-2-Mini-Q8_0.gguf`. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta publicación no reside en el modelo en sí, sino en el proceso de cuantización. El autor aplica imatrix (matriz de importancia) para las cuantizaciones de 2 y 3 bits, lo que permite que el build IQ2_XXS de 10,1 GB alcance un 83,5 % de precisión media frente al 86,9 % del original, superando a otros builds de referencia como bartowski IQ2_XXS (81,4 %, 10,3 GB) o ISTA IQ3_XXS (81,4 %, 10,6 GB). El build Q3_K_M de 14,5 GB alcanza el 85,2 %, muy cerca del original.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) según la configuración de muestreo recomendada (`--temp 1.0 --top-p 1.0 --top-k 0 --min-p 0`).
- Razonamiento matemático y científico: evaluado en AIME 2025, HMMT febrero 2025 y HMMT febrero 2026.
- Generación de código: evaluado en LiveCodeBench v6.
- Conocimiento general y experto: evaluado en MMLU-Pro y GPQA Diamond.
- Entrada de imagen: el repositorio incluye el codificador visual, por lo que `llama-server` acepta imágenes; evaluado en MMMU-Pro y ChartQA.
- Conversación multi-turno: etiquetado como "conversational" y compatible con endpoints OpenAI a través de `llama-server`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: el modo de razonamiento está documentado, pero no se detallan capacidades de agente.
- Capacidades multilingües: no disponible.

## Casos de uso

- Razonamiento científico y técnico en local: el modelo puede resolver problemas de nivel GPQA Diamond y MMLU-Pro ejecutándose en una GPU de consumo con el build IQ2_XXS de 10,1 GB, lo que permite desplegar razonamiento experto sin depender de APIs externas.
- Asistencia matemática y competiciones: con resultados evaluados en AIME 2025 y HMMT, es adecuado para tutoría de matemáticas avanzadas o generación de problemas resueltos, usando el modo de pensamiento para desglosar el razonamiento paso a paso.
- Generación y revisión de código: el modelo se evalúa en LiveCodeBench v6, por lo que puede integrarse en flujos de revisión de código o generación de parches, ejecutándose con `llama-server` y su API compatible con OpenAI.
- Análisis de documentos con gráficos: la inclusión del codificador de imagen y la evaluación en ChartQA (81,0 % en IQ2_XXS) permiten extraer datos de gráficos e imágenes en pipelines de análisis documental.
- Procesamiento de contexto largo: con 65.536 tokens configurados en el ejemplo de ejecución y un máximo de 1.048.576, el modelo sirve para resumir o consultar corpus extensos, como expedientes o documentación técnica, manteniendo el KV cache en 8 bits (11,1 GB a 32.768 tokens en el build IQ2_XXS).
- Despliegue en estaciones de trabajo sin GPU dedicada: el build Q2_K de 9,1 GB funciona en CPU y en GPUs integradas (probado en Intel Arc B390 con Vulkan a 12,8 tok/s), lo que habilita prototipos de razonamiento en portátiles.
- Chat conversacional autoalojado: `llama-server` ofrece una interfaz web y API compatible con OpenAI, adecuada para asistentes internos con requisitos de privacidad.

## Benchmarks y rendimiento

Precisión media sobre seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026, LiveCodeBench v6):

| Build | Tamaño (GB) | Precisión media |
|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 72,7 % |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7 % |
| Omko Q2_K | 9,1 | 77,5 % |
| Omko IQ2_XXS | 10,1 | 83,5 % |
| bartowski IQ2_XXS | 10,3 | 81,4 % |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4 % |
| ISTA IQ3_XXS | 10,6 | 81,4 % |
| Omko Q3_K_M | 14,5 | 85,2 % |
| bartowski Q3_K_M | 14,5 | 82,8 % |
| Modelo original | 20,2 | 86,9 % |

Capacidades multimodales (build IQ2_XXS frente al original):

| Benchmark | IQ2_XXS | Original |
|---|---|---|
| MMMU-Pro | 66,0 % | 70,0 % |
| ChartQA | 81,0 % | 84,0 % |

Velocidad de generación (tokens por segundo, contexto de 8.192 tokens):

| Máquina | Omko IQ2_XXS | Omko Q2_K |
|---|---|---|
| Mac mini, Apple M5 Pro 48 GB (Metal) | 39,6 / 36,4 | 37,9 / 34,9 |
| NVIDIA H200 (CUDA) | 78,8 | no disponible |
| Intel Arc B390, Panther Lake (Vulkan) | no disponible | 12,8 |

## Requisitos de hardware

- VRAM estimada: 10,1 GB para IQ2_XXS, 9,1 GB para Q2_K y 14,5 GB para Q3_K_M, más 0,35 GB del codificador de imagen si se usa entrada visual.
- Memoria a 32.768 tokens de contexto con KV cache en 8 bits: 11,1 GB (IQ2_XXS) y 10,1 GB (Q2_K), medido en Mac.
- GPU recomendadas: NVIDIA H200 (78,8 tok/s con IQ2_XXS), Apple M5 Pro 48 GB (39,6 tok/s), Intel Arc B390 (12,8 tok/s con Q2_K).
- Cabe en GPU de consumo: sí, con 12 GB o más de VRAM para IQ2_XXS y Q2_K; 16 GB o más para Q3_K_M.
- Opciones de despliegue: llama.cpp build b12672 o superior (probado con b12723), `llama-cli`, `llama-server` (API compatible con OpenAI e interfaz web en el puerto 8080) y `llama-bench` para medir velocidad. El autor publica además un build específico para Intel Panther Lake con `omko`.
- Parámetros de ejecución relevantes: `-ngl 99` para descargar todas las capas en GPU, `-c 65536` para evitar que llama.cpp dimensione el contexto al máximo de 1.048.576 tokens, `-ub 64` para mantener pequeño el buffer de cómputo.
- Latencia y throughput: ver tabla de velocidad; el autor recomienda medir con `llama-bench` en cada máquina.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media (6 benchmarks) | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini (original) | 26,07 B | 1.048.576 | 86,9 % | OOML | safetensors |
| Omko IQ2_XXS (esta ficha) | 26,07 B | 1.048.576 | 83,5 % | OOML | GGUF |
| Omko Q3_K_M | 26,07 B | 1.048.576 | 85,2 % | OOML | GGUF |
| bartowski IQ2_XXS | 26,07 B | 1.048.576 | 81,4 % | OOML | GGUF |
| Unsloth UD-Q2_K_XL | 26,07 B | 1.048.576 | 75,7 % | OOML | GGUF |

No se dispone de información sobre modelos de otros autores con los que comparar parámetros, contexto o rendimiento, por lo que la comparativa se limita a las distintas cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- La cuantización a 2 bits introduce una pérdida de precisión medible: 3,4 puntos porcentuales de media en IQ2_XXS y 1,7 puntos en Q3_K_M respecto al original.
- Las capacidades multimodales también se degradan: MMMU-Pro cae 4 puntos y ChartQA 3 puntos en IQ2_XXS.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo de razonamiento, puede generar cadenas de pensamiento plausibles pero incorrectas.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento uniforme fuera del inglés.
- Licencia OOML v1.0: es una licencia "other" con términos propios recogidos en LICENSE y NOTICE; deben revisarse antes de cualquier uso comercial, ya que no es una licencia OSI estándar.
- El contexto máximo de 1.048.576 tokens exige configuración explícita (`-c`) y memoria proporcional; sin ella, llama.cpp reserva buffers para el máximo y puede agotar la VRAM.
- Requiere llama.cpp build b12672 o superior; versiones anteriores pueden no cargar los tensores cuantizados con imatrix.
- El autor solo ha probado los pasos de ejecución en Linux con Vulkan; el soporte en otras plataformas depende de los binarios oficiales de llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build para Intel Panther Lake: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b12723: https://github.com/ggml-org/llama.cpp/releases/tag/b12723
- Thinking Machines Lab en Hugging Face: https://huggingface.co/thinkingmachines

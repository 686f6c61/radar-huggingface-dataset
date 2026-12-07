# precisit/Qwen4-35B-A3B-Text-MLX-4bit

## Resumen

Qwen4-35B-A3B-Text-MLX-4bit es una cuantización de 4 bits en formato MLX del recorrido de texto del modelo Qwen/Qwen4-35B-A3B, publicada por Precisit para su ejecución en Apple Silicon. El paquete incluye únicamente la torre lingüística, el `lm_head` sin atar, el embedding n-gram y los pesos de la cabeza MTP; la torre de visión queda excluida, por lo que se trata de una distribución estrictamente de texto. La nomenclatura "35B" y "A3B" proviene del modelo original y no refleja el recuento real del checkpoint: la partición de texto contiene 56,4 mil millones de parámetros, de los cuales la tabla de embedding n-gram supone la mayor parte de la diferencia.

La arquitectura subyacente es un transformer MoE con componentes híbridos: routers de mezcla de expertos, bloques de hiperconexión, atención dispersa con proyector de indexación y capas DeltaNet con proyecciones `in_proj_a`/`in_proj_b`. El convertidor mantiene en BF16 los routers, las compuertas de expertos compartidos, las normas, las convoluciones 1D y los búferes hash n-gram (en I64), mientras que el resto se cuantiza de forma afín a 4 bits con tamaño de grupo 64, lo que da un tamaño efectivo de 4,509 bits por parámetro.

Su relevancia actual es práctica: permite ejecutar un MoE de gran tamaño en un Mac con memoria unificada de 64 GB, con un rendimiento medido de 74 tokens generados por segundo y un pico de 33 GB de memoria en un M5 Pro. No obstante, requiere una versión de mlx-vlm con soporte para `qwen4_moe` que, en el momento de la publicación, solo estaba disponible en la rama principal del repositorio y no en una release estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa, DeltaNet e hiperconexiones (tipo `qwen4_moe`) |
| Parametros totales | 28.518.123.427 (safetensors del repo); 56,4B en la partición de texto del modelo base |
| Parametros activos | aproximadamente 3B por token (denominación A3B del modelo original; no medido en este paquete) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | afín, 4 bits, tamaño de grupo 64, uniforme; 4,509 bits efectivos por parámetro |
| Idiomas soportados | no disponible (la evaluación de perplejidad cubre inglés y sueco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6 shards, 31.775.670.296 bytes (29,6 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con innovaciones híbridas: routers MoE y compuertas de expertos compartidos que dirigen el cómputo hacia aproximadamente 3B parámetros activos por token, bloques de hiperconexión con pesos de inyección por bloque, un proyector de indexación para atención dispersa y capas DeltaNet con proyecciones específicas. La tabla de embedding n-gram, con 128 shards en el paquete, constituye una parte sustancial del recuento paramétrico total. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO aplicadas por Qwen.

La conversión realizada por Precisit se llevó a cabo con su herramienta `smt`, en flujo con memoria acotada (0,3 GiB de huella para un intermedio BF16 de 105 GiB). El proceso fijó la revisión `c06f0c19`, reconcilió las cabeceras safetensors con el índice (113.646.523.896 bytes, 56.823.261.843 parámetros, exacto), extrajo la partición de texto verificando identidad de bytes en los 1.133 tensores y cuantizó con la política descrita, rederivando y comprobando cada tensor antes de publicar. La carga se validó bajo mlx-vlm en el commit `bb224121`, con los 664 módulos cuantizados instanciados en su nivel declarado.

## Capacidades

- Generación de texto conversacional y continuaciones largas, con plantilla de chat que entiende `enable_thinking` y `reasoning_effort`.
- Razonamiento en modo thinking con esfuerzo configurable (la evaluación usó `reasoning_effort: low`).
- Generación de código: HumanEval+ pass@1 de 0,65 con 20 ítems y semilla 0.
- Razonamiento matemático: GSM8K con 0,95 de acierto en la misma configuración.
- Capacidades multilingües parcialmente evidenciadas: perplejidad medida en inglés y sueco.
- No incluye visión: la torre visual se excluye y mlx-vlm desactiva esa ruta al no encontrar pesos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el paquete cabe en 33 GB de memoria en un equipo con 64 GB unificados y genera a 74 tokens/s, lo que permite mantener diálogos multi-turno fluidos sin conexión a servicios externos.
- Generación de código en el puesto de desarrollo: con HumanEval+ pass@1 de 0,65 en la medición realizada, es adecuado para autocompletado, explicación de fragmentos y generación de tests dentro de un flujo local en Apple Silicon.
- Resolución de problemas matemáticos y verificación de cálculos: el 0,95 en GSM8K lo hace útil para tutoring o comprobación de resultados en entornos educativos.
- Procesamiento por lotes de documentos en inglés y sueco: la perplejidad medida (8,250 y 12,050 respectivamente) permite estimar la calidad esperada en tareas de resumen o extracción sobre esos idiomas.
- Prototipado de investigación en entornos Apple: al ser un MoE con componentes híbridos, sirve para experimentar con atención dispersa y DeltaNet sin necesidad de GPUs dedicadas.
- Evaluación de cuantizaciones: el paquete incluye un manifiesto de empaquetado y comparativas directas con `mlx-community/Qwen4-35B-A3B-4bit-text`, lo que facilita estudios de degradación por cuantización.
- Despliegue de bajo consumo en clústeres de Mac mini: el pico de 33 GB y el rendimiento medido permiten planificar servicios internos de generación de texto con hardware de consumo.

## Benchmarks y rendimiento

Mediciones del autor sobre Mac mini M5 Pro, 64 GB, macOS 27, mlx 0.32.5, decodificación greedy, `reasoning_effort: low`, hasta 2.048 tokens nuevos:

| Metrica | Este paquete | mlx-community/Qwen4-35B-A3B-4bit-text |
|---|---:|---:|
| Perplejidad retenida, EN + SV (169 docs, 217.157 tokens) | 10,690 | 10,567 |
| Perplejidad inglés | 8,250 | 8,231 |
| Perplejidad sueco | 12,050 | 11,860 |
| HumanEval+ pass@1, n = 20 (semilla 0) | 0,65 | 0,55 |
| GSM8K, n = 20 | 0,95 | 1,00 |

Rendimiento en el mismo equipo, prompt de 1.337 tokens, 178 tokens generados, 3 ejecuciones: aproximadamente 1.460 tokens de prompt por segundo en caliente, 74 tokens generados por segundo y 33,0 GB de memoria pico. El autor advierte que la tabla debe leerse como comprobación de cordura y no como ranking: 20 ítems por tarea implican 5 puntos por ítem, y las dos cuantizaciones usan consumidores distintos (mlx-vlm frente a mlx-lm). La diferencia de perplejidad es pequeña pero sistemática (+1,2 % agrupada, +0,2 % en inglés; razón de logaritmos emparejada +0,016, IC bootstrap del 95 % de +0,010 a +0,023) y no se atribuye con certeza, aunque el consumidor es la causa más probable. No se midió referencia en BF16 porque el modelo de texto de 112 GB no cabe en la memoria de los equipos de prueba.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 33,0 GB de pico medidos durante la generación; el payload en disco es de 29,6 GiB.
- Equipo de referencia: Mac mini M5 Pro con 64 GB de memoria unificada y límite de memoria cableada de 56 GB.
- GPU recomendadas: Apple Silicon con al menos 48 GB de memoria unificada; no se documenta ejecución en GPU NVIDIA.
- Cabe en GPU de consumo: no aplica en el sentido habitual; en Apple Silicon, los modelos con 64 GB o más son el objetivo.
- Opciones de despliegue: mlx-vlm en la rama principal (commit `bb224121` o posterior) con mlx 0.32.5; mlx-lm estándar no carga `qwen4_moe` (incidencia ml-explore/mlx-lm#2140 abierta); el paquete está dispuesto para mlx-vlm.
- Latencia y throughput: aproximadamente 1.460 tokens/s de prompt en caliente y 74 tokens/s de generación en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precisit/Qwen4-35B-A3B-Text-MLX-4bit | 28,5B en safetensors; 56,4B en texto del base | no disponible | HumanEval+ 0,65; GSM8K 0,95; 74 tok/s en M5 Pro | Apache 2.0 | Hugging Face, requiere mlx-vlm main |
| mlx-community/Qwen4-35B-A3B-4bit-text | no disponible | no disponible | HumanEval+ 0,55; GSM8K 1,00; perplejidad 10,567 | no disponible en la información | Hugging Face, mlx-lm (rama de la incidencia #2140) |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B en texto | no disponible | no medido en esta información | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El paquete es solo de texto: la torre de visión no está incluida y mlx-vlm la desactiva al no encontrar pesos.
- Requiere mlx-vlm en la rama principal, no una release estable; mlx-lm estándar no carga la arquitectura `qwen4_moe`.
- El tokenizador de referencia tiktoken del repositorio original (con `trust_remote_code`) no está incluido; se usan los ficheros `tokenizer-compat/` de Qwen.
- La cabeza MTP está presente en los pesos, pero mlx-vlm la descarta al cargar, por lo que no aporta decodificación especulativa en este consumidor.
- Los benchmarks se realizaron con 20 ítems por tarea, lo que da una resolución de 5 puntos por ítem y una fiabilidad limitada.
- La perplejidad es ligeramente superior a la de la cuantización de mlx-community (+1,2 % agrupada), de forma sistemática aunque no atribuida; el consumidor es la causa más probable según el autor.
- No se midió referencia en BF16 por falta de memoria en los equipos de prueba, por lo que no hay cota superior de calidad conocida.
- Los idiomas soportados no están documentados; la evidencia empírica se limita a inglés y sueco.
- Riesgo de sesgos y alucinaciones: no disponible en la información proporcionada; se heredan los del modelo base Qwen.
- Licencia Apache 2.0, igual que el modelo base; los pesos son de Qwen y el repositorio contiene un derivado cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-Text-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Incidencia de mlx-lm sobre `qwen4_moe`: https://github.com/ml-explore/mlx-lm/issues/2140
- Visualización de la asignación de bits (TensorLens): https://tensorlens.dev/precisit/Qwen4-35B-A3B-Text-MLX-4bit

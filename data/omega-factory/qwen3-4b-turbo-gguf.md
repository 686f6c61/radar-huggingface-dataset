# Omega-Factory/Qwen3-4B-Turbo-GGUF

## Resumen

Qwen3-4B-Turbo-GGUF es una redistribución cuantizada en formato GGUF del modelo denso Qwen/Qwen3-4B, publicada por Omega-Factory. El modelo base, desarrollado por Alibaba Qwen, cuenta con 4.022.468.096 parámetros y una arquitectura transformer densa de 36 capas, orientada a generación de texto, razonamiento y código.

La aportación de Omega-Factory es un empaquetado con cuantizaciones Q8_0, Q4_K_M e IQ2_M generadas con imatrix, acompañadas de verificación SHA-256 por fichero, evaluación pareada frente a BF16 y comparativas con las cuantizaciones de Unsloth. El objetivo es ofrecer variantes comprimidas con pérdidas de precisión acotadas y medidas, algo relevante para despliegues en local o en servidores con VRAM limitada.

El modelo destaca por su relación tamaño-rendimiento: la variante recomendada Q4_K_M ocupa 2,50 GB en disco (3,22x de compresión frente a los 8,05 GB del BF16) y mantiene métricas cercanas al baseline en ARC-MC y GSM8K, con una caída de 1,60 puntos porcentuales en MATH-500. Soporta una longitud de contexto de 40.960 tokens según la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Densa (transformer), 36 capas, FFN width 9728 |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantización | Q8_0, Q4_K_M (recomendada), IQ2_M |
| Idiomas soportados | Inglés (etiqueta `en` en el Hub y en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen3-4B (revisión `1cfa9a720891`) |
| Tamaño del repositorio | 8,5 GB |
| Tamaño de cada artefacto | Q8_0: 4,28 GB · Q4_K_M: 2,50 GB · IQ2_M: 1,72 GB |
| Método de cuantización | imatrix |
| Plantilla de chat | Verificada (paridad PASS con la del modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen/Qwen3-4B original, un transformer denso de 36 capas con un ancho de FFN de 9728 que no ha sido recortado en el proceso de compresión. No se ha realizado entrenamiento adicional: se trata de una conversión a GGUF con cuantización mediante tablas de importancia (imatrix), manteniendo la plantilla de chat original verificada mediante SHA-256 (coincidencia exacta entre la plantilla de Hugging Face y la embebida en el GGUF).

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento del modelo base, el número de tokens, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de la cuantización más allá del uso de imatrix y de la verificación por SHA-256 de cada artefacto. La model card sí verifica la paridad de la plantilla de chat en seis casos canónicos: single_turn, multi_turn_think, system_user, enable_thinking_true, enable_thinking_false y tool_call_turn.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de varios pasos, incluyendo modo "thinking" (etiquetas think) controlable mediante la plantilla de chat.
- Resolución de problemas matemáticos (evaluado en GSM8K y MATH-500).
- Razonamiento científico y de sentido común (evaluado en ARC-MC).
- Soporte de tool calling y turnos de llamada a herramientas, según los casos canónicos verificados en la plantilla de chat.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Ejecución mediante llama.cpp, llama-server y Ollama.
- Capacidad multilingüe: no disponible (la model card solo declara inglés).

## Casos de uso

- Asistente conversacional en local: el modelo puede gestionar conversaciones multi-turno con hasta 40.960 tokens de contexto, lo que permite mantener historiales largos e instrucciones de sistema extensas sin truncar. Es adecuado para despliegues en estaciones de trabajo con una única GPU consumer o incluso en CPU con la variante Q4_K_M.
- Generación de código asistida en el editor: con 4.000 millones de parámetros y tool calling, puede integrarse en extensiones tipo autocompletado o refactorización, ejecutándose en la máquina del desarrollador con la variante IQ2_M (1,72 GB) o Q4_K_M (2,50 GB).
- Razonamiento matemático en pipelines educativos: los resultados en GSM8K (89,20 % en Q4_K_M) lo hacen utilizable para resolución de problemas aritméticos y explicación paso a paso en aplicaciones de tutoría.
- Clasificación y extracción de información en texto: con una ventana de 40.960 tokens puede procesar documentos largos en una sola pasada, útil para resumen, extracción de entidades o análisis de contratos, siempre en inglés.
- Agentes con uso de herramientas: la plantilla de chat verificada incluye soporte de tool_call_turn, lo que permite construir agentes que invocan APIs o funciones externas en flujos de varios pasos.
- Evaluación y benchmarking reproducible: la model card publica hashes SHA-256 de cada fichero y métricas pareadas frente al BF16 del modelo base, lo que facilita auditar la pérdida de precisión en un pipeline de evaluación propio.
- Despliegue en entornos con VRAM restringida: la variante IQ2_M (1,72 GB) cabe en GPU consumer de gama media y permite servir el modelo con llama-server en un contenedor con presupuesto de memoria ajustado.

## Benchmarks y rendimiento

Evaluación pareada de Omega-Factory sobre 500 ítems por benchmark (1500 en total), temperatura 0, seed 42, contexto 16384, en una NVIDIA A100-SXM4-80GB con llama.cpp `0b144e87cc5a`.

| Variante | ARC-MC | GSM8K | MATH-500 | Tamaño en disco | Compresión | Estado |
|---|---:|---:|---:|---:|---:|---|
| Base BF16 | 91,20 % | 88,60 % | 51,40 % | 8,05 GB | 1,00x | Baseline |
| Q8_0 | 90,80 % (-0,40 pp) | 89,00 % (+0,40 pp) | 51,40 % (+0,00 pp) | 4,28 GB | 1,88x | Casi sin pérdida |
| Q4_K_M (recomendada) | 92,60 % (+1,40 pp) | 89,20 % (+0,60 pp) | 49,80 % (-1,60 pp) | 2,50 GB | 3,22x | Recomendada |
| IQ2_M | 87,60 % (-3,60 pp) | 81,40 % (-7,20 pp) | 46,80 % (-4,60 pp) | 1,72 GB | 4,69x | Por debajo del objetivo (no recomendada) |

Comparativa con Unsloth Qwen3-4B (UD-IQ2_M), mismos ítems de evaluación:

| Benchmark | Omega Factory (IQ2_M) | Unsloth (UD-IQ2_M) | Delta | IC 95 % | Resultado |
|---|---:|---:|---:|---:|---|
| ARC-MC | 87,60 % | 83,00 % | +4,60 pp | [+1,43, +7,92] | Omega Factory |
| GSM8K | 81,40 % | 65,00 % | +16,40 pp | [+12,17, +20,76] | Omega Factory |
| MATH-500 | 46,80 % | 35,20 % | +11,60 pp | [+7,88, +15,52] | Omega Factory |
| Pooled (1500 ítems) | 71,93 % | 61,07 % | +10,87 pp | — | Omega Factory |

Rendimiento medido en una NVIDIA A100-SXM4-80GB, una petición a la vez, 128 tokens generados y 5 ensayos:

| Fichero | Tokens/s mediana | Prompt tok/s | VRAM (MiB) |
|---|---:|---:|---:|
| Q4_K_M | 193,8 | — | — |
| Q8_0 | 173,4 | — | — |
| IQ2_M | 196,9 | 1798,7 | 4497 |

## Requisitos de hardware

- VRAM estimada en inferencia: la model card indica 4.497 MiB para IQ2_M en contexto 16384 con llama.cpp y `-fa on`; el tamaño del fichero (1,72 / 2,50 / 4,28 GB) es uso de disco, no VRAM. Para Q4_K_M y Q8_0 no se publican mediciones de VRAM en la información disponible.
- GPU recomendadas: NVIDIA A100-SXM4-80GB es el hardware de referencia en el que se han medido todos los resultados y velocidades. Dado el tamaño reducido de los artefactos, cualquier GPU consumer con 6-8 GB de VRAM debería ser suficiente para Q4_K_M e IQ2_M con contexto moderado.
- Cabida en GPU consumer: IQ2_M (1,72 GB) y Q4_K_M (2,50 GB) son candidatos claros para GPU de 6-8 GB (RTX 3060, RTX 4060, RTX 4070); Q8_0 (4,28 GB) encaja en GPU de 8 GB o superiores. No hay mediciones específicas en estas tarjetas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (`ollama run hf.co/Omega-Factory/Qwen3-4B-Turbo-GGUF`), y cualquier backend compatible con GGUF. También está marcado como `endpoints_compatible`.
- Latencia y throughput medidos: 193,8 tok/s (Q4_K_M), 173,4 tok/s (Q8_0) y 196,9 tok/s (IQ2_M) en A100-SXM4-80GB; 1798,7 tok/s de prompt en IQ2_M. No hay datos para otras GPU.
- Offload recomendado en la model card: `-ngl 99 -fa on` para offload completo a GPU con Flash Attention.
- Parámetros de muestreo recomendados: temperatura 0,6, top_k 20, top_p 0,95 para chat; temperatura 0,0 y seed 42 para evaluación determinista.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Omega-Factory Qwen3-4B-Turbo (Q4_K_M) | 4,02 B | 40.960 | ARC-MC 92,60 %, GSM8K 89,20 %, MATH-500 49,80 % | Apache 2.0 | Hugging Face (GGUF) |
| Unsloth Qwen3-4B (UD-IQ2_M) | 4,02 B | 40.960 (heredado del base) | ARC-MC 83,00 %, GSM8K 65,00 %, MATH-500 35,20 % (en IQ2_M) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3-4B (BF16) | 4,02 B | 40.960 | ARC-MC 91,20 %, GSM8K 88,60 %, MATH-500 51,40 % | Apache 2.0 | Hugging Face (safetensors) |
| Otras cuantizaciones GGUF de Qwen3-4B | 4,02 B | 40.960 | no disponible | Apache 2.0 | Hugging Face (GGUF) |

La comparativa se ha realizado en la model card únicamente frente a las cuantizaciones de Unsloth (UD-IQ2_M) y al BF16 del base; no se han publicado comparaciones con otras familias de modelos del mismo tamaño.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés, por lo que su uso en castellano u otros idiomas puede degradar la calidad aunque el modelo base multilingüe la soporte; no hay evaluación multilingüe publicada.
- Variante IQ2_M: la propia model card la etiqueta como "por debajo del objetivo (no recomendada)" por sus caídas en GSM8K (-7,20 pp) y MATH-500 (-4,60 pp) respecto al BF16.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al heredarse del modelo base, aplican los sesgos del mismo.
- Alucinación: no se publican tasas de alucinación; como cualquier modelo de 4B, es vulnerable a generar contenido incorrecto, especialmente en tareas de razonamiento largo.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales más allá de las obligaciones habituales de atribución. El enlace a la licencia apunta al LICENSE de Qwen/Qwen3-4B.
- Reputación del repositorio: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el mismo día de la ficha; conviene validar el comportamiento en producción antes de adoptarlo.
- Los benchmarks de la model card son internos (scorer propietario `mym.turbo.scoring.v6`), no resultados públicos independientes.
- La velocidad medida procede de una única máquina (A100-SXM4-80GB) y un patrón de una petición a la vez; no es extrapolable a otros hardware o cargas.
- No hay datos sobre el entrenamiento del modelo base (datos, método de alineación) en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Qwen3-4B-Turbo-GGUF
- Página de release de Omega Factory: https://omega-factory.ai/models/qwen3-4b-turbo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE

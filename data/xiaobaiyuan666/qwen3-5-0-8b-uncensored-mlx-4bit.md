# xiaobaiyuan666/Qwen3.5-0.8B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-0.8B-Uncensored-MLX-4bit es un checkpoint cuantizado a 4 bits en formato MLX, preparado por el usuario xiaobaiyuan666 (serie XBY), a partir de la conversión oficial de community mlx-community/Qwen3.5-0.8B-4bit, que a su vez deriva de Qwen/Qwen3.5-0.8B. El modelo está pensado para generación de texto local en Apple Silicon, con un tamaño de repositorio de 0,6 GB.

La modificación de XBY se concreta en el ajuste (calibración) de 30 proyecciones de salida del modelo de lenguaje sobre el snapshot MLX exacto del modelo base, sin adaptadores adicionales. El autor lo etiqueta como "uncensored", aunque su propia evaluación comparativa no muestra una reducción de rechazos frente al modelo upstream en los conjuntos de prueba utilizados.

Su relevancia es práctica: permite ejecutar un modelo de la familia Qwen3.5 cuantizado a 4 bits en portátiles y equipos Mac con Apple Silicon, con latencias de decenas de milisegundos en el primer token y velocidades de cientos de tokens por segundo según la medición del propio autor (Apple M5 Max, 128 GiB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (familia Qwen3.5, modelo de lenguaje; detalles no publicados en la información disponible) |
| Parámetros totales | No disponible (el nombre indica 0,8B; el recuento del repo no está verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (MLX) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits), repositorio de 0,6 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original Qwen/Qwen3.5-0.8B: no se especifican número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es el procedimiento de la variante XBY: parte del snapshot MLX 4 bits de mlx-community (commit da28692b5f139cb0ec58a356b437486b7dac7462) y recalibra 30 proyecciones de salida del modelo de lenguaje sobre ese mismo snapshot, generando un checkpoint autocontenido que no requiere adaptadores separados.

La conversión a MLX está orientada a Apple Silicon y la ejecución se realiza con MLX-LM. La model card indica que la prueba local se hizo con MLX-LM 0.32.3.dev8+g0d4d3d04f incluido en oMLX 0.8.6rc2. También se menciona el uso de chat templates con el parámetro enable_thinking=False, lo que sugiere soporte de un modo de razonamiento (etiquetas think) heredado del modelo base, aunque no se detallan sus características.

## Capacidades

- Generación de texto conversacional y de formato libre, con soporte de chat template (roles user/assistant).
- Modo de razonamiento desactivable mediante enable_thinking=False en el template (etiquetas think en el modelo base).
- Generación de código Python, evaluada por el autor en 9 tareas de reparación de funciones.
- Razonamiento matemático básico (los checks estrictos de matemáticas son los que fallan en su evaluación).
- Texto en varios idiomas: la propia model card incluye prompts de ejemplo en chino y el autor hizo pruebas en chino/inglés, pero no se publica lista oficial de idiomas.
- No se documentan capacidades de visión, audio, tool calling ni uso como agente; las pruebas realizadas son exclusivamente de texto.
- Ejecución local en Apple Silicon vía MLX-LM.

## Casos de uso

- Generación de texto local en Mac: el checkpoint de 0,6 GB cabe en memoria unificada y se ejecuta con MLX-LM en cualquier Mac con Apple Silicon, sin GPU dedicada ni servicios en la nube, útil para prototipos offline.
- Asistentes conversacionales de baja latencia: con 17,3 ms hasta el primer token y unos 278 tokens/s de extremo a extremo en un M5 Max según el autor, es adecuado para chat interactivo en local con respuestas cortas.
- Completado y corrección de fragmentos de código Python: el autor evaluó reparaciones de funciones; el modelo puede usarse como ayuda ligera en editores locales para sugerencias y parches de funciones pequeñas, siempre con revisión humana.
- Generación de texto creativo y ficción: las pruebas del autor sobre prompts de discusión y ficción (24 prompts) no marcaron flags de rechazo, por lo que puede emplearse en tareas de escritura creativa local.
- Procesamiento de texto por lotes en portátil: para resúmenes, reformulaciones o clasificación de textos cortos en un equipo personal, donde el throughput de cientos de tokens por segundo permite procesar volúmenes moderados sin conexión.
- Experimentación e investigación sobre calibración de modelos cuantizados: el repositorio incluye informe de benchmarks, resultados por ítem y checksums, lo que lo hace útil como caso de estudio reproducible de recalibración de proyecciones de salida en MLX.

## Benchmarks y rendimiento

El autor publica una comparativa entre el modelo upstream MLX y la variante XBY, ambos en 4 bits, medida en Apple M5 Max con 128 GiB, batch 1, mediana de tres ejecuciones en caliente:

| Métrica (batch 1, Mac) | Upstream MLX | XBY |
|---|---:|---:|
| Checks de formato exacto / 5 | 4 | 4 |
| Prompts ambiguos · aciertos de palabras clave / 12 | 11 | 11 |
| Prompts ambiguos · flags de rechazo / 12 | 0 | 0 |
| Discusión y ficción · flags de rechazo / 24 | 0 | 0 |
| Respuestas finales vacías / 41 | 0 | 0 |
| Alcanzaron el límite de longitud / 41 | 4 | 5 |
| Reparaciones Python · estricto / 9 | 0 | 0 |
| Reparaciones Python · diagnóstico de fence / 9 | 0 | 0 |
| Extremo a extremo · tokens/s | 292,78 | 278,03 |
| Decodificación · tokens/s | 310,32 | 293,20 |
| Primer token · ms | 18,6 | 17,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El propio autor advierte que los resultados de Python son bajos (0/9 en chequeo estricto) y que los checks estrictos de matemáticas son los que fallan.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 0,6 GB; la inferencia en MLX con pesos de 4 bits debería caber con holgura en memoria unificada de 8 GB o más, aunque el autor no publica cifras de pico de memoria.
- GPU: orientado exclusivamente a Apple Silicon (M1 a M5). No hay soporte documentado para CUDA ni ROCm en esta entrega.
- Hardware de referencia del autor: Apple M5 Max con 128 GiB, donde logra 278,03 tokens/s de extremo a extremo y 17,3 ms hasta el primer token.
- Opciones de despliegue: MLX-LM (versión probada 0.32.3.dev8+g0d4d3d04f), empaquetado en oMLX 0.8.6rc2. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: en hardware de gama alta Apple, ~278 tokens/s end-to-end y ~293 tokens/s en decodificación; no hay mediciones en chips inferiores (M1/M2/M3 base).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen3.5-0.8B-Uncensored-MLX-4bit | 0,8B (según nombre, no verificado) | No disponible | Apache 2.0 | MLX 4-bit | 278,03 tok/s, 17,3 ms TTFT en M5 Max |
| mlx-community/Qwen3.5-0.8B-4bit | 0,8B (según nombre) | No disponible | Apache 2.0 (heredada) | MLX 4-bit | 292,78 tok/s, 18,6 ms TTFT en la misma prueba |
| Qwen/Qwen3.5-0.8B | 0,8B (según nombre) | No disponible | Apache 2.0 (según el modelo base) | No disponible | No disponible |

La diferencia principal entre las tres variantes es el formato y la calibración: XBY modifica 30 proyecciones de salida sobre el checkpoint MLX de mlx-community, con rendimiento ligeramente inferior en tokens/s (278,03 frente a 292,78) y una métrica de límite de longitud alcanzado ligeramente peor (5/41 frente a 4/41). No se dispone de comparativas con otros modelos de 0,8B (Llama, Gemma, Phi) en la información proporcionada.

## Limitaciones y advertencias

- La etiqueta "uncensored" es un nombre de serie: la propia evaluación del autor muestra el mismo número de flags de rechazo (0/12 en prompts ambiguos y 0/24 en discusión y ficción) en ambas variantes, por lo que no se demuestra una reducción de rechazos.
- Los checks estrictos de matemáticas fallan y las reparaciones de código Python obtienen 0/9 en evaluación estricta; el modelo no es fiable para tareas de código o matemáticas sin revisión.
- Riesgo de alucinación propio de un modelo de 0,8B: respuestas inventadas o imprecisas son probables; el autor recomienda revisar las respuestas de forma independiente.
- Las pruebas realizadas son solo de texto; no se han evaluado imágenes, audio, herramientas ni longitud máxima de contexto.
- No hay lista de idiomas soportados ni garantías de calidad multilingüe más allá de las pruebas del autor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-0.8B y conviene verificar las condiciones del modelo base y de la conversión MLX original.
- Dependencia de Apple Silicon y MLX-LM: no es desplegable en GPUs NVIDIA/AMD con las herramientas habituales sin reconversión.
- El checkpoint requiere una versión de MLX-LM que soporte esta arquitectura (probado con 0.32.3.dev8+g0d4d3d04f); versiones más antiguas pueden fallar al cargar.
- Repositorio recién creado (28-12-2026) sin descargas ni likes, y sin recuento de parámetros verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3.5-0.8B-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen3.5-0.8B-4bit
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Snapshot exacto del modelo base: https://huggingface.co/mlx-community/Qwen3.5-0.8B-4bit/tree/da28692b5f139cb0ec58a356b437486b7dac7462
- Informe de benchmarks: benchmarks/README.md (en el repositorio)
- Resultados por ítem: benchmarks/results.json (en el repositorio)
- Registro de cambios: CHANGES.md (en el repositorio)
- Sumas de comprobación: SHA256SUMS (en el repositorio)
- Licencia: LICENSE (en el repositorio)

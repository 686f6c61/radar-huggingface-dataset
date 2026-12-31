# reaperdoesntknow/gemma-270m-math-reasoner

## Resumen

`reaperdoesntknow/gemma-270m-math-reasoner` es un ajuste fino (fine-tune) del modelo `google/gemma-3-270m` con 268.098.176 parámetros totales, entrenado para generar razonamiento matemático paso a paso. Lo publica el usuario `reaperdoesntknow` (bajo Convergent Intelligence LLC) como checkpoint experimental, y su propio autor lo presenta como artefacto de investigación más que como modelo de producción.

El modelo emplea la arquitectura `gemma3_text` (transformer decoder-only) y se distribuye en formato safetensors para la librería `transformers`, con licencia Apache 2.0. El objetivo declarado del ajuste es estudiar hasta qué punto el entrenamiento en formato de razonamiento se transfiere a escala muy pequeña (270M parámetros).

Su relevancia actual es doble: por un lado, es un caso de estudio sobre format-training en modelos diminutos; por otro, funciona como línea base (baseline) frente a destilaciones mayores. El autor anuncia una variante planificada de 1B parámetros. El checkpoint acumula 2766 descargas y 0 likes en el Hub, con lo que su validación independiente es escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer decoder-only) |
| Parámetros totales | 268.098.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; sin variantes GGUF publicadas en la información disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del checkpoint base `google/gemma-3-270m`, un transformer decoder-only de 268 millones de parámetros. El autor indica que el ajuste se realizó para que el modelo produzca cadenas de razonamiento matemático explícitas (paso a paso) antes de dar una respuesta final.

La información disponible sobre el entrenamiento está incompleta: la model card deja sin completar las secciones de datos (`dataset(s) / trace source`), método (`SFT / distillation`, épocas, `lr`) y hardware empleado, mediante comentarios vacíos tipo `<!-- fill in -->`. Por tanto, no se puede confirmar ni el dataset de entrenamiento, ni el número de tokens, ni si hubo RLHF o DPO. Lo que sí se afirma explícitamente es que el entrenamiento buscaba imitar la **forma** del razonamiento (escribir pasos y converger a una respuesta), no necesariamente acertar en la aritmética.

## Capacidades

- Generación de texto conversacional mediante `apply_chat_template` (etiqueta `conversational` en los metadatos).
- Razonamiento matemático en formato de cadena de pasos: el modelo despliega el procedimiento antes de la respuesta final.
- Resolución de problemas aritméticos de una o varias etapas, con fiabilidad muy limitada: el autor advierte que a 270M "a menudo no puede sostener la aritmética" y produce cadenas con apariencia segura que fallan a mitad de camino.
- Ajuste al formato de chat y a la generación con `max_new_tokens` según el ejemplo de la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso tipo agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles declaradas (campo de idiomas vacío).
- Capacidades especiales (modo de pensamiento explícito con etiquetas, visión, audio): no disponible.

## Casos de uso

- **Estudio de transferencia de formato de razonamiento a pequeña escala**: este es el uso declarado del autor. Sirve para investigar si el entrenamiento tipo "step-by-step" puede impartirse a un modelo de 270M y qué límites encuentra, mediante experimentos controlados frente al base `google/gemma-3-270m`.
- **Línea base (baseline) para destilaciones mayores**: al publicar resultados de razonamiento en problemas matemáticos, sirve de punto de partida para medir cuánto mejora una versión de 1B o superior con el mismo método.
- **Experimentos en dispositivos de borde y on-device**: por su tamaño (268M parámetros, repo de 1,1 GB) puede ejecutarse en dispositivos con poca memoria o en entornos sin GPU dedicada, útil para pruebas de viabilidad de inferencia local de razonamiento matemático, aunque con precisión baja.
- **Evaluación de fallos de aritmética en modelos pequeños**: útil para construir taxonomías de error (cuándo y por qué una cadena parece correcta pero falla), y para diseñar mitigaciones como verificación externa.
- **Investigación de metodologías de entrenamiento de razonamiento**: al documentar abiertamente sus resultados (aunque incompletos), permite reproducir el ajuste de `gemma-3-270m` en problemas matemáticos y comparar pipelines.
- **Pruebas de integración con `transformers`/TGI**: el modelo está publicado como `text-generation-inference` y `endpoints_compatible`, por lo que puede servir como banco de pruebas para pipelines de servido de endpoints con modelos Gemma pequeños antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La sección de evaluación de la model card empieza con "Not yet formally evaluated" y deja una plantilla sin completar para un subconjunto de GSM8K. No hay números de MMLU, GSM8K, HumanEval ni similares que reportar; únicamente la advertencia cualitativa del autor de que el modelo aprende la forma del razonamiento pero falla a menudo en la aritmética.

## Requisitos de hardware

- **VRAM estimada en inferencia**: con 268M parámetros en FP16/BF16 se requieren aproximadamente 0,5–0,7 GB de pesos, más la memoria de activaciones y KV cache. En cuantización de 8 bits, alrededor de 0,3–0,4 GB; en 4 bits, en torno a 0,2 GB. No hay cifras oficiales publicadas, solo estimaciones a partir del recuento de parámetros.
- **GPU recomendadas**: el modelo es lo bastante pequeño para ejecutarse en cualquier GPU consumer reciente (RTX 4090, RTX 3090, RTX 4060, incluso iGPU o CPU con memoria suficiente). Para servido con `text-generation-inference` o vLLM no requiere tarjetas de datacenter (A100, H100 no son necesarias).
- **¿Cabe en GPU de consumo?** Sí, en todas las GPU consumer actuales con al menos 2 GB de VRAM, y con cuantización es viable en dispositivos de muy baja memoria.
- **Opciones de despliegue**: la model card solo muestra `transformers` (`AutoTokenizer`, `AutoModelForCausalLM`). No hay publicación de pesos GGUF ni Ollama en la información disponible, aunque los metadatos incluyen `text-generation-inference` y `endpoints_compatible`, por lo que se puede servir vía TGI si se prepara el deployment correspondiente.
- **Latencia y throughput estimados**: no disponibles; no hay mediciones reportadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-270m-math-reasoner | 268M | no disponible | Entrenado en formato paso a paso, precisión no medida; autor advierte de fallos aritméticos frecuentes | Apache 2.0 | Hugging Face (checkpoint experimental) |
| google/gemma-3-270m (base) | 268M | no disponible | no entrenado específicamente en formato de razonamiento paso a paso | Apache 2.0 | Hugging Face (modelo base) |
| Variante 1B anunciada por el autor | ~1B (planificada) | no disponible | no disponible | no disponible | no publicada |
| Otras destilaciones del mismo autor (Gemma-3-270m-Opus-Distil) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa fiable se limita al base `google/gemma-3-270m`, dado que son el mismo esqueleto de parámetros y licencia, y la diferencia introducida por el ajuste es la salida en formato paso a paso. No hay benchmarks públicos de ninguno de los dos en la información disponible para cuantificar la mejora.

## Limitaciones y advertencias

- **Fiabilidad aritmética muy baja**: el propio autor indica que a 270M el modelo "a menudo no puede mantener la aritmética" y genera cadenas de razonamiento que se equivocan a mitad de camino, especialmente en problemas de varias etapas.
- **Checkpoint experimental, no de producción**: la model card lo describe explícitamente como artefacto de investigación y no como modelo de matemáticas para producción.
- **Riesgo de alucinación**: el formato de razonamiento paso a paso puede producir respuestas de apariencia convincente pero incorrectas, además de posibles "alucinaciones" de pasos inexistentes.
- **Metadatos de entrenamiento incompletos**: no se declaran dataset, método, ni hardware; esto limita la reproducibilidad y la evaluación de sesgos introducidos por los datos.
- **Sesgos conocidos**: no hay información sobre sesgos en la documentación disponible; en cualquier caso, los sesgos heredados de `gemma-3-270m` no han sido analizados en esta versión.
- **Idiomas**: el campo de idiomas está vacío en el Hub y la model card no especifica capacidades multilingües; no se recomienda asumir soporte de idiomas distintos del inglés más allá de lo que herede del base.
- **Contexto**: no se declara longitud de contexto; debe verificarse experimentalmente antes de usarlo en tareas que dependan de ventana larga.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene verificar las condiciones heredadas del base `google/gemma-3-270m` y no confundir la licencia de este checkpoint con la licencia del modelo original de Google.
- **Escasa validación externa**: 0 likes y 2766 descargas en el Hub; el autor no ha completado la sección de evaluación, por lo que no hay evidencia independiente de su rendimiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/reaperdoesntknow/gemma-270m-math-reasoner
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Otros modelos del autor:
  - https://huggingface.co/reaperdoesntknow/Gemma-3-270m-Opus-Distil
  - https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
  - https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
  - https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Papers, blogs y repos adicionales: no disponibles en la información proporcionada.

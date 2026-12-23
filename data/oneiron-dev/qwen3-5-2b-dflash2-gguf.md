# oneiron-dev/Qwen3.5-2B-DFlash2-GGUF

## Resumen

Qwen3.5-2B-DFlash2-GGUF es un modelo borrador (draft model) en formato GGUF publicado por oneiron-dev para acelerar la inferencia del modelo base Qwen/Qwen3.5-2B mediante decodificación especulativa en llama.cpp. No es un modelo de propósito general: su única función es proponer bloques de hasta 7 tokens candidatos que el modelo objetivo verifica en un solo paso, aceptando los que coinciden. Según el autor, esta configuración reduce el tiempo de generación en un factor de 1,50x en su benchmark.

El artefacto tiene 555.668.480 parámetros en sus metadatos del Hub y un repositorio de 3,2 GB. Requiere aproximadamente 1,3 GB de VRAM adicionales sobre lo que consume Qwen3.5-2B. La model card lo marca explícitamente como **superseded**: el 14 de diciembre de 2026 fue reemplazado por oneiron-dev/Qwen3.5-2B-DSpark-GGUF, que midió 1,57x frente a los 1,50x de esta versión, aunque ambas cifras provienen de ejecuciones de test separadas.

Su relevancia es acotada pero concreta: para desarrolladores que sirven Qwen3.5-2B en llama.cpp a un único usuario con latencia dominada por la decodificación, un drafter compatible puede mejorar el throughput sin cambiar el modelo objetivo ni la calidad de las respuestas (salvo desempates).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador para decodificacion especulativa sobre Qwen3.5-2B) |
| Parametros totales | 555.668.480 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | Q4_0-mix (archivo principal `qwen3.5-2b-dflash2-d2t98k-Q4_0-mix.gguf`) |
| Idiomas soportados | en, ja (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del borrador ni sobre su proceso de entrenamiento: la model card no documenta capas, tipo de transformer, número de tokens de entrenamiento ni si hubo ajuste con RLHF o DPO. Lo único documentado es su papel funcional: es un drafter que se ejecuta junto a Qwen3.5-2B y genera propuestas de hasta 7 tokens (`--spec-draft-n-max 7`), que el modelo objetivo valida en un paso de atención.

La innovación técnica destacable es el tipo de especulación `draft-dflash2`, soportado por builds recientes de llama.cpp mediante el flag `--spec-type draft-dflash2`. El archivo recomendado es `qwen3.5-2b-dflash2-d2t98k-Q4_0-mix.gguf`. Para muestreo no greedy, la model card indica añadir `--spec-draft-sampling probabilistic`. La decodificación especulativa con verificación en bloque puede alterar desempates entre tokens cercanos, por lo que la redacción de Qwen puede variar respecto a la generación sin borrador incluso con decodificación greedy.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen3.5-2B (hasta 7 tokens por paso de borrador).
- Aceleración de la decodificación en llama.cpp: 1,50x medido en el benchmark del autor.
- Compatibilidad exclusiva con Qwen3.5-2B; no funciona con otros modelos objetivo.
- Funciona en modo greedy y, con `--spec-draft-sampling probabilistic`, también con muestreo no greedy.
- No es un modelo conversacional ni de razonamiento por sí mismo: no genera respuestas finales de forma autónoma.
- Capacidades multilingües: no aplica de forma directa; los idiomas declarados (en, ja) corresponden al modelo base.
- No dispone de tool calling, function calling, visión, audio ni modo de razonamiento propios.

## Casos de uso

- **Servicio de chat de un solo usuario con Qwen3.5-2B en llama.cpp**: añadir el drafter con `--spec-type draft-dflash2 --spec-draft-n-max 7` reduce el tiempo por token en un 33 % (de 379,29 a 569,85 tokens/s en el benchmark del autor), adecuado para asistentes locales o prototipos de baja concurrencia.
- **Generación de código o matemáticas en local**: la model card reporta hasta 2,384x de aceleración en prompts de matemáticas, por lo que el drafter es especialmente útil en cargas de trabajo con respuestas largas y predecibles como resolución de problemas o generación de código.
- **Evaluación y benchmarking de pipelines de inferencia**: permite comparar configuraciones de llama.cpp con y sin decodificación especulativa sobre un modelo fijo (Qwen3.5-2B) usando el mismo prompt set (MT-Bench, 80 prompts, greedy).
- **Despliegue en GPU consumer con VRAM ajustada**: el drafter añade unos 1,3 GB de VRAM sobre Qwen3.5-2B; en una RTX 4090 el pico medido fue de 3086 MiB, lo que deja margen para el modelo objetivo y la caché KV cuantizada (`--cache-type-k q8_0 --cache-type-v q8_0`).
- **Aplicaciones interactivas con latencia sensible**: para tareas de autocompletado, resumen o reescritura de texto donde el usuario espera respuesta en streaming, el aumento de tokens/s se traduce directamente en menor tiempo hasta el primer token completo.
- **Investigación sobre decodificación especulativa**: sirve como caso de estudio reproducible de un drafter GGUF con verificación en bloque, incluyendo el análisis de cómo los desempates entre tokens pueden cambiar la salida del modelo objetivo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (RTX 4090, un usuario, 80 prompts de MT-Bench, decodificación greedy, tasas ponderadas en los ajustes de benchmark, no en los valores por defecto del servidor):

| Metrica | Qwen3.5-2B solo | Qwen3.5-2B + DFlash2 | Mejora |
|---|---|---|---|
| Throughput (tokens/s, ponderado) | 379,29 | 569,85 | 1,50x |
| Pico de VRAM (MiB) | no disponible | 3086 | no disponible |
| Aceleracion en prompts de matematicas | no disponible | no disponible | 2,384x |
| Aceleracion en prompts de humanidades | no disponible | no disponible | 1,115x |
| Aceleracion con DSpark (modelo sucesor) | no disponible | no disponible | 1,57x (test separado) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, ya que el drafter no es un modelo evaluable de forma independiente.

## Requisitos de hardware

- **VRAM estimada**: aproximadamente 1,3 GB adicionales sobre lo que ocupe Qwen3.5-2B en la GPU; pico total medido de 3086 MiB en el benchmark del autor con Qwen3.5-2B Q4_K_M y caché KV en q8_0.
- **GPU recomendadas**: RTX 4090 (configuración de referencia del benchmark). No hay datos publicados para A100, H100 u otras GPU.
- **GPU consumer**: cabe en tarjetas con al menos ~4 GB de VRAM libre tras cargar el modelo objetivo en Q4_K_M; no se han publicado pruebas en GPUs de gama media o baja.
- **Opciones de despliegue**: llama.cpp (`llama-server`) con soporte para `--spec-type draft-dflash2`; el ejemplo oficial usa `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dflash2 --spec-draft-n-max 7 --spec-draft-p-min 0 --port 18080`. No se documenta soporte en vLLM, TGI ni Ollama.
- **Latencia y throughput estimados**: 569,85 tokens/s ponderados con el drafter frente a 379,29 tokens/s sin él, para un único usuario en RTX 4090.
- **Nota de concurrencia**: la model card advierte de que el borrador suele acelerar el caso de un solo usuario; para servir a varios usuarios puede ser más rápido usar decodificación por lotes sin drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3.5-2B-DFlash2-GGUF (este) | 555.668.480 | no disponible | 1,50x sobre Qwen3.5-2B (569,85 tokens/s) | Apache 2.0 | Superseded |
| Qwen3.5-2B-DSpark-GGUF | no disponible | no disponible | 1,57x sobre Qwen3.5-2B (test separado) | no disponible | Sucesor recomendado |
| Qwen3.5-2B (modelo objetivo) | no disponible | no disponible | 379,29 tokens/s sin drafter | no disponible | Base |

No se dispone de información sobre otros drafters comparables para Qwen3.5-2B en la información proporcionada.

## Limitaciones y advertencias

- **Modelo obsoleto**: la model card lo marca como superseded desde el 14 de diciembre de 2026; el autor recomienda usar Qwen3.5-2B-DSpark-GGUF, que midió más rápido (1,57x frente a 1,50x), aunque ambas cifras proceden de ejecuciones separadas y la diferencia no debe interpretarse como exacta.
- **Compatibilidad restringida**: solo funciona con Qwen3.5-2B; no es utilizable con otros modelos objetivo.
- **Cambios en la salida**: la verificación de varios tokens a la vez puede alterar desempates entre tokens cercanos, de modo que la redacción de Qwen puede diferir de la generación sin borrador incluso con decodificación greedy. Si se necesita exactamente el texto que produce Qwen por sí solo, hay que prescindir del drafter.
- **Ganancia dependiente del prompt**: Qwen3.5-2B ya es rápido por sí mismo; la mejora varía entre 1,115x en prompts de humanidades y 2,384x en matemáticas.
- **Concurrencia**: para servir a múltiples usuarios, la decodificación por lotes puede ser más rápida que el drafter.
- **Requisito de versión**: necesita una build de llama.cpp que incluya `--spec-type draft-dflash2`; versiones anteriores no lo soportan.
- **Sesgos y alucinación**: no hay información específica sobre sesgos del drafter; al no generar respuestas finales, el riesgo de alucinación recae en el modelo objetivo, no en este artefacto.
- **Licencia**: Apache 2.0, permisiva para uso comercial, sin restricciones adicionales documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-2B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo sucesor: https://huggingface.co/oneiron-dev/Qwen3.5-2B-DSpark-GGUF
- GGUF de Qwen3.5-2B usado en el ejemplo: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3.5-2B-DFlash2-GGUF/resolve/main/oneiron-release.json

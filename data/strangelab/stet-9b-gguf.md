# strangelab/stet-9b-GGUF

## Resumen

Stet-9B GGUF es la versión cuantizada y lista para inferencia local del modelo Stet-9B, un editor de prosa en inglés desarrollado por strangelab. El modelo está especializado en dos tareas concretas: reescribir texto en inglés y transformar notas fuente en párrafos coherentes, manteniendo fidelidad estricta a los hechos y matices del material original. Se distribuye como par de ficheros GGUF para llama.cpp: un editor principal en cuantización Q4_K_M y un adaptador LoRA auditor en F16 que verifica la salida contra la fuente.

El sistema funciona en dos pasadas: el editor redacta un borrador y el auditor lo contrasta con el texto de entrada, devolviendo un veredicto (PASS, PASS (restraint), UNVERIFIED) y, opcionalmente, una versión corregida. Ambos componentes se cargan en un único servidor llama.cpp, lo que permite ejecutar el flujo completo en hardware de consumo. La reducción de peso frente a los shards originales en BF16 es notable: de 18,07 GB a 5,71 GB en el par GGUF, un 68,4 % menos.

El modelo base es de tipo transformer con arquitectura Qwen3_5TextModel (según el proceso de conversión documentado), con 9B parámetros nominales. La licencia Apache 2.0 y el soporte exclusivo de inglés lo orientan a herramientas de edición, copyediting y redacción asistida en entornos donde la fidelidad a la fuente es crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3_5TextModel según el proceso de conversión) |
| Parametros totales | 9B (nominal); 40.108.032 en el recuento del repo safetensors del base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración recomendada en el servidor) |
| Tipos de cuantizacion | Q4_K_M (editor); F16 (adaptador auditor LoRA) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (editor Q4_K_M y auditor F16); base original en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base Stet-9B es un transformer de 9B parámetros construido sobre la arquitectura Qwen3_5TextModel, según se desprende del script de conversión documentado (el conversor aplica un ajuste sobre `Qwen3_5TextModel._SHARED_INPUT_MERGES` para mantener separados los targets del LoRA entrenado). El sistema se compone de dos piezas: un editor principal y un adaptador LoRA auditor de 200 matrices objetivo (400 tensores en F16, 80,2 MB). El adaptador se activa con escala cero en peticiones de edición y escala uno en peticiones de auditoría, de modo que un único servidor alterna entre ambos roles.

La conversión a GGUF se realizó con llama.cpp en el commit `4f9c6e7b` (release b13088) y Transformers 5.22.2. El editor se exportó a BF16 GGUF con `--no-mtp` y después se cuantizó a Q4_K_M con `llama-quantize`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El ajuste fino se realizó mediante LoRA sobre el modelo base, con prompts publicados para las tareas de edición y auditoría. La generación recomendada es greedy, con thinking desactivado y un límite de 512 tokens generados por pasada.

## Capacidades

- Reescritura de prosa en inglés con restricción de fidelidad a la fuente (source-faithful rewriting).
- Transformación de notas fuente en párrafos coherentes preservando cifras, tamaños y recomendaciones.
- Copyediting y corrección de estilo con conservación de matices y cualificaciones.
- Edición factual: el auditor contrasta el borrador con el texto original y detecta desviaciones materiales.
- Flujo de dos pasadas editor + auditor con veredicto automático (PASS, PASS (restraint), UNVERIFIED).
- Modo de una sola pasada (`--no-verify`) para edición rápida sin auditoría.
- Salida estructurada opcional en JSON con primer borrador, auditoría cruda, texto final, motivo de finalización, recuentos de tokens y tiempo transcurrido.
- Detección de copia exacta bajo la regla de restricción de copyedit publicada, que devuelve PASS (restraint) sin ejecutar auditoría.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Edición de documentación técnica en inglés: el modelo reescribe párrafos preservando especificaciones, cifras y advertencias, y el auditor verifica que no se han alterado datos críticos antes de publicar.
- Redacción de notas a prosa para guías de producto: a partir de notas dispersas (por ejemplo, tamaños de modelos y recomendaciones de GPU) genera un párrafo único y coherente, como demuestra el ejemplo de la model card con cifras de 210 MB, 620 MB y 2,7 GB.
- Copyediting en pipelines editoriales: integrado en un servidor llama.cpp local, permite procesar borradores por lotes con veredicto automático y revisión humana solo de los casos UNVERIFIED.
- Asistencia a redactores no nativos: tighten de párrafos y conservación de cualificaciones, con salida a stdout y veredicto a stderr para integración en scripts.
- Verificación factual de borradores generados por otros sistemas: el auditor LoRA puede contrastar un texto contra su fuente y devolver una pasada corregida cuando detecta desviaciones.
- Despliegue en estaciones de trabajo sin GPU dedicada: el par Q4_K_M + auditor F16 cabe en memoria de un Apple M4 con Metal (arranque de 1,03 s y edición más auditoría de 6,63 s en el ejemplo documentado).
- Prototipado de herramientas de escritura offline: al usar solo la biblioteca estándar de Python en el cliente y un binario llama-server, se puede empaquetar como utilidad local sin dependencias de red.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye una comparación cualitativa entre el par GGUF y el editor BF16 original con auditor, sobre cinco tareas de edición y nueve auditorías de borradores fijos, con prompts publicados, generación greedy, thinking desactivado y límite de 512 tokens por pasada:

| Resultado sobre los mismos ejemplos | Par GGUF | Original BF16 con auditor |
|---|---:|---:|
| Ediciones finales que preservan todos los hechos y cualificaciones materiales | 4 de 5 | 4 de 5 |
| Borradores defectuosos corregidos por completo sin nuevo error material | 2 de 4 | 2 de 4 |
| Borradores limpios aprobados sin reparación innecesaria | 3 de 5 | 3 de 5 |

El autor advierte que estos recuentos describen solo los documentos probados y no establecen equivalencia general de calidad. Se documenta un fallo compartido: en un ejemplo, la petición de un lugar más tranquilo para "hear callers" fue cambiada por ambos sistemas a un lugar para "make calls", y el cambio se mantuvo tras la auditoría.

## Requisitos de hardware

- VRAM estimada: el editor Q4_K_M ocupa 5.629.108.800 bytes (5,25 GiB) y el auditor F16 80.243.648 bytes (76,5 MiB); el total de pesos es de 5.709.352.448 bytes (5,32 GiB). La memoria en tiempo de ejecución depende de la configuración del servidor (contexto de 4096 tokens, paralelismo 1).
- GPU recomendadas: no se especifican modelos concretos en la información disponible. El ejemplo documentado se ejecutó en un Apple M4 con Metal; la comparación BF16 se realizó en una NVIDIA L40S.
- Cabe en GPU de consumo: sí, con 5,32 GiB de pesos más overhead de contexto y servidor; es viable en tarjetas con 8 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (llama-server, release b13088 o superior) con soporte LoRA (`--lora`, `--lora-init-without-apply`), `--jinja`, `--reasoning off`, `--spec-type none`, `--ctx-size 4096`, `--parallel 1`.
- Latencia y throughput: en Apple M4 con Metal y perfil de servidor recién arrancado, el arranque tarda 1,03 s y el ejemplo completo (edición más auditoría) 6,63 s, excluyendo la descarga. No se documentan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con modelos de edición o copyediting de la misma categoría en la información proporcionada. La única comparación documentada es interna, entre el par GGUF y el original BF16 con auditor (ver sección de benchmarks). Para contextualizar el tamaño:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Stet-9B GGUF (este) | 9B | 4096 (recomendado) | Apache 2.0 | GGUF Q4_K_M + LoRA F16 |
| Stet-9B (original) | 9B | No disponible | Apache 2.0 | Safetensors/BF16 |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta capacidad multilingüe.
- Ventana de contexto recomendada de 4096 tokens, limitada para documentos largos.
- El autor reconoce que los recuentos de la comparación son pequeños y no establecen equivalencia general de calidad frente al BF16.
- Se documenta al menos un caso de deriva semántica no detectada por el auditor ("hear callers" convertido en "make calls" y mantenido tras la auditoría), lo que indica riesgo de errores materiales sutiles.
- Una auditoría malformada o truncada devuelve UNVERIFIED con el primer borrador; ese borrador debe revisarse antes de usarse.
- Una primera pasada truncada reporta error; el límite por defecto es de 512 tokens generados por pasada.
- El nombre del fichero del auditor debe mantenerse tal cual, ya que el cliente ajusta su escala según el tipo de petición.
- Riesgo de alucinación no cuantificado en la información disponible; la tarea está diseñada para minimizarlo mediante la auditoría contra fuente, pero no lo elimina.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni evaluaciones de sesgo.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no es adecuado para esos escenarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/strangelab/stet-9b-GGUF
- Modelo base Stet-9B (release original): https://huggingface.co/strangelab/stet-9b/tree/58c454b36c1d8e046f6fc377a80477cf88f9abb2
- Helper de verificación y reparación publicado: https://huggingface.co/strangelab/stet-9b/blob/58c454b36c1d8e046f6fc377a80477cf88f9abb2/verify_and_repair.py
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Binarios de llama.cpp (release b13088): https://github.com/ggml-org/llama.cpp/releases/tag/b13088
- Código fuente de llama.cpp fijado: https://github.com/ggml-org/llama.cpp/tree/4f9c6e7bfd87267bc80fee13132d0c6227ccf247
- Fuente del ejemplo de notas: https://github.com/DamRsn/NeuralNote/blob/c24e34beba602a9628951b9400b33f41577e462a/README.md

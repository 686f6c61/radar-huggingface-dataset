# oneiron-dev/Qwen3.5-9B-DFlash-GGUF

## Resumen

Qwen3.5-9B-DFlash-GGUF es un modelo borrador (*drafter*) para decodificación especulativa, empaquetado en formato GGUF por oneiron-dev a partir del DFlash de z-lab, diseñado específicamente para acelerar la inferencia de Qwen3.5-9B en llama.cpp. No es un modelo generativo autónomo: es un modelo auxiliar pequeño que propone hasta 7 tokens candidatos por paso, que el modelo base verifica en paralelo y acepta si coinciden.

El interés de esta ficha radica en que documenta una técnica de optimización de inferencia (DFlash, una variante de speculative decoding) con métricas concretas: 2,46x de aceleración en decodificación greedy sobre una RTX 4090 con un solo usuario, pasando de 146,22 a 360,02 tokens/s en un benchmark ponderado de 80 prompts IFEval. El repositorio ocupa 2,3 GB y los pesos suman 2.309.023.232 parámetros según los metadatos del Hub.

La relevancia actual está en que la decodificación especulativa se ha consolidado como una de las pocas vías prácticas para reducir la latencia de LLMs en hardware de consumo sin cambiar el modelo base ni la calidad de la salida de forma sustancial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador (*drafter*) para decodificación especulativa DFlash sobre Qwen3.5-9B; arquitectura interna del borrador no disponible |
| Parámetros totales | 2.309.023.232 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantización | Q4_0 (archivos `Q4_0-raw-d2t98k-Q4_0.gguf` y `Q4_0-full248k-cen-Q4_0.gguf`) |
| Idiomas soportados | Inglés (según metadatos); la variante de vocabulario completo está pensada para texto mayoritariamente no inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.5-9B (relación: drafter) |
| Librería | gguf |
| Tamaño del repositorio | 2,3 GB |
| Memoria GPU adicional | Aproximadamente 2,1 GB sobre lo que ocupa Qwen3.5-9B |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa basado en DFlash de z-lab, que oneiron-dev ha reempaquetado para mejorar su velocidad en llama.cpp. En decodificación especulativa, un modelo pequeño predice varios tokens futuros y el modelo grande los verifica en un único paso de forward, conservando el prefijo coincidente. Según la model card, DFlash propone hasta 7 tokens por paso (`--spec-draft-n-max 7`) y Qwen3.5-9B los comprueba conjuntamente.

No se dispone de información sobre el proceso de entrenamiento del borrador (número de tokens, composición del dataset, si hubo destilación del modelo base o ajuste fino). Sí se documenta una decisión de diseño relevante: el archivo principal `qwen3.5-9b-zlab-dflash-Q4_0-raw-d2t98k-Q4_0.gguf` restringe el vocabulario a los 98.304 tokens más frecuentes en lugar del vocabulario completo de Qwen, lo que reduce el consumo de memoria a costa de rendimiento en texto no inglés. Existe una variante con vocabulario completo (`full248k`) que mide 2,36x frente a 2,46x del archivo reducido.

## Capacidades

- No genera texto de forma autónoma: su única función es proponer tokens candidatos para que Qwen3.5-9B los verifique.
- Acelera la decodificación del modelo base en llama.cpp mediante `--spec-type draft-dflash`.
- Compatible con decodificación greedy y con muestreo (2,46x en greedy, 2,23x con sampling sobre 16 prompts).
- Soporta dos variantes de vocabulario: reducido a 98.304 tokens (más rápido, menos memoria) y completo de 248k tokens (mejor para texto no inglés).
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento propios; esas capacidades pertenecen al modelo base Qwen3.5-9B.
- Funciona exclusivamente con Qwen3.5-9B; no es compatible con otros modelos.

## Casos de uso

- Servicio de inferencia interactiva para un solo usuario: en un servidor llama.cpp con una RTX 4090, el borrador eleva el throughput de 146,22 a 360,02 tokens/s en decodificación greedy, lo que reduce de forma directa la latencia percibida en chat o generación de documentos largos.
- Generación de código asistida en local: la model card reporta 467,66 tokens/s con DFlash en una comprobación separada sobre 20 prompts de HumanEval, útil para autocompletado o generación de funciones en entornos de desarrollo sin GPU de datacenter.
- Evaluación de pipelines de inferencia: permite medir el impacto real de la decodificación especulativa en un despliegue concreto antes de adoptarla en producción, comparando tokens/s con y sin borrador.
- Despliegue en estaciones de trabajo con GPU de consumo: al requerir solo unos 2,1 GB adicionales sobre Qwen3.5-9B en Q4_K_M, encaja en tarjetas de 24 GB como la RTX 4090 (pico de 7.702 MiB reportado en el benchmark).
- Procesamiento por lotes de un solo flujo con requisitos de latencia estrictos: aplicaciones donde un único usuario espera respuesta y el cuello de botella es la decodificación secuencial, no el prefill.
- Prototipado de asistentes en inglés: el archivo de vocabulario reducido (98.304 tokens) es adecuado para cargas mayoritariamente en inglés, donde el impacto de la restricción de vocabulario es menor.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-9B solo | Con DFlash | Aceleración | Condiciones |
|---|---|---|---|---|
| Benchmark ponderado (80 prompts IFEval) | 146,22 tokens/s | 360,02 tokens/s | 2,46x | RTX 4090, un usuario, greedy |
| Muestreo (16 prompts) | No disponible | No disponible | 2,23x | RTX 4090, un usuario |
| HumanEval (20 prompts) | No disponible | 467,66 tokens/s | No disponible | RTX 4090, un usuario |
| Variante vocabulario completo (248k) | No disponible | No disponible | 2,36x | RTX 4090, un usuario |

Memoria GPU pico reportada: 7.702 MiB. No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K, etc.) en la información disponible; el modelo no genera texto propio y su calidad se mide por la tasa de aceptación de borradores, que tampoco se documenta numéricamente.

## Requisitos de hardware

- VRAM adicional: aproximadamente 2,1 GB sobre lo que ocupa Qwen3.5-9B (en Q4_K_M). Pico total medido: 7.702 MiB en RTX 4090.
- GPU recomendadas: RTX 4090 (medido); cualquier GPU con al menos ~10 GB de VRAM libre para el conjunto modelo base + borrador en Q4.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o superiores con el modelo base en Q4_K_M; en 8 GB es ajustado.
- Opciones de despliegue: llama.cpp (`llama-server`) con una build que incluya `--spec-type draft-dflash`. No se menciona soporte en vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 360,02 tokens/s en decodificación greedy con un usuario en RTX 4090; 467,66 tokens/s en HumanEval; 2,23x con muestreo.
- Parámetros de lanzamiento relevantes: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dflash --spec-draft-n-max 7 --spec-draft-p-min 0`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev/Qwen3.5-9B-DFlash-GGUF | Drafter DFlash para Qwen3.5-9B | 2.309.023.232 | No disponible | 2,46x (greedy), 2,23x (sampling) | Apache-2.0 | GGUF en HF |
| z-lab/Qwen3.5-9B-DFlash | Drafter DFlash original (referencia) | No disponible | No disponible | No disponible | No disponible | HF |
| Anbeeld DFlash drafter para Qwen3.5-9B | Drafter DFlash alternativo | No disponible | No disponible | Ligeramente inferior según la model card | No disponible | No disponible |
| oneiron-dev/Qwen3.5-9B-DFlash2-GGUF | Versión anterior del mismo autor | No disponible | No disponible | Inferior y con más memoria que la actual | Apache-2.0 | HF |

La model card indica que el repack de oneiron-dev es algo más rápido que el drafter de Anbeeld para el mismo modelo base, a cambio de un poco más de memoria GPU, sin cifras concretas de esa comparación.

## Limitaciones y advertencias

- Solo funciona con Qwen3.5-9B; no es intercambiable con otros modelos.
- El texto generado puede diferir del que produce Qwen3.5-9B sin borrador: en el benchmark, la redacción cambió en 63 de 80 prompts incluso con decodificación greedy, por empates cercanos entre tokens al verificar varios a la vez. Si se requiere exactitud literal respecto al modelo base, no debe usarse.
- El archivo principal limita el vocabulario a 98.304 tokens; para texto mayoritariamente no inglés se recomienda la variante `full248k`, con mayor consumo de memoria y 2,36x en lugar de 2,46x.
- La aceleración está medida con un solo usuario; con múltiples usuarios concurrentes puede ser más eficiente el decodificado por lotes sin borrador.
- Requiere una build de llama.cpp con soporte de `--spec-type draft-dflash`; no funciona en versiones antiguas.
- No hay datos publicados sobre sesgos, tasa de alucinación ni evaluación multilingüe del borrador.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Los benchmarks reportados usan ajustes de lanzamiento concretos, no los valores por defecto del servidor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash-GGUF
- Metadatos de la release (JSON): https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash-GGUF/resolve/main/oneiron-release.json
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Drafter DFlash original de z-lab: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- Versión anterior del autor (DFlash2): https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash2-GGUF
- GGUF de Qwen3.5-9B usado en los ejemplos: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF

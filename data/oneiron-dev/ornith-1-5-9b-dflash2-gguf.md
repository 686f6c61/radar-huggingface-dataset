# oneiron-dev/Ornith-1.5-9B-DFlash2-GGUF

## Resumen

Ornith-1.5-9B-DFlash2-GGUF es un modelo borrador (draft model) para decodificación especulativa distribuido en formato GGUF por el usuario oneiron-dev, diseñado específicamente para acelerar la inferencia del modelo base ornith-ai/Ornith-1.5-9B en llama.cpp. No es un modelo de generación de texto autónomo: su función es proponer varios tokens candidatos que el modelo objetivo verifica en un solo paso, aceptando el prefijo coincidente y descartando el resto.

El modelo emplea la técnica DFlash2, que permite redactar hasta 6 tokens por paso de verificación. Según las mediciones publicadas por el autor, esta combinación eleva el rendimiento de 142,28 tokens/s a 321,06 tokens/s (un factor de 2,26x) en una RTX 4090 con un solo usuario y decodificación greedy sobre 80 prompts de MT-Bench. El borrador requiere aproximadamente 2,3 GB adicionales de memoria GPU más allá de lo que consume el modelo objetivo.

Su relevancia práctica radica en que ofrece una mejora de latencia sustancial sin cambiar de modelo base ni de licencia (MIT), integrándose directamente en el flujo de llama-server mediante flags específicos de decodificación especulativa. El repositorio tiene 1.785 descargas y un tamaño total de 9,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo borrador para decodificacion especulativa DFlash2) |
| Parametros totales | 1.470.621.184 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa -c 4096) |
| Tipos de cuantizacion | GGUF Q4_0 (archivo ornith-1.5-9b-dflash2-q4mix-d2t98k-Q4_0.gguf) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un drafter especializado que opera junto al modelo objetivo Ornith-1.5-9B. Su arquitectura concreta (número de capas, dimensiones, mecanismo de atención) no está detallada en la información disponible; los metadatos del Hub indican 1.470.621.184 parámetros de pesos completos, lo que lo sitúa como un modelo auxiliar de tamaño reducido respecto al objetivo de 9B.

La innovación técnica principal es el esquema DFlash2 de decodificación especulativa: el borrador genera hasta 6 tokens candidatos por paso, el modelo objetivo los verifica simultáneamente y conserva el prefijo que coincide. El autor indica que, con muestreo probabilístico (`--spec-draft-sampling probabilistic`), el speedup medido fue de 2,10x frente a 1,93x sin esa opción. No se dispone de información sobre el dataset de entrenamiento del borrador, el número de tokens utilizados ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Ornith-1.5-9B (hasta 6 tokens por paso con `--spec-draft-n-max 6`).
- Verificación en un solo paso por parte del modelo objetivo, con aceptación del prefijo coincidente.
- Compatibilidad con decodificación greedy y con muestreo probabilístico (`--spec-draft-sampling probabilistic`).
- Integración nativa en llama.cpp mediante el tipo de especulación `draft-dflash2`.
- Soporte de servidor HTTP vía llama-server con endpoints compatibles.
- No dispone de capacidades autónomas de razonamiento, código, matemáticas, visión, tool calling ni agentes: su única función es asistir al modelo objetivo.
- Capacidades multilingües limitadas al inglés (idioma declarado: en).

## Casos de uso

- Aceleración de inferencia en un solo usuario: en despliegues interactivos donde un único usuario consulta Ornith-1.5-9B de forma secuencial, el borrador reduce la latencia de generación de 142,28 a 321,06 tokens/s (2,26x) en RTX 4090, lo que mejora directamente la experiencia de chat o generación en tiempo real.
- Asistentes conversacionales de baja concurrencia: en aplicaciones de chat personal o herramientas de escritorio con un único usuario activo, la decodificación especulativa es más efectiva que el procesamiento por lotes, según indica el propio autor.
- Generación de texto en estaciones de trabajo con GPU consumer: con un consumo adicional de unos 2,3 GB de VRAM, el borrador cabe en tarjetas como la RTX 4090 (pico medido de 7.876 MiB en el benchmark), permitiendo acelerar el modelo objetivo sin hardware de datacenter.
- Pipelines de generación de contenido en lote pequeño: para tareas donde la latencia por token importa y la concurrencia es baja (por ejemplo, generación de borradores de documentación o respuestas a consultas individuales), el speedup de 2,26x reduce el tiempo total de respuesta.
- Evaluación y benchmarking de modelos: investigadores que comparan el rendimiento de Ornith-1.5-9B pueden usar el borrador para acelerar sus propias evaluaciones con decodificación greedy, manteniendo la reproducibilidad mediante los comandos documentados.
- Servidores llama.cpp compatibles con endpoints: al ejecutarse con llama-server y `--spec-type draft-dflash2`, el borrador se integra en despliegues que exponen una API HTTP compatible con clientes de inferencia, acelerando las respuestas en escenarios de un solo request activo.

## Benchmarks y rendimiento

| Metrica | Ornith 1.5 9B solo | Ornith 1.5 9B + DFlash2 | Speedup |
|---|---|---|---|
| Tokens/s (ponderado, RTX 4090, 1 usuario, 80 prompts MT-Bench, greedy) | 142,28 | 321,06 | 2,26x |
| Speedup por categoria (rango) | - | - | 1,826x (humanities) a 3,124x (extraction) |
| Speedup con muestreo probabilistico | - | - | 2,10x (vs 1,93x sin la opcion) |
| Memoria GPU pico | - | 7.876 MiB | - |

Las mediciones se realizaron en la ejecución `NE-428-ornith15-9b-v2-colab-eval-r3` sobre `question.jsonl` (80 prompts de MT-Bench sin modificar, 8 categorías equilibradas, decodificación greedy, un solo usuario, caché KV `q8_0`). Los brazos se ejecutaron en orden de bloques de cuatro `A/B/B/A` con dos arranques en frío. El autor advierte que estos son los ajustes del benchmark, no los valores por defecto del servidor, y que los empates cercanos pueden cambiar la redacción incluso en decodificación greedy.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,3 GB adicionales sobre lo que consume Ornith-1.5-9B (pico total medido de 7.876 MiB en RTX 4090 con el benchmark).
- GPU recomendada: RTX 4090 (donde se midió el 2,26x); no se han publicado mediciones en A100, H100 u otras GPUs.
- Cabe en GPU consumer: sí, en RTX 4090 según las mediciones; no hay datos para GPUs con menos VRAM.
- Opciones de despliegue: llama.cpp / llama-server con soporte para `--spec-type draft-dflash2`; el ejemplo usa `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`.
- Latencia y throughput: 321,06 tokens/s ponderados con un usuario en RTX 4090 y decodificación greedy; 142,28 tokens/s sin el borrador.
- El autor indica que para servir a múltiples usuarios puede ser más rápido usar decodificación por lotes en lugar de drafting.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-DFlash2-GGUF (este) | 1.470.621.184 | no disponible | 2,26x sobre Ornith 1.5 9B (321,06 vs 142,28 tokens/s en RTX 4090) | MIT | Hugging Face, GGUF |
| DFlash drafter de aminya | no disponible | no disponible | Ligeramente más lento que DFlash2 según el autor | no disponible | no disponible |
| Ornith-1.5-9B (modelo objetivo) | 9B (según denominación) | no disponible | 142,28 tokens/s solo en RTX 4090 | no disponible | Hugging Face (ornith-ai/Ornith-1.5-9B-GGUF) |

El autor menciona una comparación con el drafter DFlash de aminya, indicando que DFlash2 resultó "un poco más rápido", pero no se proporcionan cifras concretas de esa comparación en la información disponible.

## Limitaciones y advertencias

- El borrador es específico para Ornith 1.5 9B y no funciona con otros modelos.
- Solo está disponible en inglés (idioma declarado: en).
- La decodificación especulativa puede alterar la redacción del modelo objetivo incluso en modo greedy: al verificar varios tokens a la vez, un empate cercano entre dos tokens puede resolverse de forma distinta. El autor indica que en sus pruebas todos los cambios fueron empates cercanos; si se necesita exactamente el texto que Ornith produce por sí solo, hay que prescindir del drafting.
- El speedup está orientado a un solo usuario; con múltiples usuarios concurrentes puede ser más rápido usar decodificación por lotes.
- Requiere una versión de llama.cpp que incluya `--spec-type draft-dflash2`; no funciona con builds sin ese soporte.
- Consume aproximadamente 2,3 GB adicionales de VRAM, lo que puede impedir su uso en GPUs con poca memoria.
- Los resultados publicados (2,26x) corresponden a los ajustes del benchmark, no a los valores por defecto del servidor.
- No se dispone de información sobre sesgos, tasas de alucinación o comportamiento fuera del inglés, dado que el modelo no genera texto de forma autónoma.
- La licencia MIT permite uso comercial, pero el modelo base Ornith-1.5-9B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Ornith-1.5-9B-DFlash2-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- GGUF del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Datos de la release en JSON: https://huggingface.co/oneiron-dev/Ornith-1.5-9B-DFlash2-GGUF/resolve/main/oneiron-release.json

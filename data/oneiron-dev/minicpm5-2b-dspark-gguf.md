# oneiron-dev/MiniCPM5-2B-DSpark-GGUF

## Resumen

MiniCPM5-2B-DSpark-GGUF es un modelo borrador (drafter) para decodificación especulativa, publicado por el usuario oneiron-dev, que acelera la inferencia del modelo MiniCPM5-2B de OpenBMB dentro de llama.cpp. No es un modelo generativo autónomo: se ejecuta junto al modelo objetivo MiniCPM5-2B, propone hasta siete tokens siguientes por paso y el modelo objetivo los verifica en una sola pasada, conservando el prefijo coincidente. El drafter original es el DSpark de OpenBMB, que no se distribuía en formato GGUF; esta conversión lo adapta a llama.cpp con soporte de `--spec-type draft-dspark`.

La relevancia de esta publicación es práctica: permite obtener una aceleración declarada de 2,15x en decodificación (de 335,64 a 721,57 tokens/s en una RTX 4090 con un único usuario y decodificación greedy sobre 80 prompts de MT-Bench), con un coste adicional de 912 MiB de VRAM. El paquete se distribuye bajo licencia Apache 2.0 y soporta inglés y chino, los mismos idiomas que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador para decodificación especulativa sobre MiniCPM5-2B) |
| Parametros totales | 323.776.001 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los comandos de ejemplo usan `-c 4096`) |
| Tipos de cuantizacion | Q4_0 (archivo recomendado `minicpm5-2b-dspark-Q4_0_DS2-d2t98k-Q4_0.gguf`); también `minicpm5-2b-dspark-Q4_0_DS2.gguf` con vocabulario completo |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del drafter en la documentación disponible. Por su función, se trata de un modelo de menor tamaño que opera en paralelo al modelo objetivo MiniCPM5-2B y genera borradores de hasta 7 tokens que el objetivo verifica de forma conjunta en un solo paso. El archivo recomendado (`d2t98k`) restringe el espacio de candidatos a 98.304 de los 130.560 tokens del vocabulario de MiniCPM5-2B; el modelo objetivo sigue verificando cada propuesta y puede emitir por sí mismo los tokens raros excluidos. Existe una variante con vocabulario completo (`minicpm5-2b-dspark-Q4_0_DS2.gguf`), descrita como algo más lenta y algo más ligera en memoria.

No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El drafter procede de OpenBMB (modelo `openbmb/MiniCPM5-2B-DSpark`) y esta publicación es una conversión a GGUF realizada por oneiron-dev.

## Capacidades

- Decodificación especulativa: propone hasta 7 tokens por paso que MiniCPM5-2B verifica en una sola pasada.
- Aceleración de inferencia en llama.cpp con el parámetro `--spec-type draft-dspark` (requiere llama.cpp b13171 o superior).
- Compatible exclusivamente con MiniCPM5-2B; no funciona con otros modelos objetivo.
- Soporte de inglés y chino, heredado del modelo base.
- No es un modelo de chat ni de generación autónoma: no debe usarse solo, sino siempre emparejado con MiniCPM5-2B.
- No dispone de tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Servicio de inferencia local de un solo usuario: en estaciones de trabajo con una RTX 4090, emparejar el drafter con MiniCPM5-2B Q4_K_M eleva el rendimiento de 335,64 a 721,57 tokens/s en decodificación greedy, lo que mejora la experiencia interactiva en asistentes de chat locales.
- Aplicaciones de escritorio con presupuesto de VRAM ajustado: el coste adicional de 912 MiB permite acelerar MiniCPM5-2B en tarjetas de gama media sin necesidad de cambiar de GPU.
- Prototipado y evaluación de técnicas de decodificación especulativa: sirve como referencia reproducible para comparar drafters (por ejemplo, frente a Paretrix-Balanced de Soulfate24) dentro de llama.cpp.
- Generación de texto en inglés y chino de baja latencia: útil en entornos donde se requiere respuesta rápida en ambos idiomas, como traducción asistida o resúmenes interactivos.
- Despliegue con llama-server: el comando documentado descarga y arranca modelo y drafter en un solo paso, adecuado para pruebas rápidas y entornos de desarrollo.
- Investigación sobre el impacto de la decodificación especulativa en la fidelidad de la salida: permite medir cuántas veces cambia el texto respecto a la decodificación sin borrador (en las pruebas del autor, todos los cambios fueron empates cercanos).

## Benchmarks y rendimiento

| Metrica | MiniCPM5-2B solo | Con DSpark | Mejora |
|---|---|---|---|
| Tokens/s (ponderado, RTX 4090, 1 usuario, 80 prompts MT-Bench, greedy) | 335,64 | 721,57 | 2,15x |
| Tokens/s con sampling a temperatura 1 | no disponible | no disponible | 1,69x |
| Memoria GPU adicional | 0 | 912 MiB | no aplica |
| Memoria GPU pico | no disponible | 2886 MiB | no aplica |

El autor indica que la mejora por categoría en MT-Bench va de 1,829x en humanidades a 2,638x en matemáticas. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un drafter y su calidad se mide por la del modelo objetivo.

## Requisitos de hardware

- VRAM adicional: 912 MiB sobre el consumo del modelo objetivo.
- VRAM pico medida: 2886 MiB en total (MiniCPM5-2B Q4_K_M más el drafter) en RTX 4090.
- GPU recomendadas: RTX 4090 (medición oficial); cabe en prácticamente cualquier GPU con al menos ~3 GB de VRAM libre.
- Cabe en GPU de consumo: sí, gracias al bajo consumo adicional.
- Despliegue: llama.cpp (llama-server) con soporte de `--spec-type draft-dspark`, versión b13171 o superior. No se mencionan vLLM, TGI ni Ollama.
- Throughput: 721,57 tokens/s en el escenario de benchmark; en el comando de ejemplo del servidor los valores por defecto no coinciden con los del benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-DSpark-GGUF (este) | 323.776.001 | no disponible | 2,15x sobre MiniCPM5-2B (greedy, RTX 4090) | Apache 2.0 | GGUF en Hugging Face |
| Paretrix-Balanced (Soulfate24) | no disponible | no disponible | Unos pocos por ciento más lento que DSpark y algo menos de memoria | no disponible | no disponible |
| DSpark original (openbmb/MiniCPM5-2B-DSpark) | no disponible | no disponible | Base del drafter convertido | Apache 2.0 | Sin GGUF |

## Limitaciones y advertencias

- Solo funciona con MiniCPM5-2B; no es compatible con otros modelos.
- La aceleración está pensada para un único usuario; con varios usuarios concurrentes puede ser más rápido usar decodificación por lotes sin drafter.
- Con sampling a temperatura 1 la mejora baja a 1,69x.
- La verificación conjunta de varios tokens puede alterar empates cercanos: el texto final puede diferir del que produce MiniCPM5-2B solo, incluso con decodificación greedy.
- El archivo recomendado excluye 32.256 tokens raros del vocabulario; el modelo objetivo los genera por sí mismo cuando son necesarios.
- Requiere llama.cpp b13171 o superior; versiones anteriores no soportan `--spec-type draft-dspark`.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas más allá de los idiomas soportados (inglés y chino).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/MiniCPM5-2B-DSpark-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Drafter original de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- GGUF del modelo objetivo: https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/MiniCPM5-2B-DSpark-GGUF/resolve/main/oneiron-release.json

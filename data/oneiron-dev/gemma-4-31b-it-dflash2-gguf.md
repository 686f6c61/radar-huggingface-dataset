# oneiron-dev/gemma-4-31B-it-DFlash2-GGUF

## Resumen

Gemma 4 31B DFlash2 GGUF es un modelo borrador (draft model) especializado para decodificación especulativa sobre `google/gemma-4-31B-it` en llama.cpp. Lo publica el usuario `oneiron-dev`, que ha convertido a formato GGUF el especulador DFlash2 de Ashlyn4202025 (`gemma-4-31B-it-speculator.dflash2-b16`) y lo ha empaquetado con instrucciones de despliegue listas para usar.

No es un modelo generalista: es un componente auxiliar que propone hasta 15 tokens candidatos por paso y que Gemma 4 31B verifica en una sola pasada. Según las mediciones del autor, esto eleva el rendimiento de 46,04 tokens/s a 111,57 tokens/s (2,42x ponderado, 3,17x de media por prompt) en una RTX 4090 con un único usuario y 80 prompts de MT-Bench en decodificación greedy.

Su relevancia práctica es que permite acelerar un modelo de 31B en una GPU de 24 GB sin cambiar el modelo principal, siempre que la carga de trabajo sea mayoritariamente matemáticas, código o extracción de datos. El repo pesa 1,6 GB y contiene pesos con 2.747.321.856 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (draft model) para decodificación especulativa DFlash2 sobre un transformer Gemma 4 31B; arquitectura interna detallada no disponible |
| Parametros totales | 2.747.321.856 (según metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; los comandos de ejemplo usan `-c 4096` |
| Tipos de cuantizacion | GGUF; el archivo publicado es `gemma-4-31B-it-dflash2-Q4_K_M.gguf` (Q4_K_M) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un especulador de tipo DFlash2: un modelo pequeño que se ejecuta en paralelo al modelo objetivo (`google/gemma-4-31B-it`) y propone hasta 15 tokens candidatos por paso (`--spec-draft-n-max 15`). Gemma verifica las propuestas en una sola pasada y conserva el prefijo coincidente hasta el primer desacuerdo, descartando el resto. En la ilustración de la model card se describe ese mecanismo como coincidencia de prefijo inicial seguida del primer fallo y descarte de las conjeturas posteriores.

El autor indica que el borrador es la conversión a GGUF del especulador DFlash2 de Ashlyn4202025 (`gemma-4-31B-it-speculator.dflash2-b16`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO para el borrador. Tampoco se especifica la relación exacta de parámetros entre el borrador y el modelo objetivo, aunque por el tamaño del repo (1,6 GB) y el conteo de parámetros del Hub se trata de un modelo de aproximadamente 2,7 mil millones de parámetros.

Como innovación técnica destacable, el autor señala que la verificación de varios tokens a la vez puede alterar empates muy ajustados entre dos tokens, de modo que el texto generado puede variar respecto a Gemma sin borrador incluso con decodificación greedy. En sus pruebas, todos los cambios observados fueron de ese tipo.

## Capacidades

- Generación de texto acelerada por decodificación especulativa sobre Gemma 4 31B.
- Especialmente eficaz en matemáticas, código y extracción de datos, según las ganancias medidas por categoría.
- Verificación multi-token en un solo paso del modelo objetivo.
- No es un modelo autónomo: no genera respuestas por sí mismo en producción, solo propuestas que Gemma valida.
- Soporte de conversación y prompt de tipo chat, siempre que el modelo objetivo lo soporte.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repo.
- No dispone de tool calling, visión, audio ni modo de razonamiento propios; hereda lo que ofrezca Gemma 4 31B como modelo principal.

## Casos de uso

- Aceleración de inferencia local en una sola GPU: el borrador se carga junto a Gemma 4 31B en llama.cpp y reduce la latencia por token en cargas de un único usuario, con un pico medido de 20.414 MiB de VRAM en RTX 4090.
- Asistentes de programación en local: en tareas de código el autor reporta ganancias claras frente a Gemma sin borrador, lo que resulta útil para autocompletado y generación de parches en entornos de desarrollo sin conexión.
- Resolución de problemas matemáticos paso a paso: la categoría de matemáticas alcanzó 5,73x de aceleración, por lo que es adecuada para pipelines de razonamiento numérico con muchos tokens de salida.
- Extracción estructurada de datos: la extracción de información es una de las categorías con mayor ganancia, útil para convertir documentos en JSON o tablas con respuestas largas y deterministas.
- Servicio de un solo usuario en estación de trabajo: con `llama-server` y los parámetros `--spec-type draft-dflash2`, se obtiene un endpoint compatible con la API de OpenAI para uso personal o de equipo pequeño.
- Evaluación comparativa de técnicas de especulación: el repo sirve como banco de pruebas para medir DFlash2 frente a MTP de Unsloth en el mismo modelo base y hardware.
- No se recomienda para servir a múltiples usuarios concurrentes: el propio autor advierte de que, en ese escenario, la decodificación por lotes puede ser más rápida que el borrador.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput Gemma 4 31B solo | 46,04 tokens/s |
| Throughput con DFlash2 | 111,57 tokens/s |
| Aceleración ponderada | 2,42x |
| Aceleración media por prompt | 3,17x |
| Aceleración en matemáticas | 5,73x |
| Aceleración en roleplay | 1,74x |
| Pico de memoria GPU | 20.414 MiB |
| Hardware de prueba | RTX 4090, un usuario, 80 prompts MT-Bench, greedy |
| Contexto de prueba | 4096 tokens (`-c 4096`), `-np 1`, `-fa on`, caché K/V en q8_0 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones de rendimiento de inferencia, no de calidad.

## Requisitos de hardware

- VRAM estimada: aproximadamente 19,9 GB en total para Gemma 4 31B más el borrador, con pico medido de 20.414 MiB en la configuración de benchmark.
- GPU recomendadas: RTX 4090 de 24 GB (probada por el autor); cabe con margen ajustado. GPUs de 24 GB o más, como A10G, L4 de 24 GB o A100/H100, también son candidatas, aunque no se han publicado mediciones en ellas.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 4090, pero el autor advierte de que es un ajuste apretado y que los valores por defecto del servidor pueden no caber en memoria.
- Opciones de despliegue: `llama-server` de llama.cpp, versión `b12377` o superior, con soporte de `--spec-type draft-dflash2`. No se mencionan vLLM, Ollama ni TGI.
- Parámetros de lanzamiento relevantes: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dflash2 --spec-draft-n-max 15 --spec-draft-p-min 0 --no-mmproj`.
- Latencia y throughput: 111,57 tokens/s ponderados con el borrador frente a 46,04 tokens/s sin él en las condiciones de prueba descritas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev/gemma-4-31B-it-DFlash2-GGUF | Borrador DFlash2 en GGUF | 2.747.321.856 | No disponible (ejemplo con 4096) | 111,57 tokens/s con Gemma 4 31B en RTX 4090 | Apache 2.0 | Hugging Face, llama.cpp b12377+ |
| Ashlyn4202025/gemma-4-31B-it-speculator.dflash2-b16 | Borrador DFlash2 original | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Unsloth MTP drafter para Gemma 4 31B | Borrador MTP | No disponible | No disponible | Más tokens/s que DFlash2 en el test del autor, según la model card | No disponible | Hugging Face |

El autor recomienda Unsloth MTP para chat cotidiano y DFlash2 para cargas de matemáticas, código o extracción. No se dispone de comparativas con borradores de otros modelos base.

## Limitaciones y advertencias

- Solo funciona con `google/gemma-4-31B-it`; no es compatible con otros modelos.
- La verificación multi-token puede alterar empates ajustados y cambiar la redacción respecto a Gemma sin borrador, incluso con decodificación greedy. Si se necesita exactamente el texto original, hay que prescindir del borrador.
- En cargas de chat abierto la ganancia es menor (roleplay 1,74x) y el autor sugiere probar MTP de Unsloth primero.
- En un entorno con múltiples usuarios concurrentes la decodificación por lotes puede superar al borrador.
- El ajuste en GPU de 24 GB es apretado: los valores por defecto del servidor pueden no caber y requieren los parámetros de benchmark.
- Requiere llama.cpp `b12377` o superior con soporte de DFlash2 y Gemma 4.
- Idioma declarado únicamente inglés.
- No se han publicado evaluaciones de sesgo, alucinación ni calidad del modelo borrador en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma tiene sus propias condiciones que conviene revisar antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-31B-it-DFlash2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Borrador original de Ashlyn4202025: https://huggingface.co/Ashlyn4202025/gemma-4-31B-it-speculator.dflash2-b16
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/gemma-4-31B-it-DFlash2-GGUF/resolve/main/oneiron-release.json
- GGUF de Gemma 4 31B usado en las pruebas: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF

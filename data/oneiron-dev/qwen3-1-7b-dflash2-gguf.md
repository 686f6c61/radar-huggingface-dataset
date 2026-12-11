# oneiron-dev/Qwen3-1.7B-DFlash2-GGUF

## Resumen

Qwen3-1.7B-DFlash2-GGUF es una conversión a formato GGUF del modelo borrador (draft model) `rasyosef/Qwen3-1.7B-DFlash2`, publicada por oneiron-dev (Oneiron). No es un modelo de propósito general, sino un componente de decodificación especulativa diseñado para acelerar la inferencia de `Qwen/Qwen3-1.7B` dentro de `llama.cpp` upstream, sin necesidad de parches ni cambios en el cliente. Se carga junto al modelo objetivo mediante el flag `-md` y el tipo de especulación `--spec-type draft-dflash2`.

La innovación principal es el "parallel block drafting" con `block_size=8`: el borrador propone bloques de tokens en paralelo que el modelo objetivo verifica en una sola pasada. Según las mediciones del autor en una RTX 4090, esto eleva el throughput de decodificación de un solo usuario de 386,18 tok/s a 497,92 tok/s (1,289x frente a decodificación plana), con un pico de VRAM de 2552 MiB usando el objetivo en Q4_K_M y caché KV en q8_0.

El modelo es relevante para quienes despliegan Qwen3-1.7B en local y quieren ganar velocidad en cargas de un solo usuario (código, matemáticas, razonamiento y chat) sin sacrificar el objetivo. La arquitectura del borrador usa ventana deslizante de 2048 tokens en las tres primeras capas y atención completa en la última. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (draft model para decodificación especulativa, block_size=8); 3 capas con ventana deslizante de 2048 tokens y última capa con atención completa |
| Parametros totales | 304.894.976 (dato real en safetensors del modelo base); los GGUF publicados comparten embeddings y lm_head con el objetivo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuración de benchmark (`-c 4096`); ventana deslizante interna de 2048 en las tres primeras capas |
| Tipos de cuantizacion | Q8_0 (330.144.000 bytes) y Q4_K_M (185.309.440 bytes) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El borrador es un transformer ligero derivado de Qwen3-1.7B, con solo 304,9 M de parámetros, y comparte los embeddings y la `lm_head` con el modelo objetivo. Su diseño híbrido de atención combina una ventana deslizante de 2048 tokens en las tres primeras capas con atención completa en la capa final, lo que reduce el coste de cómputo del borrado sin perder contexto global en la verificación. El mecanismo de "parallel block drafting" (block_size=8) propone hasta 8 tokens por paso, que el objetivo valida de forma multi-fila.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo deriva de `rasyosef/Qwen3-1.7B-DFlash2`, y esta publicación solo aporta la conversión a GGUF, la verificación y la medición. La innovación técnica destacable es la integración nativa en `llama.cpp` (versión b12377 o superior) mediante `--spec-type draft-dflash2`, con soporte de muestreo probabilístico opcional (`--spec-draft-sampling probabilistic`).

## Capacidades

- Decodificación especulativa: acelera la generación del objetivo Qwen3-1.7B en cargas de un solo usuario, con ganancias medidas de hasta 1,698x en matemáticas y 1,583x en extracción.
- Generación de texto asistida: no genera respuestas de forma autónoma, sino que propone tokens que el objetivo verifica.
- Soporte de código, matemáticas, razonamiento y chat: las categorías con mayor aceleración son math (1,698x), extraction (1,583x) y reasoning (1,400x).
- Integración con llama.cpp: funciona con `llama-server` y `llama-cli` sin parches, usando `-md` y `--spec-type draft-dflash2`.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible`.
- No soporta tool calling ni function calling de forma nativa como borrador; esas capacidades dependen del modelo objetivo.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- Sin modo thinking, visión ni audio propios.

## Casos de uso

- Aceleración de asistentes de código en local: cargando el borrador junto a `Qwen3-1.7B-Q4_K_M.gguf` en una RTX 4090, se obtiene 1,316x de velocidad en tareas de coding, útil para autocompletado y generación de fragmentos en el editor.
- Razonamiento matemático interactivo: con 1,698x de aceleración en math y longitud de aceptación de 4,59 tokens, es adecuado para tutores o resolutores paso a paso que requieren baja latencia por token.
- Extracción de información estructurada: la categoría extraction alcanza 1,583x y 4,07 de longitud de aceptación, lo que lo hace idóneo para pipelines que convierten texto libre en JSON o campos tabulares.
- Chat de un solo usuario en GPUs de consumo: con 2552 MiB de pico en una RTX 4090 (o tarjetas menores para el objetivo 1.7B), permite desplegar un chatbot local con mayor fluidez percibida.
- Evaluación y benchmarking de decodificación especulativa: sirve como referencia reproducible para comparar estrategias de draft (frente a `ngram-mod`) en configuraciones greedy y con caché KV cuantizada.
- Prototipado de agentes de razonamiento multi-paso: la ganancia de 1,400x en reasoning reduce el coste temporal de cadenas de pensamiento largas en entornos de desarrollo.
- Despliegue en servidores con concurrencia baja: para uno o dos usuarios simultáneos, el borrador mantiene la ventaja; con alta concurrencia se recomienda volver a decodificación plana.

## Benchmarks y rendimiento

Mediciones del autor en run `NE-099-qwen3-17b-mtbench80-v4`, RTX 4090, llama.cpp upstream, 80 prompts held-out en 8 categorías, decodificación greedy, `-c 4096`, caché KV q8_0.

| Arm | Weighted tok/s | vs Plain (IC bootstrap) | vs ngram-mod | Live acc. len | Large-margin div |
|---|---:|---:|---:|---:|---:|
| Plain target (dos runs en frío) | 386,18 | baseline | — | — | — |
| ngram-mod | 383,44 | 0,993x | baseline | — | — |
| DFlash2 Q4_K_M | 489,67 | 1,268x [1,200; 1,340] | 1,277x | 3,19 | 0 |
| DFlash2 Q8_0 | 497,92 | 1,289x [1,229; 1,355] | 1,299x | 3,21 | 0 |

Desglose por categoría para DFlash2 Q8_0:

| Categoría | vs Plain | Live acc. len |
|---|---:|---:|
| coding | 1,316x | 3,37 |
| extraction | 1,583x | 4,07 |
| humanities | 1,059x | 2,63 |
| math | 1,698x | 4,59 |
| reasoning | 1,400x | 3,44 |
| roleplay | 1,099x | 2,67 |
| stem | 1,156x | 2,84 |
| writing | 1,295x | 3,01 |

## Requisitos de hardware

- VRAM estimada: 2552 MiB de pico con objetivo Qwen3-1.7B-Q4_K_M, borrador ganador y caché KV q8_0 a `-c 4096`.
- GPU recomendadas: RTX 4090 (24 GB) para el benchmark publicado; tarjetas de consumo menores son viables para el objetivo 1.7B, ya que el pico es de ~2,5 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~4 GB de VRAM libre para esta configuración.
- Opciones de despliegue: llama.cpp (b12377 o superior) con `llama-server` o `llama-cli`; requiere `--spec-type draft-dflash2`. No se documenta soporte en vLLM, TGI u Ollama.
- Throughput estimado: 497,92 tok/s ponderados en RTX 4090 con Q8_0; 489,67 tok/s con Q4_K_M.
- Latencia: no disponible de forma explícita; la longitud de aceptación media es de 3,21 tokens por paso.
- Flags relevantes: `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-draft-n-max 7 --spec-draft-p-min 0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3-1.7B-DFlash2-GGUF (este) | 304,9 M (borrador) | 4096 en benchmark | Decodificación especulativa block_size=8 | Apache 2.0 | Hugging Face, GGUF |
| ngram-mod (en llama.cpp) | n/a (basado en n-gramas) | según objetivo | Draft por n-gramas | según llama.cpp | Integrado en llama.cpp |
| Decodificación plana de Qwen3-1.7B | 1,7 B (objetivo) | según objetivo | Sin draft | Apache 2.0 | Hugging Face |

Frente a `ngram-mod`, el borrador DFlash2 ofrece 1,299x de mejora adicional (497,92 frente a 383,44 tok/s). Frente a la decodificación plana, la ganancia es de 1,289x con intervalo de confianza [1,229; 1,355]. No se dispone de comparación con otros borradores neuronales en la información proporcionada.

## Limitaciones y advertencias

- Alta concurrencia: con dos a cuatro slots simultáneos, la decodificación plana por lotes es más rápida; el autor recomienda `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4` en ese escenario.
- Empates cercanos en greedy: la verificación multi-fila puede alterar argmax en empates próximos dentro de matmuls cuantizados; el autor verificó 0 divergencias con margen de logit superior a 0,50 en los 80 prompts, pero el riesgo persiste en otros datos.
- Dependencia de tarea: las ganancias son muy variables (1,059x en humanities frente a 1,698x en math); no es una aceleración universal.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está medido.
- No es un modelo autónomo: requiere el objetivo Qwen3-1.7B y una versión concreta de llama.cpp (b12377 o superior); no funciona en otros runtimes sin adaptación.
- Riesgo de alucinación: heredado del modelo objetivo Qwen3-1.7B, no evaluado de forma independiente en esta publicación.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del borrador original (`rasyosef/Qwen3-1.7B-DFlash2`), ambos Apache 2.0 según la model card.
- Los datos de sesiones de agente del autor requieren licencia separada (contacto: contact@oneiron.dev).

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-1.7B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Borrador original: https://huggingface.co/rasyosef/Qwen3-1.7B-DFlash2
- Objetivo GGUF recomendado: https://huggingface.co/unsloth/Qwen3-1.7B-GGUF
- Sitio del autor: https://oneiron.dev

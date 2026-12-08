# oneiron-dev/Qwen3-1.7B-DFlash2-GGUF

## Resumen

Qwen3-1.7B-DFlash2-GGUF es una conversión a formato GGUF del modelo borrador (draft model) DFlash2 construido sobre Qwen3-1.7B, publicada por oneiron-dev (Oneiron). No se trata de un modelo generativo autónomo, sino de un modelo auxiliar de decodificación especulativa diseñado para acelerar la inferencia de Qwen3-1.7B en llama.cpp mediante el tipo de especulación `draft-dflash2`, disponible a partir de la build `b12377`. El modelo base original es rasyosef/Qwen3-1.7B-DFlash2, con `block_size=8`, y comparte embeddings y `lm_head` con el modelo objetivo.

La relevancia práctica es concreta: en la medición del autor sobre una RTX 4090 con llama.cpp upstream, el borrador Q8_0 alcanza 497,92 tok/s frente a 386,18 tok/s del objetivo sin especulación, un factor de 1,289x con intervalo de confianza bootstrap [1,229, 1,355]. Los mayores beneficios se observan en matemáticas (1,698x) y extracción de información (1,583x), mientras que humanidades y roleplay apenas superan el 1,05x.

La arquitectura interna del borrador no está detallada en la información disponible más allá de la estructura de atención: las tres primeras capas usan ventana deslizante de 2048 tokens y la capa final usa atención completa. El repositorio ocupa 0,5 GB e incluye dos cuantizaciones, Q8_0 y Q4_K_M, bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-1.7B; tres capas iniciales con sliding window de 2048 tokens y capa final con atención completa |
| Parámetros totales | 304.894.976 (según safetensors del modelo base reportado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens configurados en la medición (`-c 4096`); ventana deslizante interna de 2048 en las tres primeras capas |
| Tipos de cuantización | Q8_0 (330.144.000 bytes) y Q4_K_M (185.309.440 bytes) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa derivado de Qwen3-1.7B. La información disponible indica que las tres primeras capas emplean una ventana deslizante de 2048 tokens y la capa final atención completa, una configuración orientada a reducir el coste de verificación durante la especulación. El borrador comparte los embeddings y el `lm_head` del modelo objetivo Qwen3-1.7B, lo que evita duplicar esa parte del vocabulario en memoria. El `block_size` del entrenamiento es 8, y el número máximo de tokens especulados por paso en la configuración recomendada es 7 (`--spec-draft-n-max 7`).

No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO para el borrador. La conversión a GGUF fue realizada y verificada por Oneiron, y se ofrecen dos variantes cuantizadas con hashes SHA-256 publicados. La innovación principal no está en el entrenamiento del borrador en sí, sino en la integración con el tipo de especulación `draft-dflash2` de llama.cpp, que permite cargarlo con `-md` sin parches ni cambios en el cliente.

## Capacidades

- Aceleración de decodificación especulativa de Qwen3-1.7B en llama.cpp con `--spec-type draft-dflash2`.
- Generación de tokens candidatos verificados por el modelo objetivo, con longitud de aceptación en vivo de 3,21 tokens en la medición agregada.
- Soporte de muestreo greedy y no greedy (este último con `--spec-draft-sampling probabilistic`).
- Funcionamiento en una sola GPU, incluida la serie RTX 4090 y tarjetas de menor VRAM para el objetivo de 1,7B.
- Integración directa con `llama-server` mediante `-md` y `-ngld`, sin modificaciones en el cliente.
- No es un modelo conversacional autónomo: no se debe usar como modelo principal de generación, sino como acompañante del objetivo.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Aceleración de asistentes de código en local: cargar el borrador junto a `Qwen3-1.7B-Q4_K_M.gguf` en una RTX 4090 permite un 1,316x de velocidad en tareas de coding, útil para autocompletado interactivo en editores.
- Razonamiento matemático interactivo: la categoría math alcanza 1,698x con longitud de aceptación de 4,59, lo que reduce la latencia percibida en resolución paso a paso de problemas.
- Extracción de información estructurada: con 1,583x y aceptación de 4,07, es adecuado para pipelines que convierten texto libre en JSON o campos tabulares en local.
- Chat de un solo usuario con contexto de 4096 tokens: el consumo pico medido es de 2552 MiB con objetivo Q4_K_M, borrador ganador y KV cache q8_0, por lo que cabe en GPUs de 8 GB o más.
- Despliegue en estaciones de trabajo sin conectividad: al ser GGUF y funcionar con llama.cpp, se puede ejecutar completamente offline en hardware consumer.
- Evaluación comparativa de técnicas de especulación: sirve como brazo DFlash2 frente a `ngram-mod` o decodificación plana en experimentos reproducibles con el mismo build de llama.cpp.
- Prototipado de agentes locales de bajo coste: el modelo objetivo de 1,7B más el borrador permite iterar en bucles multi-paso sin depender de APIs externas.

## Benchmarks y rendimiento

Medición del autor en run `NE-099-qwen3-17b-mtbench80-v4`, RTX 4090, llama.cpp upstream, 80 prompts, decodificación greedy, `-c 4096`, KV cache q8_0, orden A/B/B/A balanceado por categorías, spread de líneas base A/A del 1,17%.

| Brazo | tok/s ponderados | vs Plain (IC bootstrap) | vs ngram-mod | Longitud de aceptación en vivo | Divergencias de margen amplio |
|---|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 386,18 | baseline | — | — | — |
| ngram-mod | 383,44 | 0,993x | baseline | — | — |
| DFlash2 Q4_K_M | 489,67 | 1,268x [1,200, 1,340] | 1,277x | 3,19 | 0 |
| DFlash2 Q8_0 | 497,92 | 1,289x [1,229, 1,355] | 1,299x | 3,21 | 0 |

Desglose por categoría para DFlash2 Q8_0:

| Categoría | vs Plain | Longitud de aceptación en vivo |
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

- VRAM pico medida: 2552 MiB con objetivo `Qwen3-1.7B-Q4_K_M`, borrador ganador y KV cache q8_0 a `-c 4096`.
- GPU de referencia en la medición: RTX 4090 (24 GB). El autor indica que también es apto para tarjetas más pequeñas con el objetivo de 1,7B.
- Cabe en GPUs consumer: cualquier tarjeta con al menos 3-4 GB de VRAM libre para esta configuración concreta; con contexto mayor o KV cache en f16 el margen se reduce.
- Despliegue: `llama-server` de llama.cpp build `b12377` o superior, con `-md` para el borrador, `-ngl 99 -ngld 99`, `-fa on` y `--spec-type draft-dflash2`.
- Throughput medido: 497,92 tok/s ponderados con Q8_0 y 489,67 tok/s con Q4_K_M, frente a 386,18 tok/s sin especulación.
- Alta concurrencia: para dos a cuatro slots simultáneos, el autor recomienda `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`; con batching intenso, la decodificación plana por lotes es más rápida.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Aceleración medida | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| DFlash2 Q8_0 (este) | Borrador especulativo | 304.894.976 | 4096 configurado | 1,289x vs plain; 1,299x vs ngram-mod | apache-2.0 | GGUF en HF |
| DFlash2 Q4_K_M (este) | Borrador especulativo | 304.894.976 | 4096 configurado | 1,268x vs plain; 1,277x vs ngram-mod | apache-2.0 | GGUF en HF |
| ngram-mod | Especulación n-grama en llama.cpp | no disponible | no disponible | 0,993x vs plain (referencia) | no disponible | Integrado en llama.cpp |
| Qwen3-1.7B (objetivo) | Modelo generativo | 1,7B (nominal) | hasta 4096 en la prueba | 386,18 tok/s como línea base | apache-2.0 | GGUF en unsloth/Qwen3-1.7B-GGUF |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Qwen3-1.7B como objetivo y llama.cpp `b12377` o superior; sin esa build, `--spec-type draft-dflash2` no está disponible.
- Concurrencia alta: bajo batching intenso, la decodificación plana por lotes supera al borrador; el autor recomienda parámetros específicos para 2-4 slots.
- Empates cercanos en greedy: la verificación multi-fila puede invertir argmax casi empatados en matmuls cuantizados. En la ejecución reportada, todas las divergencias se confirmaron con margen de logit superior a 0,50 y 0 divergencias al replicar secuencialmente.
- Idiomas: la model card declara únicamente inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni de tasa de alucinación para el borrador; al heredar del objetivo Qwen3-1.7B, comparte sus riesgos, pero no se aportan métricas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo y de los datos de entrenamiento originales.
- Contexto efectivo limitado por la ventana deslizante de 2048 en las tres primeras capas del borrador; no se debe asumir contexto largo en el borrador aunque el objetivo lo soporte.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de las cifras del autor.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-1.7B-DFlash2-GGUF
- Modelo base original del borrador: https://huggingface.co/rasyosef/Qwen3-1.7B-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-1.7B
- GGUF del objetivo usado en la guía: https://huggingface.co/unsloth/Qwen3-1.7B-GGUF
- Autor: https://oneiron.dev

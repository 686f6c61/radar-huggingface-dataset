# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 es una cuantización de los pesos de Qwen3-4B-Thinking-2507 (modelo de razonamiento de 4.000 millones de parámetros desarrollado por Alibaba Qwen) preparada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole). En lugar de pesos en punto flotante convencional, el repositorio almacena los tensores de atención y MLP en formato de bloque flotante `bfloat4_b` o `bfloat8_b` dispuestos como *tiles* nativos de Tensix, mientras que el resto de tensores permanece en BF16.

El modelo base es un transformer causal de 36 capas con atención GQA (32 cabezas de consulta y 8 de clave/valor), 4.000 millones de parámetros totales (3.600 millones sin embeddings) y una ventana de contexto nativa de 262.144 tokens. La variante 2507 está entrenada exclusivamente en modo de razonamiento (etiquetas think obligatorias en la plantilla de chat) y mejora sustancialmente las versiones anteriores en matemáticas, lógica, código y seguimiento de instrucciones.

La relevancia de esta ficha radica en que es una de las pocas publicaciones que ofrece pesos cuantizados a 4 y 8 bits específicamente empaquetados para hardware Tenstorrent, con métricas de degradación (KL frente a BF16) y rendimiento medido en un chip Blackhole p300c. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., distribuido bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con GQA (32 cabezas Q, 8 cabezas KV), 36 capas |
| Parámetros totales | 4,0 mil millones (3,6 mil millones sin embeddings) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en atención y MLP; resto de tensores en BF16; empaquetado como tiles Tensix |
| Idiomas soportados | No disponible en la model card (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal denso de 36 capas con atención de consulta agrupada (GQA) de 32 cabezas de consulta y 8 de clave/valor, 4.000 millones de parámetros totales y 3.600 millones sin contar embeddings. El contexto nativo alcanza 262.144 tokens. El entrenamiento combina preentrenamiento y postentrenamiento; la versión 2507 se centra en escalar la capacidad de razonamiento, con una longitud de pensamiento ampliada y mejoras en instrucciones, uso de herramientas y alineación con preferencias humanas. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La contribución específica de Xylolabs es la cuantización a bloque flotante para Tensix: los tensores de atención y MLP se convierten a `bfloat4_b` o `bfloat8_b` y se almacenan como *tiles* nativos del acelerador, con el resto en BF16. Según la model card, la degradación medida como KL medio frente a BF16 sobre 16.256 posiciones en inglés y coreano es de 0,04599 para BFP4 y 0,00087 para BFP8. El repositorio incluye herramientas para desempaquetar los tiles a BF16 (`python -m tensix_bfp.packed unpack`) y un ejecutor (`tensix-runner`) para cargar los pesos directamente en hardware Tenstorrent.

## Capacidades

- Generación de texto con modo de razonamiento obligatorio: la plantilla de chat incluye por defecto la etiqueta think de apertura, por lo que la salida puede mostrar solo la etiqueta de cierre; no existe modo sin razonamiento.
- Razonamiento lógico, matemáticas, ciencia y código de forma explícita y extensa (la model card recomienda su uso en tareas de alta complejidad).
- Comprensión de contexto largo de hasta 262.144 tokens, con mejoras declaradas en la versión 2507.
- Seguimiento de instrucciones y alineación con preferencias humanas (mejoras declaradas en IFEval y Arena-Hard v2).
- Uso de herramientas (*tool calling*) y capacidades de agente, según los benchmarks de la sección Agent de la model card (datos parciales en la información disponible).
- Capacidades multilingües: la evaluación de cuantización cubre inglés y coreano, pero la model card no enumera los idiomas oficialmente soportados.
- Ejecución en aceleradores Tenstorrent Tensix mediante `tensix-runner`; también es posible desempaquetar a BF16 para su uso con `transformers`.

## Casos de uso

- Razonamiento matemático y científico en entornos de investigación: el modelo está optimizado para cadenas de pensamiento largas y obtiene 81,3 en AIME25 y 65,8 en GPQA, por lo que resulta adecuado para resolver problemas de competición y preguntas de nivel experto en un contexto de 262.144 tokens.
- Generación y revisión de código en pipelines de desarrollo: con 55,2 en LiveCodeBench v6 y soporte de *tool calling*, puede integrarse como asistente de programación en flujos de integración continua para explicar fallos, proponer parches y validar cambios.
- Despliegue en hardware Tenstorrent Blackhole o Wormhole: los pesos empaquetados en `bfp8-packed/` o `bfp4-packed/` permiten ejecutar el modelo en un único chip p300c con 71 W de consumo y 83,33 tok/s de decodificación sostenida, lo que lo hace apto para inferencia de borde o en centros de datos con aceleradores Tensix.
- Evaluación de cuantización en producción: los datos de KL frente a BF16 (0,00087 en BFP8 y 0,04599 en BFP4) permiten decidir entre ambas variantes según la tolerancia a degradación y el presupuesto de memoria (3,612 GB empaquetados en BFP4 frente a 5,428 GB en BFP8).
- Asistente de análisis de documentos extensos: la ventana de 262.144 tokens facilita el resumen y la extracción de información de contratos, informes técnicos o bases de código completas en una sola pasada.
- Agentes multi-paso con uso de herramientas: el modelo puede encadenar razonamiento y llamadas a funciones en tareas de automatización (consulta de APIs, ejecución de comandos, recuperación de información) gracias a su modo de pensamiento explícito y a las mejoras de la versión 2507 en la categoría Agent.
- Investigación sobre formatos de bloque flotante: el repositorio sirve como referencia reproducible para estudiar el impacto de BFP4 y BFP8 en un modelo de razonamiento de 4.000 millones de parámetros, con scripts de empaquetado y desempaquetado disponibles.

## Benchmarks y rendimiento

Rendimiento del modelo base Qwen3-4B-Thinking-2507 frente a versiones anteriores (datos de la model card del modelo base):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 (25.02-25.05) | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |

Métricas de cuantización del repositorio (KL medio frente a BF16 sobre 16.256 posiciones en inglés y coreano):

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL medio a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP en `bfloat4_b`; resto en BF16 | 3,612 | 0,04599 |
| `bfp8-packed/` | Atención y MLP en `bfloat8_b`; resto en BF16 | 5,428 | 0,00087 |

Rendimiento medido en un chip Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner ce67aea`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 4.269,58 | 78,79 | 69,69 | 83,33 | 71,0 | 0,853 |

Para `bfp8-packed/`, las capas 0, 18 y 35 alcanzan PCC ≥ 0,999946 y la decodificación voraz coincide con Transformers en 31 de 32 casos más un empate (0 discrepancias). No se han publicado resultados de benchmarks para la variante `bfp4-packed/` en la información disponible.

## Requisitos de hardware

- VRAM o memoria equivalente: 3,612 GB empaquetados para `bfp4-packed/` y 5,428 GB para `bfp8-packed/` (tamaño del repositorio: 7,5 GB). No se dispone de estimaciones de memoria de activaciones ni de caché KV para el contexto completo de 262.144 tokens.
- GPU recomendadas: no aplica de forma nativa; los pesos están empaquetados como tiles Tensix y requieren un acelerador Tenstorrent. Para su uso en GPU convencional es necesario desempaquetar a BF16 con `python -m tensix_bfp.packed unpack`, lo que multiplica el tamaño de los pesos.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada. La model card solo documenta ejecución en Tenstorrent Blackhole p300c.
- Opciones de despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa en hardware Tenstorrent; `tensix-bfp-gptq` para desempaquetar tiles a BF16 y usar con `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: en un chip Blackhole p300c con `bfp8-packed/`, 4.269,58 tok/s de prefill (pp512), 78,79 tok/s de generación a distancia 0, 69,69 tok/s a distancia 4096 y 83,33 tok/s de decodificación sostenida, con 71 W de consumo y 0,853 J/token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 (este) | 4,0 B (3,6 B sin embeddings) | 262.144 | Apache 2.0 | Hugging Face, pesos Tensix BFP4/BFP8 | Cuantizado para Tenstorrent; KL 0,04599 (BFP4) y 0,00087 (BFP8) |
| Qwen3-4B-Thinking-2507 (base) | 4,0 B (3,6 B sin embeddings) | 262.144 | Apache 2.0 | Hugging Face, BF16 | Referencia de calidad; AIME25 81,3, GPQA 65,8 |
| Qwen3-4B Thinking (versión anterior) | 4,0 B | No disponible | Apache 2.0 | Hugging Face | AIME25 65,6, GPQA 55,9, LiveCodeBench 48,4 |
| Qwen3-30B-A3B Thinking | 30 B totales (MoE) | No disponible | Apache 2.0 | Hugging Face | Referencia de gama superior; AIME25 70,9, MMLU-Pro 78,5 |

No se dispone de datos de otros modelos cuantizados para Tenstorrent en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo funciona en modo de razonamiento: la plantilla de chat incluye la etiqueta think de apertura de forma automática y no se puede desactivar, lo que incrementa la longitud de las respuestas y el coste de inferencia.
- La model card advierte de que la versión 2507 tiene una longitud de pensamiento mayor y recomienda su uso en tareas de razonamiento muy complejas; en consultas simples puede resultar ineficiente.
- La cuantización BFP4 introduce una degradación medible (KL 0,04599 frente a 0,00087 en BFP8); para tareas sensibles a la precisión conviene validar la variante BFP4 antes de usarla en producción.
- Los pesos están empaquetados como tiles Tensix y no son cargables directamente por `transformers` sin desempaquetar a BF16, lo que aumenta el espacio en disco y la memoria necesaria.
- El rendimiento publicado corresponde únicamente a un chip Blackhole p300c con `bfp8-packed/`; no hay datos de `bfp4-packed/`, de configuraciones multi-chip ni de otros aceleradores Tenstorrent.
- La model card no enumera los idiomas soportados oficialmente; la evaluación de cuantización solo cubre inglés y coreano.
- No se detallan sesgos conocidos, tasas de alucinación ni restricciones adicionales más allá de la licencia Apache 2.0.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La información de benchmarks de la categoría Agent aparece truncada en la model card proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- README del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/768f209d9ea81521153ed38c47d515654e938aea/README.md
- Ejecutor para Tenstorrent: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización y empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Artículo de referencia (arXiv): https://arxiv.org/abs/2505.09388

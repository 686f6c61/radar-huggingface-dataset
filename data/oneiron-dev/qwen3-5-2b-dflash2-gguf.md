# oneiron-dev/Qwen3.5-2B-DFlash2-GGUF

## Resumen

Qwen3.5-2B-DFlash2-GGUF es una conversión a formato GGUF del modelo borrador (draft model) `rasyosef/Qwen3.5-2B-DFlash2`, un modelo auxiliar de decodificación especulativa diseñado para acelerar la inferencia de `Qwen/Qwen3.5-2B` en `llama.cpp`. Lo publica el usuario `oneiron-dev` (Oneiron) bajo licencia Apache 2.0, y su función no es generar respuestas finales por sí mismo, sino proponer tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo el coste por token generado.

El modelo emplea la técnica DFlash2 con `block_size=8`, integrada de forma nativa en `llama.cpp` a partir de la build `b12377` mediante el flag `--spec-type draft-dflash2`, sin necesidad de parches ni cambios en el cliente. Está pensado para inferencia local en una sola GPU (RTX 4090 o tarjetas menores cuando el objetivo es de 2B), en cargas de un solo usuario: código, matemáticas, razonamiento y chat.

Su relevancia práctica reside en las cifras medidas: sobre 80 prompts held-out en una RTX 4090, la variante Q8_0 del borrador alcanza 501,22 tok/s frente a 358,50 tok/s del objetivo en modo plano, un 1,399x de aceleración con una longitud de aceptación media de 3,20 tokens, manteniendo un pico de VRAM de solo 2902 MiB junto al objetivo en Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo borrador de decodificación especulativa DFlash2, `block_size=8`) |
| Parametros totales | 354.243.584 (dato real de safetensors del repo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los benchmarks se ejecutaron con `-c 4096` |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (ambos publicados en el repo) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`qwen3.5-2b-dflash2-Q8_0.gguf`, 387.585.952 bytes; `qwen3.5-2b-dflash2-Q4_K_M.gguf`, 217.536.416 bytes) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa derivado de `Qwen/Qwen3.5-2B` y entrenado por `rasyosef` con la técnica DFlash2, que opera con bloques de 8 tokens. Comparte los embeddings de entrada y el `lm_head` con el modelo objetivo, de modo que el borrador solo aporta las capas transformer necesarias para proponer secuencias candidatas que el modelo de 2B verifica de forma multi-fila. Esta compartición explica el reducido tamaño del artefacto (unos 354 millones de parámetros) frente al modelo objetivo.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el borrador. La integración en `llama.cpp` es nativa desde la build `b12377` y se activa con `--spec-type draft-dflash2`, con parámetros de control como `--spec-draft-n-max 7` y `--spec-draft-p-min 0`; para muestreo no greedy debe añadirse `--spec-draft-sampling probabilistic`.

## Capacidades

- Aceleración de decodificación especulativa sobre `Qwen/Qwen3.5-2B` en `llama.cpp`, con verificación multi-fila de tokens candidatos.
- Generación de propuestas de tokens en bloques de 8 (`block_size=8`) con longitud de aceptación media de 3,20 tokens en Q8_0.
- Soporte de decodificación greedy y no greedy (esta última mediante `--spec-draft-sampling probabilistic`).
- Funcionamiento en un solo usuario y una sola GPU, con soporte limitado para concurrencia (2-4 slots con ajustes específicos).
- Integración directa con `llama-server` sin parches ni cambios en el cliente.
- No es un modelo de propósito general: no está pensado para generar respuestas finales, tool calling ni razonamiento autónomo por sí mismo.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Aceleración de inferencia local en una RTX 4090: cargar el borrador Q8_0 junto a `Qwen3.5-2B-Q4_K_M.gguf` con `-md` y `--spec-type draft-dflash2` permite pasar de 358,50 a 501,22 tok/s en cargas de un solo usuario, lo que reduce la latencia percibida en asistentes interactivos.
- Cargas de matemáticas y razonamiento: la categoría `math` alcanza 1,770x de aceleración con longitud de aceptación de 4,16 tokens, el mejor resultado por categoría, lo que lo hace idóneo para pipelines de resolución de problemas paso a paso.
- Extracción de información estructurada: la categoría `extraction` logra 1,450x con aceptación de 3,42 tokens, útil en tareas de parsing de documentos y generación de JSON donde la salida es predecible.
- Asistencia de código en local: `coding` rinde 1,336x con aceptación de 3,03 tokens, adecuado para autocompletado y generación de funciones en entornos de desarrollo sin conexión.
- Chat y roleplay de un solo usuario: `roleplay` (1,343x) y `writing` (1,325x) mantienen ganancias moderadas pero consistentes, apropiadas para interfaces conversacionales locales.
- Despliegue en GPUs de gama media: con un pico de 2902 MiB usando objetivo Q4_K_M, borrador ganador y KV cache `q8_0` a `-c 4096`, cabe en tarjetas de 8 GB o menos, lo que habilita estaciones de trabajo modestas.
- Comparación de estrategias de aceleración: sirve para evaluar DFlash2 frente a `ngram-mod` (1,496x de mejora relativa del borrador Q8_0 sobre `ngram-mod`) en un mismo servidor y build.

## Benchmarks y rendimiento

Resultados del run `NE-098-qwen35-2b-mtbench80-v4` sobre `question.jsonl` (80 prompts no vistos, 8 categorías equilibradas, decodificación greedy, un solo usuario, `-c 4096`, KV cache `q8_0`, RTX 4090, `llama.cpp` upstream, orden A/B/B/A con dos baselines en frío y dispersión A/A del 6,12%):

| Arm | Tok/s ponderados | vs Plain (IC bootstrap) | vs `ngram-mod` | Longitud de aceptación | Divergencias de margen amplio |
|---|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 358,50 | baseline | — | — | — |
| `ngram-mod` | 335,11 | 0,935x | baseline | — | — |
| DFlash2 Q4_K_M | 467,56 | 1,305x [1,257; 1,357] | 1,395x | 3,18 | 0 |
| DFlash2 Q8_0 | 501,22 | 1,399x [1,349; 1,453] | 1,496x | 3,20 | 0 |

Desglose por categoría para DFlash2 Q8_0:

| Categoría | vs Plain | Longitud de aceptación |
|---|---:|---:|
| coding | 1,336x | 3,03 |
| extraction | 1,450x | 3,42 |
| humanities | 1,297x | 2,91 |
| math | 1,770x | 4,16 |
| reasoning | 1,456x | 3,30 |
| roleplay | 1,343x | 3,03 |
| stem | 1,323x | 2,98 |
| writing | 1,325x | 3,08 |

## Requisitos de hardware

- VRAM: pico de 2902 MiB con objetivo `Qwen3.5-2B-Q4_K_M`, borrador ganador y KV cache `q8_0` a `-c 4096`.
- GPU recomendadas: RTX 4090 (24 GB) como referencia de medida; tarjetas menores son viables para objetivos de 2B según la model card.
- Cabe en GPU de consumo: sí, con un pico inferior a 3 GB en la configuración medida.
- Despliegue: `llama.cpp` build `b12377` o superior con `llama-server`; flags clave `-md`, `-ngl 99`, `-ngld 99`, `-fa on`, `--cache-type-k q8_0`, `--cache-type-v q8_0`, `--jinja`, `--spec-type draft-dflash2`, `--spec-draft-n-max 7`, `--spec-draft-p-min 0`.
- Throughput: 501,22 tok/s ponderados con Q8_0 y 467,56 tok/s con Q4_K_M, frente a 358,50 tok/s del objetivo en plano.
- Concurrencia: para 2-4 slots usar `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`; con batching intenso la decodificación por lotes en plano es más rápida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-DFlash2-GGUF (este) | 354.243.584 | no disponible (benchmarks a 4096) | Borrador especulativo DFlash2 | apache-2.0 | GGUF en Hugging Face |
| `ngram-mod` (método integrado en `llama.cpp`) | no disponible | no disponible | Borrador basado en n-gramas | no disponible | Integrado en `llama.cpp` |
| `rasyosef/Qwen3.5-2B-DFlash2` | no disponible | no disponible | Borrador DFlash2 en formato original | apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-2B` (objetivo) | no disponible | no disponible | Modelo generativo de propósito general | no disponible | Hugging Face |

En el benchmark citado, este borrador Q8_0 supera a `ngram-mod` en 1,496x y al objetivo en plano en 1,399x; la variante Q4_K_M queda en 1,395x sobre `ngram-mod` y 1,305x sobre plano.

## Limitaciones y advertencias

- No es un modelo de propósito general: solo sirve como borrador para `Qwen/Qwen3.5-2B`; no debe usarse para generar respuestas finales.
- Alta concurrencia: con batching pesado, la decodificación por lotes en plano es más rápida; para 2-4 slots hay que aplicar flags específicos y aun así el beneficio se reduce.
- Empates cercanos en greedy: la verificación multi-fila puede invertir argmax casi empatados en multiplicaciones cuantizadas; en el run held-out todas las divergencias se replicaron secuencialmente sobre el objetivo plano con 0 divergencias y margen de logit superior a 0,50, pero el riesgo persiste en otros conjuntos.
- Idioma: solo inglés declarado; el rendimiento en otros idiomas no está medido.
- Contexto: la model card no especifica la ventana nativa; los benchmarks usan 4096 tokens.
- Dependencia de versión: requiere `llama.cpp` `b12377` o superior; builds anteriores no soportan `--spec-type draft-dflash2`.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo objetivo (`Qwen/Qwen3.5-2B`) deben verificarse por separado.
- Sin datos publicados sobre sesgos, alucinación o composición del dataset de entrenamiento del borrador.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-2B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Borrador original: https://huggingface.co/rasyosef/Qwen3.5-2B-DFlash2
- GGUF del objetivo: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Oneiron: https://oneiron.dev

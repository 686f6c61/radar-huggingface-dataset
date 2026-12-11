# SlayerLab/gollem-v5-ckpts

## Resumen

GoLLeM-v5 es una familia de modelos de lenguaje en inglés de tamano muy reducido (16M a 128M parámetros) desarrollada por SlayerLab. Se trata de decodificadores GPT de linaje nanoGPT, entrenados específicamente para competir en el Glint Tiny-ML Leaderboard, un ranking de modelos minúsculos. El repositorio no contiene un único modelo, sino un estudio de escalado controlado (tokens, anchura, optimizador) junto con experimentos de atribución de datos sobre el modelo de 64M, con ejecuciones emparejadas que solo difieren en la composición del corpus.

La relevancia de esta ficha es metodológica antes que de producto: los checkpoints se publican con especificaciones completas (hash del pool de datos, versión del entrenador, semilla, pasos y tokens), y la métrica reportada ("eff") proviene de un protocolo canónico de evaluación, no de una selección del mejor checkpoint. Los dos modelos finales son GoLLeM-v5 64M (14 capas, d_model 576, 9 cabezas, 62,9M parámetros) y GoLLeM-v5 128M (16 capas, d_model 768, 12 cabezas, 122,8M parámetros), ambos finalizados a finales de septiembre de 2026.

El modelo resuelve un nicho concreto: servir de referencia reproducible para estudiar cómo escalan el rendimiento y la atribución de datos en modelos por debajo de 100M de parámetros, con presupuestos de entrenamiento de miles de millones de tokens. No está pensado para uso en producción general, sino para investigación y experimentación a pequena escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder GPT-style (linaje nanoGPT) |
| Parámetros totales | 62,9M (variante 64M) / 122,8M (variante 128M); también hay checkpoints de 16M, 31,3M, 32M y 145,6M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoints en PyTorch sin cuantizar) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`ckpt.pt`, `ckpt_<N>k.pt`) |
| Dataset de entrenamiento | SlayerLab/minimal-en-corpus-5b; ARC-MIX; FineWeb-Edu en experimentos |
| Tarea | text-generation |
| Repositorio | 105,3 GB (múltiples runs y checkpoints) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de estilo GPT con atención estándar, derivado de la línea nanoGPT. La variante 64M usa 14 capas, dimensión de modelo 576 y 9 cabezas de atención (62,9M parámetros). La variante 128M usa 16 capas, dimensión 768 y 12 cabezas (122,8M parámetros). No se documenta en la información disponible el uso de atención lineal, SSM ni arquitecturas híbridas.

El entrenamiento se organiza en una serie de estudios de escalado y optimizador. El modelo insignia de 64M (v1_muon) usa el optimizador Muon, el corpus ARC-MIX (hash `e87f594f…`), 400k pasos y 13,1B tokens con semilla 1337. La variante de 128M replica la misma receta y datos. Los modelos finales de GoLLeM-v5 se entrenaron hasta 760k pasos con checkpoints cada 20k. Hay además experimentos de atribución de datos que parten del paso 320k del modelo de 64M y continúan 80k pasos de la cola coseno con distintas mezclas (ARC-MIX puro, 45% ARC-MIX + 55% educativo, Q&A duplicado, control de semilla 1338), y pruebas desde cero de 32M con el entrenador r6 (150k pasos, 4,9B tokens) comparando FineWeb-Edu frente a ARC-MIX. La innovación metodológica destacable es la publicación de reglas de selección escritas antes de conocer los resultados, y el uso de la métrica "eff" bajo un protocolo canónico.

## Capacidades

- Generación de texto en inglés a partir de prompts, en formato de modelo causal autoregresivo.
- Razonamiento y conocimiento general limitados por el tamano (por debajo de 130M de parámetros).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés; no se reportan otros idiomas.
- No se documentan modos especiales (thinking, visión, audio).
- Adecuado para experimentación con escalado, optimizadores y mezclas de datos.

## Casos de uso

- Investigación sobre leyes de escalado en modelos pequenos: comparar los checkpoints de 16M, 32M, 64M y 128M bajo la misma receta permite aislar el efecto del tamano y de los tokens con presupuestos de 3B a 18B tokens.
- Estudios de atribución de datos: las ejecuciones emparejadas sobre el modelo de 64M (ARC-MIX frente a mezclas educativas y Q&A) sirven para medir el impacto de la composición del corpus con control de semilla.
- Evaluación de optimizadores: la comparación entre Muon y recetas alternativas (z-loss, logit cap, WSD) en el mismo corpus ofrece un banco de pruebas reproducible para investigadores de entrenamiento.
- Docencia y formación: modelos de menos de 130M parámetros que caben en una GPU de consumo y permiten explicar el ciclo completo de entrenamiento y evaluación sin infraestructura grande.
- Reproducción de resultados de leaderboard: los checkpoints y los enlaces de seguimiento (track.fabryka.ai) permiten verificar las métricas "eff" reportadas en el Glint Tiny-ML Leaderboard.
- Generación de texto de bajo coste en entornos de prueba: útil para prototipar pipelines de inferencia (tokenización, decodificación, evaluación) antes de escalar a modelos mayores.
- Experimentos de destilación o inicialización: los checkpoints intermedios (40k, 80k, 160k, 320k, 360k, 400k) permiten estudiar la evolución del aprendizaje y servir como punto de partida para fine-tuning controlado.

## Benchmarks y rendimiento

Los resultados publicados se expresan en la métrica "eff" del protocolo canónico del Glint Tiny-ML Leaderboard, no en benchmarks estándar como MMLU o HumanEval.

| Modelo | Parámetros | Tokens | eff (protocolo canónico) |
|---|---|---|---|
| GoLLeM-v5 64M final (14×576) | 62,9M | 760k pasos | 76,07 |
| GoLLeM-v5 128M final (16×768) | 122,8M | 760k pasos | 76,94 |
| v1 64M flagship (Muon) | 62,9M | 13,1B | 75,81 |
| v1 128M (Muon) | 122,8M | 13,1B | 75,84 |
| run_32m_16b | 32M | 16B | 75,41 |
| run_16m_expanded | 16M | 16B | 74,33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 62,9M parámetros en fp32 ocupa aproximadamente 0,25 GB de pesos; en fp16, unos 0,13 GB. El de 122,8M ocupa aproximadamente 0,49 GB en fp32 y 0,25 GB en fp16. La VRAM adicional depende de la longitud de contexto y del tamano de batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser checkpoints PyTorch sin formato GGUF publicado, el despliegue requiere cargar los pesos con PyTorch o convertirlos a GGUF para llama.cpp/Ollama. No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| GoLLeM-v5 64M | 62,9M | no disponible | Apache 2.0 | Hugging Face | eff 76,07 (protocolo Glint) |
| GoLLeM-v5 128M | 122,8M | no disponible | Apache 2.0 | Hugging Face | eff 76,94 (protocolo Glint) |
| GPT-2 small (referencia de la categoría) | 124M | 1024 | MIT | Amplia | no comparable directamente (métricas distintas) |
| Modelos nanoGPT de referencia | variable | variable | variable | Repositorios de investigación | no disponible |

No se dispone de datos de benchmarks comunes que permitan una comparación numérica directa con alternativas de la misma categoría; la comparación se limita a tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse principalmente en corpus en inglés (ARC-MIX, FineWeb-Edu), hereda los sesgos de esas fuentes; no se documenta una evaluación de sesgos.
- Riesgo de alucinación: alto en proporción a su capacidad; con menos de 130M de parámetros, la fidelidad factual es limitada.
- Limitaciones de contexto e idioma: solo inglés y longitud de contexto no documentada; no apto para tareas multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- Caveat de producción: el repositorio contiene múltiples runs y checkpoints intermedios; es necesario identificar el checkpoint concreto (`ckpt_760k.pt` para los finales) y verificar la regla de selección documentada en cada carpeta.
- El modelo de 128M se entrenó reanudando desde el paso 120k, lo que puede introducir diferencias respecto a un entrenamiento continuo.
- No se documentan medidas de seguridad, filtrado de salidas ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/gollem-v5-ckpts
- Dataset: https://huggingface.co/datasets/SlayerLab/minimal-en-corpus-5b
- Glint Tiny-ML Leaderboard: https://huggingface.co/spaces/Glint-Research/Tiny-ML-Leaderboard
- Seguimiento del run 64M final: https://track.fabryka.ai/run/a7e6791b-30c5-4546-b157-8aac12c4d6fd
- Seguimiento del run 128M final: https://track.fabryka.ai/run/d96091ad-922b-404c-8e8d-6ddaa5fa090a
- Seguimiento del 64M flagship v1: https://track.fabryka.ai/run/16b892d3-2a72-4b54-a595-6f03a9ad4a8b
- Seguimiento del 128M v1: https://track.fabryka.ai/run/df196fb9-1918-4dc7-a581-a23b2b0a820f
- Seguimiento del control de atribución de datos: https://track.fabryka.ai/run/ec34c7bb-91b5-413f-8362-4a7e979dcfae

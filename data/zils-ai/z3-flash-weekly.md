# zils-ai/z3-flash-weekly

## Resumen

z3-flash-weekly es un modelo de extracción de características y toma de decisiones publicado por zils-ai, construido como un "model soup": una media aritmética de pesos de dos modelos entrenados y publicados por mineros de la red zils (joamCriff123/zils-flash-f1128a y joamCriff123/zils-flash-f1211a). No es una release oficial de z3-flash, sino la base semanal que los mineros utilizan como punto de partida para entrenar en la ronda siguiente; el entrenamiento y el servicio a clientes permanecen sobre el modelo liberado.

El repositorio corresponde a la semana 2026-w51 (ronda d3-flash-2026-12-14) y contiene 8.392.695.024 parámetros en pesos completos, con un tamaño de repositorio de 16,8 GB en formato safetensors. La arquitectura declarada en los metadatos es qwen3_5, con código personalizado (custom_code) y pipeline de feature-extraction. La licencia es Apache-2.0, aunque cada ingrediente conserva su propia licencia permisiva (Apache-2.0, MIT o BSD, exigida por el validador a todos los cuerpos participantes).

La relevancia de este modelo es acotada: se trata de un artefacto interno de un proceso de minería descentralizada, útil para quienes participan en el pool d3-flash y necesitan una base semanal verificable mediante hash, no para aplicaciones de producción generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según metadatos del Hub; requiere custom_code) |
| Parametros totales | 8.392.695.024 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (cada ingrediente conserva su licencia permisiva: Apache-2.0, MIT o BSD) |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Tamano del repositorio | 16,8 GB |
| Hash del soup | 5d261c9450aa3858fa79321f7065f8c6a8cd3a8fcc10115bb50b0e67523f26eb |
| Temperatura | 1.2589254117941682 (ajustada sobre el conjunto sellado) |
| Ronda | d3-flash-2026-12-14 |
| Semana | 2026-w51 |

## Arquitectura y entrenamiento

El modelo es un model soup: una media simple de los pesos de dos cuerpos entrenados y publicados por mineros, joamCriff123/zils-flash-f1128a (commit a15b164, hash de cuerpo 343e8e76a135) y joamCriff123/zils-flash-f1211a (commit 37c70d6, hash de cuerpo 66de261673e7). La arquitectura subyacente es qwen3_5, según los metadatos del Hub, y el pipeline declarado es feature-extraction, con etiquetas de decision-model, model-soup y merge.

El proceso de selección lo realiza el "weekly judge" del validador que publica el repositorio, escogiendo el soup sobre un conjunto privado sellado; la temperatura de 1.2589254117941682 se ajustó sobre ese mismo conjunto y queda registrada en los metadatos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Extracción de características (feature-extraction), según el pipeline declarado en el Hub.
- Modelo de decisión (decision-model), según las etiquetas del repositorio.
- Base de entrenamiento semanal para mineros del pool d3-flash: los mineros entrenan a partir de este soup y publican nuevos cuerpos.
- Verificación de integridad mediante hash del soup (zils.soup.soup_hash) y descarga controlada con zils-miner weekly-base --pool d3-flash.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Minería en el pool d3-flash: un minero descarga la base semanal con `zils-miner weekly-base --pool d3-flash --week 2026-w51`, verifica el soup hash y entrena su propio cuerpo a partir de estos pesos, publicándolo para la siguiente ronda.
- Reproducción de la ronda d3-flash-2026-12-14: investigadores del proceso pueden reconstruir la media de pesos a partir de los dos ingredientes referenciados (commits a15b164 y 37c70d6) y comprobar que coincide con el hash publicado.
- Auditoría de integridad de pesos: el hash del soup y los hashes de cuerpo de cada ingrediente permiten verificar que los pesos descargados no han sido alterados antes de usarlos como base de entrenamiento.
- Evaluación del ajuste de temperatura: la temperatura registrada (1.2589254117941682) permite reproducir la calibración del judge sobre el conjunto sellado en experimentos posteriores.
- Integración en pipelines de feature-extraction: al declarar el pipeline feature-extraction, el modelo puede cargarse con transformers (custom_code) para obtener representaciones vectoriales en tareas internas de decisión.
- Estudio comparativo de model soups: sirve como ejemplo documentado de media aritmética de pesos entre dos cuerpos con licencias permisivas, útil para analizar el efecto del merging en modelos de 8.392 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, 8.392.695.024 parámetros en pesos completos (16,8 GB en safetensors) requieren aproximadamente 17 GB en fp16/bf16 solo para pesos, más memoria para activaciones y KV cache.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; por tamaño de pesos, una GPU con 24 GB (por ejemplo, RTX 4090) podría alojar los pesos en fp16 sin margen amplio para contexto, pero no hay confirmación en la documentación.
- Opciones de despliegue: carga mediante transformers con custom_code (según metadatos). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-ai/z3-flash-weekly | 8.392.695.024 | no disponible | Apache-2.0 | Hugging Face (repo zils-ai/z3-flash-weekly) | Model soup semanal, base de minería |
| joamCriff123/zils-flash-f1128a | no disponible | no disponible | permisiva (Apache-2.0, MIT o BSD) | Hugging Face (commit a15b164) | Ingrediente del soup |
| joamCriff123/zils-flash-f1211a | no disponible | no disponible | permisiva (Apache-2.0, MIT o BSD) | Hugging Face (commit 37c70d6) | Ingrediente del soup |

No se dispone de datos de rendimiento ni de contexto para establecer comparativas cuantitativas con modelos de la misma categoría.

## Limitaciones y advertencias

- No es una release de z3-flash: el autor indica explícitamente que el entrenamiento de clientes y el servicio permanecen sobre el modelo liberado.
- El modelo está pensado como base de entrenamiento para mineros; su uso directo en producción no está documentado ni respaldado.
- No se documentan sesgos conocidos, pero tampoco se documenta el dataset de entrenamiento, por lo que no es posible evaluar sesgos.
- Riesgo de alucinación: no evaluable, ya que el pipeline declarado es feature-extraction y no generación de texto.
- Longitud de contexto e idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- Requiere custom_code para cargarse en transformers, lo que implica ejecutar código del repositorio y revisar su procedencia.
- Cada ingrediente conserva su propia licencia permisiva (Apache-2.0, MIT o BSD); aunque el repo declara Apache-2.0, conviene verificar las licencias de los ingredientes antes de uso comercial.
- El modelo se actualiza semanalmente como tag del repositorio; `main` apunta a la última semana, por lo que la reproducibilidad exige fijar el tag o el hash del soup.
- El ajuste de temperatura se realizó sobre un conjunto privado sellado no público, lo que limita la reproducibilidad completa de la calibración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zils-ai/z3-flash-weekly
- Ingrediente 1: https://huggingface.co/joamCriff123/zils-flash-f1128a/tree/a15b164683aae5bacd1904734334713020cff15f
- Ingrediente 2: https://huggingface.co/joamCriff123/zils-flash-f1211a/tree/37c70d67c6dbbef9745713822540caed143b8734

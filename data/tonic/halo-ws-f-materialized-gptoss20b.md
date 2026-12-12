# Tonic/halo-ws-f-materialized-gptoss20b

## Resumen

`halo-ws-f-materialized-gptoss20b` es un artefacto experimental publicado por el usuario Tonic en Hugging Face, no un modelo entrenado de propósito general. Se trata de una reconstrucción completa de Qwen/Qwen3-4B-Instruct-2507 en la que 24 bloques de pesos muestreados (256 valores float32 cada uno, con carga cuantizada a 4 bits) fueron emitidos por un modelo "bit-writer" denominado F y posteriormente decodificados y materializados de vuelta en la matriz de pesos original. El resto de los pesos permanece intacto respecto al modelo base.

El interés del artefacto es metodológico: forma parte de la White Circle Halo Competition (pista `ft-hf`, modelo Qwen/Qwen3-4B-Instruct-2507, fecha de corte 10 de diciembre de 2026), un certamen centrado en el espacio de pesos (*weight-space*). El objetivo declarado es evaluar si un modelo auxiliar puede emitir bits que, al decodificarse, reconstruyan fielmente pesos de un transformer. Los propios autores reportan `mean_rel_err` y `max_rel_err` infinitos y `pass_5pct` de 0.0, es decir, la materialización no superó el umbral de tolerancia del 5 % en la métrica de error relativo.

Aunque el repositorio pesa 13,8 GB y declara 20.914.757.184 parámetros en safetensors, la model card indica que el modelo subyacente es Qwen3-4B-Instruct-2507 y que solo se modificaron 24 bloques pequeños. La discrepancia entre el recuento de parámetros del archivo y el tamaño del modelo base, junto con la falta de documentación sobre el pipeline de evaluación, obliga a tratar este artefacto como material de investigación reproducible, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507); pesos parcialmente reescritos vía materialización de bits |
| Parametros totales | 20.914.757.184 (según safetensors del repo); modelo base declarado: Qwen3-4B-Instruct-2507 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Qwen3-4B-Instruct-2507, no confirmada) |
| Tipos de cuantizacion | 8-bit y mxfp4 (según tags); payloads de pesos muestreados cuantizados a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero: parte de Qwen/Qwen3-4B-Instruct-2507 y sustituye 24 bloques de pesos muestreados (256 valores float32 cada uno) por los valores decodificados a partir de las emisiones de un modelo "bit-writer" llamado F. Según la model card, los payloads se cuantizaron a 4 bits y se decodificaron con la variante `with_scale` mediante el script `competition/daytona_materialize.py materialize`, ejecutado en una Daytona RTX 4090 con las filas fuente `ab_f_v2_gptoss20b_emitted.jsonl` del repositorio `Tonic/halo-ws-f-ab`. Todos los demás pesos son los del base sin tocar.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO, porque no se entrenó un modelo nuevo. La innovación técnica es el propio protocolo de materialización weight-space: emitir bits desde un modelo auxiliar y reconstruir tensores del transformer. Las métricas reportadas en la model card (`n_blocks: 2`, `mean_rel_err: Infinity`, `max_rel_err: Infinity`, `pass_5pct: 0.0`, `ppl_base` y `ppl_materialized` idénticos en 1.516245583430603, `sanity_generation_ok: true`) indican que la evaluación de fidelidad falló en la métrica de error relativo, aunque la generación de sanidad funciona.

## Capacidades

- Generación de texto conversacional heredada del base Qwen3-4B-Instruct-2507.
- Razonamiento y código: capacidades del base, no verificadas de forma independiente en este artefacto.
- Tool calling / function calling: presumiblemente heredado del base; no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingües: no documentadas; los idiomas figuran como "no disponibles".
- Capacidad especial: artefacto de investigación en espacio de pesos, no una capacidad funcional adicional.
- `sanity_generation_ok: true` según la model card, lo que sugiere que el modelo genera texto coherente pese a los errores de materialización.

## Casos de uso

- Reproducción de experimentos weight-space: sirve para replicar el pipeline `daytona_materialize.py` y verificar si la decodificación de bits desde el modelo F reconstruye pesos dentro de tolerancia.
- Investigación sobre compresión extrema: los payloads a 4 bits y la métrica `pass_5pct` permiten estudiar límites de cuantización en bloques muestreados de un transformer.
- Auditoría de artefactos de competición: útil para equipos que participan en la White Circle Halo Competition y necesitan comparar su materialización con esta referencia.
- Estudio de robustez del base: al modificar solo 24 bloques, permite medir cuánto afecta al comportamiento del Qwen3-4B-Instruct-2507 la perturbación localizada de pesos.
- Docencia sobre espacio de pesos: ejemplo práctico de cómo un modelo auxiliar puede emitir bits y cómo se materializan en tensores reales.
- Evaluación de pipelines de decodificación: el par de perplejidades idénticas (`ppl_base` = `ppl_materialized` = 1.516245583430603) sirve como caso de control para detectar fallos en scripts de evaluación.

## Benchmarks y rendimiento

La model card reporta métricas internas de materialización, no benchmarks estándar:

| Metrica | Valor |
|---|---|
| n_blocks | 2 |
| mean_rel_err | Infinity |
| max_rel_err | Infinity |
| pass_5pct | 0.0 |
| ppl_base | 1.516245583430603 |
| ppl_materialized | 1.516245583430603 |
| sanity_generation_ok | true |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 13,8 GB en safetensors; en 8-bit se puede estimar en torno a 10-12 GB, y en mxfp4 alrededor de 6-7 GB, aunque no hay mediciones publicadas.
- GPU recomendadas: RTX 4090 (usada en la materialización según la model card), A100 o H100 para evaluación a mayor escala.
- Compatibilidad con GPU de consumo: sí, previsiblemente en RTX 4090 y GPUs con 12-16 GB o más, dado el tamaño del repo.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-ws-f-materialized-gptoss20b | 20.914.757.184 (safetensors) / base 4B | no disponible | apache-2.0 | Hugging Face, 0 descargas | Artefacto de competición weight-space |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible en esta ficha | apache-2.0 | Hugging Face | Modelo base original, funcional |
| Alternativas de 4B tipo Llama 3.2 3B / Gemma 2 2B | 2-4B | 8K-128K según modelo | licencias variables | Hugging Face | No comparables directamente por falta de datos de benchmark del artefacto |

No hay datos de benchmark del artefacto que permitan una comparación de rendimiento fiable con alternativas.

## Limitaciones y advertencias

- La materialización falló la métrica de error relativo (`mean_rel_err` y `max_rel_err` infinitos, `pass_5pct` = 0.0): los pesos reconstruidos no son fieles a los originales en los bloques muestreados.
- Discrepancia entre el recuento de parámetros del safetensors (20,9 mil millones) y el modelo base declarado (Qwen3-4B-Instruct-2507): conviene verificar la integridad del repo antes de usarlo.
- No es un modelo entrenado ni ajustado para producción; es un artefacto de investigación de una competición con fecha de corte en diciembre de 2026.
- Idiomas soportados no documentados; no se puede garantizar comportamiento multilingüe.
- Riesgo de alucinación y sesgos: heredados del base, no evaluados en este artefacto.
- Sin datos de benchmarks estándar ni de latencia/throughput; no apto para decisiones de despliegue en producción.
- Los resultados de la competición figuran como "training/eval in progress" en la model card; las métricas pueden cambiar.
- La licencia apache-2.0 permite uso comercial, pero el estado experimental del artefacto desaconseja su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-ws-f-materialized-gptoss20b
- Repositorio de resultados de materialización: https://huggingface.co/Tonic/halo-ws-f-ab
- Demo de la competición: https://huggingface.co/Tonic/halo-demo-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo (los resultados devueltos corresponden a la aplicación médica Tonic y a la bebida tónica, sin relación con este artefacto).

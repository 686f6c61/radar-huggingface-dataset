# Tonic/halo-wf-materialized-gemma4e2b

## Resumen

`Tonic/halo-wf-materialized-gemma4e2b` es un artefacto experimental publicado en Hugging Face por el usuario Tonic, consistente en una reconstrucción funcional de `Qwen/Qwen3-4B-Instruct-2507` en la que 24 bloques de pesos (256 valores float32 cada uno, con payload cuantizado a 4 bits) fueron generados por un "bit-writer model" denominado F y decodificados de vuelta a pesos mediante un script de materialización ejecutado en una RTX 4090. El resto de los pesos del modelo base permanece sin modificar.

El modelo se enmarca en la White Circle Halo Competition (pista `ft-hf`, con fecha de corte el 10 de diciembre de 2026) y su propósito es demostrar que un modelo puede reconstruir fragmentos de pesos de otro modelo a partir de bits emitidos, un ejercicio de investigación sobre weight-space y compresión extrema. No es un modelo entrenado para uso general: es un artefacto de competición con métricas de reconstrucción pobres (error relativo infinito en los bloques evaluados, tasa de acierto al 5 % de 0,0) aunque la generación de sanity check funciona y la perplejidad coincide con la del modelo base.

Su relevancia es acotada: sirve como referencia metodológica para experimentos de materialización de pesos y como ejemplo de pipeline de evaluación head-to-head de perplejidad, pero no está pensado para despliegue en producción ni para tareas de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-Instruct-2507; detalles internos no disponibles en la ficha) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en safetensors; 24 bloques concretos con payload cuantizado a 4 bits en el proceso de emisión/materialización |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `Qwen/Qwen3-4B-Instruct-2507`, un transformer de 4.022 millones de parámetros. Este artefacto no ha sido entrenado desde cero ni fine-tuneado de forma convencional: parte del modelo base y sustituye 24 bloques de pesos por versiones reconstruidas a partir de bits emitidos por el modelo F. Los bloques afectados corresponden a 256 valores float32 cada uno, con payload cuantizado a 4 bits, y fueron decodificados mediante `competition/daytona_materialize.py materialize` sobre las filas fuente `ab_f_v2_gemma4e2b_emitted.jsonl` del repositorio `Tonic/halo-ws-f-ab`.

La innovación técnica es precisamente el método de materialización: en lugar de almacenar los pesos directamente, se almacenan bits emitidos por otro modelo y se reconstruyen los tensores. Las métricas reportadas indican que la reconstrucción no es fiel en términos de error relativo (media y máximo infinitos, `pass_5pct` = 0,0), pero la perplejidad del modelo materializado coincide exactamente con la del base (1,1058042761845963 en ambos casos) y el sanity check de generación pasa. No se dispone de información sobre datos de entrenamiento, RLHF/DPO ni innovaciones adicionales más allá de este proceso de materialización.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matemáticas: capacidades del modelo base, no verificadas específicamente en este artefacto.
- Generación de código: capacidades del modelo base, no verificadas específicamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidades especiales: el artefacto incluye una variante `with_scale` en el proceso de materialización; no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Investigación sobre materialización de pesos: el artefacto permite reproducir el pipeline de emisión de bits y reconstrucción de bloques de pesos, comparando la perplejidad del modelo materializado frente al base mediante `python -m competition.ws_ab`.
- Evaluación de compresión extrema en weight-space: sirve para estudiar hasta qué punto se pueden reconstruir tensores a partir de representaciones de 4 bits sin degradar la perplejidad, aunque el error relativo reportado sea infinito.
- Benchmark de pipelines de cuantización: los 24 bloques con payload de 4 bits permiten probar herramientas de decodificación y comparar métricas de error relativo y tasa de acierto al 5 %.
- Reproducibilidad de competiciones: el repositorio documenta el flujo completo (script de materialización, filas fuente, métricas), lo que facilita auditar resultados de la White Circle Halo Competition.
- Pruebas de sanity check de generación: el modelo pasa el check de generación y puede usarse para validar que un pipeline de materialización no rompe la inferencia.
- Referencia negativa en experimentos de weight-space: con `pass_5pct` = 0,0 y error relativo infinito, es un caso de estudio de reconstrucción fallida con perplejidad preservada, útil para calibrar métricas de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas reportadas son las del proceso de materialización:

| Metrica | Valor |
|---|---|
| n_blocks | 3 |
| mean_rel_err | Infinity |
| max_rel_err | Infinity |
| pass_5pct | 0.0 |
| ppl_base | 1.1058042761845963 |
| ppl_materialized | 1.1058042761845963 |
| sanity_generation_ok | true |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del repo (8,1 GB en safetensors) y los 4.022 millones de parámetros, la inferencia en fp16 requeriría del orden de 8-9 GB de VRAM, aunque este dato no está confirmado en la ficha.
- GPU recomendadas: no disponibles; el proceso de materialización se ejecutó en una RTX 4090 según la model card.
- Cabe en GPU consumer: no confirmado, pero el proceso de materialización se realizó en RTX 4090.
- Opciones de despliegue: el Hub marca `text-generation-inference` y `endpoints_compatible`, además de `transformers`; no se documentan soportes para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-wf-materialized-gemma4e2b | 4.022.468.096 | No disponible | PPL 1,1058 (igual al base); error relativo infinito en bloques materializados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022.468.096 (base) | No disponible en esta ficha | Modelo base de referencia | Apache 2.0 | Hugging Face |
| Tonic/halo-ws-f-ab | No disponible | No disponible | Repositorio fuente de las filas emitidas | No disponible | Hugging Face |

El artefacto comparte tamaño y licencia con su modelo base, pero se diferencia en que solo 24 bloques de pesos han sido materializados y en que las métricas de reconstrucción son pobres pese a mantener la perplejidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al heredar el modelo base, arrastra los sesgos de Qwen3-4B-Instruct-2507, no documentados en esta ficha.
- Riesgo de alucinación: no evaluado específicamente; el sanity check de generación pasa, pero no hay evaluación de calidad de respuestas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el artefacto es un experimento de competición sin garantías de calidad.
- Caveats para producción: el error relativo de reconstrucción es infinito y `pass_5pct` = 0,0, lo que indica que los bloques materializados no reproducen fielmente los originales; solo 3 bloques fueron evaluados según las métricas reportadas, frente a los 24 bloques mencionados en la descripción. No debe usarse en producción sin validación exhaustiva.
- El repositorio tiene 0 descargas y 0 likes, y su fecha de creación es de diciembre de 2026, lo que sugiere un artefacto de competición sin adopción comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-wf-materialized-gemma4e2b
- Repositorio fuente de filas emitidas: https://huggingface.co/Tonic/halo-ws-f-ab
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Resultados de búsqueda web: no relevantes (los resultados obtenidos corresponden a Tonic App, agua tónica y tonic water, sin relación con el modelo).

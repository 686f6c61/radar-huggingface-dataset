# Tonic/halo-ws-f-materialized-luciole1b

## Resumen

`halo-ws-f-materialized-luciole1b` es un artefacto experimental publicado por el usuario Tonic en Hugging Face, derivado del modelo base Qwen/Qwen3-4B-Instruct-2507. Se trata de una reconstruccion funcional ("F artifact") en la que 24 bloques de pesos muestreados del modelo base (256 valores float32 cada uno, con payload cuantizado a 4 bits) fueron emitidos por un modelo escritor de bits denominado "F" y posteriormente decodificados e insertados de nuevo en los pesos. El resto de los pesos permanecen intactos respecto al modelo base.

El modelo se enmarca en la White Circle Halo Competition (pista `ft-hf`, modelo Qwen/Qwen3-4B-Instruct-2507, fecha de corte 10 de diciembre de 2026), con @Josephrp como lider de equipo. No es un modelo entrenado de forma convencional, sino un experimento de espacio de pesos (weight-space) orientado a evaluar la fidelidad de la reconstruccion de pesos mediante un codificador/decodificador de bits.

A pesar de estar etiquetado con base Qwen3-4B-Instruct-2507, el checkpoint publicado contiene 1.319.309.312 parametros segun safetensors (aproximadamente 1,3 mil millones), lo que sugiere que el artefacto materializado no reproduce la totalidad del modelo base de 4B. Los metadatos de la model card indican `n_blocks: 0` y `mean_rel_err: 0.0`, con una perplejidad identica entre base y materializado (1,3116), lo que apunta a que la materializacion efectiva fue nula o trivial en esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507; detalles de la variante materializada no disponibles) |
| Parametros totales | 1.319.309.312 (segun safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Payload de bloques emitidos en 4 bits; pesos publicados en safetensors (precision completa del checkpoint no disponible) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507, un transformer denso con capacidad conversacional e instrucciones. Sin embargo, este artefacto no ha sido entrenado en el sentido habitual: se ha generado mediante un proceso de materializacion en el que un modelo escritor de bits ("F") emitio 24 bloques de pesos muestreados (256 valores float32 cada uno, cuantizados a 4 bits) que posteriormente fueron decodificados e insertados en el checkpoint del modelo base. El script de materializacion (`competition/daytona_materialize.py materialize`) se ejecuto en una Daytona RTX 4090, tomando como fuente las filas `ab_f_v2_luciole1b_emitted.jsonl` del repositorio `Tonic/halo-ws-f-ab`.

La innovacion tecnica reside en el propio protocolo de competicion: evaluar la capacidad de un modelo de emitir bits que, al decodificarse, reconstruyan pesos funcionales del modelo original. Los metadatos reportados (`n_blocks: 0`, `mean_rel_err: 0.0`, `pass_5pct: 0.0`, `variant: with_scale`) indican que en esta version no se materializaron bloques efectivos, y la perplejidad del modelo materializado coincide exactamente con la del base (1,3116), coherente con que los pesos no se modificaron respecto al original. No se dispone de informacion sobre datos de entrenamiento, RLHF/DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507 (sujeto a que la materializacion no altere los pesos, lo cual los metadatos sugieren).
- Razonamiento e instrucciones de proposito general, segun las capacidades del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Etiquetas think: la model card no las menciona; no se confirma su soporte.

## Casos de uso

- Investigacion en espacio de pesos (weight-space): el artefacto sirve para estudiar la fidelidad de la reconstruccion de pesos mediante codificadores/decodificadores de bits, comparando la perplejidad del modelo materializado frente al base.
- Reproducibilidad de experimentos de competicion: permite replicar el pipeline de materializacion (`competition/daytona_materialize.py`) y auditar los resultados reportados en `Tonic/halo-ws-f-ab`.
- Evaluacion de tecnicas de compresion extrema: los bloques de 256 valores float32 cuantizados a 4 bits son un banco de pruebas para medir el impacto de la cuantizacion en la calidad del modelo.
- Generacion de texto de proposito general: si los pesos son funcionalmente equivalentes al base, puede usarse como modelo conversacional ligero en tareas de instrucciones.
- Base para experimentos de destilacion o fine-tuning: al ser un checkpoint de ~1,3B parametros con licencia Apache 2.0, puede servir como punto de partida para experimentos academicos.
- Docencia y divulgacion: util para explicar como se materializan pesos a partir de representaciones comprimidas y como se valida la equivalencia funcional mediante perplejidad.

## Benchmarks y rendimiento

La model card reporta metricas internas del proceso de materializacion, no benchmarks estandar:

| Metrica | Valor |
|---|---|
| n_blocks | 0 |
| mean_rel_err | 0.0 |
| max_rel_err | no disponible (null) |
| pass_5pct | 0.0 |
| ppl_base | 1.3115960352318459 |
| ppl_materialized | 1.3115960352318459 |
| sanity_generation_ok | true |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~1,3B parametros, en fp16 requiere aproximadamente 2,6 GB de pesos mas overhead de activaciones y KV cache; en 8 bits, ~1,3 GB; en 4 bits, ~0,7 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) deberia poder cargar el modelo en cuantizaciones bajas; para precision completa se recomienda 8-16 GB.
- Cabe en GPU consumer: si, en la mayoria de GPU con 8 GB o mas en cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), y potencialmente vLLM, llama.cpp u Ollama si se generan conversiones GGUF (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| halo-ws-f-materialized-luciole1b | ~1,3B (safetensors) | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Tonic/halo-ws-f-ab (repositorio de resultados) | no aplica (artefactos) | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: no es un modelo entrenado de forma convencional, sino el resultado de un proceso de materializacion de pesos en el contexto de una competicion; su uso en produccion no esta validado.
- Metadatos inconsistentes: `n_blocks: 0` y `mean_rel_err: 0.0` sugieren que la materializacion efectiva fue nula, por lo que el checkpoint podria ser funcionalmente identico al base o estar incompleto (1,3B parametros frente a los ~4B del base).
- Riesgo de alucinacion: heredado del modelo base; no evaluado en este artefacto.
- Sesgos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de competicion sin validacion, se recomienda precaucion en entornos productivos.
- La model card indica que los resultados de la competicion se actualizan automaticamente; el estado "training/eval in progress" implica que las metricas pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-ws-f-materialized-luciole1b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de resultados de la competicion: https://huggingface.co/Tonic/halo-ws-f-ab
- Demo de la competicion: https://huggingface.co/Tonic/halo-demo-v1

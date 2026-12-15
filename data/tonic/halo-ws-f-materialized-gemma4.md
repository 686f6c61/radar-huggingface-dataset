# Tonic/halo-ws-f-materialized-gemma4

## Resumen

`Tonic/halo-ws-f-materialized-gemma4` es un derivado experimental de `Qwen/Qwen3-4B-Instruct-2507` publicado por el usuario Tonic en el marco de la White Circle Halo Competition (track `ft-hf`, con fecha de corte el 10 de diciembre de 2026). El modelo consiste en el checkpoint completo de Qwen3-4B-Instruct-2507 en el que 24 bloques de pesos muestreados (256 valores float32 cada uno, con payload cuantizado a 4 bits) fueron emitidos por un "bit-writer model" denominado F y decodificados de vuelta a pesos mediante el script `competition/daytona_materialize.py`. El resto de los pesos permanece sin modificar respecto al modelo base.

El interés de esta ficha es limitado desde el punto de vista de aplicaciones en produccion: no se trata de un modelo nuevo entrenado con un objetivo de calidad, sino de una prueba de concepto de "weight-space communication", en la que un modelo genera bits que se materializan como pesos de otro modelo. Los metadatos del Hub declaran 25.805.936.206 parametros totales y un tamano de repositorio de 51,6 GB, cifras que no encajan con el modelo base declarado (Qwen3-4B, aproximadamente 4.000 millones de parametros), lo que sugiere que el repo contiene artefactos adicionales o pesos en precision completa junto con el checkpoint materializado.

La relevancia actual es, por tanto, la de un artefacto de investigacion reproducible dentro de una competicion: permite comparar la perplexidad del modelo base frente al materializado y auditar el pipeline de emision y decodificacion de pesos. No hay evidencia en la informacion disponible de mejoras funcionales sobre Qwen3-4B-Instruct-2507.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B-Instruct-2507; detalles de capas no disponibles) |
| Parametros totales | 25.805.936.206 segun metadatos del Hub (en conflicto con el modelo base Qwen3-4B, que ronda los 4.000 millones; no disponible la explicacion de la discrepancia) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Payload de los bloques emitidos cuantizado a 4 bits; el resto de pesos en el formato del checkpoint base (safetensors). No se detallan esquemas GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tamano del repositorio | 51,6 GB |
| Descargas / likes | 101 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3 en su variante instruct actualizada en julio de 2025. Sobre ese checkpoint no se ha realizado un entrenamiento adicional clasico: la modificacion consiste en sustituir 24 bloques de pesos muestreados, cada uno de 256 valores float32 con payload cuantizado a 4 bits, por los bits emitidos por el modelo "F bit-writer" y decodificados con `competition/daytona_materialize.py` en una RTX 4090 (entorno Daytona). Las filas de origen de la emision estan en `ab_f_v2_gemma4_emitted.jsonl`, dentro del repositorio `Tonic/halo-ws-f-ab`.

Las metricas declaradas en la model card son: `n_blocks: 3`, `mean_rel_err: Infinity`, `max_rel_err: Infinity`, `pass_5pct: 0.0`, variante `with_scale`, `ppl_base: 1.257867765970231` y `ppl_materialized: 1.2532871407451172`, con `sanity_generation_ok: true`. Es decir, la reconstruccion de pesos no supera el umbral de error relativo del 5 % en ningun bloque (de ahi los infinitos y el 0.0), aunque la perplexidad medida sobre el conjunto de evaluacion es practicamente identica e incluso ligeramente inferior en el modelo materializado. La evaluacion se ejecuta con `python -m competition.ws_ab` y la comparativa de perplexidad esta en `Tonic/halo-ws-f-ab/materialize_gemma4.json`. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO especificas de este artefacto.

## Capacidades

- Generacion de texto conversacional, heredada del checkpoint Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas basicas segun las capacidades del modelo base (no verificadas de forma independiente en esta ficha).
- Generacion de codigo y soporte de tool calling / function calling, atribuibles al modelo base Qwen3-Instruct; no hay evaluacion especifica publicada para este artefacto.
- Capacidad multimodal de entrada image-text-to-text declarada en el pipeline del Hub, aunque no se detalla que torre visual o proyector se utiliza ni si los bloques modificados afectan a esa parte.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- El unico "modo especial" documentado es la materializacion de pesos desde bits emitidos por el modelo F, con `sanity_generation_ok: true` como comprobacion minima de que la generacion no se rompe.

## Casos de uso

- Investigacion en comunicacion por espacio de pesos (weight-space communication): el artefacto sirve para reproducir el experimento de emitir bits desde un modelo y materializarlos como pesos de otro, comparando `ppl_base` frente a `ppl_materialized` con `competition/ws_ab`.
- Auditoria de pipelines de cuantizacion a 4 bits: los 24 bloques muestreados permiten medir error relativo por bloque (`mean_rel_err`, `max_rel_err`, `pass_5pct`) y validar herramientas de decodificacion como `daytona_materialize.py`.
- Reproducibilidad de competiciones: al fijar el checkpoint base Qwen3-4B-Instruct-2507 y la fecha de corte del 10 de diciembre de 2026, el repo permite a otros equipos replicar exactamente la submission del track `ft-hf`.
- Evaluacion comparativa de perplexidad: el par de valores de perplexidad (1,2579 base frente a 1,2533 materializado) permite estudiar si la sustitucion de bloques introduce degradacion medible en un conjunto de evaluacion concreto.
- Docencia y divulgacion tecnica: como ejemplo practico de que "escribir bits que se convierten en pesos" no equivale a entrenar, y de como se disena un protocolo A/B de evaluacion de artefactos de pesos.
- Integracion como checkpoint de transformers: al estar en safetensors y cargarse con `transformers`, puede usarse en pruebas de humo de pipelines image-text-to-text para comprobar que el modelo sigue generando texto coherente tras la materializacion.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la informacion disponible son los de la propia model card, referidos al experimento de materializacion y no a benchmarks estandar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor |
|---|---|
| n_blocks | 3 |
| mean_rel_err | Infinity |
| max_rel_err | Infinity |
| pass_5pct | 0.0 |
| Variante | with_scale |
| ppl_base | 1,257867765970231 |
| ppl_materialized | 1,2532871407451172 |
| sanity_generation_ok | true |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MT-Bench u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para este artefacto. Como referencia del modelo base Qwen3-4B-Instruct-2507 en bfloat16, se necesitarian del orden de 8-9 GB solo para pesos, mas KV cache; en cuantizacion de 4 bits, aproximadamente 2,5-3 GB de pesos.
- GPU recomendadas: el propio autor menciona una RTX 4090 para la materializacion (entorno Daytona). Para inferencia del modelo base, una RTX 4090, RTX 3090, L4 o A10 son suficientes en bfloat16; A100/H100 solo serian necesarias para lotes grandes o contextos muy largos.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bfloat16 (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) y en tarjetas de 8 GB con cuantizacion de 4 bits, siempre que se confirme el tamano real de pesos del repo (51,6 GB de repo sugieren artefactos adicionales que no hay que cargar en inferencia).
- Opciones de despliegue: transformers (libreria declarada), y por compatibilidad con el modelo base, vLLM, llama.cpp, Ollama o TGI una vez convertidos los pesos; el autor no documenta despliegue en servidor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-ws-f-materialized-gemma4 | 25.805.936.206 segun Hub (base Qwen3-4B, ~4B) | no disponible | ppl_materialized 1,2533; sin benchmarks estandar | apache-2.0 | Hugging Face, 101 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4.000 millones | no disponible aqui | ppl_base 1,2579 en la evaluacion del autor; benchmarks publicos no recogidos aqui | apache-2.0 | Hugging Face, ampliamente disponible |
| Qwen3-4B (variante instruct previa) | ~4.000 millones | no disponible aqui | no disponible | apache-2.0 | Hugging Face |
| Otros derivados de Qwen3-4B en la competicion Halo | no disponible | no disponible | no disponible | apache-2.0 (segun el track) | Hugging Face (repos Tonic/halo-*) |

La comparativa relevante es con el propio Qwen3-4B-Instruct-2507: el artefacto materializado mantiene la licencia Apache 2.0 del base y presenta una perplexidad practicamente identica en la evaluacion del autor, pero no aporta mejoras funcionales documentadas ni benchmarks estandar que justifiquen su uso frente al checkpoint original.

## Limitaciones y advertencias

- La reconstruccion de pesos no supera el umbral de error relativo del 5 %: `pass_5pct` es 0.0 y los errores relativos se reportan como infinitos, lo que indica que la decodificacion de bits a pesos no reproduce fielmente los bloques originales.
- La discrepancia entre los 25.805.936.206 parametros declarados en el Hub y los ~4.000 millones del modelo base Qwen3-4B no esta explicada; conviene inspeccionar el repo antes de asumir tamanos o requisitos de memoria.
- El repositorio ocupa 51,6 GB, muy por encima de lo esperable para un checkpoint de 4B en bfloat16, por lo que puede contener duplicados, pesos en float32 u otros artefactos.
- No hay evaluacion de capacidades reales (razonamiento, codigo, matematicas, multimodal) mas alla de `sanity_generation_ok: true`, que solo verifica que la generacion no falla.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al heredar el modelo base, arrastra los sesgos de Qwen3-4B-Instruct-2507, no documentados aqui.
- Idiomas soportados no disponibles; no debe asumirse cobertura multilingue sin verificar el modelo base.
- El pipeline declarado es image-text-to-text, pero no se documenta que componentes multimodales se han modificado ni si la materializacion afecta a la torre visual.
- Uso comercial: la licencia apache-2.0 lo permite en principio, pero el caracter experimental del artefacto y la ausencia de benchmarks desaconsejan su uso en produccion.
- La model card indica "training/eval in progress" y resultados autoactualizados desde `Tonic/halo-demo-v1`; las metricas pueden cambiar.
- Los enlaces de busqueda web encontrados (tonicapp.fr, tonic water, etc.) no guardan relacion con este modelo: no hay informacion externa verificable sobre el proyecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tonic/halo-ws-f-materialized-gemma4
- Repositorio de filas emitidas y evaluacion: https://huggingface.co/Tonic/halo-ws-f-ab
- Demo con resultados autoactualizados (referenciado en la model card): https://huggingface.co/Tonic/halo-demo-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507

# Tonic/halo-ws-f-materialized-v2

## Resumen

halo-ws-f-materialized-v2 es un artefacto experimental publicado por el usuario Tonic en Hugging Face, consistente en una reconstruccion completa del modelo Qwen/Qwen3-4B-Instruct-2507 en la que 24 bloques de pesos muestreados (256 valores float32 cada uno, almacenados como payloads cuantizados a 4 bits) fueron emitidos por un modelo escritor de bits denominado "F" y posteriormente decodificados e insertados en los pesos del modelo base. El resto de los pesos permanece intacto respecto al modelo original de Qwen.

El modelo se enmarca en la White Circle Halo Competition (track ft-hf), un certamen centrado en la manipulacion de espacios de pesos (weight-space), con fecha de corte el 10 de diciembre de 2026. El equipo esta liderado por @Josephrp. La relevancia de esta publicacion es fundamentalmente metodologica: demuestra un pipeline de emision y materializacion de pesos comprimidos a 4 bits sobre un transformer denso de 4.022 millones de parametros, con licencia Apache 2.0 y compatibilidad con el ecosistema transformers.

No se trata de un modelo entrenado o afinado de forma convencional, sino de un experimento de reconstruccion de pesos con fines de competicion. La model card reporta una perplejidad practicamente identica entre el modelo base (1,10587) y el materializado (1,10573), y una generacion de sanity check correcta, aunque las metricas de error relativo de reconstruccion aparecen como infinito y el porcentaje de bloques dentro del 5% de error es 0,0, lo que indica que la comparacion numerica de los bloques no se completo correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Payloads internos de 4 bits en 24 bloques muestreados; pesos del resto sin cuantizar (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros con capacidad conversacional e instrucciones. Sobre esa base, el artefacto aplica una modificacion quirurgica: 24 bloques de pesos, cada uno de 256 valores float32, fueron emitidos por un modelo escritor de bits ("F bit-writer") como payloads cuantizados a 4 bits y luego decodificados y materializados de vuelta en el checkpoint mediante el script `competition/daytona_materialize.py materialize`, ejecutado en una RTX 4090 en Daytona. Las filas de origen de la emision estan en `ab_f_final_emitted.jsonl` del repositorio `Tonic/halo-ws-f-ab`.

No hay evidencia de un entrenamiento adicional, RLHF o DPO sobre el modelo materializado: la model card describe explicitamente que "all other weights are the untouched base". La innovacion tecnica reside en el propio pipeline de compresion y reconstruccion de pesos (weight-space materialization) y en la validacion mediante perplejidad comparada, no en cambios de arquitectura ni en datos de entrenamiento nuevos. La variante reportada es "with_scale".

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento e instrucciones de multiples pasos, en la medida en que lo soporte el modelo base.
- Generacion de codigo y matematicas, segun las capacidades del checkpoint original.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este artefacto concreto.
- Capacidades de agente y razonamiento multi-paso: no confirmadas especificamente para este artefacto.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en compresion de pesos: el artefacto sirve como banco de pruebas para evaluar si la emision y materializacion de bloques a 4 bits preserva el comportamiento del modelo, comparando perplejidad y generacion cualitativa frente al base.
- Reproducibilidad de pipelines de weight-space: permite replicar el flujo `materialize` sobre los mismos bloques y verificar la estabilidad de las metricas reportadas.
- Estudio de robustez ante perturbaciones de pesos: util para analizar como pequenas modificaciones en bloques seleccionados afectan a la generacion de texto en un transformer de 4B.
- Generacion de texto conversacional en entornos de investigacion: al conservar los pesos del base, puede usarse como sustituto del Qwen3-4B-Instruct-2507 en experimentos controlados donde se quiera medir el efecto de la materializacion.
- Validacion de tooling de inferencia: comprobar la compatibilidad del checkpoint con transformers y text-generation-inference en pipelines de CI para modelos.
- Docencia y divulgacion: ejemplo didactico de como se reconstruyen pesos cuantizados y como se valida el resultado con perplejidad y sanity generation.

## Benchmarks y rendimiento

La model card reporta las siguientes metricas internas del pipeline de materializacion:

| Metrica | Valor |
|---|---|
| Bloques muestreados (n_blocks) | 24 |
| Error relativo medio (mean_rel_err) | Infinity |
| Error relativo maximo (max_rel_err) | Infinity |
| Bloques con error < 5% (pass_5pct) | 0.0 |
| Perplejidad modelo base (ppl_base) | 1,1058688181888656 |
| Perplejidad modelo materializado (ppl_materialized) | 1,1057313897303065 |
| Sanity generation | correcta (true) |
| Variante | with_scale |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los valores de error relativo infinito y pass_5pct igual a 0,0 deben interpretarse con cautela: la comparacion numerica de bloques no se completo correctamente, aunque la perplejidad y la generacion de sanity si son validas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa para un modelo de 4B; no confirmada en la informacion).
- VRAM estimada en cuantizacion 4 bits (si se aplica externamente): en torno a 2,5-3 GB para pesos, mas overhead.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (usada en la materializacion) y RTX 3090 para experimentacion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en 4-6 GB con cuantizacion, sujeto a verificacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); vLLM, llama.cpp y Ollama no estan confirmados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-ws-f-materialized-v2 | 4.022 M | no disponible | Apache 2.0 | Hugging Face (62 descargas) | Artefacto experimental de weight-space |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 M | no disponible | Apache 2.0 | Hugging Face | Modelo base sin modificar |
| Otros modelos de 4B de la familia Qwen3 | ~4.000 M | no disponible | Apache 2.0 | Hugging Face | Alternativas de misma categoria; datos concretos no disponibles |

La comparativa de rendimiento frente a alternativas no esta disponible porque no se han publicado benchmarks estandar para este artefacto.

## Limitaciones y advertencias

- El artefacto es un experimento de competicion, no un modelo afinado para produccion; su uso comercial deberia evaluarse con cautela pese a la licencia Apache 2.0.
- Las metricas de error relativo de reconstruccion aparecen como infinito y pass_5pct es 0,0, lo que sugiere que la validacion numerica de los bloques no se completo; no debe asumirse una reconstruccion exacta.
- Solo 24 bloques de pesos fueron modificados; el resto es el modelo base, por lo que las diferencias de comportamiento pueden ser marginales o nulas.
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen3-4B-Instruct-2507; no se documentan evaluaciones de sesgo especificas para este artefacto.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue mas alla de la del base.
- Longitud de contexto no documentada en la informacion proporcionada.
- La fecha de creacion y actualizacion (diciembre de 2026) y el contexto de competicion implican que el artefacto puede quedar obsoleto o no mantenerse.
- No hay confirmacion de soporte de tool calling, agentes ni modo thinking para este checkpoint concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-materialized-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de emision asociado: https://huggingface.co/Tonic/halo-ws-f-ab
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados obtenidos (tonicapp.fr, Wikipedia sobre tonic water, Destination Cocktails, Hysope) no guardan relacion con este artefacto.

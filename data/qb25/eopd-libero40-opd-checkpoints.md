# qb25/eopd-libero40-opd-checkpoints

## Resumen

E-OPD LIBERO-40 OPD checkpoints es un repositorio de pesos publicado por el usuario qb25 en Hugging Face que contiene los pesos completos (`full_weights.pt`) de distintas ejecuciones de RLinf OPD y AC-OPD sobre el benchmark de manipulación robótica LIBERO-40. Cada fichero es un state dict completo de una política Pi0.5 (Pi05), es decir, no se trata de un modelo de lenguaje generativo sino de un checkpoint de política visuomotora entrenada para control robótico, cargable mediante `runner.ckpt_path=<...>/full_weights.pt` en el script `evaluations/eval_embodied_agent.py`.

El repositorio documenta ocho configuraciones experimentales organizadas en dos familias: E1 (OPD ordinario, sin prior Cosmos) y E2 (OPD condicionado por acción, con prior Cosmos ACWM). Cada ejecución combina un estudiante (`Pi05_few_shot_libero_16/global_step_12000`) con un profesor de steering (`Pi05_few_shot_libero_16_steering_zv` en distintos global steps) y semillas de entrenamiento 42 o 43. Los checkpoints se publican en pasos de 10 a 80 para las ejecuciones E2 y en el paso 80 para las E1.

La relevancia de este repositorio es acotada y muy específica: sirve como material reproducible para investigar destilación de políticas (on-policy distillation, OPD) en robótica de manipulación con el benchmark LIBERO-40. No es un modelo de propósito general, no tiene model card con benchmarks publicados en la información disponible y su tamaño de repositorio (1244,9 GB) refleja la acumulación de múltiples state dicts completos de Pi0.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuomotora Pi0.5 (Pi05), state dict completo; no se detalla la arquitectura interna en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publican pesos completos en `full_weights.pt`, sin variantes GGUF/AWQ/GPTQ indicadas) |
| Idiomas soportados | no disponible (modelo de control robótico, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `full_weights.pt` (PyTorch state dict); no se publican los shards `dcp_checkpoint` |
| Tamano del repositorio | 1244,9 GB |
| Benchmark objetivo | LIBERO-40 (manipulación robótica) |
| Familias de experimento | E1 (OPD ordinario), E2 (OPD condicionado por acción con prior Cosmos ACWM) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna de Pi0.5 más allá de identificarla como política (`policy state dict`). Lo que sí documenta es el procedimiento de entrenamiento: destilación on-policy (OPD) y su variante condicionada por acción (AC-OPD, con prior Cosmos ACWM) sobre el benchmark LIBERO-40. En cada ejecución se parte de un estudiante `Pi05_few_shot_libero_16/global_step_12000` y se le destila desde un profesor `Pi05_few_shot_libero_16_steering_zv` fijado en distintos global steps (8000, 12000 o 20000), con semillas de entrenamiento 42 y 43.

La tabla de la model card especifica, para cada ejecución, el par estudiante-profesor, la semilla y los pasos publicados. Las ejecuciones E2 (`E2_P12_Z20_S42` y `E2_P12_Z8_S42`) publican checkpoints en los pasos 10, 20, 30, 40, 50, 60, 70 y 80; las E1 (`E1_P12_Z8_S42`, `E1_P12_Z12_S42`, `E1_P12_Z20_S42`, `E1_P12_Z8_S43`, `E1_P12_Z12_S43`, `E1_P12_Z20_S43`) publican únicamente el paso 80. No se detallan en la información disponible el número de tokens, la composición del dataset de destilación ni si hubo RLHF/DPO.

## Capacidades

- Control visuomotor para manipulación robótica en el entorno LIBERO-40.
- Carga directa como política Pi0.5 mediante `runner.ckpt_path` en `evaluations/eval_embodied_agent.py`.
- Destilación on-policy (E1) y destilación condicionada por acción con prior Cosmos ACWM (E2).
- Reproducibilidad de experimentos con semillas 42 y 43 y pares estudiante-profesor documentados.
- Checkpoints intermedios en pasos 10-80 para las ejecuciones E2, útiles para estudiar la evolución del entrenamiento.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de destilación on-policy: cargar los `full_weights.pt` de E1 y E2 en `eval_embodied_agent.py` para replicar las curvas de destilación sobre LIBERO-40 con las semillas 42 y 43.
- Estudio comparado de OPD frente a AC-OPD: comparar los checkpoints E1 (sin prior Cosmos) y E2 (con prior Cosmos ACWM) en el paso 80 para aislar el efecto del prior de mundo en la política destilada.
- Análisis de la influencia del profesor: las ejecuciones varían el global step del profesor (8000, 12000, 20000) manteniendo el estudiante en 12000, lo que permite estudiar cómo afecta la calidad del profesor a la destilación.
- Investigación sobre checkpoints intermedios: los pasos 10-80 de E2 permiten trazar la convergencia de la política y detectar inestabilidades tempranas en el entrenamiento.
- Evaluación de robustez ante semilla: los pares S42/S43 de E1 permiten medir la varianza del resultado de destilación frente a la semilla de entrenamiento.
- Base para transferencia a otros benchmarks de manipulación: los pesos Pi0.5 destilados pueden servir como inicialización para fine-tuning en entornos distintos de LIBERO-40, siempre que se respete la licencia (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un informe de experimentos interno (`reports/eopd_libero40_results_20261003.md`) que no forma parte de la información proporcionada, por lo que no se incluyen cifras de éxito en LIBERO-40 ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1244,9 GB por acumulación de múltiples state dicts completos, pero el tamaño de un único checkpoint Pi0.5 no se especifica.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; depende del tamaño real de Pi0.5, que no se documenta.
- Opciones de despliegue: carga mediante el runner de RLinf (`evaluations/eval_embodied_agent.py`) con `runner.ckpt_path` apuntando a `full_weights.pt`. No se indican integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a una política visuomotora).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| E-OPD LIBERO-40 OPD checkpoints (qb25) | Política Pi0.5 destilada (OPD/AC-OPD) | no disponible | no disponible | LIBERO-40 (sin cifras publicadas) | no disponible | Hugging Face, 1244,9 GB |
| Pi0.5 base (`Pi05_few_shot_libero_16`) | Política visuomotora | no disponible | no disponible | LIBERO-40 | no disponible | Referenciado como estudiante/profesor, no enlazado |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con otros modelos de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts conversacionales; su uso está restringido al control robótico en LIBERO-40.
- Solo se publican los `full_weights.pt`; los shards `dcp_checkpoint` no están disponibles, lo que puede dificultar la reanudación exacta del entrenamiento.
- La licencia no está indicada, por lo que el uso comercial queda sin autorización explícita y debe considerarse restringido hasta confirmación del autor.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas porque el modelo no opera en dominio lingüístico.
- El repositorio es muy pesado (1244,9 GB) y contiene múltiples checkpoints; la descarga completa es costosa y requiere planificación de almacenamiento.
- No se publican cifras de rendimiento en la información disponible, por lo que no es posible validar la calidad de los checkpoints sin ejecutar la evaluación por cuenta propia.
- La fecha de creación indicada (2026-10-13) y la de actualización (2026-12-09) deben tratarse con cautela; verificar en el repositorio antes de citarlas.
- No hay garantía de que los checkpoints sean compatibles con versiones futuras de RLinf o de Pi0.5.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qb25/eopd-libero40-opd-checkpoints
- Informe de experimentos referenciado en la model card: `reports/eopd_libero40_results_20261003.md` (no enlazado en la información disponible)
- Script de evaluación referenciado: `evaluations/eval_embodied_agent.py` (no enlazado en la información disponible)
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada.

# StructBench/wave-propagation-1d

## Resumen

`wave-propagation-1d` es un checkpoint de referencia del benchmark StructBench, un conjunto de pruebas de verificación y validación para modelos sustitutos (surrogate models) entrenados para predecir respuesta estructural. No se trata de un modelo de lenguaje: es una red neuronal implementada en PyTorch que aproxima la simulación de propagación de ondas en una dimensión, sustituyendo al simulador numérico completo en tareas de ingeniería estructural. Lo publica Qilin Li bajo la organización StructBench, con licencia Apache 2.0.

El artefacto corresponde a la release de código v0.4.0 (cláusula 8 de la ADR-0074) y contiene un único checkpoint registrado de la familia CGN con esquema autorregresivo, identificado como `model-best-050000.pt` (paso 50.000), junto con su `config.json` resuelto, las estadísticas de normalización, los ficheros `metrics-<split>.json` de los splits evaluados y un `SHA256SUMS` para verificar integridad. El resultado principal publicado es un error relativo L2 de desplazamiento en rollout de 0,3507 sobre el split de test (`test_interp`).

Es relevante ahora porque ejemplifica el patrón de publicación de benchmarks en ingeniería estructural: checkpoints reproducibles, con hashes verificables y evaluación estandarizada mediante una CLI propia, en lugar de pesos sueltos sin trazabilidad. El tamaño del repositorio es de 0,0 GB según los metadatos, lo que sugiere un modelo de pequeña escala, coherente con un problema 1D de dinámica de ondas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal CGN (familia `cgn`), esquema autorregresivo; implementada en PyTorch. Detalle de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre series temporales 1D de propagación de ondas) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante PyTorch, `model-best-050000.pt`) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), con `config.json`, estadísticas de normalización, `metrics-<split>.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El checkpoint pertenece a la familia CGN con esquema autorregresivo, es decir, el modelo predice el siguiente estado del campo de ondas a partir de los estados previos y retroalimenta sus propias predicciones durante el rollout. La evaluación oficial se realiza en modo `rollout`, lo que mide el error acumulado a lo largo de la simulación y no solo el error de un paso. La arquitectura concreta (número de capas, dimensión oculta, mecanismo de atención o convolución) no se detalla en la información disponible.

El entrenamiento se enmarca en el benchmark StructBench, que define casos canónicos y splits de evaluación (incluido `test_interp`, presumiblemente interpolación). El checkpoint publicado corresponde al paso 50.000 de un run con commit `48046ea` fechado el 2026-07-10. No se especifican en la información proporcionada el número de tokens o muestras de entrenamiento, la composición del dataset ni si se aplicaron técnicas de refinamiento tipo RLHF o DPO, algo por otra parte poco habitual en modelos sustitutos de simulación física.

## Capacidades

- Predicción autorregresiva de la propagación de ondas en una dimensión sobre casos canónicos del benchmark StructBench.
- Ejecución en modo rollout: genera trayectorias completas de la respuesta estructural retroalimentando sus propias predicciones.
- Evaluación reproducible mediante la CLI `structbench-train`, que reconstruye el simulador a partir del `config.json` incluido en el bundle.
- Verificación de integridad de los artefactos mediante `SHA256SUMS`.
- Uso como referencia (baseline) para comparar otros modelos sustitutos en la misma tarea.
- No soporta tool calling, function calling, agents, razonamiento multi-paso genérico ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de modelos sustitutos en dinámica de ondas 1D: sirve como referencia contra la que medir nuevos modelos en el split `test_interp`, usando el mismo protocolo de rollout y las mismas métricas.
- Sustitución del simulador en estudios paramétricos: al aproximar la respuesta de propagación de ondas, permite barrer configuraciones estructurales sin ejecutar el solver numérico completo en cada caso.
- Validación de pipelines de ingeniería estructural: el bundle incluye configuración, normalización y métricas, lo que facilita integrarlo en flujos de verificación y validación (V&V) reproducibles.
- Reproducción de resultados de investigación: el hash SHA-256 y el commit del run permiten replicar exactamente el resultado publicado (0,3507 de error relativo L2 en desplazamiento).
- Formación y docencia en surrogate modelling: un caso 1D acotado y con métricas claras sirve para ilustrar el ciclo completo de entrenamiento, rollout y evaluación de un sustituto.
- Auditoría de integridad de artefactos ML: el patrón de publicación con `SHA256SUMS` y métricas por split es directamente reutilizable como plantilla en otros benchmarks de ingeniería.

## Benchmarks y rendimiento

| Split | Metrica | Valor |
|---|---|---|
| `test_interp` | rollout_rel_l2_disp | 0,3507 |

No se han publicado en la información disponible resultados adicionales de benchmarks ni comparaciones numéricas con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y el problema es 1D, por lo que se espera un modelo de escala pequeña, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. Por la naturaleza del modelo (PyTorch, serie temporal 1D), es probable que quepa en GPU de consumo, aunque no se confirma en la información.
- Despliegue: la vía oficial es la CLI `structbench-train` del repositorio StructBench; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada solo incluye un checkpoint de la familia CGN para este benchmark; no se detallan otros modelos comparables ni sus métricas.

## Limitaciones y advertencias

- El checkpoint está atado a una tarea muy concreta (propagación de ondas 1D) y a los casos canónicos del benchmark; no es un modelo de propósito general.
- El error de rollout relativo L2 en desplazamiento es de 0,3507, un valor considerable: la acumulación de error en predicciones autorregresivas limita su uso en simulaciones largas sin control de deriva.
- El esquema autorregresivo puede amplificar errores paso a paso; la evaluación en modo rollout es la única representativa.
- Los metadatos indican 0 descargas y 0 likes, y el repositorio figura con tamaño 0,0 GB: conviene verificar la descarga real y los hashes antes de confiar en los artefactos.
- La evaluación sobrescribe el `metrics-<split>.json` descargado; hay que conservar una copia para comparar.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige mantener los avisos de licencia y atribución; no hay restricciones adicionales documentadas.
- No se documentan sesgos ni riesgos de alucinación en el sentido de modelos de lenguaje; el riesgo análogo es la extrapolación fuera de la distribución de los casos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StructBench/wave-propagation-1d
- Repositorio de código y definiciones del benchmark: https://github.com/qilinli/StructBench
- Registro de resultados del benchmark: https://github.com/qilinli/StructBench/blob/v0.4.0/docs/benchmarks/wave_propagation_1d.md
- DOI del software (Zenodo): https://doi.org/10.5281/zenodo.24214777

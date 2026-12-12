# StructBench/notch-beam-2d-impact

## Resumen

`StructBench/notch-beam-2d-impact` es un checkpoint de referencia del benchmark StructBench, un conjunto de pruebas de verificación y validación para modelos sustitutos (surrogate models) aprendidos que predicen la respuesta estructural de componentes sometidos a impacto. Lo desarrolla Qilin Li y se publica junto con la versión de código v0.4.0 (ADR-0074, cláusula 8) del repositorio StructBench. No es un modelo de lenguaje: es un modelo sustituto entrenado para simular la respuesta mecánica de una viga con entalla (notch beam) en un escenario bidimensional de impacto.

El checkpoint incluido en este repositorio corresponde a la fila CGN (familia `cgn`, esquema autorregresivo), entrenado con el commit `5956d81` el 24 de julio de 2026. El artefacto principal es `model-best-186000.pt`, un fichero de pesos PyTorch con hash SHA-256 verificado, acompañado de `config.json`, estadísticas de normalización, ficheros `metrics-<split>.json` y un `SHA256SUMS` que cubre todos ellos.

Su relevancia es la de un punto de referencia reproducible: permite evaluar y comparar modelos sustitutos de respuesta estructural bajo una definición de benchmark fija, con métricas registradas como el error relativo L2 de desplazamiento en rollout (`rollout_rel_l2_disp` 0.2827 en test_interp). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB en la API de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia `cgn`, esquema autorregresivo; detalles de capas no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre mallas/campos 2D de simulacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`model-best-186000.pt`), con `config.json`, estadisticas de normalizacion, `metrics-<split>.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La model card identifica la fila como familia `cgn` con esquema autorregresivo. No se detalla la arquitectura interna (tipo de red, número de capas, dimensión de embeddings, mecanismo de atención o convolución) ni el número de parámetros. El esquema autorregresivo implica que el modelo predice la evolución del campo de respuesta paso a paso, condicionado en el estado previo, lo que explica que la métrica principal sea de rollout (`rollout_rel_l2_disp`).

El checkpoint se entrenó con el commit `5956d81` el 24 de julio de 2026 y el artefacto es `model-best-186000.pt`, lo que sugiere un entrenamiento de al menos 186.000 pasos o épocas (el nombre no lo especifica). No se publican en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF/DPO (no aplicable a un surrogate físico). La evaluación se realiza con la CLI `structbench-train --mode rollout`, que reconstruye el simulador a partir del `config.json` del propio bundle, garantizando que la evaluación use la misma configuración que el entrenamiento.

## Capacidades

- Predicción de la respuesta estructural de una viga con entalla en un escenario 2D de impacto, como sustituto del simulador físico.
- Generación de rollouts autorregresivos de la evolución temporal del campo de desplazamientos.
- Evaluación reproducible mediante la CLI de StructBench en modo `rollout`.
- Verificación de integridad de los artefactos mediante `SHA256SUMS`.
- Comparación con otras filas del benchmark a través del registro de resultados del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso genérico ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Validación de modelos sustitutos de respuesta estructural: usar el checkpoint como referencia contra la que comparar nuevos surrogates entrenados para el mismo escenario `notch_beam_2d_impact`, con la métrica `rollout_rel_l2_disp` como criterio.
- Reproducción de resultados de benchmark: descargar el bundle con `hf download ... --revision v0.4.0` y ejecutar `structbench-train --mode rollout` para regenerar las métricas de los splits puntuados.
- Integración en pipelines de verificación y validación (V&V): incorporar la comprobación de `SHA256SUMS` y la reevaluación del checkpoint como paso de CI para detectar regresiones en el simulador o en el código de evaluación.
- Estudio de propagación de error en rollouts: analizar cómo se acumula el error relativo L2 a lo largo de la simulación autorregresiva, usando el checkpoint como caso de referencia.
- Docencia e investigación en ingeniería estructural computacional: disponer de un surrogate reproducible y con licencia permisiva para ilustrar el flujo completo de entrenamiento, evaluación y validación.
- Punto de partida para fine-tuning: reutilizar `model-best-186000.pt` y su `config.json` como inicialización para variantes del escenario (otras geometrías de entalla, otras condiciones de impacto) dentro del mismo marco de StructBench.
- Auditoría de artefactos científicos: verificar la correspondencia entre el hash publicado y el fichero descargado antes de confiar en las métricas reportadas.

## Benchmarks y rendimiento

| Fila | Familia | Esquema | Commit | Fecha | Checkpoint | Metrica | Valor |
|---|---|---|---|---|---|---|---|
| CGN | cgn | autorregresivo | `5956d81` | 2026-07-24 | `model-best-186000.pt` | test_interp `rollout_rel_l2_disp` | 0.2827 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje, por no ser aplicables a este modelo. Tampoco se ofrecen comparaciones numéricas con otras filas del benchmark en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publica el tamaño del modelo ni el número de parámetros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un surrogate 2D de tamaño presumiblemente reducido podría caber en GPU de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: CLI `structbench-train` del repositorio StructBench (modo `rollout`), sobre PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada solo incluye la fila CGN de este benchmark; no se detallan otras filas, familias ni modelos sustitutos comparables con parámetros, contexto o licencia.

## Limitaciones y advertencias

- Modelo de dominio muy específico: solo cubre el escenario `notch_beam_2d_impact`; no es extrapolable a otras geometrías o condiciones sin reentrenamiento.
- Error de rollout no trivial: `rollout_rel_l2_disp` de 0.2827 en test_interp indica una desviación relativa considerable que debe tenerse en cuenta en cualquier uso predictivo.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni razonamiento genérico.
- Sin datos publicados sobre sesgos, alucinación o comportamiento fuera de distribución; el riesgo principal es la extrapolación a regímenes físicos no representados en el conjunto de entrenamiento.
- La evaluación sobrescribe el `metrics-<split>.json` descargado; hay que conservar una copia para comparar, tal como advierte la model card.
- Es imprescindible verificar cada fichero contra `SHA256SUMS` antes de confiar en él.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- Repositorio sin descargas ni likes en el momento de la consulta: ecosistema de validación aún incipiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StructBench/notch-beam-2d-impact
- Repositorio de código y definiciones del benchmark: https://github.com/qilinli/StructBench
- Registro de resultados del benchmark: https://github.com/qilinli/StructBench/blob/v0.4.0/docs/benchmarks/notch_beam_2d_impact.md
- DOI del software: https://doi.org/10.5281/zenodo.24214777

# rasulkhanbayov/ec-tttlrm-archive

## Resumen

`rasulkhanbayov/ec-tttlrm-archive` no es un modelo generativo al uso, sino un archivo de investigación completo del proyecto "Error-corrective fast-weight updates for long-stream tttLRM". El autor, rasulkhanbayov, publica aquí todos los checkpoints (incluidos los fallidos), el código, los logs de evaluación, los resultados por escena en CSV, los scripts SLURM y las notas de decisión de un proyecto que ajusta finamente el modelo autorregresivo tttLRM (tttLRM-AR) mediante una actualización correctora de errores de sus pesos rápidos (*fast weights*).

El modelo base tttLRM se orienta a reconstrucción 3D y síntesis de vistas noveles (*novel-view synthesis*) usando *Gaussian splatting* y entrenamiento en tiempo de test (*test-time training*). Este archivo contiene los checkpoints de las distintas rondas de entrenamiento (`r1`, `r2`, `r3`, `pilot`, `smoke`, `debug`) y los modelos finales evaluados en las tablas del paper, como `r3/nat_ec05_s0` (EC, propuesta del autor) y `r3/nat_ctl_s0` (control de ajuste fino emparejado).

Es relevante para investigadores que quieran reproducir o auditar el proyecto: incluye trazabilidad completa (`provenance/MANIFEST_sha256.tsv`, `provenance/lineage.tsv`, `provenance/third_party_commits.tsv`), el entorno software (`env_fwf27.yml`, `pip_freeze_fwf27.txt`) y los criterios de éxito/fracaso fijados antes de obtener resultados. El repositorio ocupa 178,9 GB y no incluye los datos de entrenamiento ni los pesos originales de tttLRM, que deben obtenerse de sus fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tttLRM-AR (modelo autorregresivo con pesos rápidos y actualización correctora de errores); reconstrucción 3D y *novel-view synthesis* con Gaussian splatting |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en `final.pt`, sin GGUF ni safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Adobe Research License (uso exclusivamente no comercial para investigación) |
| Formato de pesos | `final.pt` (state dict de PyTorch); `depth_head.pt` para el warm start |

## Arquitectura y entrenamiento

El proyecto parte de tttLRM-AR, un modelo autorregresivo con pesos rápidos que se actualizan durante la inferencia (*test-time training*) para reconstruir escenas 3D y sintetizar vistas noveles. La contribución del autor es una regla de actualización correctora de errores (*error-corrective*, EC) de los pesos rápidos, comparada contra un ajuste fino emparejado (control), una variante solo de dirección (`ecdir`), la regla de consolidación elástica de FSM y una pérdida interna L2.

Cada modelo principal se entrena en tres etapas: (1) partiendo de `dl3dv_ar.pt` liberado, primera etapa a baja resolución (`r2/{ctl,ec05,l2}_s0_n256`, `r3/{ecdir,fsm}_s0_n256`); (2) entrenamiento a mayor resolución (`r3/hr_*`); (3) entrenamiento a resolución nativa (`r3/nat_*`), que son los modelos evaluados. Los datos de entrenamiento son DL3DV-10K / DL3DV-140 y ScanNet++ (no redistribuidos en el repo; deben obtenerse de sus propietarios). Se realizaron ablaciones (`tune30`) y ejecuciones posteriores al 2026-11-03 con tamaño de escritura constante aprendido por capa (`*const*`) y un calendario de decaimiento `(1 + A/tau)^(-gamma)` con `tau = 16`, `gamma = 0.25` aplicado solo en inferencia.

## Capacidades

- Reconstrucción 3D de escenas a partir de secuencias de imágenes.
- Síntesis de vistas noveles (*novel-view synthesis*) con representación de Gaussian splatting.
- Entrenamiento en tiempo de test con actualización de pesos rápidos.
- Variantes de investigación: corrección de errores (EC), solo dirección, paso plano, regla delta, consolidación elástica (FSM) y pérdida L2.
- Ajuste fino sobre ScanNet++ (`spp/`).
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de reconstrucción 3D: usar `provenance/lineage.tsv` y los scripts de `project/07_slurm_jobs/` para reentrenar cada etapa partiendo de los checkpoints intermedios.
- Auditoría de resultados del paper: regenerar las tablas con `project/02_code/fwf_torch/jobs/main_analyze.py` y `make_paper_tables.py` a partir de los logs de `project/04_results`.
- Comparación de reglas de actualización de pesos rápidos: contrastar `r3/nat_ec05_s0` (EC) con `r3/nat_ctl_s0` (control), `r3/nat_ecdir_s0` (solo dirección), `r3/nat_fsm_s0` (FSM) y `r3/nat_l2_s0` (L2).
- Investigación sobre *test-time training* en visión 3D: usar los checkpoints `r3/nat_ecconst_s0` y `r3/nat_ecconst_s1` para estudiar el tamaño de escritura constante aprendido y el calendario de decaimiento en inferencia.
- Estudio de robustez y fallos: los checkpoints de `r1`, `pilot`, `pilots`, `smoke` y `debug` documentan variantes exploradas o fallidas con sus notas en `project/04_results/notes.md`.
- Reutilización del pipeline de datos: los scripts en `project/02_code/fwf_torch/data_prep/` y las listas de escenas en `project/04_results/scene_lists/` permiten reconstruir los inputs exactos sobre DL3DV y ScanNet++.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las tablas del paper se generan desde los logs de `project/04_results`, pero no incluye cifras concretas (PSNR, SSIM, LPIPS u otras) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el proyecto usa PyTorch, SLURM y scripts propios (`project/07_slurm_jobs/`).
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio completo ocupa 178,9 GB, lo que condiciona el almacenamiento necesario para descargar todos los checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ec-tttlrm-archive (este) | no disponible | no disponible | Reconstrucción 3D / NVS con TTT | Adobe Research (no comercial) | Hugging Face, 178,9 GB |
| tttLRM (base) | no disponible | no disponible | Reconstrucción 3D / NVS con TTT | según su fuente original | Pesos públicos en su origen, no incluidos aquí |
| Long-LRM | no disponible | no disponible | Reconstrucción 3D de secuencias largas | según su fuente original | Referenciado en `provenance/third_party_commits.tsv` |
| ReCoSplat | no disponible | no disponible | Reconstrucción 3D | según su fuente original | Referenciado en `provenance/third_party_commits.tsv` |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Licencia Adobe Research: uso exclusivamente no comercial para investigación; los checkpoints son obras derivadas de tttLRM.
- Los datos de entrenamiento (DL3DV-10K / DL3DV-140 y ScanNet++) no se redistribuyen y deben obtenerse bajo los términos de sus propietarios.
- Los pesos originales de tttLRM no están incluidos; solo se identifican por sha256 en `provenance/released_tttlrm/sha256.txt`.
- El repositorio contiene checkpoints fallidos o descartados; no todos los modelos son útiles para producción.
- No hay información sobre sesgos, alucinación, idiomas ni rendimiento en producción.
- El tamaño del repositorio (178,9 GB) y la dependencia de SLURM y de un entorno software concreto (`env_fwf27.yml`) complican su despliegue fuera de un clúster de investigación.
- Es un archivo de investigación, no un modelo listo para uso comercial ni para integración en productos.

## Enlaces

- Hugging Face: https://huggingface.co/rasulkhanbayov/ec-tttlrm-archive
- Licencia: https://huggingface.co/rasulkhanbayov/ec-tttlrm-archive/blob/main/LICENSE_tttLRM_Adobe_Research.md
- Manifiesto de integridad: `provenance/MANIFEST_sha256.tsv` (dentro del repositorio)
- Linaje de ejecuciones: `provenance/lineage.tsv` (dentro del repositorio)
- Commits de terceros: `provenance/third_party_commits.tsv` (dentro del repositorio)
- Notas de resultados: `project/04_results/notes.md` (dentro del repositorio)

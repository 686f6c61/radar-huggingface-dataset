# NEVODESIGN/act-so101-cylinder-stock-vs-wg2

## Resumen

El repositorio NEVODESIGN/act-so101-cylinder-stock-vs-wg2 contiene dos políticas ACT (Action Chunking with Transformers) entrenadas con LeRobot para la tarea de recogida de cilindros con el brazo robótico SO-101 en simulación MuJoCo. El objetivo es comparar el rendimiento entre dedos estándar (stock) y dedos con fundas WG2 sobre el mismo escenario, entrenando ambas políticas con idénticos hiperparámetros y datos equivalentes (1.000 demostraciones por política).

El modelo es relevante para la comunidad de robótica open source porque documenta de forma controlada el impacto del hardware del efector final sobre la viabilidad de una política aprendida. Ejecuta dos checkpoints, uno denominado `wg2/` y otro `stock/`, evaluables con el script `scripts/eval_policy.py` del repositorio asociado. El tamaño del repositorio es de 0,4 GB y la librería de carga indicada es `lerobot` (probado en versión 0.7.1). No se proporcionan parámetros totales ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), chunk size 20 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio LeRobot) |

Además, la tarea opera con tamaño de batch 8, 5 pasos de acción por inferencia, dos cámaras (front y wrist) a 224 píxeles y estado articular como entrada.

## Arquitectura y entrenamiento

ACT es un transformer de imitación aprendido que predice un bloque (chunk) de 20 acciones a partir de observaciones de cámara y estado articular, ejecutando 5 pasos por inferencia mediante re-planificación. Las dos políticas se entrenaron con la misma configuración: 1.000 demostraciones cada una (datasets `so101-wg2-cylinder-pick-1000` y `so101-stock-cylinder-pick-1000`), semilla de entrenamiento 4, 40.000 pasos de optimización, selección de checkpoint sobre 50 posiciones de validación. En concreto, el checkpoint elegido para `wg2/` fue el de 35.000 pasos y el de `stock/` el de 40.000.

Los datos provienen de un experto programado (scripted-expert) en simulación MuJoCo, con cámara frontal y de muñeca a 224 píxeles. No se menciona RLHF ni DPO; se trata de aprendizaje por imitación supervisada. Como curva de referencia, se entrenaron 5 semillas completas para cada política.

## Capacidades

- Predicción de acciones articulares en bloques de 20 pasos para el brazo SO-101.
- Control de agarre de cilindros en simulación MuJoCo.
- Integración con dos cámaras (front y wrist) y estado articular como observación.
- Compatibilidad con la librería LeRobot 0.7.1 mediante `ACTPolicy.from_pretrained`.
- Evaluación reproducible con el script `scripts/eval_policy.py` pasando checkpoint, escena (`stock` o `wg2tcp`), número de episodios, semilla y fichero de salida JSON.
- No se documentan habilidades de generación de texto, razonamiento simbólico, tool calling ni multilingüismo. El pipeline es exclusivamente `robotics`.

## Casos de uso

- Evaluación comparativa de hardware de efector final: la política `wg2/` sirve para cuantificar la ganancia de las fundas WG2 (83% de éxito en 100 colocaciones no vistas frente a 38% del stock) permitiendo replicar el protocolo con el script de evaluación.
- Baseline de imitación en robótica simulada: ambas políticas funcionan como referencia con hiperparámetros idénticos (1.000 demos, 40.000 pasos, semilla 4) para nuevos experimentos que quieran medir mejoras por datos o arquitectura.
- Validación de pipelines LeRobot: cargando con `ACTPolicy.from_pretrained` en LeRobot 0.7.1 se puede verificar la compatibilidad y el flujo de evaluación end-to-end.
- Inspección de robustez por semilla: el repositorio incluye la variabilidad por semilla (82,8% vs 48,0% en 5 semillas), útil para estimar la incertidumbre esperada en tareas de pick simulado.
- Formación de holguras de diseño: si una política con dedos estándar rinde significativamente peor, el equipo puede descartar ese grado de libertad en la fase de simulación antes de fabricar hardware.
- Benchmark interno de tareas de manipulación de un solo objeto: el escenario sirve como prueba controlada para comparar nuevos modelos de política ACT con el mismo objeto, escena y protocolo.

## Benchmarks y rendimiento

| Politica | Checkpoint | Exito en test (100 colocaciones no vistas) | Media en 5 semillas |
|---|---|---|---|
| `wg2/` | 35.000 pasos | 83% | 82,8% |
| `stock/` | 40.000 pasos | 38% | 48,0% |

En las 5 semillas WG2 fue superior a stock en todos los casos.

## Requisitos de hardware

- El repositorio ocupa 0,4 GB, lo que sugiere un tamaño de parámetros bajo (compatible con GPU de consumo), aunque no se publica el conteo de parámetros.
- No se especifica VRAM mínima; por la escala del repositorio y el chunk de acción (20) es esperable que quepa en GPUs de consumo medias, pero el dato no está garantizado por el autor.
- La inferencia se ha realizado con LeRobot 0.7.1 en simulación MuJoCo; la política no se ha probado en un SO-101 real.
- No se publican latencias ni throughput estimados.
- No se indican opciones alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI) porque el modelo es una política robótica LeRobot y no un LLM; la carga natural es `ACTPolicy.from_pretrained`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto chunk | Exito en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEVODESIGN ACT WG2 (`wg2/`) | ACT sobre LeRobot | 20 | 83% (100 test) | MIT | Hugging Face, 0,4 GB repo |
| NEVODESIGN ACT stock (`stock/`) | ACT sobre LeRobot | 20 | 38% (100 test) | MIT | Hugging Face, 0,4 GB repo |
| Otras políticas ACT para SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

No se han documentado alternativas concretas de la misma tarea en la información proporcionada; la comparativa interna más informativa es la de los dos checkpoints del propio repositorio.

## Limitaciones y advertencias

- Solo simulación: no se ha validado en un SO-101 real.
- Datos de un experto programado (scripted-expert): el modelo imita una política determinista y hereda sus sesgos de trayectoria.
- Un único objeto y una única familia de tareas (cilindros); no hay evidencia de generalización a otros objetos.
- Escena obligatoria: la política WG2 debe ejecutarse en la escena WG2 y la stock en la suya; mezclarlas invalida la evaluación.
- La variabilidad por semilla es considerable (stock varía entre semillas hasta llegar a una media de 48,0% frente al mejor checkpoint 38%), por lo que un único entrenamiento no es indicativo.
- El repositorio reporta 0 descargas y 0 likes en la fecha de creación, por lo que no hay evidencia de uso o validación comunitaria.
- Licencia MIT, sin restricciones conocidas para uso comercial, aunque la ausencia de validación física desaconseja uso productivo sin pruebas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/NEVODESIGN/act-so101-cylinder-stock-vs-wg2
- Repositorio del proyecto: https://github.com/nevodesigns/cad-to-policy
- DOI de cita: https://doi.org/10.5281/zenodo.25719036

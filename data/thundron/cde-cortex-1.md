# thundron/cde-cortex-1

## Resumen

CDE-Cortex-1 (nombre interno `coding-agent-v1`, encoder `coding-agent-v1-public-2026-r3.5`) es el primer "domain pack" publicado de CDEngine (Calibrated Decision Engine), un motor de decisión calibrado desarrollado por el usuario de Hugging Face `thundron`. No es un modelo generativo: no escribe código ni mantiene conversaciones. Es un clasificador de texto que predice, antes de ejecutar ninguna tarea, la probabilidad de que un modelo de código concreto resuelva un problema dado, y que además estima el riesgo de que un fallo se produzca de forma silenciosa (sin que los tests o el CI lo detecten).

El modelo se enmarca en el ámbito del enrutamiento de agentes (agent routing) y la calibración bayesiana. Combina un modelo de Teoría de Respuesta al Ítem (IRT) de tipo Rasch con Empirical Bayes y un motor de decisión escrito en Zig compilado a WASM, empaquetado con la librería `cdengine`. Su propósito es alimentar políticas de cascada entre modelos de distintos laboratorios: intentar primero un modelo barato y, si falla, escalar a uno más potente, con la particularidad de que la decisión de enrutado se toma con probabilidades calibradas y no con heurísticas.

Es relevante ahora porque el enrutamiento entre modelos se ha convertido en una pieza central de los pipelines de agentes de código, y la mayoría de soluciones existentes carecen de calibración verificable. CDE-Cortex-1 declara un ECE de 1,02 % en la predicción de resolución sobre 58.040 ejecuciones de repositorios no vistos, además de capacidad de incorporar un laboratorio nuevo sin reentrenamiento. El modelo tiene solo 52.712 parámetros, un tamaño ínfimo que refleja que su función es estadística, no neuronal profunda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decision calibrado: IRT Rasch 1D con Empirical Bayes, motor Zig/WASM (no transformer) |
| Parametros totales | 52.712 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en 8-bit (tag `8-bit`); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura no es un transformer. Se trata de un modelo de Teoría de Respuesta al Ítem (IRT) unidimensional de tipo Rasch, con calibración de dificultades por tarea y de habilidades por modelo (arm), ajustado mediante Empirical Bayes. El núcleo de decisión está implementado en Zig y compilado a WASM (`router-core.wasm`), con verificación de integridad SHA-256 en modo fail-closed. La salida es una probabilidad calibrada de resolución y una estimación de riesgo de fallo silencioso, no texto generado.

El entrenamiento y la evaluación se realizan sobre seis benchmarks públicos de código: SWE-bench Verified, SWE-bench Multilingual, Multi-SWE-bench, Terminal-Bench 2.0, SWE-rebench (líder y trayectorias Longtail) y Long-Horizon-Terminal-Bench. La evaluación principal emplea validación cruzada de 5 pliegues sobre repositorios no vistos (58.040 ejecuciones). El modelo incorpora una innovación destacable: incorporación de un laboratorio nuevo sin reentrenamiento (zero-retrain onboarding) usando dificultades Rasch no centradas calculadas a partir de los otros 11 laboratorios del panel, con reducción del error de tasa de resolución del 23,9 % (K=0) al 9,4 % con 12 sondas aleatorias. El autor advierte que la elección entre dificultades centradas y no centradas se hizo tras inspeccionar la comparación de los 12 laboratorios, no como validación fuera de muestra.

## Capacidades

- Predicción pre-ejecución de probabilidad de resolución de una tarea de código por parte de un modelo concreto, con calibración verificada (ECE 1,02 %).
- Predicción de riesgo de fallo silencioso (silent flaw/fail): detecta cuándo un fallo es probable que termine sin error visible, con ECE de 3,92 % sobre etiqueta proxy.
- Enrutamiento automático entre modelos de distintos laboratorios: política de cascada con `route()`, despacho directo seguro (1 modelo) o cascada verificada de 2 etapas.
- Incorporación de un laboratorio nuevo sin reentrenamiento mediante IRT con Empirical Bayes.
- Pesos de presupuesto (`lambda_cost`) para equilibrar coste y precisión en la política de enrutado.
- Verificación de integridad SHA-256 fail-closed, incluido `router-core.wasm`.
- Abstención fail-closed ante entradas vacías o inválidas y ante brazos no calibrados.
- No soporta generación de texto, tool calling, agentes multi-paso ni capacidades multimodales; es exclusivamente un clasificador de decisión.

## Casos de uso

- Enrutamiento de coste en pipelines de agentes de código: antes de lanzar un modelo caro sobre una tarea, CDE-Cortex-1 estima la probabilidad de que un modelo barato la resuelva, permitiendo intentar primero el económico y escalar solo cuando la probabilidad calibrada es baja. Es adecuado porque su ECE de 1,02 % hace que el umbral de decisión sea fiable.
- Cascadas entre laboratorios con verificación: con `has_verifier=True` o `--verify-cmd`, el modelo gestiona la caída a un segundo modelo de otro laboratorio cuando los tests o el CI detectan el fallo del primero. Adecuado porque el autor demuestra que la cascada fija ya captura la mayor parte de la ganancia y el modelo añade la capa de calibración.
- Detección de fallos silenciosos en CI: el modelo marca las ejecuciones con alta probabilidad de terminar sin error aparente pero con resultado incorrecto, lo que permite priorizar revisión manual o tests adicionales. Adecuado por su ROC-AUC de 0,815 sobre la etiqueta proxy de fallo silencioso.
- Incorporación de un proveedor de modelos nuevo: al añadir un laboratorio al pool, el modelo calibra su tasa de resolución con solo 12 sondas, sin reentrenar. Adecuado para equipos que rotan proveedores con frecuencia.
- Control de presupuesto en producción: con `lambda_cost` se ajusta el peso del coste frente a la precisión, de modo que el enrutador puede priorizar ahorro en cargas masivas o precisión en tareas críticas.
- Auditoría de integridad de despliegue: las comprobaciones SHA-256 fail-closed (incluido el WASM del núcleo) permiten verificar que el artefacto de enrutado no ha sido manipulado antes de ejecutarlo en producción.
- Evaluación comparativa de modelos de código: el modelo puede usarse para estimar, con probabilidades calibradas y sobre repositorios no vistos, qué modelo conviene para cada tipo de tarea antes de comprometer presupuesto de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Metrica | CDE-Cortex-1 (r3.5) | Baseline Arm-Only |
|---|---|---|
| ROC-AUC prediccion de resolucion (58.040 ejecuciones, repo no visto) | 0,7557 | 0,749 |
| ECE prediccion de resolucion | 1,02 % | 1,3 % |
| ROC-AUC fallo silencioso (etiqueta proxy) | 0,8153 | 0,817 |
| ECE fallo silencioso (etiqueta proxy) | 3,92 % | no disponible |

Comparaciones adicionales declaradas por el autor:

| Escenario | CDE-Cortex-1 | Beta(1,1) | Offset logit 2 lineas |
|---|---|---|---|
| Error tasa resolucion, 12 sondas aleatorias | 9,4 % | 11,1 % | 10,0 % |
| Error tasa resolucion, 12 smoke tests faciles | 10,5 % | 36,4 % | 11,1 % |
| Error tasa resolucion, 12 sondas dificiles | 12,5 % | 29,7 % | 14,6 % |

Frente a la cascada fija seleccionada solo con datos de entrenamiento (Fixed Cascade OOF), el autor declara cero perdidas estadisticamente significativas en las 8 evaluaciones de benchmark, con ganancias en SWE-rebench Python 5-fold CV (+2,2 puntos, p=0,006) y en el pliegue 4 de Longtail-SWE (+3,5 puntos, p=0,036), y empate estadistico en el resto (p > 0,40). Frente a Arm-Only, 6 de 8 evaluaciones empatan exactamente y en SWE-rebench Multilingual 5-fold CV el modelo queda 1,1 puntos por debajo en tasa de aprobados (p=0,001) a un coste 0,070 USD por tarea inferior.

## Requisitos de hardware

- VRAM estimada: insignificante; el modelo tiene 52.712 parámetros y el repositorio ocupa 0,0 GB. Cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier RTX, A100 o H100 es sobredimensionada para este modelo. La inferencia del núcleo Zig/WASM puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en todas; el cuello de botella es el motor WASM, no la memoria.
- Opciones de despliegue: librería `cdengine` (Zig/WASM); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CDE-Cortex-1 | 52.712 | no disponible | Enrutamiento calibrado de modelos de codigo | Apache 2.0 | Hugging Face |
| Fixed Cascade (OOF) | no aplica | no aplica | Cascada fija seleccionada en entrenamiento | no disponible | Baseline interno del autor |
| Arm-Only | no aplica | no aplica | Enrutamiento por habilidad del modelo sin features de tarea | no disponible | Baseline interno del autor |
| Beta(1,1) | no aplica | no aplica | Media simple bayesiana para laboratorio nuevo | no disponible | Baseline interno del autor |

No se identifican en la información proporcionada modelos públicos comparables de enrutamiento calibrado con IRT; las alternativas documentadas son los baselines internos del propio autor.

## Limitaciones y advertencias

- No es un modelo generativo: no escribe código, no responde preguntas y no soporta tool calling; usarlo fuera de su función de clasificación produce resultados sin sentido.
- El rendimiento en ranking por tarea para un laboratorio completamente nuevo arranca cerca del azar (TextAUC = 0,524), según el propio autor.
- La elección de dificultades Rasch no centradas frente a centradas se hizo tras inspeccionar la comparación de los 12 laboratorios, no mediante validación fuera de muestra en laboratorios nuevos; puede existir sobreajuste a ese panel.
- Frente a Arm-Only, el modelo pierde 1,1 puntos de tasa de aprobados en SWE-rebench Multilingual 5-fold CV (p=0,001); no es una mejora uniforme.
- Los resultados de fallo silencioso se basan en una etiqueta proxy, no en una verificación oracle.
- La cascada solo funciona cuando existe un verificador fiable (tests o CI) que detecte el fallo del primer modelo; sin verificador, la ganancia se reduce al despacho directo.
- Todos los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades calibradas pueden desviarse si la distribución de tareas en producción difiere de la de los benchmarks de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios ajenos a los benchmarks evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/cde-cortex-1
- Repositorio del proyecto (CDEngine): https://github.com/thundron/CDEngine
- Paper referenciado (arXiv 2611.17440): no disponible el título en la información proporcionada
- Paper referenciado (arXiv 2305.05176): no disponible el título en la información proporcionada
- Paper referenciado (arXiv 2403.12031): no disponible el título en la información proporcionada
- Paper referenciado (arXiv 2406.18665): no disponible el título en la información proporcionada
- Paper referenciado (arXiv 2506.01048): no disponible el título en la información proporcionada
- Dataset SWE-bench Verified: https://huggingface.co/datasets/SWE-bench/SWE-bench_Verified
- Dataset SWE-bench Multilingual: https://huggingface.co/datasets/SWE-bench/SWE-bench_Multilingual
- Dataset Multi-SWE-bench: https://huggingface.co/datasets/ByteDance-Seed/Multi-SWE-bench
- Dataset Terminal-Bench 2.0: https://huggingface.co/datasets/harborframework/terminal-bench-2.0
- Dataset SWE-rebench leaderboard trajectories: https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard-trajectories
- Dataset Longtail-SWE trajectories: https://huggingface.co/datasets/nebius/Longtail-SWE-trajectories
- Dataset LHTB leaderboard: https://huggingface.co/datasets/IntelligenceLab/LHTB-leaderboard
- Dataset Long-Horizon-Terminal-Bench: https://huggingface.co/datasets/IntelligenceLab/Long-Horizon-Terminal-Bench

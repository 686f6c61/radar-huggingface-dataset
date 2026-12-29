# YusJade/smolvla-stackcube-ee-delta-bimodal-a2

## Resumen

SmolVLA StackCube-v1 Experiment A2 Bimodal Arc+Yaw (`pd_ee_delta_pose`) es un modelo de política robótica basado en SmolVLA y la librería LeRobot, publicado por el usuario YusJade en Hugging Face. Con 450.046.176 parámetros en `safetensors` y un repositorio de 1,0 GB, está entrenado sobre el conjunto de datos `YusJade/StackCube-v1_clean_s3001-4000_t2_n2000_ee_delta_bimodal_arc_yaw_11d` y orientado a la tarea StackCube de ManiSkill.

El modelo resuelve un problema concreto de investigación: comprobar si una política entrenada con Flow Matching en el espacio de acciones `pd_ee_delta_pose` sufre promediado de modos (mode averaging) cuando la distribución de acciones es estrictamente bimodal 50/50, o si consigue separar ambos modos. Para ello se definen dos modos simétricos: uno con un arco de rodeo perpendicular de +6 cm y orientación canónica (`yaw_0`), y otro con un arco de -6 cm y una cara del cubo ortogonal (`yaw_0 ± 90°`). La media de ambos modos cae en una línea recta de 0 cm y una orientación de `yaw_0 ± 45°`, apuntando a la esquina del cubo, de modo que cualquier política que promedie falla de forma detectable.

Es relevante ahora porque proporciona evidencia empírica controlada, con 20.000 pasos de entrenamiento y evaluaciones con 50 semillas, sobre cómo se comporta Flow Matching ante distribuciones multimodales en control robótico. El mejor checkpoint (`step_016000`) alcanza una tasa de éxito del 42,0% (21/50, IC de Wilson al 95% entre 29,4% y 55,8%), 10,5 veces superior a la línea base en espacio articular (2/50 = 4,0%), con una media de 158,0 pasos por episodio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) con Flow Matching; detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no orientado a lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA, una política vision-language-action multimodal de tipo transformer que predice acciones mediante Flow Matching. En este experimento, la representación de acción corresponde a `pd_ee_delta_pose`, es decir, deltas de pose del efector final, con un vector de 11 dimensiones según se desprende del nombre del dataset (`ee_delta_bimodal_arc_yaw_11d`). No se detalla en la información disponible la composición exacta de encoder visual, encoder de lenguaje ni del módulo de difusión o flow, ni el número de capas o dimensiones ocultas.

El entrenamiento se realizó durante 20.000 pasos sobre el dataset `StackCube-v1_clean_s3001-4000_t2_n2000_ee_delta_bimodal_arc_yaw_11d`, que contiene 2.000 episodios con bimodalidad estricta 50/50: el modo L (arco de +6 cm y `yaw_0`) y el modo R (arco de -6 cm y `yaw_0 ± 90°`). Se realizaron evaluaciones periódicas cada 2.000 pasos en pistas ID y OOD. No se menciona el uso de RLHF, DPO ni ningún otro ajuste por preferencias, algo esperable en un modelo de robótica. La innovación técnica principal es el diseño experimental que separa de forma limpia el promediado de modos del reparto real de modos: en bucle abierto, el 59,9% de las muestras se inclinan por L frente al 37,8% por R y solo un 2,3% cae en la zona muerta central (`±1,5 cm`), lo que indica que la política no promedia sistemáticamente.

## Capacidades

- Control robótico de manipulación en el entorno StackCube-v1 de ManiSkill mediante deltas de pose del efector final (`pd_ee_delta_pose`).
- Predicción de acciones multimodales mediante Flow Matching, con capacidad de separar dos modos de trayectoria (arco izquierdo y arco derecho) y dos orientaciones de agarre (`yaw_0` y ortogonal `yaw_0 ± 90°`).
- Ejecución en bucle cerrado con re-planificación por horizonte (probado con H=4, H=8 y H=12).
- Generalización a escenarios fuera de distribución (OOD) evaluada con semillas no vistas (`2001:2050`).
- Integración con la librería LeRobot para carga, evaluación y despliegue.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión genérica ni multilingüismo; el modelo está especializado en la tarea robótica descrita.

## Casos de uso

- Investigación sobre Flow Matching en robótica: el modelo permite medir directamente si una política flow-based promedia modos en acciones multimodales, usando la métrica de reparto de ramas (L/M/R) en bucle cerrado.
- Benchmark reproducible de políticas VLA: sirve como referencia en benchmarks controlados de 20.000 pasos sobre ManiSkill StackCube-v1, con semillas y horizontes documentados.
- Evaluación de estrategias de agarre bimodales: el diseño de dos modos con orientaciones ortogonales permite estudiar cómo una política decide entre agarres alternativos del mismo cubo.
- Análisis de robustez OOD: las evaluaciones con 50 semillas y CI de Wilson permiten estudiar la estabilidad de la tasa de éxito fuera de distribución.
- Estudio de horizonte de re-planificación: las comparativas H=4, H=8 y H=12 (55,0%, 45,0% y 30,0% de éxito respectivamente con 20 semillas) sirven para calibrar el compromiso entre frecuencia de re-planificación y estabilidad de la rama elegida.
- Docencia y reproducción de experimentos: el checkpoint `step_016000` y los scripts de evaluación permiten reproducir el experimento y comparar con la línea base en espacio articular (4,0% de éxito).

## Benchmarks y rendimiento

Evaluación formal con 50 semillas OOD (`seeds 2001:2050`, H=4, checkpoint `step_016000`):

| Metrica | Valor |
|---|---|
| Tasa de éxito | 21/50 = 42,0% (IC 95% Wilson: 29,4%–55,8%) |
| Mejora frente a línea base articular | 10,5x (frente a 2/50 = 4,0%) |
| Pasos medios | 158,0 |
| Reparto de ramas (L / M / R) | 21 (42%) / 3 (6%) / 26 (52%) |
| `\|peak_lat\|` medio | 4,19 cm |

Sondeo en bucle abierto con 64 muestras por frame (`t=4`, `seeds 2001:2006`, N=384):

| Metrica | Valor |
|---|---|
| Modo L (> +1,5 cm) | 59,9% |
| Zona muerta (±1,5 cm) | 2,3% (9/384) |
| Modo R (< -1,5 cm) | 37,8% |

Barrido de horizonte en bucle cerrado (`seeds 2001:2020`, 20 semillas):

| Horizonte | Aciertos | Tasa de éxito | IC 95% Wilson | Pasos medios | `\|peak_lat\|` medio | Ramas (L/M/R) | Cambios de signo medios |
|---|---|---|---|---|---|---|---|
| H4 | 11/20 | 55,0% | 34,2%–74,2% | 146,2 | 4,65 cm | 10 / 0 / 10 | 1,65 |
| H8 | 9/20 | 45,0% | 25,8%–65,8% | 152,0 | 3,82 cm | 9 / 1 / 10 | 1,85 |
| H12 | 6/20 | 30,0% | 14,5%–51,9% | 117,5 | 4,13 cm | 10 / 4 / 6 | 2,15 |

Evaluación periódica durante el entrenamiento (ID 10 semillas, OOD 20 semillas):

| Paso | Pista | Aciertos | Tasa de éxito |
|---|---|---|---|
| step_002000 | ID | 0/10 | 0,0% |
| step_002000 | OOD | 2/20 | 10,0% |
| step_004000 | ID | 3/10 | 30,0% |
| step_004000 | OOD | 3/20 | 15,0% |
| step_006000 | ID | 4/10 | 40,0% |
| step_006000 | OOD | 4/20 | 20,0% |
| step_008000 | ID | 5/10 | 50,0% |
| step_008000 | OOD | 9/20 | 45,0% |
| step_010000 | ID | 5/10 | 50,0% |
| step_010000 | OOD | 9/20 | 45,0% |
| step_012000 | ID | 7/10 | 70,0% |
| step_012000 | OOD | 12/20 | 60,0% |
| step_014000 | ID | 3/10 | 30,0% |
| step_014000 | OOD | 12/20 | 60,0% |
| step_016000 | ID | 4/10 | 40,0% |
| step_016000 | OOD | 12/20 | 60,0% |
| step_018000 | ID | 6/10 | 60,0% |
| step_018000 | OOD | 8/20 | 40,0% |
| step_020000 | ID | 6/10 | 60,0% |
| step_020000 | OOD | 11/20 | 55,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 450.046.176 parámetros en precisión completa (FP32) se sitúa en torno a 1,8 GB solo de pesos; en BF16/FP16 alrededor de 0,9 GB, y en cuantizaciones de 8 bits o 4 bits por debajo, pero estos valores son estimaciones basadas en el tamaño de los pesos y no cifras publicadas por el autor.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cabría esperar ejecución en GPU de consumo (RTX 3090/4090, 24 GB), si bien no hay datos de referencia publicados.
- Cabe en GPU de consumo: sí, en principio, dado el tamaño de 450 millones de parámetros; no obstante, no se detallan requisitos mínimos probados.
- Opciones de despliegue: librería `lerobot` (evaluación con `eval_smolvla.py` citado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia indirecta, los episodios medios de la evaluación H=4 consumieron 146,2 pasos, sin datos de tiempo por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|---|
| SmolVLA StackCube-v1 A2 (este modelo) | 450,05 M | no disponible | Manipulación StackCube (`pd_ee_delta_pose`, bimodal arc+yaw) | Apache 2.0 | Hugging Face (lerobot) | 42,0% éxito OOD (50 semillas, H=4) |
| SmolVLA base (configuración general) | no disponible en esta ficha | no disponible | Política VLA genérica | no disponible | Hugging Face (lerobot) | no disponible |
| Línea base en espacio articular del mismo experimento | no disponible | no disponible | StackCube en espacio articular | no disponible | no disponible | 4,0% éxito (2/50) |

No se han localizado en la información proporcionada otros modelos comparables con datos públicos dentro de la misma categoría y tarea; la comparativa queda, por tanto, limitada al propio experimento.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente en StackCube-v1 (ManiSkill); no hay evidencia de transferencia a otros entornos, tareas o robots.
- La tasa de éxito máxima documentada es del 42,0% en la evaluación formal de 50 semillas (y 55,0% con 20 semillas en H=4); menos de la mitad de los episodios logran el objetivo, por lo que no es adecuado para uso en producción sin ajuste o reentrenamiento.
- La varianza entre checkpoints es alta: el éxito en ID oscila entre 0% y 70% a lo largo del entrenamiento, con caídas notables (por ejemplo, `step_014000` cae a 30% en ID). La selección de checkpoint requiere validación específica.
- El horizonte de re-planificación afecta de forma significativa al rendimiento: H=12 reduce la tasa de éxito al 30,0% y aumenta los cambios de signo (2,15 de media), lo que sugiere inestabilidad en la rama elegida.
- En bucle abierto el reparto L/R es asimétrico (59,9% frente a 37,8%), lo que indica un sesgo hacia el modo L, aunque en bucle cerrado la tendencia se invierte (21 frente a 26).
- No hay documentación sobre sesgos de otro tipo, idiomas soportados ni comportamiento fuera del dominio robótico.
- La licencia Apache 2.0 permite uso comercial con las condiciones habituales, pero el modelo se publica con fines experimentales y su fiabilidad en producción no está validada.
- No se proporcionan garantías de seguridad física; cualquier despliegue en un robot real debe ir precedido de validación con límites de movimiento y parada de emergencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YusJade/smolvla-stackcube-ee-delta-bimodal-a2
- Dataset asociado: https://huggingface.co/datasets/YusJade/StackCube-v1_clean_s3001-4000_t2_n2000_ee_delta_bimodal_arc_yaw_11d
- Otros enlaces (papers, blogs, repositorios, demos): no disponibles en la información proporcionada.

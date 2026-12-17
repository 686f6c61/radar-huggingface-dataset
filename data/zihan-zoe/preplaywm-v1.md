# Zihan-Zoe/preplaywm-v1

## Resumen

PreplayWM v1 es un conjunto de checkpoints de dinámica inversa (inverse dynamics) publicados por Zihan Jin, Shawn Li, Yuehan Qin, Defu Cao y Yue Zhao (University of Southern California) como material complementario del artículo *Don't Shoot from One End: A Preplay Planner for Frozen JEPA World Models*. No es un modelo generativo de lenguaje ni un modelo base de gran tamaño: son cuatro módulos `BlockLatentIDM` ligeros (1,5 MB cada uno, 6,0 MB en total) que se acoplan a modelos de mundo JEPA preentrenados y congelados al 100 % (`quentinll/lewm-*` e `INTACT-JEPA`) para resolver tareas de planificación robótica mediante un planificador "preplay".

El problema que aborda es el coste computacional de la planificación con modelos de mundo congelados: los enfoques clásicos tipo CEM (Cross-Entropy Method) requieren cientos o miles de evaluaciones del modelo de mundo por cada acción, lo que resulta inviable en control robótico en tiempo real. Los `BlockLatentIDM` aprenden una dinámica inversa ciclo-consistente sobre el espacio latente del modelo de mundo congelado, de forma que el planificador puede proponer acciones directamente en el espacio latente sin reentrenar ni modificar un solo peso del modelo de mundo.

La relevancia inmediata es doble: por un lado, reduce el número de evaluaciones del modelo de mundo (NFE) en torno a tres órdenes de magnitud (1.434× de media en los cuatro entornos evaluados) manteniendo o mejorando las tasas de éxito; por otro, el repositorio es minúsculo (6 MB) e incluye las estadísticas de normalización y los umbrales `err_q99`, lo que permite reproducir los resultados sin descargar los 250 GB de vídeo bruto de los datasets originales. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `BlockLatentIDM` (dinámica inversa post-hoc sobre espacio latente de modelos de mundo JEPA congelados); no es un transformer de lenguaje |
| Parametros totales | No disponible de forma explícita; el repositorio completo ocupa 6,0 MB (cuatro checkpoints de 1,5 MB cada uno) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; dimensión de entrada/salida latente: 192D → 10D (TwoRoom, Reacher, PushT) y 192D → 25D (OGBCube) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch `.pt` en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) más `action_scalers_and_stats.json` |

## Arquitectura y entrenamiento

El componente central es `BlockLatentIDM`, un módulo de dinámica inversa que opera sobre representaciones latentes de 192 dimensiones producidas por modelos de mundo JEPA congelados (`LeWorldModel` / `LeWM` e `INTACT-JEPA`). El módulo mapea un par de estados latentes (o transición latente) a una acción de dimensión 10 (TwoRoom-v1, ReacherDMControl-v0, PushT-v1) o 25 (OGBCube-v0, robot UR5e de 6 grados de libertad). La propiedad clave es la "ciclo-consistencia": la acción predicha por el IDM, al ser aplicada al modelo de mundo congelado, debe reproducir la transición latente observada, lo que permite usar el IDM como generador de propuestas dentro de un planificador "preplay" sin modificar los pesos del modelo de mundo.

El entrenamiento es post-hoc: se parte de los checkpoints oficiales de `quentinll/lewm-*` e `INTACT-JEPA` completamente congelados y se ajustan únicamente los módulos de dinámica inversa sobre los cuatro entornos de `stable-worldmodel` (`TwoRoom-v1`, `ReacherDMControl-v0`, `PushT-v1` y `OGBCube-v0`). El repositorio incluye `action_scalers_and_stats.json` con las medias y escalas exactas de `StandardScaler`, el parámetro $\bar{\delta}$ y los umbrales automáticos `err_q99` para los cuatro entornos. No se documentan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni el uso de RLHF/DPO (no aplica a este tipo de modelo). La innovación técnica destacable es la reducción del número de evaluaciones del modelo de mundo (NFE) frente a CEM: de 58 a 1.248× menos según el entorno, con una media de 1.434× y 50 NFE de media.

## Capacidades

- Planificación de acciones en espacios latentes de modelos de mundo JEPA congelados (preplay planning).
- Dinámica inversa ciclo-consistente: predice acciones a partir de transiciones latentes y verifica su consistencia con el modelo de mundo.
- Control robótico en cuatro entornos: navegación 2D (`TwoRoom-v1`), control continuo (`ReacherDMControl-v0`), manipulación (`PushT-v1`) y brazo UR5e 6-DOF en 3D (`OGBCube-v0`).
- Reducción drástica del coste de planificación: 1.434× menos evaluaciones del modelo de mundo que CEM de media.
- Funciona como complemento plug-and-play: no requiere reentrenar ni modificar los pesos del modelo de mundo.
- Calibración automática de errores mediante `err_q99` y estadísticas de normalización incluidas.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling, soporte de agentes conversacionales ni capacidades multilingües.

## Casos de uso

- Planificación en robótica con presupuesto computacional limitado: en lugar de ejecutar CEM con cientos de rollouts del modelo de mundo, el `BlockLatentIDM` propone acciones directamente en el espacio latente, reduciendo el NFE en ~1.400× y haciendo viable el control en tiempo real sobre hardware modesto.
- Control de brazos robóticos 6-DOF (UR5e): el checkpoint `ogbcube_block_idm.pt` mapea latentes de 192D a acciones de 25D, permitiendo planificar manipulaciones en 3D con un error medio de 51 mm en el benchmark OGBCube-v0.
- Navegación 2D en entornos con obstáculos: `tworoom_block_idm.pt` alcanza el 100 % de éxito en TwoRoom-v1 con P=0 y el 94 % en la suite dura 1B, adecuado para planificación de trayectorias en mapas discretos.
- Manipulación tipo PushT: `pusht_block_idm.pt` sirve para tareas de empuje de bloques en 2D, con un 82 % de éxito a P=0 y hasta un 92 % con P=10, útil en entornos de simulación de manipulación.
- Control continuo de bajo nivel (Reacher): `reacher_block_idm.pt` logra el 100 % de éxito en ReacherDMControl-v0, aplicable a tareas de alcance y seguimiento en espacios de acción continuos.
- Evaluación reproducible sin descargar vídeo bruto: gracias a `action_scalers_and_stats.json` (<5 KB), un investigador puede reproducir las tablas del artículo descargando solo este repositorio de 6 MB, el dataset `PreplayWM-OOD` (<1 MB) y los checkpoints oficiales congelados de LeWM/INTACT-JEPA.
- Integración en pipelines de investigación sobre modelos de mundo: el IDM actúa como módulo post-hoc que se acopla a cualquier modelo de mundo JEPA congelado, facilitando experimentos de planificación sin reentrenamiento.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el planificador con y sin el `BlockLatentIDM` sobre modelos de mundo congelados:

| Benchmark oficial | Suite 1A (`LeWorldModel+CEM` → Ours `P=0`) | Suite dura 1B (`CEM` / `INTACT` → `LeWorldModel+Ours P=0`) | `INTACT` congelado (`Native` → `INTACT+Ours P=0`) | Reducción NFE vs. CEM |
|---|---|---|---|---|
| `TwoRoom-v1` | 86,0 % → 100,0 % | 0 % / 4 % → 94,0 % (100 % con P=3) | 4,0 % → 68,0 % | 1.248× (58) |
| `ReacherDMControl-v0` | 92,0 % → 100,0 % | 2 % / 8 % → 100,0 % | 8,0 % → 98,0 % | 1.769× (41) |
| `PushT-v1` | 88,0 % → 82,0 % (92 % con P=10) | 8 % / 38 % → 54,0 % (40 ms) | 38,0 % → 46,0 % | 1.451× (50) |
| `OGBCube-v0` (UR5e 3D) | 68,0 % → 100,0 % | 22 % / 56 % → 92,0 % (51 mm) | 50,0 % (Grd) → 54,0 % (172× menos NFE) | 1.361× (53) |
| Media macro 4 entornos | 83,5 % → 95,5 % | 8,0 % / 24,0 % → 85,0 % (10,6× CEM) | 24,0 % → 66,5 % (+42,5 pp) | 1.434× (50) |

No se han publicado en la información disponible resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint ocupa 1,5 MB en disco y el módulo es una red pequeña (192D → 10D/25D), por lo que la huella de memoria del IDM es mínima (del orden de decenas de MB en GPU, incluyendo overhead de PyTorch).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente para el IDM; el coste real lo determina el modelo de mundo congelado JEPA al que se acopla (LeWM/INTACT-JEPA), cuyos requisitos no se detallan en la información disponible.
- Cabe en GPU de consumo: sí, el IDM cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.); la viabilidad depende del modelo de mundo congelado.
- Opciones de despliegue: PyTorch nativo (`.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma general; la model card menciona 40 ms en PushT-v1 y 51 mm de error en OGBCube-v0, y una reducción media de NFE de 1.434× (50 NFE de media frente a CEM).

## Comparativa con modelos similares

| Modelo / enfoque | Tipo | Contexto / dimensión | Rendimiento (media 4 entornos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PreplayWM v1 (`BlockLatentIDM`) | Dinámica inversa post-hoc sobre JEPA congelado | Latente 192D → 10D/25D | 95,5 % (Suite 1A), 85,0 % (Suite 1B), 1.434× menos NFE | MIT | Hugging Face + GitHub + arXiv |
| CEM sobre `LeWorldModel` congelado | Planificación por muestreo | Latente 192D | 83,5 % (Suite 1A), 8,0 % (Suite 1B) | Según modelo de mundo | Checkpoints oficiales `quentinll/lewm-*` |
| `INTACT-JEPA` nativo | Planificador sobre JEPA congelado | Latente 192D | 24,0 % (media 4 entornos) | Según modelo de mundo | Checkpoints oficiales |
| `LeWorldModel+Ours P=0` | Híbrido (modelo de mundo + IDM) | Latente 192D | 85,0 % (Suite 1B) | MIT (IDM) | Hugging Face |

No se dispone de comparativas con otros módulos de dinámica inversa fuera del ecosistema `stable-worldmodel` / JEPA en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene únicamente los checkpoints de dinámica inversa y las estadísticas de calibración; no incluye los modelos de mundo `quentinll/lewm-*` ni `INTACT-JEPA`, que deben descargarse por separado y están sujetos a sus propias licencias.
- Cada checkpoint está especializado en un entorno concreto (`TwoRoom-v1`, `ReacherDMControl-v0`, `PushT-v1`, `OGBCube-v0`); no hay evidencia de generalización cero-shot a entornos no vistos en la información disponible.
- La dimensión de acción está fijada por entorno (10D o 25D); no es un modelo configurable para espacios de acción arbitrarios.
- No es un modelo de lenguaje: no soporta generación de texto, código, razonamiento lingüístico, tool calling ni capacidades multilingües.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones de acción inconsistentes fuera de la distribución de entrenamiento; los umbrales `err_q99` incluidos sirven como mecanismo de detección.
- La reducción de NFE es una media sobre cuatro entornos; en PushT-v1 el éxito a P=0 baja de 88 % a 82 % respecto a CEM, por lo que el ajuste de P (número de propuestas) es crítico según la tarea.
- No se documentan sesgos, restricciones de uso comercial más allá de la licencia MIT, ni caveats adicionales para producción en la información disponible.
- El artículo tiene fecha 2026 y el repositorio se creó en diciembre de 2026; la madurez del ecosistema y el soporte de la comunidad son limitados (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/Zihan-Zoe/preplaywm-v1
- GitHub: https://github.com/Zihan-Zoe/PreplayWM
- Project page: https://zihan-zoe.github.io/PreplayWM/
- arXiv: https://arxiv.org/abs/2612.21260
- Paper PDF: https://huggingface.co/Zihan-Zoe/preplaywm-v1/blob/main/paper.pdf
- Dataset 13-Suite Benchmark: https://huggingface.co/datasets/Zihan-Zoe/PreplayWM-OOD
- Checkpoints de modelos de mundo congelados: https://huggingface.co/quentinll/lewm-tworooms, https://huggingface.co/quentinll/lewm-reacher, https://huggingface.co/quentinll/lewm-pusht, https://huggingface.co/quentinll/lewm-cube

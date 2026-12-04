# Sunlight-Zero/prt-flow-models

## Resumen

PrT-Flow es un conjunto de checkpoints de evaluación publicados por el usuario Sunlight-Zero para el método **PrT-Flow: Probability-Tractable Flow Matching for Reinforcement Learning** (arXiv:2610.17667). No se trata de un modelo de lenguaje, sino de una colección de políticas de control continuo entrenadas con flow matching y aprendizaje por refuerzo, orientadas a tareas de robótica y control (OGBench, Robomimic y Gymnasium MuJoCo v4). El repositorio contiene 25 checkpoints que cubren tanto el método propuesto (prt-flow) como varias líneas base (flow-g, flow-t y vanilla-sac).

El interés del artefacto es fundamentalmente reproducibilidad: permite verificar los resultados del paper y comparar el rendimiento del método propuesto frente a alternativas de flow matching y SAC clásico en un panel fijo de episodios y semillas. El tamaño del repositorio es de 0,1 GB y los pesos están en formato PyTorch (.pt), por lo que su uso requiere el repositorio de código de PrT-Flow (paquete dp_modified) y sus dependencias.

No se dispone de información sobre arquitectura de red concreta, número de parámetros, datos de entrenamiento ni benchmarks numéricos en la información proporcionada. La ficha se limita, por tanto, a describir lo que el autor documenta explícitamente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (políticas de control continuo basadas en flow matching; detalles en el paper arXiv:2610.17667) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch .pt) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pt (PyTorch) |

## Arquitectura y entrenamiento

El autor no detalla en la model card la arquitectura de red de las políticas. Por el título del paper y las etiquetas del repositorio, se trata de políticas de control continuo entrenadas con flow matching en el contexto de aprendizaje por refuerzo, con una propuesta denominada "probability-tractable" que presumiblemente aborda la estimación de verosimilitud en modelos de flujo. El repositorio incluye tres variantes del método y líneas base: `prt-flow.pt` (método propuesto), `flow-g.pt` y `flow-t.pt` (variantes de flow matching) y `vanilla-sac.pt` (SAC clásico, solo para la tarea Cube-Triple T4).

Los checkpoints cubren tres familias de benchmarks: OGBench Cube-Triple T4, Robomimic Lift y Can en configuración multi-horizonte (MH), y cinco entornos de Gymnasium MuJoCo v4 (ant, halfcheetah, hopper, humanoid, walker2d). No se especifican en la información disponible el número de pasos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio). El repositorio incluye un fichero SHA256SUMS.txt para verificar la integridad de los 25 checkpoints.

## Capacidades

- Control continuo en entornos de robótica y locomoción: políticas entrenadas para tareas de manipulación (Lift, Can, Cube-Triple) y control locomotor (ant, halfcheetah, hopper, humanoid, walker2d).
- Evaluación reproducible: protocolo de evaluación fijo con panel de semillas, número de episodios y pasos máximos documentado por benchmark.
- Comparación entre métodos: permite contrastar prt-flow frente a flow-g, flow-t y vanilla-sac bajo el mismo protocolo.
- Verificación de integridad: suma SHA-256 de los 25 checkpoints incluida en el repositorio.
- No soporta tool calling, agentes multi-paso, capacidades multilingües, visión, audio ni modos de razonamiento: es un artefacto de control, no un modelo generativo de propósito general.

## Casos de uso

- Reproducción de resultados del paper: ejecutar el script de evaluación sobre cada checkpoint con el protocolo documentado (panel fijo, semillas 100/0, episodios y pasos por benchmark) para contrastar las cifras publicadas en arXiv:2610.17667.
- Comparación de métodos de flow matching en RL: usar los checkpoints prt-flow, flow-g y flow-t sobre los mismos entornos para medir diferencias de rendimiento bajo condiciones idénticas.
- Baseline frente a SAC: emplear vanilla-sac.pt en Cube-Triple T4 como referencia clásica al evaluar nuevas propuestas de políticas basadas en flujos.
- Investigación en manipulación robótica: partir de los checkpoints de Robomimic Lift y Can para experimentos de fine-tuning o análisis de estabilidad de políticas.
- Benchmarking de locomoción: utilizar los cinco entornos MuJoCo v4 para validar métodos de control continuo en tareas estándar de la comunidad.
- Docencia y divulgación: ilustrar el funcionamiento de flow matching aplicado a RL con checkpoints listos para evaluar y sin necesidad de reentrenar.
- Auditoría de reproducibilidad: verificar la integridad de los artefactos con sha256sum antes de incorporarlos a pipelines de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper arXiv:2610.17667 para las cifras de rendimiento y no incluye tablas numéricas de retorno ni tasas de éxito.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio (0,1 GB para 25 checkpoints) sugiere políticas pequeñas que probablemente quepan en GPU de consumo, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible. El protocolo de evaluación documentado incluye `collector.device=cpu`, lo que indica que la inferencia puede ejecutarse en CPU para la evaluación.
- Cabe en GPU de consumo: probablemente sí por el tamaño del artefacto, aunque no se especifica.
- Opciones de despliegue: script de evaluación del repositorio de código de PrT-Flow (`python -m dp_modified.scripts.eval`), con opciones para dispositivo del colector, ejecución eager y configuración de episodios y semillas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entornos | Licencia | Disponibilidad |
|---|---|---|---|---|
| PrT-Flow (este repo) | Flow matching + RL | OGBench, Robomimic, MuJoCo v4 | Apache 2.0 | Checkpoints públicos en HF |
| flow-g | Flow matching (variante) | Mismos entornos | Apache 2.0 | Incluido en este repo |
| flow-t | Flow matching (variante) | Mismos entornos | Apache 2.0 | Incluido en este repo |
| vanilla-sac | SAC clásico | Solo Cube-Triple T4 | Apache 2.0 | Incluido en este repo |

No se dispone de información sobre otros repositorios de checkpoints comparables de la misma categoría (políticas de control con flow matching) en la búsqueda realizada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, tool calling, agentes ni generación de código; cualquier uso fuera del control continuo queda fuera de su alcance.
- Dependencia del código de PrT-Flow: los checkpoints solo son utilizables con el repositorio de código asociado (paquete dp_modified) y sus dependencias, no documentadas en esta model card.
- Sin datos de arquitectura ni de parámetros: no es posible estimar coste computacional ni comparar tamaño con otras políticas sin consultar el paper.
- Sin resultados de benchmarks en la información disponible: la validez de los checkpoints debe contrastarse contra el paper, no contra la model card.
- Sesgos y alucinaciones: no aplica en el sentido habitual de modelos generativos, pero las políticas pueden sobreajustarse a la distribución de entrenamiento y fallar en condiciones fuera de distribución.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las licencias de los entornos y datasets utilizados (OGBench, Robomimic, MuJoCo).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Verificar integridad antes de usar: el autor incluye SHA256SUMS.txt precisamente para detectar corrupción en la descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sunlight-Zero/prt-flow-models
- Paper: https://arxiv.org/abs/2610.17667
- Repositorio de código de PrT-Flow: no disponible (la model card lo menciona pero no incluye URL)
- Fichero de integridad: SHA256SUMS.txt en la raíz del repositorio
- Licencia: LICENSE en el repositorio (Apache 2.0)

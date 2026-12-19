# OpenCausaLab/PAIRS

## Resumen

PAIRS (Pretrained Action Adapters) es un conjunto de adaptadores de accion continua preentrenados para agentes basados en modelos del mundo (world models), desarrollado por OpenCausaLab. El modelo resuelve el problema de la adaptacion en tiempo de test (test-time adaptation) de agentes de control continuo cuando la dinamica del entorno cambia respecto al entrenamiento original: en lugar de reentrenar el agente, PAIRS aplica un adaptador ligero que corrige el plan de accion fisico generado por el world model base (LE-WM, una variante de JEPA).

La propuesta tecnica combina atribucion causal de acciones emparejadas (paired action attribution) con un mecanismo de compuerta (gate) calibrado que decide cuando adaptar y cuando abstenerse. El repositorio incluye 24 checkpoints verificados (8 tareas de control continuo x 3 semillas) con informes de ajuste, sumas SHA256 y resumenes de evaluacion en bucle cerrado. Es relevante porque demuestra que es posible recuperar hasta +26,1 puntos porcentuales de rendimiento medio en 8 tareas bajo cambios severos de dinamica sin degradar el rendimiento nominal (-0,9 pp), un compromiso dificil de conseguir con fine-tuning clasico.

El modelo no es un LLM: es un modulo de adaptacion para robotica y control continuo, empaquetado en PyTorch y distribuido con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de accion sobre world model JEPA (LE-WM) con atribucion causal y compuerta calibrada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; control continuo por pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), cargados via `huggingface_hub` y el paquete `pairs` |

## Arquitectura y entrenamiento

PAIRS se construye sobre LE-WM, un world model basado en la familia JEPA (Joint Embedding Predictive Architecture), que predice representaciones latentes del entorno en lugar de reconstruir observaciones. Sobre ese world model congelado se entrenan adaptadores de accion continua que transforman el plan de accion base en un plan corregido, guiados por un mecanismo de atribucion causal de acciones emparejadas: se comparan pares de acciones y sus efectos para identificar que componente del plan debe ajustarse ante un cambio de dinamica (atenuacion, retardo, rotacion, etc.).

El sistema incorpora una compuerta de calibracion (gate) que estima, mediante AUROC calibrado, si la adaptacion aporta o perjudica; cuando la senal es debil (por ejemplo, AUROC 0.491 en PushCube o 0.273 en Door), el adaptador se abstiene y conserva el plan nominal. Los adaptadores se entrenan por tarea y semilla (8 tareas x 3 semillas = 24 checkpoints) con informes `fit_report.json` y verificacion criptografica SHA256. No se dispone de datos sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Adaptacion en tiempo de test de agentes de control continuo ante cambios de dinamica del entorno.
- Correccion de planes de accion fisicos generados por un world model base (LE-WM).
- Atribucion causal de acciones emparejadas para identificar el componente del plan a ajustar.
- Compuerta calibrada de abstencion: decide cuando adaptar y cuando mantener el plan nominal.
- Cobertura de 8 tareas de control continuo: `pusht`, `PushCube`, `Door`, `drawer-open-v2`, `button-press-v2`, `reacher`, `tworoom` y `cube`.
- Evaluacion en bucle cerrado con metricas de exito por tarea y semilla.
- No soporta generacion de texto, codigo, vision ni tool calling; no es un modelo de lenguaje.

## Casos de uso

- Robotica de manipulacion bajo cambios de dinamica: en tareas como `pusht` o `drawer-open-v2`, el adaptador corrige el plan cuando la friccion o la rotacion del efector cambian respecto al entrenamiento, recuperando hasta 66,7% y 80,0% de exito frente a 10,0% y 15,0% del modelo congelado.
- Despliegue de agentes de control sin reentrenamiento: cuando un robot cambia de actuador o de superficie, PAIRS aplica un adaptador ligero en lugar de reentrenar el world model, reduciendo el coste de mantenimiento en produccion.
- Control con retardo de actuacion: en `PushCube` con retardo de 2 pasos, el adaptador mantiene el 93,3% de exito y la compuerta se abstiene correctamente (AUROC 0.491), evitando degradar el rendimiento nominal.
- Tareas de navegacion y alcance en entornos simulados: en `tworoom` y `reacher` con atenuacion 0,5x, el adaptador mejora el exito de 46,7% a 65,6% y de 26,7% a 32,2% respectivamente.
- Investigacion en adaptacion causal: el repositorio sirve como banco de pruebas reproducible (24 checkpoints, SHA256, informes de ajuste) para estudiar atribucion causal de acciones en agentes.
- Integracion en pipelines de evaluacion de world models: los resumenes de evaluacion en bucle cerrado permiten comparar variantes de adaptacion frente al modelo congelado con metricas estandarizadas por tarea.

## Benchmarks y rendimiento

Resultados de evaluacion en bucle cerrado (media de 3 semillas), extraidos de la model card:

| Tarea | Cambio de dinamica | Frozen / LE-WM (%) | PAIRS Shifted (%) | PAIRS Nominal (%) | Gate Cal. AUROC |
|---|---|---|---|---|---|
| `pusht` | atenuacion 0,5x | 10,0 | 66,7 ± 5,0 | 69,3 ± 0,9 | 0,962 |
| `PushCube` | retardo de 2 pasos | 93,3 | 93,3 ± 0,0 | 93,3 ± 0,0 | 0,491 (abstencion) |
| `Door` | rotacion 42 grados | 90,0 | 90,0 ± 0,0 | 85,0 ± 0,0 | 0,273 (abstencion) |
| `drawer-open-v2` | rotacion 30 grados | 15,0 | 80,0 ± 10,8 | 63,3 ± 4,7 | 0,875 |
| `button-press-v2` | rotacion 30 grados | 0,0 | 56,7 ± 2,4 | 95,0 ± 0,0 | 0,953 |
| `reacher` | atenuacion 0,5x | 26,7 | 32,2 ± 7,8 | 74,4 ± 1,6 | 0,720 |
| `tworoom` | atenuacion 0,5x | 46,7 | 65,6 ± 1,6 | 72,2 ± 1,6 | 0,708 |
| `cube` | atenuacion 0,5x | 66,7 | 72,2 ± 3,1 | 73,3 ± 2,7 | 0,554 |
| Media 8 tareas | — | 43,5 | 69,6 (+26,1 pp) | 78,3 (-0,9 pp) | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; los adaptadores son modulos ligeros sobre un world model JEPA, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga via `huggingface_hub` y el paquete `pairs` (PyTorch); no se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card compara PAIRS unicamente frente al world model base congelado (LE-WM), no frente a otros adaptadores o metodos de adaptacion en tiempo de test.

| Modelo | Parametros | Contexto | Rendimiento (media 8 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAIRS (adaptador) | no disponible | no aplica | 69,6% shifted / 78,3% nominal | MIT | Hugging Face + GitHub |
| LE-WM congelado (base) | no disponible | no aplica | 43,5% | no disponible | referenciado en la model card |
| Otros adaptadores TTA | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni soporta tool calling; cualquier uso fuera de control continuo y robotica requiere otro modelo.
- Los adaptadores estan entrenados por tarea y semilla (8 tareas x 3 semillas); no se documenta generalizacion a tareas no vistas.
- La compuerta puede abstenerse en escenarios donde la adaptacion seria beneficiosa: en `Door` (AUROC 0.273) y `PushCube` (AUROC 0.491) el adaptador no corrige el plan, lo que limita la mejora en esos casos.
- En `reacher` la mejora bajo cambio de dinamica es modesta (26,7% a 32,2%) y el rendimiento nominal cae a 74,4% frente a 78,3% de media, lo que indica sensibilidad por tarea.
- En `button-press-v2` el rendimiento nominal (95,0%) supera al shifted (56,7%), mostrando una brecha notable entre condiciones.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero el world model base puede predecir dinamicas erroneas si el cambio de entorno queda fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; no se documentan restricciones adicionales.
- Caveat para produccion: el repositorio figura con 0 descargas y 4 likes en el momento de la consulta, y el tamano del repo es 0,0 GB, por lo que conviene verificar la integridad de los checkpoints con las sumas SHA256 incluidas antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/OpenCausaLab/PAIRS
- Repositorio GitHub: https://github.com/OpenCausaLab/PAIRS
- Paper (arXiv): https://arxiv.org/abs/2612.06903
- Checkpoints e informes: `checkpoints/CHECKPOINTS.md` dentro del repositorio de Hugging Face

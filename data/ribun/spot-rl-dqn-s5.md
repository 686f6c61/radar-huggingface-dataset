# RiBun/spot-rl-dqn-s5

## Resumen

`spot-rl-dqn-s5` es un agente de aprendizaje por refuerzo desarrollado por RiBun que actúa como controlador de flotas de instancias EC2 (spot y on-demand) para colas de trabajos de integración continua. No es un modelo de lenguaje: es una red de Q-values de 232.074 parámetros que cada 15 minutos observa precios spot, riesgo de interrupción y estado de la cola de trabajos en 15 pools (5 tipos de instancia × 3 zonas de disponibilidad en `ap-southeast-1`) y elige entre 121 acciones discretas (lanzar o liberar capacidad spot/on-demand, convertir entre modalidades, reequilibrar, reservar capacidad o mantener).

La arquitectura es un DQN con dueling network y Double DQN, entrenado exclusivamente en simulador con trazas sintéticas de precios spot y carga de trabajo sintética. En evaluación simulada reduce el coste semanal un 57,8 % frente a un autoscaler solo on-demand (159,7 USD/semana frente a 378,9 USD/semana) manteniendo un SLA del 98,9 % en el escenario realista y del 96,1 % en el escenario de estrés.

Es relevante para equipos de FinOps e infraestructura que quieran aplicar RL a la optimización de costes cloud con un modelo pequeño, desplegable en CPU y con licencia MIT, aunque su validación se limita a entornos simulados y requiere un guard de seguridad en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DQN con dueling network y Double DQN (poolwise) |
| Parámetros totales | 232.074 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 254 flotantes; ventana de decisión de 15 minutos) |
| Tipos de cuantización | no disponible (pesos float32 en ONNX y safetensors) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) y safetensors (`model.safetensors`) con `modeling_spot_rl.py` para PyTorch |

## Arquitectura y entrenamiento

El modelo es una red neuronal pequeña de tipo dueling Double DQN con 232.074 parámetros. Recibe un vector de estado de 254 flotantes normalizados a `[0, 1]` compuesto por 59 características globales (los 3 pools más baratos con ratio de precio, riesgo de interrupción, vCPU por dólar, score de placement, coeficiente de variación de precio; resúmenes por zona de disponibilidad y tipo de instancia; tamaño de flota; trabajos pendientes y en ejecución; previsión de trabajos a 2 horas; hora, día y progreso del episodio; precio spot medio, riesgo medio de interrupción, ratio spot, tasa de coste, salud del SLA y ratio de presupuesto) y 15 pools × 13 características locales. La salida son 121 Q-values, uno por acción, que se enmascaran antes de aplicar `argmax`.

El entrenamiento se realizó íntegramente en simulador con trazas sintéticas de precios spot y carga de trabajo sintética, sin datos reales de AWS. La versión `v2-s5-resume` (actual `main`) reanudó el entrenamiento desde `v1-s5` y alcanzó el último checkpoint a 2,075 millones de pasos; la primera versión `v1-s5` obtuvo su mejor evaluación periódica a 1,54 millones de pasos. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de ajuste supervisado, algo esperable en un agente RL. Como innovación destacable, el modelo incorpora una máscara de acciones válidas construida con reglas del entorno (la acción HOLD, índice 120, siempre está permitida) y un guard de seguridad en el controlador Go que puede ejecutarse en modo shadow para registrar decisiones sin aplicarlas.

## Capacidades

- Selección de acciones discretas sobre 121 opciones: lanzar o liberar capacidad spot u on-demand en un pool, convertir entre spot y on-demand, reequilibrar, reservar capacidad o mantener.
- Toma de decisiones periódica cada 15 minutos sobre un estado de 254 características normalizadas.
- Gestión conjunta de 15 pools (5 tipos de instancia × 3 zonas de disponibilidad) en `ap-southeast-1`.
- Optimización multiobjetivo implícita: coste semanal, SLA y riesgo de interrupción.
- Soporte de máscara de acciones para restringir el espacio de decisión según reglas del entorno.
- Inferencia en ONNX Runtime (Python y Go) y en PyTorch mediante `modeling_spot_rl.py`.
- No soporta tool calling, agentes multi-paso, capacidades multilingües, visión, audio ni modos de razonamiento extendido, por no ser un modelo de lenguaje.

## Casos de uso

- Optimización de costes de flotas CI/CD en AWS: el controlador consulta el modelo cada 15 minutos con el estado actual de precios spot, riesgo de interrupción y cola de Jenkins, y aplica la acción de lanzar, liberar o convertir capacidad. En simulación reduce el coste semanal un 57,8 % frente a un autoscaler on-demand.
- Despliegue en modo shadow para validación previa: el controlador Go puede ejecutar el modelo en modo shadow, registrando las decisiones sin aplicarlas, lo que permite comparar durante semanas las acciones del agente con las del autoscaler actual antes de activarlo.
- Gestión de SLA en cargas sensibles a interrupciones: el modelo incorpora en su estado la salud del SLA y el riesgo de interrupción, y en el escenario de estrés (aproximadamente 1 reclaim por instancia y día) mantiene un SLA medio del 96,1 % con un coste de 160 USD/semana.
- Reequilibrado entre zonas de disponibilidad: las 121 acciones incluyen rebalanceo entre las 3 zonas de `ap-southeast-1`, útil cuando una zona presenta mayor riesgo de interrupción o peor precio.
- Conversión dinámica spot/on-demand: el agente puede convertir capacidad entre modalidades según el riesgo observado, lo que permite mantener capacidad on-demand solo cuando el riesgo de interrupción compromete el SLA.
- Investigación en RL aplicado a FinOps: el modelo y su simulador sirven como banco de pruebas reproducible para comparar algoritmos (DQN, Double DQN, dueling) en un problema de control de flotas con recompensa multiobjetivo.
- Integración en pipelines de infraestructura como código: al exportarse en ONNX y cargarse desde un controlador Go con ONNX Runtime, puede integrarse en un bucle de control existente sin dependencias de Python en producción.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el simulador SpotOrchestrator, 30 episodios × 4 escenarios en cada evaluación:

| Evaluación | mean_reward | Coste medio flota (USD/semana) | SLA medio (%) | Ahorro vs autoscaler on-demand (%) |
|---|---|---|---|---|
| Sim realista (interrupciones realistas) | -205,05 ± 41,99 | 159,7 | 98,9 | 57,8 |
| Sim de estrés (~1 reclaim/instancia/día) | -311,02 ± 56,86 | 160,0 | 96,1 | 57,8 |

El autor indica además que el modelo es ligeramente más barato que un heurístico de autoscaler spot (168,2 USD/semana) y con mejor SLA en el peor caso (96,6 % frente a 94,3 %), y que la versión `v2-s5-resume` reduce los trabajos fallidos en el simulador realista de 96 a 88 por semana frente a `v1-s5`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en float32 (232.074 parámetros × 4 bytes ≈ 0,9 MB más buffers de entrada y salida); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU; el modelo está pensado para ejecutarse en CPU. Cualquier GPU consumer (RTX 3060 o superior) es sobrada si se desea acelerar.
- Cabe en GPU consumer: sí, en cualquier modelo, e incluso en CPU de un nodo de control.
- Opciones de despliegue: ONNX Runtime (Python y Go), PyTorch con `modeling_spot_rl.py`, y el controlador Go de referencia `RibunLoc/NT549.Q21_spot-rl-controller`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo y la cadencia de decisión de 15 minutos, la latencia de inferencia es despreciable frente al intervalo de control.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `RiBun/spot-rl-dqn-s5` | Dueling Double DQN para control de flotas EC2 | 232.074 | Estado fijo de 254 flotantes | 57,8 % de ahorro vs autoscaler on-demand; SLA 98,9 % (realista) y 96,1 % (estrés) en simulación | MIT | Hugging Face (ONNX + safetensors) |
| Autoscaler on-demand (baseline del autor) | Heurístico | no aplica | no disponible | 378,9 USD/semana en simulación realista | no disponible | Integrado en AWS |
| Autoscaler spot heurístico (baseline del autor) | Heurístico | no aplica | no disponible | 168,2 USD/semana; SLA peor caso 94,3 % | no disponible | no disponible |

No se han identificado en la información disponible otros modelos RL publicados comparables para este problema concreto de gestión de flotas spot/on-demand.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulador con trazas sintéticas de precios spot y carga de trabajo sintética; el comportamiento en producción real puede diferir y no está validado con datos reales de AWS.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El espacio de acciones y el estado están fuertemente acoplados a la implementación del simulador SpotOrchestrator (15 pools, 5 tipos de instancia × 3 zonas en `ap-southeast-1`, vector de 254 características); cambiar de región, tipos de instancia o número de pools invalida el modelo.
- Requiere aplicar una máscara de acciones válidas construida con reglas del entorno; usar `argmax` sin máscara puede seleccionar acciones imposibles.
- El controlador de referencia incluye un guard de seguridad y modo shadow; se recomienda encarecidamente su uso antes de aplicar decisiones en producción.
- Riesgo de sobreajuste al simulador: el autor advierte explícitamente de consultar la sección de limitaciones antes de confiar en el modelo.
- La versión `v1-s5` declara el batch de salida ONNX como 1 y emite un aviso de ONNX Runtime con batches mayores; la versión `v2-s5-resume` corrige esto con batch dinámico.
- Licencia MIT: permite uso comercial sin restricciones, pero sin garantía alguna.
- No es un modelo de lenguaje: no tiene capacidades multilingües, de generación de texto ni de razonamiento general.

## Enlaces

- Hugging Face: https://huggingface.co/RiBun/spot-rl-dqn-s5
- Controlador Go de referencia: https://github.com/RibunLoc/NT549.Q21_spot-rl-controller
- Repositorio de archivos del modelo: `model.onnx`, `model.safetensors`, `modeling_spot_rl.py`, `obs_spec.json`, `examples/example_onnx.py` (disponibles en el repositorio de Hugging Face)
- Revisión `v1-s5`: https://huggingface.co/RiBun/spot-rl-dqn-s5/tree/v1-s5

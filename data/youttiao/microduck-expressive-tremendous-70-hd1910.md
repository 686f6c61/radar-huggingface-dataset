# youttiao/microduck-expressive-tremendous-70-hd1910

## Resumen

`microduck-expressive-tremendous-70-hd1910` es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo resuelve una tarea concreta y episódica: ejecutar una secuencia de agarre desde el suelo (`ground_pick`) con una duración de 18,25 segundos, tras la cual el robot vuelve a una postura estable de pie. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino una política neuronal exportada a ONNX que se ejecuta a 50 Hz sobre las observaciones del robot.

La política consume observaciones de 61 dimensiones y produce 14 acciones de control. Se distribuye a través del sistema de manifiestos de microduck (esquema 2), pensado para que la comunidad pueda cargar políticas en el robot mediante el comando `robotctl policy load`. El repositorio es de tamaño prácticamente nulo (0,0 GB según Hugging Face), lo que sugiere un artefacto compacto (presumiblemente `policy.onnx` más `manifest.json`), coherente con una política de red neuronal de pequeña escala.

El interés de esta ficha radica en su valor como ejemplo del ecosistema de políticas robóticas comunitarias para microduck: un modelo con requisitos de configuración muy específicos (el parámetro `ground_pick_period` debe fijarse exactamente en 26,071429 s) y con un alcance funcional deliberadamente acotado. No dispone de descargas ni valoraciones, y la información pública sobre arquitectura interna, licencia o benchmarks es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles internos no disponibles); exportada a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica de 18,25 s a 50 Hz; no es un modelo de contexto textual) |
| Tipos de cuantización | no disponible (se distribuye como `policy.onnx`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 de microduck) |

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`), bajo la tarea `Mjlab-Expressive-Tremendous-70-MicroDuck-HD1910` y el run `2026-12-08_15-13-03_expressive_tremendous_70_hd1910`, con checkpoint `999`. El entorno de entrenamiento es Mjlab, un framework de simulación física para RL. La política opera a 50 Hz, con un espacio de observación de 61 dimensiones y un espacio de acción de 14 dimensiones.

Un aspecto técnico destacable es el uso de una señal de fase periódica: el periodo de entrenamiento (`trained_period_s`) es de 26,071429 s, idéntico al `command.period_s` del entorno. La política es episódica, dura 18,25 s y termina devolviendo el robot a una postura de pie. El normalizador de observaciones está embebido en el propio `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto. No se dispone de información sobre el número de tokens, la composición del dataset (en RL se trata de rollouts de simulación) ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control motor de un robot cuadrúpedo microduck mediante política neuronal a 50 Hz.
- Ejecución de una secuencia episódica de agarre desde el suelo (`ground_pick`) de 18,25 s de duración.
- Retorno autónomo a una postura estable de pie al finalizar el episodio.
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones de control.
- Integración con el daemon de microduck mediante manifiesto de política (esquema 2) y carga con `robotctl policy load`.
- Normalización de observaciones integrada en el modelo ONNX (no requiere preprocesado externo de normalización).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento, por no ser un modelo de lenguaje.

## Casos de uso

- Demostración de agarre desde el suelo en microduck: cargar la política en el slot `ground_pick` y fijar `ground_pick_period` en 26,071429 s para que el robot ejecute la secuencia completa de recogida y vuelta a la postura de pie.
- Investigación en aprendizaje por refuerzo aplicado a robótica: usar esta política como referencia o baseline para comparar con otras políticas comunitarias del mismo slot o de slots distintos.
- Docencia y divulgación: ilustrar cómo una política entrenada en simulación (Mjlab) se exporta a ONNX y se despliega en un robot real mediante un manifiesto estandarizado.
- Pruebas de integración del daemon microduck: validar el flujo `robotctl configure` → `allow_community = true` → `robotctl policy load` con una política de terceros.
- Experimentación con políticas episódicas y señales de fase: estudiar el efecto del periodo de fase en el comportamiento del robot y documentar los fallos descritos (periodo 0, negativo o demasiado grande).
- Benchmarking de robustez en hardware real: evaluar la repetibilidad del agarre y la vuelta a postura estable en distintas superficies y condiciones de iluminación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y la naturaleza de política ONNX, se espera un modelo muy pequeño, ejecutable en CPU.
- GPU recomendadas: no disponibles; probablemente innecesarias para la inferencia, dado que el robot ejecuta la política a 50 Hz y el cómputo es ligero.
- Compatibilidad con GPU de consumo: no disponible, aunque es plausible que no requiera GPU.
- Opciones de despliegue: ONNX Runtime sobre el propio robot microduck, a través del daemon y el comando `robotctl policy load`; no se documentan otros backends (vLLM, llama.cpp, Ollama, TGI) porque no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la política está diseñada para ejecutarse a 50 Hz (periodo de 20 ms por tick).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| youttiao/microduck-expressive-tremendous-70-hd1910 | Política RL para microduck (ONNX) | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas) |
| Otras políticas comunitarias de microduck | Políticas RL para microduck | no disponible | no aplica | no disponible | variable | Hugging Face (según autor) |
| Políticas oficiales de microduck (Pollen Robotics) | Políticas RL para microduck | no disponible | no aplica | no disponible | según repositorio oficial | Repositorio oficial / Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la comparación se limita a la categoría funcional (políticas RL para microduck).

## Limitaciones y advertencias

- El parámetro `ground_pick_period` debe fijarse exactamente en 26,071429 s; valores de 0, negativos o muy superiores provocan fallos documentados (movimiento que no se ejecuta, bloqueo en postura de alcance, caída o cojera).
- El periodo del manifiesto no es leído por el daemon; la configuración debe establecerse manualmente en el robot.
- Política episódica de alcance muy acotado: solo ejecuta la tarea `ground_pick` y no es un modelo de propósito general.
- Requiere habilitar `allow_community = true` en la configuración del robot, lo que implica confiar en políticas de terceros.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de utilizarla en producción.
- No hay información sobre sesgos, robustez fuera de distribución ni comportamiento ante perturbaciones no vistas en entrenamiento.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto), pero sí existe riesgo de comportamiento errático si las observaciones o la fase no coinciden con las condiciones de entrenamiento.
- Sin descargas ni valoraciones: no hay evidencia pública de validación por parte de la comunidad.
- Fecha de creación indicada como 2026-12-08, posterior a la fecha actual de referencia; conviene verificar la integridad y procedencia del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/youttiao/microduck-expressive-tremendous-70-hd1910
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`); no se ha proporcionado URL directa.
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon; no se ha proporcionado URL directa.

# open-gigaai/GigaBrain-WBC-0.5

## Resumen

GigaBrain-WBC-0.5 es una política de control de cuerpo completo (whole-body control, WBC) para robots humanoides, desarrollada por el equipo open-gigaai (vinculado a la Universidad de Tsinghua y a investigadores del ecosistema GigaAI, según la autoría del paper). Se presenta como un "behavior world model" que unifica en una sola política tres comportamientos habitualmente tratados por separado: seguimiento de movimiento (motion tracking), recuperación de caídas y interacción con terreno irregular. El modelo está entrenado mediante aprendizaje por refuerzo y se distribuye en formato ONNX para su despliegue en el robot Unitree G1, con un checkpoint adicional para el robot Maker L01.

La relevancia del modelo reside en su planteamiento de política única: en lugar de encadenar controladores especializados con lógicas de conmutación frágiles, GigaBrain-WBC-0.5 aprende un comportamiento que cubre el ciclo completo de locomoción, incluida la recuperación tras una caída, lo que simplifica la integración en producción y reduce los fallos por transiciones entre modos. El repositorio ocupa 1,3 GB e incluye el checkpoint de entrenamiento (para fine-tuning) y los pares encoder/decoder exportados a ONNX.

No se dispone de información sobre el número de parámetros, la longitud de contexto (concepto no aplicable a una política de control) ni los idiomas soportados, ya que no se trata de un modelo de lenguaje sino de una política robótica. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control entrenada por refuerzo (RL), exportada como par encoder/decoder ONNX; modelo de comportamiento ("behavior world model") para control de cuerpo completo |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplicable: política de control robótico) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplicable) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder/decoder exportados) y checkpoint `.pt` de PyTorch para fine-tuning |

## Arquitectura y entrenamiento

La model card describe GigaBrain-WBC-0.5 como un "behavior world model" para seguimiento robusto de cuerpo completo con interacción con el entorno. La política se distribuye como un par encoder/decoder en ONNX: el encoder procesa la referencia de movimiento y las observaciones, y el decoder produce las acciones de control. Además del par principal, el paquete incluye un checkpoint de entrenamiento en PyTorch (`checkpoint.pt`) acompañado de un `model_config.yaml` que define la configuración de observaciones, lo que permite fine-tuning sobre el propio checkpoint.

El entrenamiento se realiza mediante aprendizaje por refuerzo, con un dataset de terreno publicado aparte (`GigaBrain-WBC-0.5-TerrainData`). La innovación declarada es la cobertura de tres regímenes con una sola política: seguimiento de movimiento, recuperación de caídas y locomoción sobre terreno irregular. Para el robot Maker L01 se incluye además una política AMP (Adversarial Motion Priors) para los estados base de marcha (`amp_terrain.onnx`), junto con el encoder de referencia GIGA-WBC y el decoder de acciones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables en este dominio).

## Capacidades

- Seguimiento de movimiento de cuerpo completo (whole-body motion tracking) sobre el humanoide Unitree G1.
- Recuperación de caídas integrada en la misma política, sin conmutación explícita a un controlador de recuperación separado.
- Locomoción e interacción sobre terreno irregular (terrain interaction).
- Política AMP adicional para los estados base de marcha en el robot Maker L01.
- Exportación a ONNX para inferencia en el bucle de control del robot.
- Checkpoint de PyTorch para fine-tuning con configuración de observaciones incluida.
- No soporta tool calling, function calling, agentes de razonamiento ni capacidades multilingües: es una política de control motor, no un modelo de lenguaje.

## Casos de uso

- Despliegue de locomoción en el Unitree G1: cargar el par `policy_encoder.onnx`/`policy_decoder.onnx` en el controlador de despliegue del repositorio para ejecutar seguimiento de movimiento en el robot real.
- Recuperación autónoma tras caídas: al integrar la recuperación en la misma política, el robot puede levantarse sin lógica de conmutación externa, reduciendo el tiempo de inactividad en entornos no estructurados.
- Navegación en terreno irregular: el modelo está entrenado con datos de terreno (`GigaBrain-WBC-0.5-TerrainData`), lo que lo hace adecuado para superficies no planas en tareas de inspección o logística.
- Investigación en aprendizaje por refuerzo para robótica: el checkpoint `.pt` y el `model_config.yaml` permiten reproducir el entrenamiento y hacer fine-tuning sobre nuevas morfologías o tareas.
- Evaluación en simulación: el runner de evaluación del repositorio de código permite validar la política en simulación antes de transferirla al hardware.
- Prototipado con el robot Maker L01: la política AMP y el par encoder/decoder específicos permiten arrancar un pipeline de locomoción base en esta plataforma.
- Benchmarking de control de cuerpo completo: el dataset de terreno publicado facilita comparar políticas WBC bajo condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,3 GB e incluye checkpoint de entrenamiento y exportaciones ONNX; el tamaño exacto de los modelos ONNX no se detalla.
- GPU recomendadas: no disponible. Al ser una política de control con inferencia en el bucle del robot, es habitual el despliegue en CPU o en GPUs integradas del propio robot, pero la información proporcionada no lo confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo), a través del runner de evaluación y el controlador de despliegue del repositorio `open-gigaai/giga-brain-wbc`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de control de cuerpo completo para humanoides con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo está entrenado y validado para plataformas concretas (Unitree G1 y Maker L01); su transferencia a otras morfologías requiere fine-tuning y no está garantizada.
- No se dispone de datos sobre sesgos, tasas de alucinación (concepto no aplicable) ni robustez fuera de las condiciones del dataset de entrenamiento.
- La recuperación de caídas y la locomoción en terreno irregular dependen de la calidad y cobertura del dataset de terreno; no se detalla su composición.
- El despliegue en robot real exige el controlador del repositorio de código y una configuración de observaciones coherente con `model_config.yaml`; un desajuste puede degradar el comportamiento.
- La licencia Apache-2.0 permite uso comercial, pero no se especifican garantías ni soporte por parte de los autores.
- No se documentan requisitos de seguridad para operación cerca de personas; en un humanoide, los fallos de control conllevan riesgo físico y requieren pruebas exhaustivas en simulación y entornos controlados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-gigaai/GigaBrain-WBC-0.5
- Paper (arXiv): https://arxiv.org/abs/2608.18234
- Página del proyecto: https://shepherd1226.github.io/gigabrain-wbc-0.5/
- Código y documentación: https://github.com/open-gigaai/giga-brain-wbc
- Dataset de terreno: https://huggingface.co/datasets/open-gigaai/GigaBrain-WBC-0.5-TerrainData

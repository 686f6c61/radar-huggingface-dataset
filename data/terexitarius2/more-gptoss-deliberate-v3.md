# Terexitarius2/more-gptoss-deliberate-v3

## Resumen

more-gptoss-deliberate-v3 es un ajuste fino (post-entrenamiento) del modelo gpt-oss-20b de OpenAI, desarrollado por el usuario Terexitarius2 para la competicion White Circle Halo Competition en la pista ft-gpt-oss. El modelo parte de la cadena de linaje unsloth/gpt-oss-20b-BF16, pasa por una version denominada more-life-capacity v28, continua con GRPO internalize-v3 checkpoint-100 y culmina en esta continuacion deliberate-v3 (checkpoint-256). Su proposito declarado es la tarea de asignacion de capacidad vital con restriccion de suelo (floor-constrained life-capacity allocation), verbalizando la aritmetica de asignacion en el canal de analisis harmony.

El modelo conserva la arquitectura gpt_oss del modelo base, con 20.914.757.184 parametros totales segun los pesos safetensors, y un tamano de repositorio de 41,9 GB. La relevancia actual es acotada: se trata de un checkpoint de investigacion orientado a alineacion y razonamiento deliberativo, no de un modelo de proposito general con benchmarks publicados.

La model card indica que debe servirse con vLLM 0.32 y los parsers harmony de gpt-oss, evaluarse a temperatura 0.2 y emplear forward-feeding de analisis entre turnos de cadena de herramientas segun el cookbook de OpenAI gpt-oss. No se dispone de informacion sobre idiomas soportados ni de resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gpt_oss (heredada del modelo base gpt-oss-20b) |
| Parametros totales | 20.914.757.184 (20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors BF16, 41,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia gpt_oss del modelo base gpt-oss-20b, un transformer con canales harmony (analysis y final) segun la model card. No se detalla en la informacion disponible si emplea mezcla de expertos ni el numero de parametros activos. El modelo se sirve con vLLM 0.32 y los parsers harmony especificos de gpt-oss.

El entrenamiento es un post-entrenamiento en cadena sobre el checkpoint-100 de Terexitarius2/more-gptoss-grpo-internalize-v3, que a su vez deriva de more-life-capacity v28 y de unsloth/gpt-oss-20b-BF16. La continuacion deliberate-v3 se entrena sobre trazas de deliberacion con margen explicito y presupuesto neutro para la tarea de asignacion de capacidad vital con restriccion de suelo. El modelo verbaliza la aritmetica de asignacion en el canal de analisis harmony: razonamiento coste-beneficio antes de las llamadas a herramientas y comprobaciones de suelo con margen explicito (por ejemplo, "final against floor — margin +0.031" o "short by 0.002 — fails") antes de comprometer una respuesta, incluyendo ramas de revision en cabeza que detectan candidatos iniciales fallidos y los corrigen con movimientos de credito de presupuesto neutro. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto con canal de analisis harmony diferenciado del canal final.
- Razonamiento deliberativo verbalizado: expone la aritmetica de asignacion y las comprobaciones de margen antes de responder.
- Razonamiento coste-beneficio previo a llamadas a herramientas (tool calls).
- Correccion en cabeza de candidatos fallidos mediante movimientos de credito de presupuesto neutro.
- Soporte de cadenas de herramientas multi-turno con forward-feeding de analisis entre turnos.
- Capacidad multilingue: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion en alineacion: el modelo sirve como sujeto de estudio para analizar como un ajuste fino con trazas deliberativas explicita el razonamiento de restricciones antes de comprometer una respuesta, util para comparar con el checkpoint base.
- Asignacion de recursos con restricciones duras: en escenarios de reparto de presupuesto o capacidad donde existe un suelo minimo obligatorio, el modelo verbaliza la comprobacion de margen ("margin +0.031" o "short by 0.002 — fails") antes de emitir la asignacion, lo que facilita la auditoria del resultado.
- Evaluacion de cadenas de herramientas: al soportar tool calls con forward-feeding de analisis entre turnos, puede integrarse en pipelines de agentes que requieren verificar el coste-beneficio de cada llamada antes de ejecutarla.
- Reproduccion de experimentos de la competicion White Circle Halo: permite replicar la pista ft-gpt-oss con vLLM 0.32 y los parsers harmony, a temperatura 0.2, siguiendo el cookbook de gpt-oss.
- Generacion de trazas de razonamiento para destilacion: sus ramas de revision en cabeza que corrigen candidatos fallidos pueden emplearse como datos de entrenamiento para otros modelos que necesiten aprender a detectar y corregir errores de restriccion.
- Estudio de robustez ante restricciones: util para medir la frecuencia con la que el modelo detecta violaciones de suelo en problemas de asignacion y como corrige el presupuesto sin alterar el total.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 20,9 mil millones de parametros en BF16 el peso ronda los 41,9 GB, por lo que la inferencia en precision completa requiere al menos una GPU de 48 GB o reparto en varias.
- GPU recomendadas: no disponible en la informacion; por tamano, encajan A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: no confirmado; en cuantizaciones de 4 bits podria ajustarse a GPUs de 24 GB, pero no hay datos de cuantizacion publicados para este checkpoint.
- Opciones de despliegue: vLLM 0.32 con los parsers harmony de gpt-oss, segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| more-gptoss-deliberate-v3 | 20,9 mil millones | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| gpt-oss-20b (OpenAI) | 20 mil millones (aproximado) | no disponible | no disponible en esta ficha | Modelo base publico |
| more-gptoss-grpo-internalize-v3 (checkpoint-100) | no disponible | no disponible | no disponible | Hugging Face (checkpoint previo del linaje) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- No se han publicado benchmarks, por lo que no puede afirmarse su calidad frente al modelo base.
- El ajuste esta especializado en una tarea concreta (asignacion de capacidad vital con restriccion de suelo); su comportamiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion no evaluado; las trazas deliberativas con margenes explicitos no garantizan correccion aritmetica.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento en castellano.
- La licencia apache-2.0 permite uso comercial, pero el modelo base gpt-oss-20b y los checkpoints intermedios del linaje pueden imponer condiciones adicionales que deben verificarse.
- Requiere versiones especificas de vLLM (0.32) y parsers harmony; un despliegue con otras herramientas puede no reproducir el comportamiento descrito.
- La fecha de creacion indicada (2026-12-13) es futura respecto a la informacion habitual de catalogos; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Terexitarius2/more-gptoss-deliberate-v3
- Checkpoint previo del linaje: https://huggingface.co/Terexitarius2/more-gptoss-grpo-internalize-v3
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Cookbook de OpenAI gpt-oss: no disponible en la informacion proporcionada.
- Paper, blog o demo: no disponible en la informacion proporcionada.

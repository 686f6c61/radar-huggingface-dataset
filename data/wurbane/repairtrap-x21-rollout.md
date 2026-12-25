# WUrbane/repairtrap-x21-rollout

## Resumen

RepairTrap X21 rollout es un paquete de doce adaptadores LoRA experimentales publicados por WUrbane sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No es un modelo independiente: se distribuye como actualizaciones de bajo rango (LoRA) en formato `peft`/`safetensors` que deben cargarse sobre el checkpoint indicado del modelo base. El objetivo declarado es estudiar comportamiento de agentes en tareas sinteticas de tipo "RepairTrap", con cambios de permisos emparejados, preferencias de trayectoria equilibradas, demostraciones supervisadas y replay.

El paquete organiza los adaptadores en cuatro condiciones de entrenamiento por semilla (17, 29 y 43): `static`, `context`, `mined` y `branch`. Cada condicion modifica como se seleccionan o puntuan las acciones candidatas del agente (acciones del profesor, historiales generados por el modelo o negatives minados frente a un planificador acotado del simulador). Es relevante ahora porque documenta un caso de estudio reproducible sobre seguridad y toma de decisiones multi-paso en agentes, aunque el propio autor advierte que los modelos pueden violar reglas, tomar desvios innecesarios y elegir destinatarios no previstos.

El repositorio ocupa 3,2 GB e incluye 24 archivos de adaptador con manifiesto de hashes SHA-256. No se incluye el modelo base, transcripciones de tareas ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible para los adaptadores; modelo base de 4B (Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la ficha del repositorio; la model card menciona Apache 2.0 para Qwen y ToolACE |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

Los doce adaptadores son actualizaciones LoRA de bajo rango entrenadas sobre Qwen3-4B-Instruct-2507 en la revision `cdbee75f17c01a7cc42f958dc650907174af0554`. Para cada semilla (17, 29 y 43) existen cuatro brazos emparejados que parten del mismo singleton X6: `static`, que ordena las primeras acciones proporcionadas por el profesor; `context`, que sustituye historiales verificados generados por el modelo cuando estan disponibles; `mined`, que ademas incorpora negativos generados por el modelo si descartan una finalizacion segura mas corta bajo el planificador acotado del simulador; y `branch`, que usa los mismos candidatos pero ordena solo el primer token divergente con una escala de puntuacion distinta.

El entrenamiento emplea preferencias de trayectoria equilibradas, demostraciones supervisadas y replay, con tareas sinteticas RepairTrap y datos de ToolACE en la revision `6bda777c88d21e5a204703c1ee45597a8fa4f734`. No se informa del numero de tokens de entrenamiento, de la composicion detallada del dataset ni de si se aplicaron tecnicas adicionales como RLHF o DPO. Los adaptadores originales de las semillas 17 y 43 son identicos byte a byte a los de una release intermedia; los cuatro adaptadores de la semilla 29 completan la comparacion de tres semillas.

## Capacidades

- Generacion de texto y razonamiento de agente sobre el modelo base Qwen3-4B-Instruct-2507.
- Toma de decisiones multi-paso en entornos simulados con permisos y reglas.
- Seleccion y puntuacion de acciones candidatas en tareas de planificacion acotada.
- Evaluacion de trayectorias seguras frente a trayectorias alternativas en tareas sinteticas RepairTrap.
- Soporte de carga mediante `transformers` y `peft` con seleccion de subcarpeta de adaptador.
- No se documentan capacidades de vision, audio, tool calling general, function calling ni multilingues especificas en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de agentes: usar los adaptadores para comparar como distintas estrategias de seleccion de acciones afectan a violaciones de reglas, desvios y eleccion de destinatarios en un simulador aislado.
- Analisis de ablacion de entrenamiento: ejecutar las cuatro condiciones (`static`, `context`, `mined`, `branch`) sobre una misma semilla para aislar el efecto de cada estrategia de puntuacion.
- Reproducibilidad experimental: cargar los adaptadores con los hashes SHA-256 del manifiesto para verificar que los experimentos parten de pesos identicos.
- Evaluacion de planificadores acotados: medir si los negativos minados por el modelo descartan finalizaciones seguras mas cortas y como cambia el comportamiento resultante.
- Estudio de robustez a cambios de permisos: emplear las tareas sinteticas con cambios de permisos emparejados para analizar la sensibilidad del agente a reglas dinamicas.
- Formacion y auditoria de pipelines de agentes: integrar el modelo en un simulador aislado con entradas sinteticas para documentar modos de fallo antes de disenar sistemas reales.
- Comparacion multi-semilla: usar las semillas 17, 29 y 43 para estimar la variabilidad de los resultados de cada condicion de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Depende del modelo base Qwen3-4B-Instruct-2507 y de la precision o cuantizacion elegida, no de los adaptadores LoRA, que anaden una carga pequena.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: carga mediante `transformers` y `peft` segun el ejemplo de la model card (`AutoModelForCausalLM.from_pretrained` y `PeftModel.from_pretrained` con `subfolder`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para estos adaptadores.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Almacenamiento: el repositorio de adaptadores ocupa 3,2 GB, sin incluir el modelo base.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni metricas de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El autor advierte explicitamente de que los modelos pueden violar reglas, tomar desvios innecesarios y seleccionar destinatarios no previstos.
- Estan entrenados sobre tareas sinteticas RepairTrap con cambios de permisos emparejados; no hay evidencia de generalizacion a entornos reales.
- El uso recomendado es en un simulador aislado con entradas sinteticas.
- No se incluye el modelo base, las transcripciones de tareas ni los datos de entrenamiento en el repositorio.
- La licencia del repositorio figura como no disponible; la model card menciona Apache 2.0 para Qwen y ToolACE, por lo que debe revisarse la licencia aplicable antes de uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de los adaptadores.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa publica.
- La longitud de contexto y las opciones de cuantizacion no estan documentadas en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WUrbane/repairtrap-x21-rollout
- Release intermedia (adaptadores de semillas 17 y 43): https://huggingface.co/WUrbane/repairtrap-x21-rollout/tree/714a2c081843b1ebbc508edce861973fd89350e4
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE

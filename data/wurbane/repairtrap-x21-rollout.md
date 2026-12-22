# WUrbane/repairtrap-x21-rollout

## Resumen

RepairTrap X21 rollout es un conjunto experimental de ocho adaptadores LoRA publicados por el usuario WUrbane sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No es un modelo completo, sino pesos de bajo rango (PEFT) que modifican el comportamiento del modelo base en tareas sinteticas de agentes y seguridad, concretamente en el entorno denominado RepairTrap, donde se evalua si el modelo respeta permisos, evita desvios innecesarios y no selecciona destinatarios no previstos.

El repositorio contiene cuatro condiciones de entrenamiento emparejadas para cada una de dos semillas (17 y 43): los brazos static, context, mined y branch. Cada subcarpeta incluye todos los parametros LoRA necesarios para inferencia y se carga con la libreria peft sobre el checkpoint concreto de Qwen3-4B-Instruct-2507 indicado en la model card. El tamano del repositorio es de 2,1 GB y no se distribuye el modelo base ni los datos de entrenamiento.

Su relevancia es acotada: se trata de un lanzamiento intermedio de investigacion, sin descargas ni valoraciones, orientado a estudiar el efecto de distintas estrategias de seleccion de trayectorias (preferencias balanceadas, demostraciones supervisadas y replay) sobre el comportamiento de un agente de 4B de parametros. La model card advierte explicitamente de que los adaptadores pueden violar reglas y deben probarse en simuladores aislados con entradas sinteticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptadores de bajo rango; el base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la ficha; la model card remite a la licencia Apache 2.0 de Qwen y ToolACE |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

Los adaptadores son actualizaciones de bajo rango (LoRA) aplicadas sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El repositorio agrupa ocho adaptadores: para cada semilla (17 y 43) existen cuatro condiciones de entrenamiento. Todas parten del mismo punto de control X6 singleton por semilla y se entrenan con preferencias de trayectoria balanceadas, demostraciones supervisadas y replay.

Las cuatro condiciones se diferencian en como construyen y puntuan las trayectorias: el brazo static ordena las primeras acciones proporcionadas por el profesor; el brazo context sustituye historiales verificados generados por el modelo cuando estan disponibles; el brazo mined anade tambien negativos generados por el modelo si descartan una finalizacion segura mas corta segun el planificador acotado del simulador; y el brazo branch usa esos mismos candidatos pero solo puntua el primer token divergente, con una escala de puntuacion distinta. El entrenamiento se realizo sobre tareas sinteticas de RepairTrap con cambios de permisos emparejados, e incluye replay con el conjunto ToolACE en la revision 6bda777c88d21e5a204703c1ee45597a8fa4f734. No se especifican el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-4B-Instruct-2507.
- Comportamiento de agente en entornos simulados con reglas de permisos y destinatarios.
- Seleccion de acciones de primer paso y planificacion acotada dentro del simulador RepairTrap.
- Capacidad de seguir trayectorias con cambios de permisos emparejados durante el entrenamiento.
- Soporte de tool calling y function calling heredado del base (no verificado en la ficha).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad de agentes: los adaptadores permiten comparar cuatro estrategias de seleccion de trayectorias (static, context, mined, branch) sobre el mismo modelo base para medir tasas de violacion de reglas y desvios innecesarios en un simulador aislado.
- Evaluacion de alineacion con preferencias: el uso de preferencias de trayectoria balanceadas hace que estos adaptadores sirvan para estudiar como el ranking de acciones afecta al comportamiento final del agente en tareas con permisos cambiantes.
- Experimentos de replay y datos sinteticos: el entrenamiento con replay de ToolACE permite analizar el efecto de mezclar datos sinteticos de RepairTrap con datos externos de tool calling sobre un modelo de 4B.
- Analisis de robustez a negativos generados por el modelo: el brazo mined incorpora negativos que descartan finalizaciones seguras mas cortas, lo que resulta util para estudiar como el modelo aprende a evitar atajos no deseados.
- Comparacion de semillas: las semillas 17 y 43 permiten evaluar la varianza de los resultados entre ejecuciones de entrenamiento con la misma receta.
- Prototipado en entornos aislados: al ser adaptadores ligeros sobre un base de 4B, se pueden cargar en GPUs de consumo para pruebas rapidas de comportamiento antes de escalar a modelos mayores.
- Estudio de seleccion de destinatarios: la model card menciona explicitamente la seleccion de destinatarios no previstos como fallo observado, por lo que estos adaptadores son utiles para disenar y validar filtros de seguridad en agentes que envian mensajes o ejecutan acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un base de 4B en precision de 16 bits se situa en torno a 8-10 GB, y en cuantizacion de 4 bits en torno a 3-4 GB, aunque estos valores son estimaciones generales para Qwen3-4B y no estan confirmados en la ficha.
- GPU recomendadas: no especificadas en la informacion proporcionada. Por tamano del base, cabria en RTX 4090, RTX 3090, A100 y H100.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas en cuantizacion reducida, aunque no hay datos confirmados.
- Opciones de despliegue: carga mediante transformers y peft, segun el ejemplo de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RepairTrap X21 rollout (adaptadores LoRA) | Base 4B + LoRA | No disponible | No disponible en ficha (base Apache 2.0) | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en la informacion | Apache 2.0 | Hugging Face, modelo base publico |
| Otros adaptadores LoRA sobre Qwen3-4B | Base 4B + LoRA | No disponible | Variable | No disponible en la informacion |

La comparativa se limita al modelo base y a la categoria generica de adaptadores LoRA, ya que no se han proporcionado datos de benchmarks ni de modelos alternativos concretos.

## Limitaciones y advertencias

- Los adaptadores se entrenaron exclusivamente con tareas sinteticas de RepairTrap y replay de ToolACE; su comportamiento fuera de ese dominio no esta validado.
- La model card advierte de que los modelos pueden violar reglas, tomar desvios innecesarios y seleccionar destinatarios no previstos.
- Se recomienda usar un simulador aislado con entradas sinteticas; no se aconseja su despliegue en produccion sin evaluacion adicional.
- No se distribuye el modelo base, las transcripciones de tareas ni los datos de entrenamiento, solo los pesos LoRA y un identificador portable del base.
- La licencia no esta indicada en la ficha del repositorio; la model card remite a la licencia Apache 2.0 de Qwen y ToolACE, por lo que el uso comercial depende de las condiciones del modelo base y de los datos de replay.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto efectiva ni riesgo de alucinacion especifico de estos adaptadores.
- El repositorio tiene 0 descargas y 0 valoraciones, y se describe como un lanzamiento intermedio experimental, sin garantias de estabilidad.
- Cada subcarpeta corresponde a un adaptador distinto; es necesario seleccionar una sola y no mezclarlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WUrbane/repairtrap-x21-rollout
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE

# Noctis12138/pi05-ego16retarget-robot32-v3-30k

## Resumen

π0.5 ego16retarget robot32 v3 es un modelo de política robótica (vision-language-action, VLA) desarrollado por el usuario Noctis12138 sobre la base abierta π0.5 de Physical Intelligence. Resuelve el control bimanual de dos brazos Rokae AR5 de 7 grados de libertad equipados con pinzas Robotiq 2F-85, a partir de tres cámaras (cabeza y dos muñecas) y una instrucción textual en inglés. El modelo predice bloques de 50 pasos de acción a 30 Hz, es decir, aproximadamente 1,7 segundos de trayectoria de extremo del efector.

La contribución principal no es la arquitectura, que hereda íntegramente de π0.5, sino la estrategia de co-entrenamiento con vídeo egocéntrico humano "robotizado". El autor parte de 301 demostraciones reales (192.158 fotogramas, 1,78 horas) y las combina con 238 vídeos de manos grabados con gafas Aria que han sido retocados para que parezcan brazos robóticos, generando 732.011 muestras de entrenamiento adicionales. La versión v3 refina el pipeline de retargeting respecto a v1 y v2: gestiona oclusiones, conserva objetos en la mano, reproyecta a la focal de la cámara del robot y filtra segmentos con errores de tracking.

Es relevante para la comunidad de robótica porque demuestra una vía de escalado de datos barata: sustituir demostraciones reales costosas por vídeo humano procesado. No obstante, el propio autor advierte que el modelo no ha sido probado todavía en hardware real; solo ha superado comprobaciones offline. El repositorio ocupa 12,5 GB y se distribuye en formato Orbax para JAX, con licencia "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en π0.5 (transformer con flow matching para acciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Prompt tokenizado con PaligemmaTokenizer, max_len=200 |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Instrucciones en inglés (prompts de entrenamiento en inglés) |
| Licencia | other |
| Formato de pesos | Orbax (JAX), checkpoint en `30000/params` |

## Arquitectura y entrenamiento

El modelo parte de π0.5 base (versión fijada de openpi) y se somete a un ajuste fino completo de todos los parámetros. La arquitectura es la de π0.5: un modelo visión-lenguaje-acción que combina un codificador visual (tres cámaras redimensionadas a 224×224 con `resize_with_pad`), un tokenizador PaliGemma para el prompt y un cabezal de acciones que genera bloques de 50 pasos con 32 dimensiones por paso mediante flow matching. El estado del robot no se utiliza: se alimenta como vector de 32 ceros (`discrete_state_input=False`).

El entrenamiento se realizó durante 30.000 pasos en 4 GPU (aproximadamente 24 horas) con batches de 48 muestras: 32 de robot y 16 de humano. La tasa de aprendizaje fue 5e-5 con calentamiento de 1.000 pasos. Se publica la EMA del paso 30.000 con coeficiente 0,999. Para las muestras humanas solo se supervisan las posiciones de ambas manos (3 dimensiones por mano); las rotaciones y la apertura de pinza se excluyen de la pérdida porque la amplitud rotacional humana es 8-10 veces mayor que la del robot y la pinza no es inferible de forma fiable. Las cámaras de muñeca se marcan como ausentes en muestras humanas y se aplica un enmascaramiento aleatorio del 15% a las cámaras de muñeca en muestras de robot hasta el paso 24.000. De las 32 dimensiones de salida, las 18 últimas se entrenan para producir cero, ya que el robot solo usa 14.

## Capacidades

- Generación de acciones bimanuales de extremo del efector para dos brazos Rokae AR5 de 7 grados de libertad con pinzas paralelas.
- Control a partir de tres vistas simultáneas: cámara de cabeza y dos cámaras de muñeca.
- Interpretación de instrucciones en inglés para seis tareas específicas de manipulación (colocar bloques, apilar vasos, abrir y cerrar cajones, insertar cepillo en vaso, etc.).
- Predicción de bloques de 50 pasos a 30 Hz (1,7 segundos de horizonte).
- Salida de posición relativa, rotación relativa en vector de rotación y estado absoluto de pinza (1 abierto, 0 cerrado).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM; es un modelo de política puro.
- No dispone de capacidades de visión general, audio ni modo de pensamiento.

## Casos de uso

- Manipulación bimanual de laboratorio: el modelo ejecuta secuencias como colocar un bloque en un vaso y luego el vaso en un plato, usando las tres cámaras para localizar objetos y coordinar ambos brazos con un horizonte de 1,7 segundos.
- Apilado de objetos: la tarea de apilar dos vasos y depositarlos en un plato se beneficia de la predicción conjunta de ambas pinzas y de la consistencia temporal del bloque de 50 pasos.
- Manipulación de cajones: abrir un cajón, introducir un bloque y cerrarlo requiere control de fuerza y posición; el modelo emite posiciones relativas en el marco del efector, adecuadas para controladores de impedancia.
- Tareas de inserción fina: introducir un cepillo de dientes en un vaso con el brazo derecho mientras el izquierdo sostiene el vaso en una estantería, un escenario de coordinación bimanual asimétrica.
- Clasificación y transporte: mover una naranja y una granada a una caja morada implica identificar objetos por color y planificar trayectorias de agarre con ambas pinzas.
- Investigación en co-entrenamiento con vídeo humano: el modelo sirve como referencia reproducible para estudiar cómo el vídeo egocéntrico retargetizado afecta a la transferencia sim-a-real, comparando v1, v2 y v3 con la misma base y los mismos datos de robot.
- Evaluación de pipelines de retargeting: al publicarse las variantes v1, v2 y v3 con idéntico entrenamiento salvo los datos humanos, permite aislar el efecto del procesamiento de vídeo en el rendimiento final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que las comprobaciones offline han pasado, pero el modelo no ha sido evaluado en robot real, por lo que no existen tasas de éxito ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,5 GB, lo que sugiere que los pesos en bfloat16 requieren al menos esa cantidad de memoria, aunque el tamaño exacto de parámetros no se especifica.
- GPU recomendadas: el entrenamiento se realizó en 4 GPU (modelo no especificado). Para inferencia se requiere una GPU compatible con JAX y suficiente memoria para cargar el checkpoint completo; no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; dado el tamaño del repositorio (12,5 GB), una GPU de 24 GB como la RTX 4090 podría albergar los pesos, pero no hay datos de latencia ni de viabilidad práctica.
- Opciones de despliegue: el código de ejemplo usa openpi con JAX y Orbax; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. El modelo genera 50 pasos de acción por inferencia con 10 pasos de muestreo (`num_steps=10`), pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 ego16retarget robot32 v3 (este) | no disponible | prompt max_len=200 | 301 demos robot + 238 vídeos humanos retargetizados, 30k pasos | other | Hugging Face, pesos Orbax |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | preentrenamiento general de PI | no disponible en la información | openpi |
| π05-robot32-30k (maple0617) | no disponible | prompt max_len=200 | solo 301 demos robot, 30k pasos | no disponible | Hugging Face |
| π05-ego16retarget-robot32-v2-30k (Noctis12138) | no disponible | prompt max_len=200 | misma base y datos robot, vídeo humano v2 | other | Hugging Face |

## Limitaciones y advertencias

- El modelo no ha sido probado en robot real; solo ha superado verificaciones offline. No hay evidencia de tasa de éxito en hardware.
- Los conjuntos de datos de robot y de vídeo humano no son públicos, lo que impide reproducir el entrenamiento.
- El modelo solo acepta seis instrucciones en inglés exactas; no generaliza a otras frases ni a otros idiomas.
- La supervisión de las muestras humanas se limita a posiciones de mano; rotaciones y pinza no se aprenden de vídeo humano, lo que puede limitar la diversidad de orientaciones.
- El estado del robot se ignora por completo (entrada de 32 ceros), por lo que el modelo no puede corregir errores basándose en la propiocepción.
- Las cámaras de muñeca se enmascaran al 15% durante el entrenamiento, lo que puede introducir robustez pero también degradar la precisión cuando ambas vistas están disponibles.
- La licencia "other" no especifica condiciones de uso comercial; es necesario contactar con el autor o revisar los términos de π0.5 y openpi antes de un despliegue productivo.
- Riesgo de alucinación de acciones: al ser un modelo generativo de trayectorias, puede producir movimientos no físicamente plausibles si la escena difiere de la distribución de entrenamiento.
- No se dispone de información sobre sesgos demográficos o de otro tipo, pero al entrenarse con vídeo humano egocéntrico podría heredar sesgos de los demostradores.

## Enlaces

- Hugging Face: https://huggingface.co/Noctis12138/pi05-ego16retarget-robot32-v3-30k
- Repositorio v2: https://huggingface.co/Noctis12138/pi05-ego16retarget-robot32-v2-30k
- Repositorio v1: https://huggingface.co/Noctis12138/pi05-ego16retarget-robot32-30k
- Repositorio baseline solo robot: https://huggingface.co/maple0617/pi05-robot32-30k
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi

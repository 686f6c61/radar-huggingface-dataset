# yudai0209/so101_shuron_cyl_even_canon_groot17

## Resumen

`yudai0209/so101_shuron_cyl_even_canon_groot17` es una política de robótica entrenada con LeRobot sobre la arquitectura GR00T N1.7 de NVIDIA, un modelo fundacional de tipo vision-language-action (VLA) para manipulación robótica generalizada. El autor, yudai0209, la ha publicado en el Hub con 3.144.016.000 parámetros de pesos completos y un tamaño de repositorio de 12,6 GB, con pesos en formato safetensors.

La política está especializada en una única tarea de manipulación: recoger un objeto verde y depositarlo en un compartimento marcado, sobre un robot `so_follower` con dos cámaras (muñeca y cenital). Se ha entrenado con el dataset `yudai0209/so101_shuron_cyl_even_canon`, compuesto por 108 episodios y 47.875 fotogramas a 30 FPS, durante 20.000 pasos con un tamaño de lote de 32.

Es relevante como ejemplo reproducible de fine-tuning de un modelo fundacional VLA abierto con LeRobot 0.7.2 sobre hardware de bajo coste, y como referencia de los requisitos de formato de observaciones y acciones (6 dimensiones de estado y 6 de acción) que exige el pipeline de GR00T.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7: backbone Cosmos-Reason2/Qwen3-VL + transformer de acciones con flow matching |
| Parametros totales | 3.144.016.000 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionado por instruccion textual de tarea) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política emplea la arquitectura GR00T N1.7 de NVIDIA, que combina un backbone vision-language de tipo Cosmos-Reason2/Qwen3-VL con un transformer de acciones entrenado con flow matching. El modelo predice acciones continuas condicionadas por visión (dos cámaras de 3x480x640), lenguaje (la instrucción de tarea) y propriocepción (estado de 6 dimensiones del robot). El resultado es un vector de acción de 6 dimensiones, coherente con un brazo `so_follower`.

El fine-tuning se realizó con LeRobot 0.7.2 sobre el dataset `yudai0209/so101_shuron_cyl_even_canon`: 108 episodios, 47.875 fotogramas a 30 FPS, para la tarea "Pick up the green object and put it in the marked compartment." La configuración de entrenamiento fue de 20.000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 42. No se documenta en la ficha información sobre datos de preentrenamiento del backbone, métodos de alineación adicionales ni innovaciones técnicas específicas del fine-tuning.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un robot `so_follower` a partir de observaciones multimodales.
- Condicionamiento por lenguaje: acepta una instrucción de tarea textual como entrada.
- Percepción visual con dos cámaras: procesa sendas imágenes RGB de 640x480 (vista de muñeca y vista cenital).
- Fusión de propriocepción: integra el vector `observation.state` de 6 dimensiones.
- Política de imitación entrenada para una tarea concreta: recoger un objeto verde y colocarlo en un compartimento marcado.
- Ejecución vía `lerobot-rollout` con el comando documentado en la model card.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión generalista fuera del control robótico, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política ejecuta la tarea de recogida y depósito de objetos verdes en un compartimento, adecuada para validar el pipeline completo de LeRobot en un banco de pruebas.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar configuraciones de fine-tuning de GR00T N1.7 sobre datasets pequeños (108 episodios).
- Transferencia a robots de bajo coste: el robot `so_follower` y cámaras estándar de 640x480 hacen que la política sea un caso de referencia para setups econmicos.
- Benchmark de despliegue VLA en local: permite medir tiempos de inferencia, estabilidad de la política y compatibilidad de versiones de LeRobot 0.7.2 en hardware de consumo.
- Generación de datos sintéticos de evaluación: ejecutar la política bajo condiciones controladas para estudiar fallos y sensibilidad a posiciones de objetos o iluminación.
- Formación de desarrolladores en robótica: el flujo `lerobot-rollout` y `lerobot-train` documentado permite enseñar el ciclo completo de grabación, entrenamiento y despliegue de una política VLA.
- Base para ampliación de datos: el modelo puede servir como inicialización para nuevos fine-tunings en tareas de manipulación similares con el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 3.144.016.000 parámetros, la inferencia en fp16 requeriría aproximadamente 6,3 GB solo para pesos, pero no se confirma el formato en que se ejecuta.
- GPU recomendadas: no disponible; el comando de entrenamiento documentado usa `--policy.device=cuda`.
- Cabeza en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: `lerobot-rollout` y `lerobot-train` con LeRobot 0.7.2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yudai0209/so101_shuron_cyl_even_canon_groot17` | 3.144.016.000 | no disponible | no disponible | no disponible | Hugging Face Hub |
| GR00T N1.7 (NVIDIA, base) | no disponible | no disponible | no disponible | no disponible en la información proporcionada | GitHub NVIDIA/Isaac-GR00T |
| Otras políticas LeRobot `groot` | no disponible | no disponible | no disponible | no disponible | Hugging Face Hub |

No se dispone de datos comparativos de rendimiento entre esta política y alternativas de la misma categoría.

## Limitaciones y advertencias

- La política está entrenada para una única tarea y un único robot (`so_follower`); no se documenta generalización a otros objetos, robots o instrucciones.
- No hay resultados de evaluación en robot real publicados, por lo que no se conoce su tasa de éxito.
- La licencia no está declarada en la ficha; no debe asumirse uso comercial permitido sin contactar con el autor o consultar el repositorio original.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no aplica como tal al ser una política de acciones, pero se desconoce su comportamiento en condiciones fuera de la distribución del dataset de entrenamiento (nuevas posiciones, distractores, cambios de iluminación).
- No se documentan idiomas ni contexto; la instrucción textual de tarea debe coincidir con la usada en entrenamiento.
- Los nombres de cámara, puertos e índices deben ajustarse a la máquina; un desajuste de claves de observación provocaría fallos en tiempo de ejecución.
- La versión de LeRobot documentada es 0.7.2; el uso con versiones distintas puede requerir adaptaciones.
- La licencia del modelo base GR00T N1.7 no se detalla en la información disponible; conviene revisar las condiciones del repositorio de NVIDIA antes de redistribuir o desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yudai0209/so101_shuron_cyl_even_canon_groot17
- Dataset de entrenamiento: https://huggingface.co/datasets/yudai0209/so101_shuron_cyl_even_canon
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=yudai0209/so101_shuron_cyl_even_canon
- Repositorio NVIDIA Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Guía de LeRobot para GR00T: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot

# SieloRobotics/pi05_ee_machine_tending_II_hil_02_03_04

## Resumen

`SieloRobotics/pi05_ee_machine_tending_II_hil_02_03_04` es una política de imitación robótica (Vision-Language-Action) publicada por SieloRobotics en Hugging Face, obtenida mediante ajuste fino de `lerobot/pi05_base`, la implementación en LeRobot del modelo π₀.₅ de Physical Intelligence. El modelo no genera texto ni código: consume observaciones multimodales (tres cámaras de 480×640 y un vector de estado de 10 dimensiones) y emite directamente una acción de 10 dimensiones para el robot `rebot_b601_follower`.

Su propósito concreto es la tarea de *machine tending* de una impresora 3D: abrir y cerrar la puerta, cargar y descargar una pieza triangular de plástico y un soporte metálico en sus bandejas correspondientes. La relevancia de esta ficha radica en que documenta un caso real de ajuste fino con datos de *human-in-the-loop* (HIL) —533 episodios y 933 787 fotogramas a 30 FPS— sobre una arquitectura VLA de propósito general, lo que permite evaluar el coste de adaptar un modelo fundacional de robótica a una celda de trabajo específica.

El repositorio ocupa 252,1 GB, lo que refleja el almacenamiento de checkpoints completos del pipeline de entrenamiento más que un único conjunto de pesos. El recuento de parámetros y el tamaño real de los pesos no están verificados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (π₀.₅ / Pi05), implementación LeRobot adaptada de OpenPI |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; las instrucciones de tarea se aportan en inglés) |
| Licencia | gemma |
| Formato de pesos | safetensors (librería `lerobot`) |
| Modelo base | `lerobot/pi05_base` |
| Tipo de robot | `rebot_b601_follower` |
| Cámaras | `top_left`, `top_right`, `wrist` |
| Entrada de estado | `observation.state`, shape `(10,)` |
| Salida de acción | `action`, shape `(10,)` |
| Versión de LeRobot | 0.7.2 |
| Tamaño del repositorio | 252,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura π₀.₅ de Physical Intelligence, un modelo Vision-Language-Action diseñado para generalización en entornos abiertos: parte de π₀ y se orienta a generalizar a situaciones y entornos no vistos durante el entrenamiento. La implementación utilizada aquí es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. La información disponible no detalla el backbone de visión, el codificador de lenguaje ni el cabezal de acciones, por lo que esos componentes se consideran no disponibles.

El ajuste fino se realizó sobre el conjunto de datos `SieloRobotics/rebot_machine_tending_II_ee_hil_02_03_04`, con 533 episodios, 933 787 fotogramas a 30 FPS y dos variantes de instrucción de tarea (orden de carga de la pieza de plástico y del soporte metálico). La configuración de entrenamiento documentada es: 9272 pasos, batch size 64, optimizador AdamW, learning rate 5e-05, semilla 1000. No se especifica el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; en un pipeline de imitación supervisada como LeRobot estos datos no se reportan habitualmente.

## Capacidades

- Política de imitación visuomotora: mapea tres vistas de cámara más el estado propioceptivo del robot a una acción continua de 10 dimensiones.
- Ejecución de tareas largas con secuencia de subtareas: abrir puerta, cargar pieza, cerrar puerta, abrir puerta, descargar pieza en bandeja, repetir con la segunda pieza.
- Condicionamiento por instrucción en lenguaje natural: la tarea se pasa como cadena de texto en `--task`, lo que permite seleccionar entre las dos variantes de orden de carga.
- Operación en bucle cerrado a 30 FPS con realimentación visual de tres cámaras (dos cenitales y una en la muñeca).
- Control de un robot concreto: `rebot_b601_follower`, con espacio de acción de 10 dimensiones.
- No dispone de generación de texto, razonamiento simbólico, tool calling, capacidades de agente ni soporte multilingüe en el sentido habitual de un LLM.

## Casos de uso

- **Automatización de una celda de impresión 3D**: el modelo ejecuta el ciclo completo de carga y descarga de piezas descrito en las instrucciones de tarea, con la puerta de la impresora abriéndose y cerrándose alrededor de cada operación. Es adecuado porque fue entrenado exactamente sobre esa secuencia con 533 episodios de demostración.
- **Prototipado de *machine tending* con datos HIL**: sirve como referencia para equipos que quieran reproducir un flujo de recogida de datos *human-in-the-loop* y ajuste fino sobre `lerobot/pi05_base` para otras celdas de trabajo.
- **Clasificación y depósito de piezas en contenedores**: la política distingue entre la pieza triangular de plástico (bandeja marcada en negro) y el soporte metálico (bandeja marcada en rojo), lo que la hace útil en tareas de *sorting* con contenedores codificados por color.
- **Investigación en políticas VLA de código abierto**: el repositorio permite estudiar cómo se comporta un ajuste fino de π₀.₅ sobre un dominio estrecho y comparar la generalización con el modelo base.
- **Integración en pipelines de LeRobot**: se despliega con `lerobot-rollout` y `--strategy.type=base`, lo que facilita su incorporación a un banco de pruebas existente con el robot `rebot_b601_follower`.
- **Evaluación de robustez de instrucciones**: al soportar dos formulaciones de tarea distintas, permite medir la sensibilidad de la política al orden de las subtareas y a la redacción de la instrucción.
- **Generación de datos sintéticos de entrenamiento**: ejecutando la política de forma indefinida (sin `--duration`) se pueden grabar nuevas trayectorias para ampliar el dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La sección de evaluación de la model card está vacía y no se reportan tasas de éxito en robot real, número de ensayos ni métricas de simulación.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. El tamaño del repositorio (252,1 GB) incluye checkpoints de entrenamiento y no permite inferir el tamaño de los pesos de inferencia.
- **GPU recomendadas**: no disponible. El ejemplo de entrenamiento de la documentación usa `--policy.device=cuda`, sin especificar modelo de GPU.
- **Viabilidad en GPU de consumo**: no disponible; no se puede confirmar ni descartar sin conocer el tamaño real de los pesos.
- **Opciones de despliegue**: `lerobot-rollout` (inferencia) y `lerobot-train` (reentrenamiento), ambos del paquete `lerobot` 0.7.2. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- **Latencia y throughput**: no disponible. La ejecución se realiza a 30 FPS, que es la tasa de captura de los datos de entrenamiento, pero no se documenta el tiempo de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SieloRobotics/pi05_ee_machine_tending_II_hil_02_03_04` | VLA ajustada para `rebot_b601_follower` | no disponible | no disponible | gemma | Hugging Face, 0 descargas, 0 likes |
| `lerobot/pi05_base` | VLA base π₀.₅ | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base declarado) |
| π₀ (Pi0) de Physical Intelligence | VLA predecesora | no disponible | no disponible | no disponible | Blog y repositorio OpenPI citados |
| Otros modelos LeRobot de la misma familia | Políticas de imitación ajustadas | no disponible | no disponible | variable | Hub de Hugging Face |

La comparación cuantitativa no es posible con los datos suministrados: no se dispone de parámetros, contexto ni métricas de rendimiento de ninguno de los modelos de la tabla.

## Limitaciones y advertencias

- **Dominio muy estrecho**: la política está ajustada a una única celda, un único robot (`rebot_b601_follower`) y dos instrucciones de tarea concretas. Fuera de ese entorno no hay garantía de comportamiento.
- **Dependencia de la configuración de cámaras**: los nombres de cámara (`top_left`, `top_right`, `wrist`) y la resolución 480×640 deben coincidir exactamente con los usados en entrenamiento; un cambio de montaje o de índice invalida la política.
- **Riesgo de alucinación motora**: como toda política de imitación, puede generar trayectorias plausibles pero incorrectas ante objetos, posiciones o iluminación no vistas; no existe mecanismo de verificación interna en la información disponible.
- **Licencia `gemma`**: impone las condiciones de uso de la familia Gemma, que deben revisarse antes de cualquier despliegue comercial. No se detallan en la información disponible los términos concretos aplicables a este ajuste fino.
- **Sin métricas de éxito publicadas**: no hay evidencia cuantitativa de fiabilidad en robot real, lo que impide estimar la tasa de fallos en producción.
- **Repositorio de gran tamaño**: 252,1 GB dificultan la descarga y el almacenamiento en entornos de desarrollo convencionales.
- **Recuento de parámetros sin verificar**: no debe inferirse el tamaño de los pesos ni los requisitos de VRAM a partir de los metadatos del Hub.
- **Idioma**: no se declaran idiomas soportados; las instrucciones de tarea del dataset están en inglés y no hay evidencia de funcionamiento con instrucciones en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SieloRobotics/pi05_ee_machine_tending_II_hil_02_03_04
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SieloRobotics/rebot_machine_tending_II_ee_hil_02_03_04
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SieloRobotics/rebot_machine_tending_II_ee_hil_02_03_04
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de π₀.₅ en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

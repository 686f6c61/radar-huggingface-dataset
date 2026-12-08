# padiredd/fm-yellowthrow-clean-right38-5382

## Resumen

fm-yellowthrow-clean-right38-5382 es una política de control robótico (no un modelo de lenguaje) publicada por el usuario padiredd en Hugging Face. Se trata de un checkpoint de diffusion policy entrenado con la librería LeRobot para una tarea muy concreta: el brazo izquierdo de un robot ROBOTIS FFW SG2 recoge un bloque de espuma amarillo y lo lanza por debajo del hombro a un cuenco azul inclinado situado en la mesa, mientras el brazo derecho permanece desactivado.

El modelo emplea una receta de rectified-flow matching sobre la red del diffusion policy estándar de LeRobot (un U-Net condicional 1-D para las acciones y un ResNet-18 por cámara para las observaciones). Tiene 274.233.800 parámetros y un tamaño de repositorio de 5,5 GB, lo que corresponde a los pesos en safetensors junto con los pre/post-procesadores. La observación combina 14 dimensiones de estado (articulaciones del brazo izquierdo, pinza, cabeza, elevación y odometría de la base) y dos cámaras (cabeza y muñeca izquierda) reescaladas a 240 x 240; la acción son 8 dimensiones de posiciones articulares absolutas a 15 Hz.

Su relevancia es acotada pero ilustrativa: documenta un pipeline completo de entrenamiento en simulación (Isaac Sim 5.1) con domain randomization visual, 5.382 episodios exitosos y 1.498.830 fotogramas, y sirve como referencia reproducible para quien quiera replicar políticas de manipulación con LeRobot y el plugin `lerobot_policy_fastdp`. No es un modelo generalista ni tiene capacidades de lenguaje, visión semántica o razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion policy con rectified-flow matching: ResNet-18 por cámara + U-Net condicional 1-D (red del diffusion policy de LeRobot) |
| Parámetros totales | 274.233.800 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (n_obs_steps 1, horizonte 64, n_action_steps 32) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica: modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 5,5 GB con pesos y pre/post-procesadores) |

## Arquitectura y entrenamiento

La arquitectura sigue el diffusion policy de LeRobot: cada cámara pasa por un ResNet-18 que extrae características visuales, y un U-Net condicional 1-D genera las acciones. La innovación respecto al diffusion policy clásico es el uso de rectified-flow matching: se define x_t = (1 - t) a + t eps, donde a es la acción y eps el ruido, y la U-Net predice eps - a. En inferencia se integra con Euler desde t = 1 hasta t = 0 con `num_flow_steps` pasos (10 por defecto, 4 en el ejemplo de la model card). La observación usa n_obs_steps 1, un horizonte de 64 y 32 pasos de acción.

El entrenamiento se hizo exclusivamente con demostraciones simuladas: 5.382 episodios exitosos (bloque en el cuenco y comprobación de seguridad superada), 1.498.830 fotogramas a 15 fps, en Isaac Sim 5.1 con domain randomization visual. La receta fue de 100.000 pasos, batch 32, Adam con lr 0.0001 (betas 0.95/0.999, weight decay 1e-06), schedule coseno con 500 pasos de warm-up, aumento de imagen activado y semilla 1000, sobre una RTX A5000. Una diferencia destacable frente a los conjuntos 715/5.974 es el "clean start": se limpia el historial del renderizador antes del fotograma 0 para evitar fantasmas de render y fotogramas granulosos. El conjunto cubre 38 posiciones de cuenco en el lado derecho de la mesa, hasta 146 cm desde el borde izquierdo, con jitter de ±4 cm y cualquier yaw, y un único estilo de lanzamiento con muñeca rígida cuyos swings varían suavemente entre posiciones.

## Capacidades

- Control robótico de manipulación: recogida de un bloque de espuma amarillo y lanzamiento por debajo del hombro a un cuenco inclinado.
- Política de imitación condicionada por observaciones multimodales (estado articular + dos cámaras).
- Generación de acciones continuas de 8 dimensiones (7 articulaciones del brazo izquierdo + pinza) a 15 Hz.
- Generalización limitada a 38 posiciones de cuenco en el lado derecho de la mesa, con tolerancia de ±4 cm y cualquier orientación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión semántica, audio ni generación de texto.

## Casos de uso

- Investigación en imitation learning: servir como checkpoint de referencia para comparar recetas de rectified-flow frente al diffusion policy estándar en una tarea de lanzamiento reproducible.
- Replicación de pipelines LeRobot: el repo documenta el plugin `lerobot_policy_fastdp`, la configuración y el código de carga, lo que permite reproducir el entrenamiento y la inferencia en entornos propios.
- Benchmark de sim-to-real: al estar entrenado solo en simulación con domain randomization, es útil para estudiar la brecha de transferencia a un robot físico FFW SG2 antes de desplegar.
- Estudio de robustez posicional: las 38 posiciones de cuenco con jitter permiten evaluar la sensibilidad de la política a variaciones de objetivo dentro de una región acotada.
- Generación de datos sintéticos de manipulación: los episodios y el modelo pueden emplearse para aumentar conjuntos de demostraciones en tareas de lanzamiento.
- Docencia y divulgación: ejemplo compacto (274 M de parámetros) de cómo se entrena y se sirve una política de difusión con LeRobot, útil en cursos de robótica o aprendizaje por imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo no ha sido evaluado todavía, ni en simulación ni en el robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 274 M de parámetros y pesos en safetensors, la carga en FP32 ronda 1,1 GB, cifra orientativa no confirmada por el autor.
- GPU recomendadas: el entrenamiento se realizó en una RTX A5000; para inferencia basta con una GPU consumer con suficiente VRAM para el ResNet-18 y el U-Net.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot con el plugin `lerobot_policy_fastdp` (registra las políticas `dpflow` y `dpcm`), instalado con `pip install --no-deps -e lerobot_policy_fastdp` en el entorno lerobot-cyclo.
- Latencia y throughput: no disponibles; dependen de `num_flow_steps` (10 por defecto, 4 en el ejemplo) y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fm-yellowthrow-clean-right38-5382 | 274.233.800 | horizonte 64, n_action_steps 32 | Lanzamiento de bloque con brazo izquierdo FFW SG2 | no disponible | Hugging Face, 0 descargas |
| padiredd/fm-yellowthrow-5974 | no disponible | no disponible | Misma tarea, receta similar, sin clean start | no disponible | Hugging Face |
| Política de diffusion estándar de LeRobot | depende del checkpoint | configurable | Manipulación genérica | según checkpoint | Hugging Face / repositorio LeRobot |

La comparación cuantitativa con alternativas no está disponible: no hay benchmarks publicados ni métricas de éxito para este checkpoint ni para los modelos de la misma familia citados en la model card.

## Limitaciones y advertencias

- No evaluado: el autor indica que no se ha evaluado ni en simulación ni en el robot real, por lo que no hay evidencia de tasa de éxito.
- Entrenado solo en simulación: la transferencia al robot físico no está validada y puede degradarse por diferencias de dinámica, iluminación o calibración.
- Alcance muy restringido: una única tarea, un único estilo de lanzamiento y 38 posiciones de cuenco en el lado derecho de la mesa; fuera de esa región no hay garantía de comportamiento.
- Dependencia de software: requiere el fork lerobot-cyclo y el plugin `lerobot_policy_fastdp`; sin ellos la carga falla.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de sobreajuste a la distribución simulada: el domain randomization visual mitiga parte del problema, pero no se documentan pruebas de robustez.
- Sin soporte de lenguaje ni razonamiento: no es adecuado para tareas de NLP, agentes conversacionales o visión semántica.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni reportes independientes de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/padiredd/fm-yellowthrow-clean-right38-5382
- Dataset de entrenamiento: https://huggingface.co/datasets/padiredd/Yellow_block_throw_left_arm_only_clean_right38_5382
- Modelo de referencia con receta similar: https://huggingface.co/padiredd/fm-yellowthrow-5974
- LeRobot (librería): no disponible en la información proporcionada
- Plugin `lerobot_policy_fastdp`: no disponible en la información proporcionada (se instala desde el fork lerobot-cyclo)

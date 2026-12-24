# van-i/so100-imitation-learning-stand

## Resumen

`van-i/so100-imitation-learning-stand` es un repositorio de Hugging Face asociado a un proyecto educativo de robótica: un banco de pruebas de aprendizaje por imitación construido con brazos SO-100, la librería LeRobot de Hugging Face y la interfaz web LeLab. No es un modelo de lenguaje ni una red neuronal con parámetros publicados, sino un paquete que documenta un experimento reproducible de control robótico basado en políticas entrenadas sobre datos de demostraciones grabadas con teleoperación.

El proyecto tiene como objetivo que estudiantes de una clase de robótica comprendan el bucle completo de aprendizaje por imitación sobre hardware real: calibrar, teleoperar, grabar episodios, entrenar una política y ejecutar un despliegue (*rollout*). El modelo almacenado en el repositorio corresponde a una política entrenada para la tarea «pick r2d2 and put to box», que consiste en levantar una pequeña figura de R2-D2 y colocarla dentro de una caja.

Su relevancia radica en su valor didáctico y de referencia práctica: muestra los datos, las herramientas y el hardware necesarios para montar un entorno completo con dos brazos SO-100, tres cámaras USB y una GPU RTX 3090. El tamaño del repositorio es de 0,0 GB según los metadatos, por lo que no se publican pesos con volumen apreciable ni métricas numéricas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; la model card menciona políticas de tipo ACT, Diffusion Policy, SmolVLA y GR00T en los tags |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; el repositorio utiliza la librería LeRobot |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura concreta de la política entrenada. Los tags incluyen referencias a ACT (Action Chunking with Transformers, arXiv:2304.13705), Diffusion Policy (arXiv:2303.04137) y SmolVLA (arXiv:2506.01844), lo que sugiere que el flujo de trabajo soporta o emplea alguna de estas familias de políticas para aprendizaje por imitación. No se detalla el número de capas, dimensiones de embedding ni el cómputo de entrenamiento.

El entrenamiento se realizaría sobre los dos datasets referenciados: `van-i/r2d2_to_box_bg_20261003_210444` y `van-i/r2d2_to_box_2_20261003_131039`. La model card describe un bucle clásico de imitación: teleoperación con el brazo líder SO-100 para grabar episodios de unos 8 a 10 segundos a 30 fps, y posterior entrenamiento de la política sobre las imágenes de tres cámaras (dos cenitales y una en la muñeca) y las posiciones articulares del brazo. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Control robótico por imitación para una tarea específica (*pick r2d2 and put to box*) sobre brazos SO-100.
- Grabación y reproducción de episodios mediante teleoperación con brazo líder y seguidor.
- Entrenamiento y evaluación de políticas locales con LeRobot (versión 0.6.0) y la interfaz LeLab.
- Flujo de trabajo completo gestionado desde el navegador: calibrar, controlar, grabar, entrenar y ejecutar.
- Uso educativo en aula para introducir conceptos de inteligencia física y aprendizaje por demostración.
- Soporte indirecto de distintas familias de políticas (ACT, Diffusion Policy, SmolVLA, GR00T) según los tags declarados.
- No se documentan capacidades de generación de texto, visión general, tool calling, agentes ni procesamiento multilingüe.

## Casos de uso

- Práctica de aula en robótica: los estudiantes recorren el bucle completo de imitación guiados por LeLab, con botones para cada fase, y observan el entrenamiento y el despliegue de la política sobre hardware real.
- Demostración de aprendizaje por imitación a escala reducida: grabar episodios cortos (8-10 s a 30 fps), entrenar una política y comparar el comportamiento antes y después del entrenamiento con métricas de pérdida y rollouts.
- Formación en teleoperación de brazos robóticos: el par líder/seguidor SO-100 permite practicar coordinación y calibración de motores servo antes de pasar a políticas autónomas.
- Reproducción de laboratorio de investigación: los datasets publicados permiten reentrenar políticas sobre la misma tarea para comparar configuraciones de hardware, cámaras o hiperparámetros.
- Desarrollo de material didáctico abierto: el repositorio y los datasets bajo licencia Apache 2.0 sirven como base para cursos y talleres de inteligencia física reproducibles.
- Integración con flujos de LeRobot para prototipado rápido: usar LeLab como front-end y LeRobot como back-end para iterar sobre tareas nuevas sin escribir código desde cero.
- Validación de configuraciones de sensores: comparar el efecto de añadir una cámara de muñeca (32×32 mm) frente a solo cámaras cenitales en el éxito de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible por la ausencia de especificaciones de la política; el proyecto usa una GPU NVIDIA RTX 3090 con 24 GB de VRAM según la model card.
- GPU recomendadas: RTX 3090 (equipo descrito en el proyecto); no se indican otras.
- ¿Cabe en GPU de consumo? El proyecto se ha ejecutado en una RTX 3090, que es una GPU de gama alta de consumo/prosumer; no se confirma que funcione en GPUs con menos VRAM.
- Equipo descrito: estación de trabajo HP Z440 con RTX 3090 ejecutando Proxmox con un contenedor LXC.
- Opciones de despliegue: LeRobot 0.6.0 como librería principal y LeLab como interfaz web; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Hardware robótico: dos brazos SO-100 (líder y seguidor) con seis servos cada uno, tres cámaras USB a 640×480 y 30 fps (dos cenitales y una en la muñeca).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Naturaleza | Hardware | Licencia | Datos publicados | Disponibilidad |
|---|---|---|---|---|---|
| so100-imitation-learning-stand (este) | Repositorio educativo de política de imitación | SO-100 + RTX 3090 | Apache 2.0 | Dos datasets de episodios | Hugging Face Hub (0 descargas) |
| ACT (arXiv:2304.13705) | Política de action chunking con transformers | No especificado en el repositorio | No disponible | Referenciado por tag | Artículo académico |
| Diffusion Policy (arXiv:2303.04137) | Política basada en modelos de difusión | No especificado en el repositorio | No disponible | Referenciado por tag | Artículo académico |
| SmolVLA (arXiv:2506.01844) | Política visión-lenguaje-acción | No especificado en el repositorio | No disponible | Referenciado por tag | Artículo académico |

Los modelos comparados son las familias de políticas que la model card cita como referencia; no son modelos equivalentes en propósito (son artículos de investigación, no bancos de pruebas educativos). La comparativa cuantitativa detallada no está disponible.

## Limitaciones y advertencias

- La model card no describe la arquitectura ni el número de parámetros de la política entrenada; no es posible evaluar su complejidad ni su rendimiento numérico.
- No se publican benchmarks ni métricas de éxito de la tarea.
- El repositorio tiene 0 GB de tamaño según los metadatos, por lo que pueden no estar incluidos los pesos entrenados o estar referenciados de forma externa.
- Los metadatos muestran 0 descargas, lo que indica un uso muy limitado; la validación por terceros es escasa.
- El proyecto está orientado a una tarea concreta («pick r2d2 and put to box») y a un entorno físico específico; no es un modelo generalizable sin reentrenamiento.
- La única búsqueda web devolvió resultados sobre una empresa francesa de alquiler de furgonetas (van-it.fr) sin relación con el modelo; no hay fuentes externas verificables adicionales.
- En producción, la latencia y la fiabilidad dependerán del hardware robótico, la calibración de los servos y la calidad de las grabaciones; estos factores no están cuantificados.
- La licencia Apache 2.0 permite uso comercial del material, pero no se especifica si los datasets asociados tienen la misma licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/van-i/so100-imitation-learning-stand
- Dataset 1: https://huggingface.co/datasets/van-i/r2d2_to_box_bg_20261003_210444
- Dataset 2: https://huggingface.co/datasets/van-i/r2d2_to_box_2_20261003_131039
- LeRobot (librería): https://github.com/huggingface/lerobot
- LeLab (interfaz web): https://github.com/huggingface/leLab
- Guía SO-100 de LeRobot: https://huggingface.co/docs/lerobot/main/en/so100
- Repositorio SO-ARM100 (The Robot Studio): https://github.com/TheRobotStudio/SO-ARM100
- Montaje de cámara superior: https://github.com/TheRobotStudio/SO-ARM100/blob/main/Optional/Overhead_Cam_Mount_Webcam/README.md
- ACT (arXiv:2304.13705): https://arxiv.org/abs/2304.13705
- Diffusion Policy (arXiv:2303.04137): https://arxiv.org/abs/2303.04137
- SmolVLA (arXiv:2506.01844): https://arxiv.org/abs/2506.01844

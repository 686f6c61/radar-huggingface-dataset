# Yi-29/ASAP-checkpoints

## Resumen

ASAP-checkpoints es un repositorio de pesos preentrenados y entrenados asociados al proyecto ASAP (Arbitrary-Step Safe Planning with MeanFlow and Control Barrier Functions), publicado por el usuario Yi-29 en Hugging Face. No es un modelo de lenguaje, sino un conjunto de checkpoints para planificacion segura en robotica y conduccion autonoma, que combina modelos generativos de tipo diffusion/MeanFlow con funciones de barrera de control (Control Barrier Functions, CBF) para imponer restricciones de seguridad durante la generacion de trayectorias.

El repositorio agrupa checkpoints para cinco entornos o benchmarks: Maze2D (`large/` y `umaze/`), manipulacion Kuka (`kuka/`), locomocion Hopper (`hopper/`), Adroit Relocate (`adroit/`) y cabezas de trayectoria para NAVSIM (`navsim/`). El tamano total del repositorio es de 1,6 GB y el acceso requiere aceptar las condiciones del repositorio (aprobacion automatica).

Su relevancia radica en que propone un enfoque de planificacion segura con pasos arbitrarios: en lugar de generar trayectorias paso a paso con un numero fijo de pasos de difusion, MeanFlow permite saltos arbitrarios en el proceso generativo, y las CBF garantizan que las trayectorias generadas respeten restricciones de seguridad. Es material de interes para investigacion en robotica, aprendizaje por refuerzo offline y conduccion autonoma, no para despliegue como modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos generativos tipo diffusion / MeanFlow con funciones de barrera de control (CBF); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints nativos del proyecto ASAP (formato concreto no disponible); verificacion mediante `SHA256SUMS.txt` |
| Tamano del repositorio | 1,6 GB |
| Pipeline declarado | robotics |
| Benchmarks cubiertos | Maze2D (`large`, `umaze`), Kuka, Hopper, Adroit Relocate, NAVSIM |

## Arquitectura y entrenamiento

El proyecto ASAP combina dos componentes tecnicos: por un lado, un modelo generativo basado en MeanFlow, una variante de los modelos de diffusion que permite generar muestras en un numero arbitrario de pasos en lugar de requerir una discretizacion fija del proceso inverso; por otro, funciones de barrera de control (CBF) que actuan como restricciones de seguridad sobre las trayectorias generadas, de modo que la planificacion resultante evita regiones inseguras del espacio de estados.

Los checkpoints incluidos cubren tareas de control y planificacion en entornos simulados de referencia: Maze2D (navegacion en laberintos), Kuka (manipulacion), Hopper (locomocion), Adroit Relocate (manipulacion diestra) y NAVSIM (planificacion de trayectorias para conduccion autonoma). No se dispone de informacion sobre el numero de tokens o episodios de entrenamiento, la composicion de los datasets, ni sobre el uso de tecnicas de ajuste como RLHF o DPO, que en cualquier caso no aplican a este tipo de modelos.

## Capacidades

- Generacion de trayectorias y planes de accion en entornos de control continuo (Maze2D, Hopper, Adroit, Kuka).
- Planificacion segura con restricciones explicitas mediante funciones de barrera de control.
- Generacion con pasos arbitrarios gracias a MeanFlow, lo que permite intercambiar calidad y coste computacional en el proceso de muestreo.
- Prediccion de cabezas de trayectoria para conduccion autonoma en el benchmark NAVSIM.
- No dispone de capacidades de generacion de texto, razonamiento linguistico, codigo, matematicas, vision general ni tool calling.
- No dispone de soporte multilingue ni de modo de razonamiento explicito.

## Casos de uso

- Investigacion en planificacion segura: uso de los checkpoints como linea base reproducible para comparar metodos de diffusion con restricciones CBF en tareas de control.
- Navegacion en laberintos (Maze2D): evaluacion de politicas de planificacion que deben alcanzar un objetivo evitando obstaculos, con los checkpoints `large/` y `umaze/`.
- Manipulacion robotica (Kuka, Adroit Relocate): entrenamiento y evaluacion de controladores que generan trayectorias de brazo robustas frente a restricciones de seguridad.
- Locomocion (Hopper): estudio de politicas de control continuo con garantias de seguridad en sistemas dinamicos.
- Conduccion autonoma (NAVSIM): integracion de las cabezas de trayectoria en pipelines de evaluacion de planificadores de movimiento.
- Reproduccion de experimentos: el repositorio incluye `SHA256SUMS.txt` y comandos de descarga selectiva por benchmark, lo que facilita la replicacion de resultados del proyecto ASAP.
- Desarrollo de metodos propios: los checkpoints pueden servir como inicializacion o referencia para investigar variantes de MeanFlow o de CBF en nuevos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas ni comparaciones numericas con otros metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1,6 GB, por lo que los checkpoints individuales son ligeros, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: no disponible. Al tratarse de modelos de robotica de pequeno tamano, es previsible que puedan ejecutarse en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: el proyecto de referencia es el repositorio GitHub `yiyuevik/ASAP`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe esperarse generacion de texto, codigo ni capacidades conversacionales.
- La licencia no esta especificada en la informacion disponible; antes de cualquier uso comercial o redistribucion es necesario consultar el repositorio GitHub del proyecto y los terminos del repositorio de Hugging Face.
- El acceso requiere aceptar las condiciones del repositorio (aprobacion automatica), lo que implica un paso adicional en pipelines automatizados.
- Los checkpoints estan ligados a entornos y benchmarks concretos (Maze2D, Kuka, Hopper, Adroit, NAVSIM); su transferencia a otros dominios no esta documentada.
- No se dispone de informacion sobre sesgos, tasas de fallo, ni sobre el comportamiento fuera de distribucion.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica del contenido.
- Las fechas de creacion y actualizacion del repositorio son posteriores a la fecha actual, lo que sugiere que los metadatos pueden no ser fiables; conviene verificar la integridad de los ficheros con `SHA256SUMS.txt`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yi-29/ASAP-checkpoints
- Repositorio GitHub del proyecto: https://github.com/yiyuevik/ASAP

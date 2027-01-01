# zhuojianli/fr3_sim2real

## Resumen

`zhuojianli/fr3_sim2real` no es un modelo de aprendizaje automatico en sentido estricto: es un paquete de simulacion y datos para un brazo robotico FR3 (Franka Research 3) destinado a investigacion en transferencia entre simuladores (sim2sim) y hacia el robot real (sim2real). Lo publica el usuario `zhuojianli` en Hugging Face bajo el pipeline `robotics` y el repositorio ocupa 0,1 GB, con codigo, activos de escena, calibracion de camaras, rejillas de disposicion (layouts) y ejemplos de ejecucion.

El problema que aborda es la falta de equivalencia entre motores de simulacion fisica: la misma mesa, los mismos cubos y platos se reproducen en tres motores distintos (ManiSkill con SAPIEN, MuJoCo 3.9 e Isaac Lab con PhysX + RTX), con un total de 1.077 disposiciones de escena repartidas en un panel de entrenamiento (`train`, 53 layouts) y dos paneles de evaluacion (`eval` y `eval-v2`, 512 layouts cada uno). Esto permite comparar politicas de manipulacion bajo protocolos de control identicos.

La relevancia actual radica en que no requiere ni robot fisico ni pesos de politica preentrenados: el usuario descarga el repositorio y ejecuta un experto basado en guiones que realiza una tarea de agarre y colocacion, lo que facilita la reproducibilidad de experimentos de sim2real. El modelo robotico combina la carcasa visual de un FR3 con la cinematica, colision e inercias de un manipulador Panda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de simulacion robotica sin red neuronal; entornos FR3 en ManiSkill/SAPIEN, MuJoCo 3.9 e Isaac Lab/PhysX+RTX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (`zh`) e ingles (`en`) en la documentacion; el codigo usa Python 3.11/3.12 |
| Licencia | no disponible |
| Formato de pesos | no aplica (activos de simulacion: mallas, texturas, JSON de layouts y capturas PNG/MP4) |

## Arquitectura y entrenamiento

El repositorio orquesta tres backends de simulacion con una interfaz comun. ManiSkill (SAPIEN) y MuJoCo 3.9 comparten entorno Python 3.11; Isaac Lab requiere un entorno aislado con Python 3.12 e Isaac Sim 6.0.1.0 sobre GPU NVIDIA con RTX. El brazo utiliza la carcasa visual del FR3 junto con el modelo cinematico, de colision e inercial del Panda, de ahi la diferencia de 105 mm en el sesgo del TCP (punto de contacto) en MuJoCo frente a 103,4 mm en los otros dos motores.

No hay entrenamiento de red neuronal implicado. Las politicas se integran externamente: el entorno expone observaciones de imagen RGB frontal (`uint8[480, 640, 3]`) y estado del TCP (posicion, angulos de Euler y apertura total de los dedos), y acepta acciones de 7 dimensiones `[dx, dy, dz, droll, dpitch, dyaw, gripper]` en incrementos acotados a +-0,1 (metros y radianes) con un maximo de 120 pasos de control. La camara frontal D435i y la apariencia se fijan mediante un JSON de calibracion; los fondos se sintetizan con mascaras de segmentacion, lo que implica que mover la camara obliga a recalibrar y regenerar fondos.

## Capacidades

- Simulacion de una tarea de agarre y colocacion en mesa con cubos y platos, con variantes de objeto vertical y apoyado de lado, en zona cercana y lejana.
- Ejecucion de la misma disposicion de escena en tres motores fisicos distintos (ManiSkill, MuJoCo, Isaac Lab) para comparacion sim2sim.
- Experto programatico basado en guiones que lee la verdad de la escena y resuelve la tarea sin politica aprendida.
- Reproduccion de secuencias de acciones abiertas en formato `.npy` de forma `[T, 7]`, con limite de 1 a 120 pasos.
- Entorno listo para politicas propias (por ejemplo adaptadores de `compactvla.sim.sim2sim.adapters`), con bucle de reinicio y paso.
- Registro de metricas por paso en `report.json`: posiciones de reset, acciones, estados, recompensa, exito nativo y banderas de terminacion.
- Captura de imagenes por paso de control (`frame_000.png` y siguientes) y grabaciones de video de 121 fotogramas a 5 Hz.
- Provision de 1.077 disposiciones de escena con posiciones, orientaciones, colores y semillas, sin solapamiento exacto de coordenadas XY entre el panel de entrenamiento y los de evaluacion.
- Funcionamiento en maquinas sin contexto grafico mediante `MUJOCO_GL=disable` o `MUJOCO_GL=egl`.
- Pruebas automatizadas con `pytest` en el directorio raiz y en el subdirectorio de Isaac.

## Casos de uso

- Investigacion de transferencia entre simuladores: ejecutar exactamente la misma disposicion (`trainA00`, `trainB02`, etc.) en ManiSkill, MuJoCo e Isaac Lab y comparar trayectorias, recompensas y tasas de exito bajo un protocolo de control identico.
- Entrenamiento por refuerzo de politicas de manipulacion: usar los 53 layouts de `train` como conjunto de entrenamiento y los 512 de `eval` como evaluacion independiente, con el entorno exponiendo imagen y estado del TCP en cada paso.
- Evaluacion comparativa de politicas existentes: integrar una politica externa en el adaptador `make_teleop_adapter` y medirla sobre la rejilla horneada de 1.077 layouts sin necesidad de robot fisico.
- Validacion sim2real previa al despliegue: las tareas de agarre de cubos verticales y apoyados de lado en zona cercana y lejana reproducen disposiciones típicas de banco de manipulacion, lo que permite filtrar politicas antes de probarlas en el FR3 real.
- Generacion de conjuntos de datos sinteticos: los scripts con renderizado de imagenes (`MUJOCO_GL=egl` en MuJoCo y ManiSkill) permiten producir pares de imagen y accion etiquetados para entrenar modelos de vision y lenguaje para accion (VLA).
- Pruebas de regresion de infraestructura robotica: el script `verify_release.py` y la suite `pytest` sirven para comprobar que una modificacion en el entorno no rompe el reinicio, la interfaz de accion ni los criterios de exito nativos.
- Desarrollo de controladores visuales en entornos sin GPU: MuJoCo con `MUJOCO_GL=disable` permite ejecutar el experto y las pruebas sin contexto grafico ni tarjeta grafica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- MuJoCo sin imagenes: funciona en CPU con `MUJOCO_GL=disable`; Python 3.11 y sin contexto grafico.
- MuJoCo con imagenes en servidor Linux: `MUJOCO_GL=egl` y GPU con EGL disponible.
- ManiSkill: requiere Vulkan, por lo que necesita GPU con Vulkan operativo; el sAPIEN usa el renderizador sobre Vulkan.
- Isaac Lab: Linux, Python 3.12, Isaac Sim 6.0.1.0 y GPU NVIDIA compatible con RTX; el primer arranque compila y cachea shaders.
- Configuracion por defecto de Isaac Lab: PhysX en CPU para el escenario y camara RTX en GPU, calidad de renderizado `balanced`, sin sombras proyectadas y FXAA de un solo fotograma.
- No se especifica VRAM minima ni maxima en la informacion disponible: no disponible.
- Opciones de despliegue: no es un modelo de generacion de texto, por lo que no aplican vLLM, llama.cpp, Ollama ni TGI; el despliegue se hace mediante los scripts del repositorio (`scripts/shared_layout.py`, `scripts/expert_demo.py`, `scripts/smoke_sim.py`) con entornos virtuales separados para Isaac Lab.
- Latencia y throughput: no disponible; solo se indica que las grabaciones de referencia se capturan a 5 Hz con 121 fotogramas por secuencia.

## Comparativa con modelos similares

| Aspecto | zhuojianli/fr3_sim2real | Habitat / iGibson | RoboSuite | Isaac Lab (oficial) |
|---|---|---|---|---|
| Proposito | Tarea concreta de agarre de cubos y platos con brazo FR3 en tres motores | Navegacion y manipulacion en interiores | Benchmark de manipulacion con brazos Panda | Marco general de aprendizaje por refuerzo con Isaac Sim |
| Motores | ManiSkill, MuJoCo, Isaac Lab | Habitat-Sim | MuJoCo | PhysX + RTX |
| Escenas | 1.077 layouts de mesa con cubos y platos | Cientos de escenas de interiores | Coleccion de tareas con cajas | Amplia libreria de tareas |
| Licencia | no disponible | MIT | MIT | BSD-3-Clause |
| Disponibilidad | Repositorio Hugging Face de 0,1 GB, 0 descargas y 0 likes en la fecha de consulta | Abierto en GitHub | Abierto en GitHub | Abierto en GitHub |

No se han identificado paquetes publicados que repliquen exactamente la combinacion de FR3 con tres backends y los mismos layouts; el valor diferencial del repositorio es la coincidencia estricta de disposicion de objetos entre los tres motores.

## Limitaciones y advertencias

- Licencia no disponible en la model card, por lo que el uso comercial debe considerarse no verificado hasta contactar con el autor.
- El brazo combina visualamente el FR3 con la cinematica, colision e inercias del Panda; la dinamica real del FR3 y el control de seguridad en hardware deben validarse por separado.
- Las diferencias de controlador, colision y resolucion de contactos entre motores implican que una misma secuencia de acciones puede producir trayectorias distintas; no es esperable una coincidencia exacta de trayectorias.
- El sesgo del TCP difiere: 105 mm en MuJoCo frente a 103,4 mm en ManiSkill e Isaac Lab.
- El criterio de exito debe unificarse antes de comparar politicas: el repositorio distingue exito nativo, exito en algun momento y exito en el ultimo paso, y la prueba de un solo paso solo valida entorno e interfaz.
- Cambiar la posicion de la camara invalida la calibracion y exige regenerar fondos y configuracion de apariencia.
- El entorno de Isaac Lab requiere dependencias pesadas (uv, Git, Isaac Sim 6.0.1.0, Python 3.12, GPU RTX) y el primer arranque consume tiempo en compilacion de shaders.
- La compatibilidad hacia atras con la rama antigua depende de la compilacion `mujoco` 2.3.7, que requiere un entorno separado; el paquete `mujoco-v3` esta fijado a la version 3.9.
- El aviso sobre el paquete de `pairwise500` (nombre de las opciones `paired500_v3_base_adapter` y `paired500_v3_assets_only`) indica que los adaptadores de ManiSkill y MuJoCo no son simetricos: el de ManiSkill usa solo activos mientras que el de MuJoCo desplaza la base 0,3 m en X.
- El soporte de idiomas es documental (chino e ingles) y no implica capacidades linguisticas del artefacto.
- La model card menciona que parte del contenido deriva de "RLinf" (texto originalmente truncado en la version en ingles), pero no se detalla la licencia heredada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhuojianli/fr3_sim2real
- Captura de video, zona cercana A00 (cubo vertical): https://huggingface.co/zhuojianli/fr3_sim2real/resolve/main/examples/formal-trainA00.mp4
- Captura de video, zona lejana B02 (cubo apoyado): https://huggingface.co/zhuojianli/fr3_sim2real/resolve/main/examples/formal-trainB02.mp4
- Instantanea antigua de referencia: https://huggingface.co/zhuojianli/fr3_sim2real/tree/61b77c23070eac54cccd5c467115b6a101489e53
- Conjunto de datos de robot real asociado: https://huggingface.co/datasets/zhuojianli/fr3
- Instrucciones del subdirectorio de Isaac Lab (ruta relativa al repositorio): `isaaclab/README.md`
- Documento de validacion y limites de ingenieria (ruta relativa al repositorio): `VALIDATION.md`

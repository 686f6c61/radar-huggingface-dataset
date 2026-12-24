# tt1225/aloha_left_urdf

## Resumen

`aloha_left_urdf` es un paquete de descripcion robotica (URDF, configuracion de RViz, calibraciones de camaras y datos de dinamica identificada) para el brazo seguidor izquierdo (`follower_left`) de una plataforma Mobile ALOHA, publicado por el usuario `tt1225` en Hugging Face. No es un modelo de lenguaje ni una red neuronal: es un repositorio de artefactos de simulacion y visualizacion para ROS 2 Humble, con copia autocontenida del modelo calibrado `aloha_vx300s_real`.

Incluye la placa base real, la extension naranja, el mastil y soporte de la camara superior, la mano Menagerie, la camara de muneca y la camara superior, junto con las calibraciones de mano-ojo de la muneca izquierda (2026-12-16) y de la camara superior (2026-12-17). Ademas incorpora las intrinsecos de ambas camaras Intel RealSense D405 (fichero YAML generado automaticamente) y la dinamica identificada por SysID del brazo real (ganancias kp/kv, armature y frictionloss por articulacion).

Su relevancia es practica para el desarrollo de robotica: ofrece un visor RViz reproducible (offline con sliders y live contra el bringup real) sin necesidad de tener el robot fisicamente, con topics y frames coherentes con el bringup (`/follower_left/robot_description`, `/follower_left/joint_states`). El tamano del repositorio es de 0.0 GB, lo que apunta a un paquete ligero de definiciones y configuraciones mas que a activos pesados. El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-17 y actualizado el 2026-12-18.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: paquete de descripcion robotica (URDF + RViz + YAML de calibracion) para ROS 2 Humble |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | URDF, YAML, ficheros de configuracion de RViz (`rviz/follower_left.rviz`), scripts Python |

## Arquitectura y entrenamiento

El paquete modela el brazo `follower_left` de Mobile ALOHA con nombre de robot `aloha_vx300s_real`, incluyendo placa base real, extension naranja, mastil y soporte de camara superior, mano Menagerie, camara de muneca y camara superior. No se incluye `follower_right` ni brazos lider. La geometria y la cinematica proceden de los valores CAD (equivalentes a MuJoCo Menagerie); el URDF no modifica masas, centros de masas ni inercias.

La innovacion tecnica principal es la incorporacion de la dinamica identificada por SysID el 2026-12-18 en el directorio `sysid/`, obtenida con el repositorio MuJoCo SysID. Como el URDF no puede representar ganancias de servo de posicion ni armature, esos parametros se guardan en un modelo MuJoCo y en un YAML complementarios. El README muestra parcialmente la tabla por articulacion: la articulacion `waist` aparece con `kp = 48.8 N·m/rad (fixed)`, `kv = 3.37 N·m·s/rad (fixed)`, `armature = 0.000 kg·m²` (truncado en el texto disponible) y `frictionloss` pendiente de leer en el fichero completo.

Las calibraciones de camaras se generan automaticamente: `cameras/make_camera_intrinsics.py` regenera `cameras/camera_intrinsics.yaml` a partir de las grabaciones del driver RealSense y aborta si dos grabaciones del mismo stream no coinciden exactamente. Los valores corresponden a la calibracion de fabrica publicada por el driver RealSense en `<ns>/color/camera_info` y `<ns>/depth/camera_info`.

## Capacidades

- Visualizacion offline del modelo `follower_left` en RViz con sliders de articulaciones (`./run.sh`), sin robot fisico conectado.
- Visualizacion offline sin sliders (`./run.sh gui:=false`), publicando `/follower_left/joint_states` manualmente.
- Visualizacion live (`./run.sh live`): RViz conectado al bringup real, mostrando el brazo moviendose y la imagen en vivo de la camara superior.
- Aislamiento de dominio ROS: el modo offline usa el dominio 88 (solo localhost, sobreescribible con `VIEW_DOMAIN_ID`), evitando mezclar TF con un robot en ejecucion.
- Deteccion del bringup en ejecucion (proceso `python3 .../ros2 launch aloha aloha_bringup.launch.py`), ignorando simuladores y shells; rechaza si hay cero o mas de uno.
- Layout RViz preconfigurado: frame fijo `follower_left/base_link`, grid, RobotModel sobre `/follower_left/robot_description`, ejes TF de los 16 frames `follower_left/*` y panel de imagen `Top camera (camera_high)` sobre `/camera_high/camera/color/image_rect_raw`.
- Lectura de intrinsecos de camara (K, D, `depth_to_color` con R y t) para `wrist_left` y `top` en resoluciones de color 640x480 y 1280x720 y de profundidad 640x480.
- Utilidades Python para cargar intrinsecos (`load_intrinsics`), mostrarlos en tabla y un autotest de 29 comprobaciones (`--self-test`).
- Datos de dinamica identificada por articulacion (kp, kv, armature, frictionloss) en formato MuJoCo + YAML.
- Sin capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling: no es un modelo de IA.

## Casos de uso

- Desarrollo sin robot fisico: un ingeniero puede inspeccionar el modelo `follower_left` en RViz con sliders y validar cinematica, colisiones y colocacion de sensores antes de tener la plataforma montada, gracias al modo offline aislado en el dominio 88.
- Depuracion de TF en el robot real: en modo live, RViz se conecta al bringup existente y muestra los 16 frames `follower_left/*`, lo que permite verificar transformaciones sin publicar nada que pueda perturbar el robot.
- Inspeccion en vivo de la camara superior: el panel de imagen sobre `/camera_high/camera/color/image_rect_raw` permite comprobar encuadre y calidad de imagen durante la operacion del brazo.
- Vision por computador en robotica: los intrinsecos K/D y la transformacion `depth_to_color` permiten reproyectar puntos de profundidad a color y calcular poses con `cv2.projectPoints` y `cv2.undistort`, usando los frames `wrist_cam_optical_frame` y `top_cam_optical_frame`.
- Calibracion mano-ojo: el paquete documenta las calibraciones del 2026-12-16 (muneca izquierda) y del 2026-12-17 (camara superior) con los ficheros y resoluciones exactos usados, lo que sirve de referencia reproducible para repetir o auditar el proceso.
- Simulacion y control con MuJoCo: el modelo MuJoCo con la dinamica identificada (kp, kv, armature, frictionloss) permite simular con mayor fidelidad el comportamiento del brazo real, especialmente para el diseno de controladores de posicion.
- Integracion en pipelines ROS 2 Humble: el paquete se puede mover de carpeta porque las rutas de mallas se rellenan en el lanzamiento, lo que facilita su inclusion en workspaces y flujos de CI de robotica.
- Gestion documental de una plataforma Mobile ALOHA: identifica seriales de las dos D405 (`123622270074` y `230422272325`), namespaces ROS y resoluciones soportadas, util para mantenimiento y trazabilidad del hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Como referencia no comparable a benchmarks de modelos, el paquete declara un autotest de 29 comprobaciones sobre el fichero de intrinsecos (`python3 cameras/read_camera_intrinsics.py --self-test`) y un proceso generativo que aborta si dos grabaciones del mismo stream difieren.

## Requisitos de hardware

- Entorno: ROS 2 Humble con `/opt/ros/humble` instalado y los paquetes `robot_state_publisher`, `joint_state_publisher_gui` y `rviz2`.
- GPU: no se requiere GPU; el paquete no ejecuta inferencia de red neuronal. RViz puede correr con renderizado por software o con GPU discreta segun disponibilidad.
- VRAM: no aplica. El repositorio ocupa 0.0 GB.
- Hardware adicional para el modo live: el robot real con su bringup ROS 2 en ejecucion y las camaras Intel RealSense D405 accesibles en `/camera_wrist_left/camera` y `/camera_high/camera`.
- Red: en modo offline solo se usa localhost en el dominio 88; en modo live se copian `ROS_DOMAIN_ID` y `ROS_LOCALHOST_ONLY` del bringup detectado.
- Despliegue: ejecucion directa con `./run.sh`, sin servidores de inferencia (vLLM, llama.cpp, Ollama o TGI no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Aportacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mobile ALOHA (repositorio oficial) | Descripcion robotica y bringup | Plataforma completa (brazos lider y seguidor, configuracion de bringup) | No disponible | No disponible |
| MuJoCo Menagerie (modelos ALOHA) | Modelos MuJoCo | Geometria, masas y colisiones CAD | No disponible | No disponible |
| `tt1225/aloha_left_urdf` | URDF + RViz + calibraciones + SysID | Copia autocontenida de `follower_left` con intrinsecos y dinamica identificada | No disponible | Hugging Face, 0 descargas |

No se ha publicado informacion suficiente para una comparativa cuantitativa; el detalle tecnico del paquete y del repositorio MuJoCo SysID referenciado en el README no esta disponible en la ficha.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse como modelo de lenguaje ni usarse para tareas de generacion de texto o codigo.
- El paquete cubre solo `follower_left`; no incluye `follower_right`, brazos lider ni el conjunto completo de 48 frames del bringup, que aparecen ocultos en la configuracion de RViz.
- En el panel de camara superior de RViz solo se muestra la camara superior (`camera_high`); en modo offline el panel queda vacio porque no hay camara.
- El URDF no puede almacenar ganancias de servo de posicion ni armature; los parametros de dinamica SysID solo estan en el modelo MuJoCo y en el YAML, de modo que un consumidor que lea unicamente el URDF perdera esa informacion.
- Los intrinsecos de camara solo existen para los tamanos registrados (`color` 640x480 y 1280x720; `depth` 640x480). Otro tamano lanza un error y hay que grabar de nuevo `camera_info`; los intrinsecos no escalan entre resoluciones por el cambio de relacion de aspecto.
- Los topicos `image_rect_raw` conservan la distorsion `plumb_bob` indicada en el YAML (k1 aproximadamente -0.054); para precision subpixel hay que aplicar D.
- El perfil de sensor en RViz usa filtrado por nombre no disponible; el README advierte que un frame anadido mas adelante al bringup apareceria hasta desmarcarlo.
- La licencia no esta declarada en el repositorio, lo que impide asumir permisos de uso comercial o redistribucion.
- El repositorio tiene 0 descargas y 0 likes, por lo que no es una referencia comunitaria valida; la trazabilidad depende de la documentacion del autor.
- El modo live rechaza ejecutarse si detecta cero o mas de un bringup en ejecucion; no esta pensado para entornos con varios robots en el mismo dominio.

## Enlaces

- Hugging Face: https://huggingface.co/tt1225/aloha_left_urdf
- Repositorio MuJoCo SysID referenciado en la model card: `~/mujoco_system_identification` (no se proporciona URL publica en la informacion disponible)
- Peninsula/ROS 2 Humble, RealSense ROS driver y MuJoCo Menagerie: no se proporcionan enlaces concretos en la informacion disponible.

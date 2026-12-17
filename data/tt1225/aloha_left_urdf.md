# tt1225/aloha_left_urdf

## Resumen

`tt1225/aloha_left_urdf` no es un modelo de lenguaje ni de aprendizaje automatico: es un paquete de descripcion robotica en formato URDF para el brazo izquierdo seguidor (`follower_left`) de una plataforma Mobile ALOHA, con el modelo `aloha_vx300s_real`. El repositorio agrupa el URDF expandido, las 14 mallas y 1 textura que utiliza, un fichero de configuracion de RViz, un launch file de ROS 2 y un script de arranque que permite visualizar el robot en modo offline (con sliders de articulaciones) o en modo live (conectado al bringup real y mostrando la imagen de la camara superior).

El paquete incluye las calibraciones vigentes a fecha 2026-12-16 (hand-eye de la muneca izquierda, opcion 1: offsets de articulacion mas camara de muneca) y 2026-12-17 (camara superior, opcion 1: lente en `top_cam_optical`). No incluye el brazo derecho ni los brazos lider. Su relevancia practica es servir como copia autocontenida y portable de la descripcion del robot para depuracion, visualizacion y verificacion de cinematica directa sin depender de la instalacion completa de `interbotix_xsarm_descriptions`.

El repositorio tiene un tamano de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: descripcion robotica URDF (arbol de enlaces y articulaciones) para ROS 2 |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | URDF, mallas 3D (14 mallas y 1 textura), configuracion RViz (`.rviz`), launch de ROS 2 (`.launch.py`) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento. El contenido es una descripcion cinematica y visual de un robot manipulador: un URDF expandido (`urdf/follower_left.urdf`) con rutas de malla del tipo `file://@FOLDER@/meshes/...` que se rellenan en el lanzamiento, de modo que la carpeta puede moverse sin romper las referencias. El modelo corresponde a `aloha_vx300s_real` con `robot_name` `follower_left`, e incluye placa base real, extension naranja, mastil y soporte de camara superior, mano Menagerie, camara de muneca y camara superior.

El arbol de transformadas expone 16 frames `follower_left/*`. La configuracion de RViz fija el frame `follower_left/base_link` y oculta explicitamente los otros 48 frames del bringup (brazo derecho, lideres, `world`, `camera_*`), porque RViz no dispone de filtro por nombre. El panel de imagen muestra `/camera_high/camera/color/image_rect_raw` en modo best effort, igual que el driver de la camara. El modo offline usa su propio dominio ROS (88, solo localhost, sobreescribible con `VIEW_DOMAIN_ID`), lo que evita mezclar TF con un robot en ejecucion.

## Capacidades

- Visualizacion offline del modelo `follower_left` con sliders de articulaciones, sin necesidad de robot fisico.
- Publicacion manual de `/follower_left/joint_states` cuando se desactivan los sliders (`gui:=false`).
- Visualizacion live conectada al bringup en ejecucion, mostrando el movimiento real del brazo y la imagen en directo de la camara superior.
- Deteccion del proceso de bringup (`ros2 launch aloha aloha_bringup.launch.py`), ignorando simuladores y shells, y rechazo si no hay ninguno o hay mas de uno.
- Copia del `ROS_DOMAIN_ID` y `ROS_LOCALHOST_ONLY` del bringup y carga de su workspace para resolver mallas.
- Arranque de RViz en modo live sin publicador, por lo que no puede interferir con el robot.
- Reutilizacion de las calibraciones de hand-eye de muneca izquierda y de camara superior incluidas en el paquete.
- Portabilidad de la carpeta: las rutas de malla se completan en el lanzamiento.

## Casos de uso

- Depuracion de cinematica sin robot: ejecutar `./run.sh` en modo offline y mover los sliders para comprobar que el URDF y las calibraciones producen una cinematica directa coherente con la herramienta de calibracion (verificado con 0,000 mm de discrepancia en una pose de prueba).
- Verificacion de integracion en el bringup: lanzar `./run.sh live` para confirmar que el modelo instalado coincide con el URDF del paquete y que la camara superior publica en `/camera_high/camera/color/image_rect_raw`.
- Desarrollo de percepcion con camara superior: usar el panel de imagen en modo live como referencia visual mientras se ajustan detectores o pipelines de vision, sin tocar el bringup.
- Trabajo en maquinas sin acceso al robot: el modo offline con dominio aislado permite abrir RViz y revisar el modelo en un portatil sin riesgo de colisionar con el dominio del laboratorio.
- Reproducibilidad de calibraciones: el paquete actua como instantanea fechada (2026-12-16 y 2026-12-17) de las calibraciones, util para comparar resultados tras recalibrar.
- Integracion en pipelines de simulacion o test: al ser autocontenido y con rutas relativas resueltas en el lanzamiento, se puede copiar a un contenedor o a otra ruta y seguir funcionando.
- Referencia para regenerar el modelo: la carpeta `source/` incluye el xacro, el URDF con rutas `package://` y el script generador, de modo que un cambio de modelo se hace regenerando y copiando el nuevo URDF y las mallas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No aplica: el artefacto no es un modelo evaluable con MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- No requiere GPU: la carga es de visualizacion en RViz y publicacion de estados de articulacion.
- Requiere ROS 2 Humble instalado en `/opt/ros/humble`, con los paquetes `robot_state_publisher`, `joint_state_publisher_gui` y `rviz2`.
- El modo live necesita el bringup del robot en ejecucion (`ros2 launch aloha aloha_bringup.launch.py`) y acceso a la camara superior.
- Funciona en cualquier equipo capaz de ejecutar RViz; no se especifican requisitos minimos de CPU, RAM ni GPU.
- Opciones de despliegue: ejecucion directa mediante `run.sh` (offline, offline sin sliders o live); no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota conocida: `robot_state_publisher` emite un aviso KDL inofensivo sobre la inercia del enlace raiz, comun a todos los brazos Interbotix.

## Comparativa con modelos similares

| Aspecto | `tt1225/aloha_left_urdf` | Descripcion instalada de Interbotix (`interbotix_xsarm_descriptions`) | Bringup completo de Mobile ALOHA |
|---|---|---|---|
| Tipo de artefacto | URDF autocontenido con mallas y RViz | Paquete xacro instalado en el workspace | Conjunto de launch y nodos del robot |
| Alcance | Solo `follower_left` | Todos los brazos Interbotix disponibles | `follower_left`, `follower_right`, lideres y camaras |
| Calibraciones incluidas | Hand-eye de muneca (2026-12-16) y camara superior (2026-12-17) | No disponibles en la informacion | Las del robot en ejecucion |
| Portabilidad | Alta: rutas de malla resueltas en el lanzamiento | Media: depende de la instalacion | Baja: requiere el entorno completo |
| Uso sin robot | Si, modo offline con dominio aislado | Si, con xacro y RViz | No |
| Licencia | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, codigo, imagenes ni soporta tool calling, agentes ni razonamiento multi-paso.
- Solo cubre el brazo izquierdo seguidor (`follower_left`); no incluye `follower_right` ni brazos lider, por lo que no sirve para visualizar la plataforma completa.
- La licencia no esta declarada: no se puede asumir uso comercial sin consultar al autor.
- Depende de ROS 2 Humble y de sus paquetes; en otras distribuciones de ROS el lanzamiento puede fallar.
- El modo live exige exactamente un proceso de bringup en ejecucion: si hay cero o mas de uno, el script se niega a arrancar.
- Los 48 frames ajenos del bringup se ocultan mediante lista explicita en la configuracion de RViz; un frame anadido posteriormente al bringup aparecera hasta que se desmarque manualmente.
- El panel de camara superior queda vacio en modo offline porque no hay camara disponible.
- Las calibraciones estan fechadas; si el robot se recalibra, el paquete queda desactualizado hasta regenerarlo con el script de `source/`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tt1225/aloha_left_urdf
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.

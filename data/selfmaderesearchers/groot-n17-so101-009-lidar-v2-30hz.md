# selfmaderesearchers/groot-n17-so101-009-lidar-v2-30hz

## Resumen

`selfmaderesearchers/groot-n17-so101-009-lidar-v2-30hz` es un ajuste fino (fine-tune) del modelo fundacional de robotica NVIDIA GR00T N1.7 (3.000 millones de parametros), especializado en una tarea concreta de manipulacion sobre el brazo robotico SO-101: limpiar con una esponja la camara situada bajo un helicoptero, segun el prompt del dataset de entrenamiento. Se trata de un modelo de vision-lenguaje-accion (VLA) que recibe imagenes de una camara de muneca y el estado del efector final, y predice 16 pasos de accion relativa del efector final (`eef_9d`) junto con la apertura absoluta de la pinza.

El modelo lo publica el usuario `selfmaderesearchers` dentro de una serie de experimentos numerados (experimento 009) sobre el embodiment SO-101. Su relevancia es acotada pero ilustrativa: muestra el flujo completo de adaptar un VLA de 3B a un robot de bajo coste mediante ajuste fino parcial (proyector, cabeza de difusion y capas de normalizacion del encoder de vision-lenguaje), congelando el backbone de lenguaje y el encoder visual. El repositorio es pesado (511 GB en total, 416,1 GB segun la API de Hugging Face) porque incluye veinte checkpoints con estado del optimizador para reanudar entrenamiento, no solo los pesos de inferencia.

No hay resultados de evaluacion ni evidencia de que algun checkpoint se haya probado en un robot real, por lo que debe considerarse un artefacto de investigacion reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA derivado de NVIDIA GR00T N1.7: backbone vision-lenguaje con cabecera de accion por difusion (diT), ajustado sobre `nvidia/GR00T-N1.7-3B` |
| Parametros totales | No disponible de forma desagregada; el modelo base se identifica como 3B en su nombre |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo distribuye pesos safetensors; no se publican versiones GGUF, int8 ni int4) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`, enlace en la model card) |
| Formato de pesos | safetensors, con 20 checkpoints que incluyen estado del optimizador |
| Libreria / pipeline | `gr00t` / `robotics` |
| Entradas | Camara `wrist`; estado `eef_9d` y `gripper` (usado para decodificar acciones relativas, oculto a la red mediante `exclude_state: true`) |
| Salidas | 16 pasos de accion por prediccion: `eef_9d` relativo (posicion + rotacion 6D) y `gripper` absoluto |
| Embodiment tag | `new_embodiment` |
| Tamano del repositorio | 416,1 GB (511,0 GB segun la model card) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un VLA que combina un backbone de vision-lenguaje con una cabecera de accion de tipo difusion que genera secuencias de acciones del efector final. En este ajuste fino solo se actualizaron tres componentes: el proyector, la cabeza de difusion de acciones y las capas de normalizacion (layer norm) de la capa vision-lenguaje; tanto el modelo de lenguaje como el encoder de vision quedaron congelados. La red recibe una unica camara (`wrist`) y una etiqueta de embodiment (`new_embodiment`), y aprende a emitir bloques de 16 acciones relativas del efector final mas la apertura absoluta de la pinza, decodificando la parte relativa con ayuda del estado `eef_9d` y `gripper`, que sin embargo no se exponen a la red.

El entrenamiento se planifico a 10.000 pasos con tamano de lote 32 sobre una unica GPU, tasa de aprendizaje 0,0001 con decaimiento coseno tras un calentamiento del 5 % y decaimiento de pesos 1e-05. La perdida de entrenamiento registrada es 0,0185 en el paso 10.000. Los datos provienen de un unico dataset privado, `smr_dataset_so101_eef_clean_lidar_v2_train`, con 46 episodios a 15 Hz y peso de mezcla 1,0. La model card advierte de una discrepancia: el nombre del repositorio indica 30 Hz, pero el dataset en Hugging Face es de 15 Hz desde el 7 de junio de 2026, un dia antes de subir el modelo, y la frecuencia real de entrenamiento no esta confirmada. No se menciona RLHF, DPO ni ninguna otra etapa de alineamiento.

## Capacidades

- Prediccion de acciones roboticas en bucle cerrado para el brazo SO-101: 16 pasos de movimiento relativo del efector final (`eef_9d`: posicion y rotacion 6D) mas control absoluto de pinza.
- Interpretacion de una camara de muneca (`wrist`) como unica entrada visual.
- Condicionamiento por instruccion en lenguaje natural; el prompt del dataset de entrenamiento es `Use the sponge to clean the camera under the helicopter`.
- Soporte de etiquetado de embodiment (`new_embodiment`), lo que permite integrarlo con el codigo de GR00T N1.7 para robots no vistos durante el preentrenamiento.
- Reanudacion de entrenamiento: los 20 checkpoints incluyen estado del optimizador y la configuracion completa en `experiment_cfg/`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision general o audio; su ambito es la generacion de acciones.

## Casos de uso

- Limpieza de camaras en plataformas aereas: es exactamente la tarea para la que se entreno (limpiar con una esponja la camara situada bajo un helicoptero), por lo que es el unico uso con respaldo directo en los datos.
- Investigacion en adaptacion de VLA a robots de bajo coste: el protocolo (congelar backbone y entrenar proyector, cabeza de difusion y layer norms) sirve de receta reproducible para experimentos con SO-101 y datasets pequenos de 46 episodios.
- Reutilizacion de checkpoints intermedios: los 20 checkpoints con estado del optimizador permiten estudiar la curva de aprendizaje y comparar el efecto del numero de pasos en la precision de las acciones.
- Punto de partida para nuevos experimentos de la serie: el prefijo `009` sugiere una secuencia; sus pesos pueden usarse como inicializacion parcial si la tarea comparte camara de muneca y espacio de acciones `eef_9d` + `gripper`.
- Mezcla con datasets propios: la infraestructura de GR00T admite pesos de mezcla por dataset (`Mix weight: 1.0` en este caso), de modo que el checkpoint puede combinarse con otros corpus para tareas de manipulacion distintas.
- Evaluacion comparativa de politicas de difusion: la perdida final (0,0185) y la configuracion de difusion permiten servir como linea base frente a politicas clasicas en el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el repositorio no contiene resultados de evaluacion, no identifica que checkpoint funciona mejor y no confirma que ninguno se haya probado en un robot fisico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia por tamano, un modelo de 3B en precision de 16 bits requiere del orden de 6 GB solo de pesos, mas el estado de la cabeza de difusion y los buffers de imagen; en 8 bits, alrededor de 3 GB. Son estimaciones genericas, no medidas publicadas por el autor.
- GPU recomendadas: no disponibles. El entrenamiento se planifico sobre una unica GPU sin especificar modelo.
- Cabida en GPU de consumo: no confirmada. El modelo base de 3B es, por tamano, compatible con GPU de 16-24 GB, pero este repositorio no aporta mediciones.
- Almacenamiento: requisito critico. El repositorio completo ocupa 416,1 GB (511,0 GB segun la model card) por los 20 checkpoints con estado del optimizador. Para inferencia puede descargarse solo un checkpoint con el patron `allow_patterns="checkpoint-10000/*"`.
- Opciones de despliegue: carga mediante la libreria `gr00t` de NVIDIA con `EmbodimentTag.NEW_EMBODIMENT`. No hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `selfmaderesearchers/groot-n17-so101-009-lidar-v2-30hz` | 3B (base) | No disponible | No publicado | NVIDIA Open Model License | Hugging Face, 0 descargas, 0 likes |
| `nvidia/GR00T-N1.7-3B` (modelo base) | 3B | No disponible | No disponible en esta busqueda | NVIDIA Open Model License | Hugging Face |
| Otros fine-tunes VLA sobre SO-101 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay resultados de benchmark ni confirmacion de que algun checkpoint haya funcionado en un robot fisico.
- Ambiguedad en la frecuencia de datos: el repositorio se llama `30hz`, pero el dataset es de 15 Hz y la tasa real de entrenamiento no esta confirmada, lo que afecta a la interpretacion de las acciones temporales.
- Dataset privado y muy pequeno: 46 episodios de una unica tarea. La generalizacion fuera del escenario de limpieza de camara bajo el helicoptero es practicamente nula.
- Incoherencia entre nombre y prompt: el sufijo `lidar` no corresponde al prompt de la tarea (`Use the sponge to clean the camera under the helicopter`), y no se describe ninguna entrada de tipo lidar en la arquitectura.
- Estado oculto a la red: `exclude_state: true` implica que el modelo no ve el estado del robot y debe inferir la accion relativa a partir de imagen y contexto; en despliegues concretos esto puede degradar la coordinacion.
- Riesgo de alucinacion y comportamiento inseguro en robotica: al ser una politica de difusion sin validacion en hardware, las trayectorias generadas no tienen garantia de seguridad y requieren limites de par, velocidad y espacio de trabajo.
- Licencia: NVIDIA Open Model License, no es una licencia permisiva tipo MIT o Apache; conviene revisar sus condiciones antes de cualquier uso comercial.
- Repositorio de infraestructura: 416,1-511,0 GB por incluir estado del optimizador en los 20 checkpoints; no es un formato de despliegue en produccion.
- Idiomas: la model card declara los idiomas como no disponibles, por lo que no se puede asumir instruccion en castellano u otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/selfmaderesearchers/groot-n17-so101-009-lidar-v2-30hz
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.

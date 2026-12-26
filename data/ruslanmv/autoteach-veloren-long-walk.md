# ruslanmv/autoteach-veloren-long-walk

## Resumen

`autoteach-veloren-long-walk`, tambien llamado "Veloren: the picture walker (one learned route)", es una red neuronal pequena entrenada para recorrer una unica ruta de aproximadamente 73 segundos dentro del videojuego de mundo abierto Veloren. Desarrollada por ruslanmv (Ruslan Magana Vsevolodovna) en el marco del proyecto BOT-MMORPG-AI, la red recibe como entrada dos imagenes del juego (la actual y la de medio segundo antes) y produce como salida las acciones de control: mantener W, saltar y cuanto girar el raton.

El modelo no es un modelo de lenguaje ni un sistema multimodal general: es un policy de control visual entrenado con aprendizaje por imitacion (ocho recorridos de profesor) y posteriormente refinado con sus propios errores corregidos, un esquema de tipo autoensename. Su interes practico reside en que demuestra que una red de vision-accion muy pequena puede aprender una ruta compleja de un MMORPG de mundo abierto a partir unicamente de pixeles, superando ampliamente a jugadores simples de referencia (11 de 12 inicios nuevos frente a 1 de 12 y 0 de 12).

El repositorio de Hugging Face ocupa 0,0 GB y contiene pesos PyTorch (`patch0.pt`) junto con material de ejecucion (`bot.zip`, parche del cliente, `setup_and_check.sh`). La ficha se redacta con la informacion disponible en la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal pequena de vision a accion; se describe como "a small network" entrenada para imitar controles a partir de dos fotogramas) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (la entrada es el fotograma actual y el de hace 0,5 segundos) |
| Tipos de cuantizacion | No disponible (pesos nativos PyTorch: `patch0.pt`) |
| Idiomas soportados | No disponible |
| Licencia | GPL-3.0 (la misma que el juego Veloren) |
| Formato de pesos | PyTorch (`.pt`, archivo `patch0.pt`) |

Datos adicionales del repositorio: ID `ruslanmv/autoteach-veloren-long-walk`, libreria PyTorch, tamano del repo 0,0 GB, 0 descargas, 0 likes, creado el 26/12/2026 y actualizado el mismo dia. Etiquetas: `bot-mmorpg-ai`, `autoteach`, `runnable`, `veloren`, `open-world`, `region:us`.

## Arquitectura y entrenamiento

La model card describe el modelo como una red pequena que recibe dos imagenes del cliente de Veloren (estado actual y estado de medio segundo antes) y emite tres tipos de accion: mantener la tecla W, saltar y una magnitud de giro del raton. No se especifican capas, dimensiones, mecanismo de atencion ni parametros concretos, por lo que la arquitectura interna debe considerarse no disponible.

El entrenamiento se realizo por imitacion a partir de ocho recorridos de profesor, seguido de una fase de autoensename en la que el modelo aprende de sus propios errores corregidos. La ruta objetivo dura unos 73 segundos. El autor declara que una ruta que se gira sobre si misma fallo en las lecciones 2 a 4, lo que indica una limitacion conocida del enfoque de aprendizaje sobre esta tarea. No se reporta el numero de fotogramas, tokens ni episodios de entrenamiento, ni si se emplearon tecnicas de RL o refuerzo adicionales.

Se describe un protocolo de evaluacion honesto: una prueba unica con la red congelada (sha256 `faae875a511ebebb…`), iniciando la ruta desde 12 posiciones nuevas, con reglas fijadas antes del resultado final (al menos 8 de 12 aciertos y al menos 4 mas que el mejor jugador simple). El veredicto fue PASS. Durante la final se cerro una vez la ventana del juego; segun la regla previa, un recorrido cortado del modelo cuenta como no llegado y uno de un jugador simple se repite.

## Capacidades

- Control visual desde pixeles: observa el fotograma actual y el de hace 0,5 segundos y predice acciones de movimiento y giro de camara.
- Navegacion de una ruta fija de aproximadamente 73 segundos en un mundo abierto offline de Veloren.
- Combinacion de tres acciones simultaneas: avance (W), salto y giro proporcional del raton.
- Aprendizaje por imitacion desde demonstraciones humanas y autoensename a partir de errores corregidos.
- Robustez sobre posiciones de inicio no vistas: 11 de 12 inicios nuevos alcanzados con la red congelada.
- No dispone de capacidades de lenguaje, vision general, reconocimiento de objetos, tool calling, agentes multietapa ni multilingueismo.
- No existe interaccion con enemigos ni comportamiento reactivo a amenazas, segun el propio autor.

## Casos de uso

- Investigacion en aprendizaje por imitacion visual: sirve como banco de pruebas reproducible para comparar politicas pequenas de vision a accion en un entorno 3D realista y gratuito como Veloren.
- Generacion de datos para imitacion: el modelo puede actuar como profesor sintetico para grabar recorridos adicionales y ampliar el conjunto de demonstraciones.
- Validacion de pipelines de autoensename: permite reproducir el bucle de entrenamiento, correccion de errores y evaluacion con reglas fijadas a priori.
- Automatizacion de tareas repetitivas de exploracion en mundos offline: un jugador automatizado que sigue una ruta conocida sin intervencion humana, util para recoger recursos o recorrer zonas de forma consistente.
- Pruebas de regresion en entornos de juego: una ruta fija y medida en segundos (77,8 s en el video de evidencia) sirve como referencia para detectar cambios de comportamiento tras modificar el cliente o el servidor.
- Demostraciones divulgativas de IA en videojuegos: el material incluye `evidence.mp4` y comandos de ejecucion para grabar clips de hasta 90 segundos con el modelo congelado.
- Benchmark interno de control visual: servir de linea base frente a jugadores simples (mantener W o giro fijo) en experimentos propios de navegacion por imagen.

## Benchmarks y rendimiento

Prueba reportada en la model card ("honest test", ejecucion unica con red congelada sha256 `faae875a511ebebb…`, 12 inicios nuevos):

| Jugador | Inicios nuevos con objetivo alcanzado |
|---|---|
| Esta red (`patch0.pt`) | 11 de 12 |
| Mantener W (jugador simple) | 1 de 12 |
| Giro fijo (jugador simple) | 0 de 12 |

Regla fijada antes del resultado final: al menos 8 de 12 aciertos y al menos 4 mas que el mejor jugador simple. Veredicto: PASS.

Evidencia en video (`evidence.mp4`): de dos recorridos filmados desde inicios nuevos, el primero llego al objetivo en 77,8 s y el segundo no lo consiguio (se salio de la ruta tras unos 80 s).

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; la model card describe una red pequena con checkpoint `patch0.pt` incluido en un `bot.zip` de un repositorio de 0,0 GB, compatible con equipos de consumo, aunque no se detalla cifra de VRAM.
- GPU recomendadas: no disponible. El autor indica ejecucion en PC con Windows ("advanced, Windows PC"), sin lista de GPUs.
- Cabe en GPU de consumo: presumiblemente si, dado el tamano reducido del artefacto, pero no esta confirmado con medidas publicadas.
- Opciones de despliegue: ejecucion local con Python y PyTorch dentro de un cliente Veloren parcheado conectado a un servidor offline propio. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Comandos de referencia: `python picture_film.py --route route.json --model patch0.pt --out out --clips 1 --seconds 90`, junto con `setup_and_check.sh` y la documentacion `docs/veloren-picture-walk-task.md` del repositorio BOT-MMORPG-AI.
- Latencia y throughput: no disponibles. Como dato indirecto, el modelo opera en tiempo real a lo largo de rutas de 70-80 segundos y el protocolo usa pares de fotogramas separados 0,5 s.

## Comparativa con modelos similares

No se han encontrado modelos comparables publicados en la informacion disponible. Los unicos terminos de referencia son los jugadores simples descritos en la propia evaluacion.

| Modelo / politica | Parametros | Contexto o entrada | Resultado en la prueba de 12 inicios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autoteach-veloren-long-walk | no disponible | Fotogramas actual y de hace 0,5 s | 11 de 12 | GPL-3.0 | Hugging Face (`ruslanmv/autoteach-veloren-long-walk`) |
| Mantener W (jugador simple) | no aplica | no aplica | 1 de 12 | no aplica | Referencia interna |
| Giro fijo (jugador simple) | no aplica | no aplica | 0 de 12 | no aplica | Referencia interna |
| Otros modelos de navegacion en Veloren | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance minimo: solo funciona en esta unica ruta y en el mundo offline propio del autor; no generaliza a otras rutas ni a lugares nuevos.
- Entorno sin combate: "nothing in its world fights back (no enemies)"; no hay comportamiento reactivo a enemigos, peligros ni cambios dinamicos.
- Geometria de la ruta: las rutas que se vuelven sobre si mismas fallaron en las lecciones 2 a 4, lo que sugiere dificultades con maniobras de retorno o giros de 180 grados.
- Generalizacion moderada, no total: 11 de 12 en inicios nuevos, pero en las dos pruebas filmadas una de las dos rutas se salio del camino tras unos 80 s.
- Reproducibilidad dependiente del entorno: requiere un cliente Veloren parcheado, un servidor offline con ajustes especificos y Windows PC; el autor califica la ejecucion como "advanced".
- Fragilidad ante fallos tecnicos: la ventana del juego se cerro una vez durante la prueba final, aunque el protocolo predefinido impidio que el fallo sesgara el resultado.
- Sesgos conocidos: no disponibles. Al ser un modelo de vision entrenado desde unas pocas demonstraciones, su comportamiento esta altamente sesgado hacia la ruta y la apariencia visual del mundo usado en entrenamiento.
- Riesgo de alucinacion: no disponible en el sentido de generacion de texto; al no producir texto, no aplica, aunque si puede producir acciones incorrectas ante estados visuales no vistos.
- Licencia GPL-3.0: obliga a redistribuir el trabajo derivado bajo la misma licencia y a liberar el codigo fuente; conviene revisar las implicaciones antes de integrar los pesos en productos propietarios o servicios cerrados.
- Restricciones de idioma: no disponible; no hay capacidades linguisticas documentadas.
- Sin datos de parametros, cuantizacion ni rendimiento numerico, la estimacion de coste de despliegue debe hacerse por medicion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-veloren-long-walk
- Repositorio del proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio oficial del juego Veloren: https://veloren.net
- Video de evidencia (`evidence.mp4`): referenciado en la model card y distribuido junto con el proyecto en el repositorio de GitHub

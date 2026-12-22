# ruslanmv/autoteach-flightgear-play

## Resumen

`ruslanmv/autoteach-flightgear-play` es un modelo de clasificacion de imagenes orientado a videojuegos, publicado por el autor ruslanmv dentro del proyecto BOT-MMORPG-AI. Su proposito concreto es pilotar los alerones de un Cessna 172 en el simulador de vuelo libre FlightGear: el modelo observa la imagen de la pantalla y decide el movimiento de alerones necesario para mantener las alas niveladas frente a rafagas de viento que se producen cada 8 segundos.

Se trata de un modelo pequeno (el repositorio ocupa 0,0 GB y el peso se distribuye en un unico `model.pth` acompanado de manifiestos JSON) con licencia GPL-2.0 y pipeline declarado como `image-classification`. No es un modelo de lenguaje ni un transformer generativo: es un clasificador de imagenes entrenado para una tarea de control visual concreta, empaquetado como "runnable" para ejecutarse en tiempo real dentro de un runtime de juego.

Su relevancia es metodologica mas que de escala: demuestra un flujo completo de entrenamiento y evaluacion para agentes visuales en simuladores, con particion declarada de antemano, evidencia de 9 vuelos en 3 aeropuertos no vistos y comparacion frente a dos lineas base (piloto sin manos y autopiloto clasico). El resultado publicado es un 57% de tiempo con alas niveladas frente al 6% del piloto sin manos y el 62% del autopiloto clasico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imagenes en PyTorch; el autor no detalla la red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen unica por decision, ~1 Hz) |
| Tipos de cuantizacion | no disponible (unico peso `model.pth`) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | GPL-2.0 |
| Formato de pesos | PyTorch (`model.pth`) con `student_manifest.json` verificado por hash |

## Arquitectura y entrenamiento

El autor no publica en la model card detalles de la arquitectura interna: no se indica el backbone, el numero de capas ni el numero de parametros. Lo que si se documenta es el esquema de aprendizaje: un modelo "student" (`student_manifest.json`) entrenado a partir de un modelo publicado previamente, `autoteach-flightgear-bank`, dentro del framework BOT-MMORPG-AI. La tarea es de clasificacion de imagenes: a partir de una captura de pantalla de FlightGear, el modelo emite una accion sobre los alerones con un nivel de confianza asociado, que queda registrado en los ficheros `play-events.v1`.

El sistema completo es hibrido: el modelo controla los alerones (el eje de alabeo), mientras que el timon de profundidad (elevator) se gobierna mediante una regla simple de mantenimiento de altura, identica para todos los pilotos comparados. No se documentan en la informacion disponible el numero de tokens o frames de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO o alguna tecnica de refuerzo. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal; el unico mecanismo destacable es la evaluacion por vuelo real en simulador con particion pre-declarada (3 aeropuertos no vistos, 9 vuelos de un minuto).

## Capacidades

- Clasificacion de imagenes de pantalla de FlightGear para decidir el movimiento de alerones.
- Control visual de un Cessna 172 en vuelo recto y nivelado frente a rafagas periodicas (una cada 8 segundos).
- Emision de una accion de control con puntuacion de confianza por paso, registrada en `play-events.v1`.
- Operacion en tiempo real a aproximadamente una decision por segundo.
- Ejecucion como paquete "runnable" dentro del runtime Play de BOT-MMORPG-AI.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes generales.
- No tiene capacidades multilingues (no procesa texto).
- No tiene vision general: la vision esta restringida a la tarea de control de alabeo.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Investigacion en agentes visuales para simuladores: el paquete incluye `play_manifest.json` con la evidencia de los 9 vuelos, el veredicto y el comando de re-ejecucion, lo que permite reproducir y auditar el experimento en un entorno controlado.
- Linea base para comparar tecnicas de control visual: el modelo sirve como referencia cuantificada (57% de tiempo nivelado) frente a la que medir otros enfoques de aprendizaje por imitacion en FlightGear.
- Pruebas de robustez ante perturbaciones: las rafagas cada 8 segundos y la evaluacion en 3 aeropuertos no vistos permiten medir generalizacion y resistencia a cambios de escenario.
- Desarrollo de bots de simulacion en BOT-MMORPG-AI: el modelo se integra en el Model Store como ejemplo funcional de un agente "runnable" que controla un eje del avion.
- Validacion de pipelines de empaquetado seguro: el uso de `student_manifest.json` con verificacion por hash y carga segura de `model.pth` sirve como plantilla para distribuir pesos de forma verificable.
- Experimentos docentes sobre aprendizaje por imitacion: el caso de estudio (modelo student derivado de `autoteach-flightgear-bank`, con particion pre-declarada y comparacion con autopiloto clasico) es un ejemplo compacto de metodologia de evaluacion.
- Analisis de latencia en tiempo real: al decidir a ~1 Hz y documentarse que la grabacion de pantalla ralentiza la inferencia en equipos debiles, el paquete permite estudiar el impacto del rendimiento del hardware en el control.

## Benchmarks y rendimiento

Resultados publicados por el autor: porcentaje de cada minuto con las alas niveladas (dentro de 10 grados), medido en 9 vuelos de un minuto en 3 aeropuertos no vistos durante el entrenamiento.

| Piloto | Alas niveladas | Peor alabeo |
|---|---|---|
| Este modelo (desde la imagen) | 57% | 39 grados |
| Sin manos (hands off) | 6% | 79 grados |
| Autopiloto clasico (lee el alabeo real, no incluido) | 62% | 34 grados |

Notas del autor: los segundos de rafaga cuentan tambien (2 de cada 8 segundos son alabeos forzados), por lo que ningun piloto puede alcanzar el 100%. Veredicto: PASS, segun la regla de al menos manos-libres + 25 puntos y al menos 50%. Re-ejecuciones por aeropuerto: 54%, 62%, 54%. No se reclama capacidad de rumbo, navegacion, despegue ni aterrizaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,0 GB, lo que sugiere un modelo muy pequeno, pero el autor no publica cifras de memoria).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no se especifica; por el tamano del repositorio es probable que si, pero no hay dato publicado.
- Opciones de despliegue: runtime Play de BOT-MMORPG-AI (requiere FlightGear instalado); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagenes en PyTorch.
- Latencia y throughput estimados: una decision por segundo en tiempo real; el autor advierte de que grabar la pantalla simultaneamente ralentiza al modelo en equipos poco potentes.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada. La unica comparacion disponible es frente a lineas base dentro del mismo experimento:

| Sistema | Tipo | Alas niveladas | Peor alabeo | Licencia |
|---|---|---|---|---|
| Este modelo | Clasificador de imagenes (PyTorch) | 57% | 39 grados | GPL-2.0 |
| Sin manos | Regla fija (sin control) | 6% | 79 grados | no aplica |
| Autopiloto clasico | Control clasico sobre alabeo real | 62% | 34 grados | no incluido en el paquete |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo solo se ha evaluado en la tarea de nivelado de alas en FlightGear.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de decision erronea de alerones ante imagenes fuera de distribucion (aeropuertos o condiciones no vistas).
- Limitaciones de contexto o idioma: el modelo no procesa texto ni lenguaje; su unica entrada es la imagen de pantalla.
- Restricciones de licencia: GPL-2.0, licencia copyleft que impone obligaciones de distribucion del codigo fuente derivado; hay que revisar su compatibilidad con el uso comercial previsto.
- Alcance muy restringido: el autor declara explicitamente que no se reclama rumbo, navegacion, despegue ni aterrizaje; el timon de profundidad lo controla una regla fija, no el modelo.
- Reproducibilidad: FlightGear corre en tiempo real y el modelo decide aproximadamente una vez por segundo, por lo que una nueva ejecucion se acerca pero no es identica a la puntuacion registrada (re-ejecuciones: 54%, 62%, 54%).
- Rendimiento dependiente del hardware: grabar la pantalla al mismo tiempo ralentiza la inferencia en equipos debiles.
- Madurez del proyecto: el modelo tiene 0 descargas y 0 likes en Hugging Face, y el runtime Play de BOT-MMORPG-AI se anuncia como "coming in the app's Play runtime", por lo que la ejecucion directa puede no estar disponible todavia.
- Datos incompletos: no se publican arquitectura, numero de parametros, dataset de entrenamiento ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-flightgear-play
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- FlightGear (simulador, GPL-2.0): https://www.flightgear.org/
- Modelo previo citado en la model card: `autoteach-flightgear-bank` (referenciado por nombre, sin URL directa en la informacion disponible)
- Evidencia en video: `evidence.mp4` (fichero dentro del repositorio del modelo)
- Ficheros de evidencia: `play_manifest.json`, `student_manifest.json`, `play-events/play-events-<airport>-1.jsonl` (dentro del repositorio del modelo)

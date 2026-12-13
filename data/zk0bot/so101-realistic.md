# zk0bot/so101-realistic

## Resumen

so101-realistic es un modelo de simulación física, no un modelo de lenguaje: se trata de una variante del brazo robótico SO-101 (ecosistema TheRobotStudio / LeRobot) empaquetada como fichero MJCF para el simulador MuJoCo. Lo desarrolla el usuario zk0bot y deriva directamente del modelo `robotstudio_so101` de MuJoCo Menagerie (Apache-2.0), del que se mantiene como upstream por defecto. Su propósito es ofrecer una versión con correcciones de realismo para entrenamiento de propuestas y evaluación de validadores, evitando que el simulador apruebe comportamientos que el brazo físico rechazaría.

El modelo parte de la premisa de que el MJCF original está deliberadamente ajustado para que las demostraciones de manipulación tengan éxito: la clase de contacto del gripper impone fricción sobre el objeto con prioridad 1 y μ = 1,0, y las ganancias del servo son unas 100 veces más rígidas que el lazo de firmware del STS3215. Esta variante elimina las elecciones favorables a la demo que se pueden corregir en MJCF y documenta las que no.

La versión 0.3.0 incorpora dos cambios respecto al upstream: la clase de contacto del gripper pasa de prioridad 1 a 0 y de condim 6 a 3, y el límite de `elbow_flex` se reduce de 1,69 a 1,474 rad según el valor medido en el PR #332 de Menagerie. El modelo tiene una masa medida de 0,6454 kg y se distribuye con licencia Apache-2.0. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo físico de cuerpo rígido en formato MJCF (MuJoCo), variante del SO-101 de MuJoCo Menagerie |
| Parametros totales | No aplica (modelo de simulación física, no red neuronal); masa medida 0,6454 kg |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | MJCF (`.xml`); perfiles de servo en `servo/bam/`; media en `media/` |

## Arquitectura y entrenamiento

El modelo es una descripción cinemática y dinámica de un brazo robótico de 6 grados de libertad más gripper, expresada en MJCF para MuJoCo 4.0.1. La geometría deriva del CAD del SO-101 original y está marcada como `MEASURED`; los parámetros de servo y contacto están marcados como `ESTIMATED` porque proceden de ajustes de la comunidad sobre bancos de terceros, no de mediciones sobre un brazo propio. El fichero principal es `model/so101_realistic.xml`, que incluye los activos de escena del upstream.

No hay entrenamiento en el sentido de machine learning. Lo que hay es un proceso de ajuste (sysID) pendiente: un ajuste de parámetros de Stage-1 contra grabaciones públicas y un ajuste de banco de Stage-3 contra el brazo del fundador. Hasta que esos ajustes se completen, las puntuaciones que produzca el modelo deben tratarse como "prior-grade", no como "measured-grade". La innovación técnica principal es la separación en perfiles de servo conmutables: el MJCF por defecto usa el servo de posición estándar, mientras que el perfil BAM (`ZK0_SERVO=bam`) añade una ley de firmware con fricción dependiente de carga, limitación de velocidad y caída por bloqueo, capas que el MJCF no puede expresar.

## Capacidades

- Simulación física de un brazo robótico SO-101 de 6 ejes más gripper en MuJoCo, con lectura de estados articulares, colisiones y contactos.
- Modelado de contacto del gripper con clases de material gobernadas por el objeto tocado, no por el dedo.
- Perfil de servo por defecto (posición MJCF) y perfil BAM con ley P de firmware, límites de par por fuerza contraelectromotriz, fricción de engranaje dependiente de carga y caída por bloqueo.
- Límite de flexión de codo ajustado a 1,474 rad, coherente con el valor medido en el PR #332 de Menagerie.
- Renderizado de media de referencia (hero, vistas lateral y superior, barrido de rango de movimiento de 11 s) generado desde los ficheros de modelo versionados.
- Integración con LeRobot únicamente en el lado de simulación; se empareja con la configuración estándar del SO-101 en el lado real.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Entrenamiento de propuestas de manipulación: el modelo se usa para que un proponente genere trayectorias y compruebe si sobreviven a un simulador más realista, reduciendo el sesgo de demos que solo funcionan con fricción impuesta y servos sobredimensionados.
- Evaluación de validadores: sirve como entorno de referencia para validar políticas antes de pasarlas al brazo físico, con la advertencia de que las puntuaciones son de grado prior hasta completar el ajuste sysID.
- Estudio de contacto y fricción: la clase de contacto del gripper sin prioridad permite investigar cómo el material del objeto gobierna el par de contacto, algo imposible con el modelo stock.
- Análisis de límites articulares: el codo limitado a 1,474 rad permite detectar colisiones de cajas de colisión contra el hombro (hasta 24,6 mm en el rango stock) en planificación de trayectorias.
- Modelado de servo realista: el perfil BAM permite estudiar caída por carga (24,8 / 43,9 / 65,1 mm a 0 / 100 / 200 g), error de estado estacionario en escalón de codo (−2,15°) y par pico de escalón (1,39 N·m).
- Simulación de flotas y variabilidad: la documentación de varianza (fricción ±30 %, eficiencia 0,94–1,17 en 8 servos) sirve para diseñar protocolos de calibración de flota y estimar propagación de incertidumbre por unidad.
- Docencia e investigación en robótica: al ser un MJCF ligero y de licencia permisiva, es adecuado para cursos y prototipos que necesiten un SO-101 simulado con comportamiento más creíble que el stock.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor documenta anclas de comportamiento en el informe `zk0-bam-tier-20261116` §2, que no son benchmarks comparativos sino mediciones internas del perfil BAM:

| Métrica | Valor |
|---|---|
| Caída a plena extensión (payload 0 g) | 24,8 mm |
| Caída a plena extensión (payload 100 g) | 43,9 mm |
| Caída a plena extensión (payload 200 g) | 65,1 mm |
| Error de estado estacionario en escalón de codo | −2,15° |
| Par pico en escalón | 1,39 N·m |
| Par pico a velocidad cero (7,4 V, ajuste BAM) | ≈3,43 N·m (referencia nominal 2,94 N·m) |

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU como simulación MuJoCo. El coste depende de la escena y del paso de simulación, no del modelo en sí.
- GPU: no requiere GPU para el modelo; el renderizado de media puede acelerarse con GPU, pero no es obligatorio.
- Cabe en cualquier equipo de consumo: el repositorio ocupa 0,0 GB y el MJCF es un fichero de texto con activos de escena.
- Despliegue: MuJoCo 4.0.1 (cargando `model/so101_realistic.xml`); perfil BAM mediante la variable de entorno `ZK0_SERVO=bam` con dependencias fijadas en `servo/bam/README.md`; integración con LeRobot solo en el lado de simulación.
- Latencia y throughput: no disponibles; dependen de la escena, el solver y el hardware, y no se documentan en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Masa | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| so101-realistic (esta ficha) | MJCF MuJoCo, variante SO-101 | 0,6454 kg (medida) | Apache-2.0 | Hugging Face, repo 0,0 GB | Dos cambios de realismo sobre el upstream; perfil BAM opcional |
| robotstudio_so101 (MuJoCo Menagerie, upstream) | MJCF MuJoCo, SO-101 stock | Idéntica al upstream | Apache-2.0 | Menagerie, commit fijado | Contacto de gripper con prioridad 1 y μ = 1,0; servos ~100× más rígidos; límite de codo 1,69 rad |
| SO-101 físico (TheRobotStudio / LeRobot) | Brazo real | No disponible en la información | No disponible en la información | Hardware comercial | Referencia de comportamiento real; el modelo simulado no está ajustado a ningún brazo concreto |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Ajuste de comunidad de Stage-1: los valores proceden de fuentes ajustadas sobre bancos de terceros (límite de codo medido del PR #332, valores contrafactuales de contacto S6b); no está ajustado a ningún brazo físico concreto ni al del fundador.
- El ajuste BAM es de Rhoban, no propio; la rigidez del lazo de servo del MJCF es stock y se sabe ~100× demasiado rígida según ajustes de la comunidad.
- Varianza por unidad no registrada (`PROVISIONAL`): no hay dispersión de rigidez/par entre servos medida; la única evidencia poblacional es el rango de eficiencia 0,94–1,17 de 8 servos de BAM.
- Las puntuaciones del modelo deben tratarse como prior-grade hasta que se completen el ajuste sysID de Stage-1 y el ajuste de banco de Stage-3.
- La varianza a nivel de ensamblaje (par de tornillos, rigidez de montaje, tolerancias de impresión) está marcada como `PROVISIONAL` con protocolos de banco nombrados pero no ejecutados.
- Es un modelo de simulación: no genera texto, no razona y no tiene capacidades de lenguaje; cualquier uso que espere un LLM es un error de categoría.
- Licencia Apache-2.0 permisiva para uso comercial, pero la procedencia de los parámetros estimados conviene documentarla en producción.
- El repositorio no registra descargas ni likes y no tiene pipeline declarado; la madurez del proyecto es temprana (versión 0.3.0, sello `NOT ISSUED`).

## Enlaces

- Hugging Face: https://huggingface.co/zk0bot/so101-realistic
- MuJoCo Menagerie (upstream `robotstudio_so101`): no disponible en la información proporcionada
- Menagerie PR #332 (límite de codo medido): no disponible en la información proporcionada
- Menagerie issue #325 (colisión de codo en rango stock): no disponible en la información proporcionada
- Documentación interna citada: `VERIFICATION.md`, `model/ARM.md`, `VARIANCE.md`, `SCHEMA.md`, `servo/bam/README.md`, informe `zk0-bam-tier-20261116` (rutas dentro del repositorio, no enlaces web)
- Ecosistema LeRobot / TheRobotStudio: no disponible en la información proporcionada

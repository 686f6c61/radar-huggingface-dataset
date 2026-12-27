# oneyerge/forge-text-to-motion

## Resumen

Forge Text to Motion es un modelo generativo de movimiento humano en 3D desarrollado por oneyerge, pensado para convertir peticiones en lenguaje natural en animaciones aplicables a un personaje con esqueleto ya existente. El usuario aporta un archivo rigado (GLB, glTF o BVH) y una frase como "He walks forward, then kicks with the left leg.", y el modelo devuelve el mismo personaje con una nueva animación.

Con 55 millones de parámetros en su variante para cuerpos humanos y 30 millones en la variante dedicada a animales y criaturas, se trata de un modelo de tamano reducido y entrenado con unas 118 horas de capturas de movimiento humanas con licencias que permiten uso comercial. Su principal diferenciador frente a otros modelos públicos de text-to-motion es que no trabaja sobre un esqueleto fijo: lee el esqueleto que se le da, genera hasta cuatro segundos de movimiento sobre un cuerpo conocido y después un solver remapea la animación al esqueleto de destino.

El paquete `text2model-forge` complementa la red con 601 grabaciones reales de movimiento, un lector de intenciones y un sistema de validación con reglas medibles que evalúa hasta ocho clips candidatos por petición y selecciona el que contiene la acción y no presenta fallos detectables. Es relevante ahora porque reduce la dependencia de modelos entrenados sobre esqueletos propietarios y por sus licencias permisivas, en un contexto donde muchos modelos públicos de animación quedan fuera del uso comercial por los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red generativa neuronal para movimiento esqueletal sobre esqueleto canónico + solver de remapeo; variante separada para criaturas) |
| Parametros totales | 55 M (cuerpo humano); 30 M (animales y criaturas) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la petición cubre hasta 4 segundos de movimiento generado) |
| Tipos de cuantizacion | No disponible (no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; entradas y salidas en GLB, glTF y BVH |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo combina tres componentes: un modelo generativo de tamano reducido, una biblioteca de grabaciones reales de movimiento (601 clips con licencias libres) y reglas medidas que validan los resultados. Para personajes con cuerpo humano, la red genera hasta cuatro segundos de movimiento sobre un esqueleto de referencia que conoce y un solver traslada la animación al esqueleto del usuario. Para animales y criaturas existe un modelo independiente de 30 millones de parámetros que genera el movimiento directamente sobre los huesos del personaje.

El entrenamiento se realizo sobre aproximadamente 118 horas de capturas de movimiento humano, con una composición que cubre caminar, correr, girar, patadas, puñetazos, caídas y tareas cotidianas con las manos. Todos los clips de entrenamiento permiten uso comercial. Cuando un detalle de la petición no ha sido aprendido por la red, el sistema recupera una grabación de la biblioteca y la remapea al personaje. No se documentan detalles sobre la presencia de RLHF, DPO u otras etapas de ajuste, ni el numero exacto de tokens u horas empleadas en preentrenamiento o ajuste.

## Capacidades

- Generación de movimiento esqueletal en 3D a partir de texto en inglés, hasta cuatro segundos por petición.
- Aplicación del movimiento sobre el esqueleto propio del usuario (GLB, glTF o BVH), sin esqueleto fijo.
- Detección de huesos por nombre semantico y, si los nombres no son informativos, inferencia de la forma del esqueleto humano; mapeo manual mediante `--bones` con un JSON de equivalencias.
- Modelo independiente de 30 millones de parámetros para animales y criaturas que genera directamente sobre los huesos del personaje.
- Recuperación de movimiento desde una biblioteca de 601 grabaciones reales cuando la red no ha aprendido un detalle.
- Generación de hasta ocho clips candidatos por petición con selección mediante reglas medibles: comprobación de presencia de la acción (por ejemplo, velocidad mínima del pie en una patada) y detección de fallos como saltos articulares en un frame.
- Control de ejecución: `--device cuda`, `--seed` para variantes, `--no-recordings` para usar solo los modelos, `--own-body` para generar sobre el esqueleto propio y `--action` para forzar la acción interpretada.
- Salida con trazas: imprime la acción leída, la fuente de cada clip con su crédito y los fallos residuales.

## Casos de uso

- Animación de personajes en pipelines de videojuegos indie: se aporta un GLB rigado y una frase en inglés para obtener animaciones de caminar, correr, caer o atacar sin pasar por un animador, con la ventaja de que el esqueleto de destino no necesita ser el del entrenamiento.
- Creación de assets en un flujo Text2Model Forge: al generar un personaje rigado con el ecosistema Forge, este modelo añade animaciones directamente sobre el resultado, integrando la libreria `text2model-forge` mediante `pip` y el comando `forge-motion sample`.
- Prototipado rápido de personajes para experiencias de realidad virtual o escenas 3D en navegador: al exportar GLB con animación, el modelo sirve para validar loops y transiciones antes de invertir en animación a medida.
- Previsualización de guiones de animación en produccion: el modelo genera hasta cuatro segundos de movimiento por petición con validación automática de fallos, lo que permite iterar sobre acciones como patadas, caídas o giros antes de refinar con captura real.
- Creación de fondos y masas en escenas 3D: con soporte para esqueletos detectados por forma, se pueden animar personajes no etiquetados de terceros (Quaternius, Mesh2Motion u otros).
- Enseñanza o demostración de conceptos de captura de movimiento: el paquete imprime el crédito y la fuente de cada clip, lo que permite mostrar la relación entre red generativa, biblioteca de grabaciones y solver de remapeo.
- Prototipado de criaturas no humanas: la variante de 30 millones de parámetros puede generar movimiento sobre los huesos de animales y criaturas del usuario, útil para escenas con fauna o enemigos cuadrupedos.

## Benchmarks y rendimiento

El autor publica pruebas cualitativas y una tabla de tasa de exito de clips individuales (no de la seleccion final) evaluada con reglas medibles sobre cuatro esqueletos de test y 280 peticiones:

| Accion | Un clip individual muestra la accion |
|---|---|
| Stand, sit, step sideways, kick, crouch, run, get up, walk backward | 100% |
| Walk, jog, punch, fall, die, jump, lie, strike and thrust with a weapon | 75–88% |
| Turn, wave | 38% |
| Reaction to a hit | 25% |

Tras la seleccion sobre hasta ocho clips, todos los clips entregados en la prueba de 280 peticiones contienen la accion y no presentan fallos medibles, segun indica el autor. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible, ya que la tarea es de generacion de movimiento y no de texto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica. El modelo tiene 55 M parametros (mas la variante de 30 M) y el repo pesa 0,6 GB, lo que sugiere una huella muy pequena; el autor no publica cifras de VRAM.
- GPU recomendadas: no se documentan modelos concretos. El comando admite `--device cuda` para usar GPU y tambien funciona en CPU (10–20 segundos por peticion en el escritorio del autor).
- Cabe en cualquier GPU de consumo por tamano de pesos, pero no hay datos oficiales de consumo para confirmarlo caso por caso.
- Opciones de despliegue: el paquete oficial se instala con `pip install "text2model-forge[motion] @ git+https://github.com/oney-erge/text2model-forge.git"` (Python 3.12 o superior) y los pesos se descargan con `hf download`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- La primera ejecucion descarga dos codificadores de texto adicionales de unos 0,7 GB, por lo que requiere conexion a red al menos una vez.
- Latencia: CPU 10–20 s por peticion en el escritorio del autor; latencia en GPU no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados comparativos frente a otros modelos de text-to-motion. El autor senala que la mayoria de modelos publicos de text-to-motion trabajan sobre un unico esqueleto fijo y que muchos no permiten uso comercial por los datos de entrenamiento, pero no cita modelos concretos ni ofrece numeros de comparacion.

## Limitaciones y advertencias

- El entrenamiento y la evaluacion se centran en personajes con cuerpo humano; la variante para criaturas existe, pero el detalle de sus tasas de exito no esta en la informacion disponible.
- Bailar produce animaciones rigidas.
- Arrodillarse, gatear y dar pasos laterales funcionan solo en algunos personajes.
- Los jumping jacks mantienen las piernas juntas y una caminata enfadada es muy similar a una caminata normal.
- Espadas y escudos pueden atravesar el cuerpo porque el modelo no sabe que objeto sostiene el personaje; el autor lo complementa con Forge Held Item Finder.
- Las reacciones a un golpe solo muestran la accion en un 25% de los clips individuales (aunque el sistema de seleccion sobre ocho clips filtra por reglas medibles).
- Los giros y los saludos son los casos mas debiles (38% de exito individual).
- El modelo solo entiende ingles en las peticiones y puede leer erroneamente la accion; existe `--action` para forzarla manualmente.
- Los renombres de huesos sin semantica clara pueden requerir un JSON manual con `--bones`.
- La evaluacion se hizo a ojo sobre ocho personajes; el autor advierte de que los esqueletos nuevos pueden exponer fallos no vistos.
- La licencia Apache 2.0 permite uso comercial, y los datos de entrenamiento tambien segun el autor, pero conviene revisar la mochila completa del paquete (`text2model-forge`) y los codificadores de texto descargados por separado, que no aparecen detallados en la informacion disponible.
- Es un modelo recien publicado (creado el 26 de diciembre de 2026, sin descargas registradas) y el autor indica que seguira mejorandolo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oneyerge/forge-text-to-motion
- Video de demostracion: https://huggingface.co/oneyerge/forge-text-to-motion/resolve/main/clips/forge-text-to-motion.mp4
- Forge Held Item Finder: https://huggingface.co/oneyerge/forge-held-item-finder
- Video de las tres herramientas Forge en YouTube: https://youtu.be/aS49RtcflrE
- Paquete de codigo: https://github.com/oney-erge/text2model-forge

# ruslanmv/autoteach-luanti-look

## Resumen

`ruslanmv/autoteach-luanti-look` es un clasificador de imágenes muy ligero desarrollado por el usuario ruslanmv dentro del proyecto BOT-MMORPG-AI, orientado a dotar de percepción visual básica a bots que juegan en el videojuego libre de bloques Luanti (antiguo Minetest). El modelo recibe una captura de pantalla del juego y predice qué hay bajo la mira del jugador entre siete clases: `sky`, `ground`, `tree`, `leaves`, `stone`, `water` y `sand`.

Se trata de un modelo de investigación y pruebas ("developer test world"), no de un modelo recomendado para producción. Su interés radica en la metodología AutoTeach: las etiquetas se generan automáticamente a partir del propio motor del juego (el bloque bajo la mira), eliminando el etiquetado manual. El autor reporta una precisión global del 53 % (376/713 aciertos) en tres mundos nunca vistos, con macro-F1 de 0,45, frente a un 0,06 de acierto por azar.

El repositorio no contiene pesos publicados (tamaño 0,0 GB) y no se especifican parámetros, arquitectura ni contexto, por lo que la ficha refleja únicamente los datos disponibles en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `pytorch`, pipeline `image-classification`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (salida en etiquetas en ingles: sky, ground, tree, leaves, stone, water, sand) |
| Licencia | LGPL-2.1 |
| Formato de pesos | no disponible (tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo (tipo de red, capas, resolucion de entrada o backbone). Los metadatos solo indican que esta implementado en PyTorch y que la tarea es clasificacion de imagenes. Tampoco se detalla el numero de imagenes de entrenamiento ni la composicion del conjunto de datos.

El entrenamiento se realizo con el sistema Premium AutoTeach del proyecto BOT-MMORPG-AI. La innovacion metodologica es la generacion automatica de etiquetas: el propio juego determina el bloque situado bajo la mira del jugador en cada captura, de modo que no hubo anotacion humana. El modelo se evaluo en tres mundos nuevos no vistos durante el entrenamiento, y el autor indica que dos reentrenamientos con mas mundos no superaron esta version, que se mantiene como version 1.

## Capacidades

- Clasificacion de capturas de pantalla de Luanti en siete clases discretas: `sky`, `ground`, `tree`, `leaves`, `stone`, `water` y `sand`.
- Percepcion visual de un unico objeto o superficie (el situado bajo la mira), no descripcion de escena completa.
- Integracion con el bot BOT-MMORPG-AI para dar contexto visual a agentes que juegan en el mundo de bloques.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, soporte de agentes multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Navegacion basica de bots en Luanti: el modelo permite al bot saber si bajo la mira hay cielo, agua o suelo para decidir si debe saltar, nadar o caminar; su F1 de 0,89 en agua y 0,79 en cielo lo hace fiable para esas dos clases.
- Investigacion sobre etiquetado automatico en entornos simulados: sirve como caso de estudio de AutoTeach, donde las etiquetas provienen del motor del juego en lugar de anotadores humanos.
- Pruebas de percepcion en entornos de bloques: util para validar pipelines de vision en videojuegos antes de escalar a modelos mayores.
- Extraccion de datos para entrenamiento de agentes: las predicciones sobre capturas pueden usarse como senal debil para generar conjuntos de datos adicionales en mundos nuevos.
- Demostracion docente de clasificacion de imagenes con datos autoetiquetados: el modelo y su video de ejemplo sirven para ilustrar el ciclo captura-etiqueta-entrena-evalua.
- Evaluacion de robustez entre mundos: al haberse probado en tres mundos no vistos, es util para estudiar la generalizacion de clasificadores entrenados en entornos sinteticos.

## Benchmarks y rendimiento

Resultados reportados por el autor en tres mundos nuevos no vistos:

| Clase | F1 |
|---|---|
| Water | 0.89 |
| Sky | 0.79 |
| Ground | 0.49 |
| Stone | 0.47 |
| Leaves | 0.35 |
| Tree | 0.12 |
| Sand | 0.06 |
| Global | 376 / 713 aciertos (53 %), macro-F1 0.45, azar 0.06 |

El propio autor advierte que cielo y agua son fiables, mientras que arboles y arena suelen fallar por ser clases raras en los mundos de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repo es de 0,0 GB y no se publican pesos, por lo que no puede estimarse.
- GPU recomendadas: no disponible; por la naturaleza del modelo (clasificador de imagen ligero) cabria esperar ejecucion en CPU o en GPU consumer, pero no hay datos que lo confirmen.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el autor indica que se usa desde la interfaz de BOT-MMORPG-AI (ModelHub, descarga de modelos, seccion Test worlds), no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de clasificacion de escenas en Luanti ni alternativas equivalentes del mismo proyecto.

## Limitaciones y advertencias

- Modelo de prueba de desarrollador ("developer test world"), explicitamente no recomendado para uso en produccion.
- Rendimiento bajo en clases raras: F1 de 0,12 en `tree` y 0,06 en `sand`, lo que provoca confusiones frecuentes en esos casos.
- Precisión global del 53 % y macro-F1 de 0,45: insuficiente para tareas que requieran fiabilidad alta.
- Solo reconoce siete clases y una unica region de la imagen (la mira central); no describe la escena completa.
- Entrenado exclusivamente con Minetest Game y el mod de biomas Ethereal; su comportamiento en otros mods o configuraciones no esta documentado.
- No se publican pesos en el repositorio (0,0 GB), lo que impide su uso directo fuera de la interfaz BOT-MMORPG-AI.
- Licencia LGPL-2.1: permite uso comercial, pero impone obligaciones de copyleft sobre la biblioteca derivada; conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- No hay informacion sobre sesgos, alucinacion (no aplica a clasificacion) ni idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-luanti-look
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Video de demostracion: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-luanti-look.mp4
- Juego Luanti: https://www.luanti.org/

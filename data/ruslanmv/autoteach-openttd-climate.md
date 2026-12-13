# ruslanmv/autoteach-openttd-climate

## Resumen

AutoTeach · OpenTTD: which climate is this map? es un modelo de clasificacion de imagenes desarrollado por ruslanmv que identifica el clima de un mapa del videojuego libre OpenTTD a partir de una captura de pantalla. Distingue entre cuatro clases: temperate, arctic, tropic y toyland. El modelo se ha entrenado con la herramienta BOT-MMORPG-AI en su modo Premium AutoTeach, un pipeline de aprendizaje automatico orientado a entornos de juego.

Se trata de un modelo marcado explicitamente por el autor como "developer test world", es decir, un banco de pruebas para validar el funcionamiento de BOT-MMORPG-AI y no un modelo destinado a produccion. El repositorio tiene un tamano de 0.0 GB y no se especifican parametros, arquitectura concreta ni longitud de contexto en la informacion disponible. La libreria declarada es PyTorch y la tarea asignada en el Hub es image-classification.

Su relevancia es limitada y experimental: sirve como ejemplo de entrenamiento automatico de clasificadores de imagen sobre capturas de videojuegos sin etiquetado humano, generando los datos a partir de mapas aleatorios iniciados con un clima conocido. El rendimiento reportado es modesto (68% de acierto sobre 12 mapas no vistos), lo que refuerza su caracter de prueba de concepto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imagenes en PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | GPL-2.0 |
| Formato de pesos | no disponible (repositorio PyTorch, 0.0 GB) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo en la informacion disponible. Por la tarea declarada (image-classification) y la libreria (PyTorch), se trata de una red neuronal de vision que recibe una captura de pantalla de OpenTTD y devuelve una de cuatro etiquetas de clima. No se especifican el backbone, el numero de parametros ni la resolucion de entrada.

El entrenamiento se realizo con el modo Premium AutoTeach de BOT-MMORPG-AI. La innovacion metodologica destacable es la generacion automatica de etiquetas: cada mapa aleatorio nuevo se inicia con un clima conocido, de modo que la etiqueta se deriva del propio proceso de generacion del mapa y no requiere anotacion humana. El conjunto de evaluacion consta de 12 mapas aleatorios no vistos durante el entrenamiento. No se indica el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino adicional.

## Capacidades

- Clasificacion de imagenes en cuatro clases discretas: temperate, arctic, tropic y toyland.
- Identificacion del clima de un mapa de OpenTTD a partir de una unica captura de pantalla con graficos OpenGFX.
- Inferencia sobre capturas no vistas previamente (evaluado en 12 mapas nuevos).
- Integracion con el flujo de trabajo de BOT-MMORPG-AI (descarga desde ModelHub y prueba sobre capturas propias).
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento, vision general mas alla de la clasificacion ni procesamiento de audio.

## Casos de uso

- Validacion de pipelines de AutoTeach: el modelo sirve para comprobar que el proceso de generacion automatica de etiquetas de BOT-MMORPG-AI produce clasificadores funcionales sobre datos de juego, usando el clima de OpenTTD como tarea controlada.
- Pruebas de regresion del framework: al ser un "test world" declarado, permite verificar que cambios en el pipeline de entrenamiento no degradan el acierto sobre un conjunto fijo de 12 mapas.
- Clasificacion auxiliar en herramientas de analisis de partidas: un bot o utilidad podria usar la prediccion de clima para etiquetar automaticamente capturas de OpenTTD en un archivo de partidas.
- Filtrado y organizacion de capturas: dado un lote de imagenes de OpenTTD, el modelo puede agruparlas por clima con un acierto aproximado del 68%, suficiente para tareas de triaje no criticas.
- Demostracion educativa de aprendizaje automatico: ejemplo de entrenamiento sin etiquetado manual en el que la etiqueta se obtiene del propio generador de mapas, util para explicar pipelines de datos sinteticos.
- Investigacion sobre clasificacion de imagenes de videojuegos: punto de partida para experimentar con backbones de vision y comparar el rendimiento en dominios graficos de baja variabilidad.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 12 mapas aleatorios no vistos:

| Clima | F1 |
|---|---|
| Temperate | 0.76 |
| Arctic | 0.51 |
| Tropic | 0.79 |
| Toyland | 0.69 |
| Global | 164 / 240 aciertos (68%), macro-F1 0.69 |

El autor indica que la linea base de azar seria 0.10. No se han publicado resultados en otros benchmarks estandar (MMLU, HumanEval, GSM8K u otros), ya que el modelo no realiza esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y no se especifican parametros, por lo que no puede calcularse una cifra fiable.
- GPU recomendadas: no disponible. Por la naturaleza de la tarea (clasificacion de una imagen), es probable que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: al ser un modelo PyTorch, la via natural es cargarlo con PyTorch o mediante la integracion de BOT-MMORPG-AI (ModelHub → Download models → Test worlds). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de clasificacion de climas de OpenTTD ni sobre clasificadores de capturas de este juego. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autoteach-openttd-climate | no disponible | no aplica | 68% acierto, macro-F1 0.69 | GPL-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo marcado por el autor como "developer test world": no esta pensado para uso en produccion.
- Confusion documentada entre climas: las tierras bajas articas sin nieve se clasifican a menudo como toyland o temperate, y algunas vistas de desierto se confunden con arctic (F1 de arctic de solo 0.51).
- Evaluacion limitada: solo 12 mapas de prueba, sin validacion cruzada ni conjuntos mayores reportados.
- Posibles sesgos derivados de los graficos: el modelo se entrena y evalua con graficos OpenGFX; su comportamiento con otros sets de graficos o mods no esta documentado.
- Sin informacion sobre sesgos demograficos, de idioma o de contexto, dado que la tarea es de vision sobre un videojuego.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza en capturas atipicas.
- Restricciones de licencia: GPL-2.0 implica obligaciones de copyleft si se distribuye el modelo o trabajos derivados; conviene revisar la compatibilidad con el uso comercial previsto.
- No se especifican requisitos de atribucion adicionales ni condiciones del autor mas alla de la licencia.
- El juego OpenTTD no se incluye en el repositorio; debe obtenerse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-openttd-climate
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio oficial de OpenTTD: https://www.openttd.org/

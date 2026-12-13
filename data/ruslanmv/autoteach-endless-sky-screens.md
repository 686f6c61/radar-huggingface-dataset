# ruslanmv/autoteach-endless-sky-screens

## Resumen

`ruslanmv/autoteach-endless-sky-screens` es un clasificador de imágenes basado en PyTorch publicado por el desarrollador ruslanmv dentro del ecosistema AutoTeach / BOT-MMORPG-AI. Su tarea es acotada y concreta: dada una captura de pantalla del videojuego libre Endless Sky, determinar cuál de las cuatro pantallas está abierta (aterrizado, en vuelo, mapa galáctico o información del piloto).

El modelo se presenta explícitamente como un "mundo de prueba para desarrolladores": sirve para validar la infraestructura de AutoTeach y el pipeline de grabación automática de BOT-MMORPG-AI, no como un modelo recomendado para producción. El autor reporta una puntuación de 104/108 aciertos (96 %) sobre 12 sistemas estelares no vistos durante el entrenamiento, con un macro-F1 de 0,95.

La relevancia es fundamentalmente metodológica: el conjunto de datos se generó sin etiquetado humano, ya que el propio grabador abría cada pantalla mediante atajos de teclado, de modo que la etiqueta era conocida a priori. El repositorio ocupa 0,0 GB, no registra descargas ni likes y no incluye información sobre arquitectura, número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificación de imágenes sobre PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la salida son cuatro etiquetas de pantalla en inglés: landed, flying, map, info) |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (librería pytorch; el repositorio ocupa 0,0 GB) |

## Arquitectura y entrenamiento

No se especifica la arquitectura concreta (backbone, resolución de entrada, número de capas ni función de pérdida); la model card solo indica que el modelo se ha entrenado con el modo "Premium AutoTeach" de BOT-MMORPG-AI y que la librería es PyTorch. La tarea es de clasificación multiclase con cuatro categorías: `landed`, `flying`, `map` e `info`.

El aspecto diferencial está en la generación de datos: el grabador abría cada pantalla del juego mediante atajos de teclado, por lo que la etiqueta de cada captura era conocida sin intervención humana. La evaluación se realizó sobre 12 sistemas estelares nunca vistos, lo que introduce variación visual real (fondos estelares distintos) y evita la fuga de información entre entrenamiento y test. No se documenta el número de imágenes de entrenamiento, la composición del dataset ni si hubo aumento de datos.

## Capacidades

- Clasificación de capturas de pantalla de Endless Sky en cuatro clases: `landed` (en planeta), `flying` (en el espacio), `map` (mapa galáctico) e `info` (información del piloto).
- Reconocimiento visual sobre fondos variables: generaliza a sistemas estelares no vistos durante el entrenamiento.
- Integración con el flujo de AutoTeach de BOT-MMORPG-AI: descarga desde ModelHub y prueba sobre capturas propias.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Validación de pipelines de automatización de videojuegos: sirve como modelo de referencia para comprobar que el grabador de capturas y el etiquetado automático de BOT-MMORPG-AI funcionan de extremo a extremo antes de entrenar tareas más complejas.
- Prueba de regresión del propio framework: al ser un "mundo de prueba", permite detectar roturas en la cadena de descarga, inferencia y evaluación cuando se actualiza BOT-MMORPG-AI.
- Detección de estado de pantalla en bots de Endless Sky: un bot podría consultar el modelo para saber si está en vuelo, en el mapa o aterrizado y decidir la siguiente acción del guion.
- Prototipado de clasificadores de estado de interfaz en otros juegos: la metodología (atajos de teclado como fuente de etiquetas) se puede replicar en títulos con pantallas bien diferenciadas.
- Docencia e investigación sobre etiquetado automático: ejemplo reproducible de entrenamiento sin anotación humana, útil para explicar el paradigma AutoTeach.
- Filtrado de capturas en conjuntos de datos de juego: clasificar automáticamente capturas por tipo de pantalla para organizar o depurar un corpus de imágenes.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 12 sistemas estelares no vistos (108 imágenes):

| Pantalla | F1 |
|---|---|
| Map | 1,00 |
| Info | 1,00 |
| Flying | 0,96 |
| Landed | 0,86 |
| Global | 104/108 aciertos (96 %), macro-F1 0,95 |

El autor indica que el azar equivale a 0,15 y que los únicos errores fueron 4 imágenes de vuelo clasificadas como `landed`. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy ligero que probablemente cabe en cualquier GPU consumer, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada, aunque por el tamaño del repositorio es plausible en tarjetas de gama baja (GTX 1060 o superior); dato no verificado.
- Opciones de despliegue: inferencia directa con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de clasificación de pantallas específicos para Endless Sky ni alternativas del mismo ecosistema AutoTeach con datos públicos.

## Limitaciones y advertencias

- Modelo marcado explícitamente por el autor como "mundo de prueba para desarrolladores", no recomendado para uso en producción.
- Tarea muy sencilla: las cuatro pantallas son visualmente muy distintas, por lo que el rendimiento no es extrapolable a tareas de reconocimiento de objetos o elementos dentro del juego.
- Confusión documentada entre `flying` y `landed` (F1 de 0,86 en `landed`), probablemente por transiciones o interfaces solapadas.
- Sin información sobre sesgos, robustez ante resoluciones, relaciones de aspecto o modificaciones gráficas del juego.
- Sin datos de arquitectura, parámetros ni dataset, lo que impide auditar el modelo o reproducir el entrenamiento.
- Licencia GPL-3.0: impone obligaciones de copyleft; conviene revisar su compatibilidad antes de integrarlo en productos de código cerrado.
- El juego Endless Sky no se incluye en el repositorio; es necesario obtenerlo por separado.
- Riesgo de alucinación no aplica en sentido estricto (es clasificación), pero sí existe riesgo de clasificación errónea fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-endless-sky-screens
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio oficial de Endless Sky: https://endless-sky.github.io/

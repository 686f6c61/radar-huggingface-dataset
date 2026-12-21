# ruslanmv/autoteach-openarena-arena

## Resumen

`ruslanmv/autoteach-openarena-arena` es un clasificador de imágenes desarrollado por el usuario ruslanmv dentro del proyecto BOT-MMORPG-AI, entrenado mediante su pipeline "Premium AutoTeach". El modelo recibe una captura de pantalla de una partida del shooter libre OpenArena y predice en cuál de cinco arenas (`oa_dm1`, `oa_dm4`, `oa_dm7`, `islanddm`, `am_lavaarena`) se está jugando la partida.

Se trata de un modelo de investigación y prueba de concepto, etiquetado por el propio autor como "developer test world": sirve para validar la infraestructura de entrenamiento AutoTeach, no como un modelo listo para producción. El repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere que los pesos no están publicados o el paquete está vacío; el autor no declara arquitectura, número de parámetros ni longitud de contexto.

Su relevancia es acotada: demuestra un flujo de etiquetado automático (las imágenes provienen de partidas bot contra bot y la etiqueta es la arena cargada por el motor del juego, sin anotación humana) aplicado a visión por computador en videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de imágenes basado en PyTorch; backbone no especificado) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrada de imagen; las etiquetas son nombres de mapa) |
| Licencia | GPL-2.0 |
| Formato de pesos | No disponible (librería declarada: pytorch; tamaño del repo: 0.0 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del backbone. Se indica únicamente que el modelo se entrenó con el pipeline "Premium AutoTeach" de BOT-MMORPG-AI y que la tarea es clasificación de imágenes (`pipeline_tag: image-classification`) sobre cinco clases correspondientes a mapas de OpenArena.

Los datos de entrenamiento provienen de partidas jugadas exclusivamente por bots, con una cámara que sigue a un bot en modo espectador. La etiqueta de cada imagen es la arena que cargó el motor del juego, de modo que el conjunto se genera de forma automática sin etiquetado manual. No se publican el número de imágenes, el número de tokens ni detalles sobre aumento de datos, función de pérdida o ajuste fino.

## Capacidades

- Clasificación de una captura de pantalla de OpenArena en una de cinco arenas: `oa_dm1`, `oa_dm4`, `oa_dm7`, `islanddm` y `am_lavaarena`.
- Reconocimiento visual de escenarios 3D de videojuego (texturas de piedra, lava, isla, castillo oscuro).
- Inferencia sobre imágenes individuales mediante la librería PyTorch.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento ni de entrada de audio.

## Casos de uso

- Validación de pipelines de etiquetado automático: sirve como banco de pruebas para comprobar que el flujo AutoTeach (captura de partidas bot, extracción de fotogramas, etiquetado por el motor) produce un clasificador funcional antes de escalar a tareas más complejas.
- Detección automática de mapa en herramientas de análisis de partidas: un sistema de estadísticas de OpenArena podría usar el modelo para etiquetar grabaciones y agrupar métricas por arena sin intervención manual.
- Indexación y organización de demos y vídeos: al clasificar fotogramas sueltos, permite etiquetar automáticamente archivos de partidas antiguas cuyo mapa no esté registrado en los metadatos.
- Investigación en visión por computador aplicada a videojuegos: el modelo y su metodología sirven de referencia para estudiar el rendimiento de clasificadores entrenados con datos generados por bots en escenarios con clases visualmente parecidas.
- Filtrado previo en sistemas de bots: un bot de OpenArena podría consultar el clasificador para confirmar en qué mapa está antes de cargar una política de navegación específica.
- Pruebas de regresión del propio BOT-MMORPG-AI: el modelo actúa como caso de prueba ("test world") para verificar que los cambios en el pipeline de entrenamiento no degradan la calidad del clasificador.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre cinco partidas nuevas no vistas durante el entrenamiento, con bots más fuertes y en menor número:

| Arena | F1 |
|---|---|
| islanddm | 0.84 |
| oa_dm1 | 0.76 |
| am_lavaarena | 0.73 |
| oa_dm4 | 0.53 |
| oa_dm7 | 0.42 |
| **Global** | **506 / 764 aciertos (66 %)**, macro-F1 0.66; línea base por azar: 0.07 |

El autor señala que las arenas de piedra se confunden entre sí a corta distancia (`oa_dm7` se clasifica a menudo como `oa_dm4`), mientras que la isla y la arena de lava son fáciles de distinguir.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0.0 GB y no se especifica el backbone, por lo que no se puede calcular.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un clasificador de imágenes de tamaño presumiblemente reducido, es probable que quepa en cualquier GPU de consumo, pero el dato no está confirmado.
- Opciones de despliegue: inferencia directa con PyTorch; el autor menciona la integración "ModelHub → Download models → Test worlds" dentro de la aplicación BOT-MMORPG-AI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la información disponible. El modelo pertenece a una categoría muy específica (clasificación de mapas de OpenArena entrenada con datos generados por bots) y no hay alternativas documentadas en la ficha.

## Limitaciones y advertencias

- Modelo de prueba de desarrollo: el propio autor lo describe como "developer test world" y "not yet a recommended model".
- Precisión moderada: 66 % de aciertos globales y F1 de 0.42 en `oa_dm7`, insuficiente para aplicaciones que requieran fiabilidad alta.
- Confusión entre arenas visualmente similares: `oa_dm4` y `oa_dm7` comparten estética de piedra y se confunden con frecuencia.
- Entrenado solo con partidas bot contra bot: el rendimiento puede degradarse con capturas de partidas humanas, HUD distinto, resoluciones o ajustes gráficos diferentes.
- El repositorio ocupa 0.0 GB, por lo que los pesos pueden no estar disponibles para descarga directa.
- Licencia GPL-2.0: impone obligaciones de copyleft si se distribuye el modelo o software derivado; conviene revisar la compatibilidad con el uso previsto antes de integrarlo en productos propietarios.
- No se documentan sesgos, idiomas ni riesgos de alucinación relevantes, al no ser un modelo generativo de texto.
- No se incluye el juego OpenArena en el repositorio; debe obtenerse por separado desde el sitio oficial.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-openarena-arena
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio oficial de OpenArena: https://openarena.ws/
- Vídeo de evidencia (referenciado en la model card): `evidence.mp4` dentro del repositorio de Hugging Face
- Imagen de ejemplo (referenciada en la model card): `example.jpg` dentro del repositorio de Hugging Face

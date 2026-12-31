# zekurio/alloy-game-classifier-v1-nano

## Resumen
Alloy game classifier v1 Nano (identificado en el repositorio como Funkbild Game Classifier v1 Nano) es un clasificador de imágenes desarrollado por el usuario zekurio que identifica el videojuego presente en una captura o clip de gameplay. Se apoya en el backbone ConvNeXt Nano preentrenado de `timm` (`timm/convnext_nano.in12k`) afinado sobre el conjunto de datos Funkbild v1 y distribuido exclusivamente en formato ONNX para su uso con ONNX Runtime.

El modelo reconoce 723 juegos distintos y es capaz de abstenerse de dar una sugerencia cuando la evidencia visual es débil, lo que lo hace adecuado para sistemas que sugieren automáticamente el título de un clip subido por un usuario. Según los datos del autor, el archivo ONNX ocupa 16,7 MiB y alcanza un top-1 del 89,25 % en capturas individuales retenidas y del 94,85 % cuando se agregan cuatro fotogramas por clip.

Su relevancia radica en el equilibrio entre cobertura (más de 700 juegos, con alineación frente a listas de Steam, Twitch, Epic, Xbox, PlayStation y Nintendo), tamaño reducido apto para CPU y licencia Apache 2.0, lo que permite integrarlo en aplicaciones de escritorio o servidores con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ConvNeXt Nano (backbone `timm/convnext_nano.in12k`) para clasificacion de imagenes |
| Parametros totales | no disponible (el autor solo indica un tamano de archivo ONNX de 16,7 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, sin ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos como ONNX; el tag `quantized` aparece en los metadatos del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `labels.json`, `model_config.json`) |

## Arquitectura y entrenamiento
El modelo parte del backbone ConvNeXt Nano de PyTorch Image Models (`timm/convnext_nano.in12k`), una red convolucional modernizada con bloques ConvNeXt y preentrenada en el conjunto ImageNet-12k. Sobre esa base, el autor ha realizado un ajuste fino como clasificador de imágenes de tipo `image-classification` con 723 clases correspondientes a sendos juegos del catálogo Funkbild v1. No se dispone de detalles sobre el número exacto de tokens, el tamaño del dataset de entrenamiento, la composición de las muestras ni el uso de técnicas de RLHF o DPO, que no aplican a un modelo de visión.

El resultado se exporta a ONNX y se acompaña de `labels.json` (etiquetas e identificador `steamgriddb_id` para 700 de los 723 juegos) y `model_config.json`. El autor advierte de que los índices de clase y los embeddings son específicos de cada versión, de modo que las etiquetas deben emparejarse por *slug* entre revisiones. El sistema puede rechazar la sugerencia cuando el nivel de confianza es bajo (mecanismo de abstención mencionado en la model card). No se documenta el detector, el umbral de rechazo ni detalles sobre preprocesado o aumentos de datos.

## Capacidades
- Clasificación de capturas de gameplay: identifica el videojuego entre 723 clases.
- Clasificación de clips: agrega cuatro fotogramas por clip para mejorar la precisión (top-1 del 94,85 % en el conjunto retenido de 1.048 clips).
- Abstención controlada: puede no sugerir un juego cuando la evidencia es débil.
- Alineación con catálogos comerciales: 700 de los 723 juegos incluyen `steamgriddb_id`, útil para relacionar títulos entre tiendas.
- Cobertura amplia de juegos populares: League of Legends, Fortnite, Teamfight Tactics, Hearthstone, Diablo IV, StarCraft II, ARC Raiders, Escape from Tarkov, Call of Duty: Warzone, entre otros.
- Sin soporte de texto, tool calling, razonamiento multi-paso, visión generativa ni capacidades de audio: es un clasificador de imágenes puro.
- Inferencia con ONNX Runtime en CPU o GPU sin dependencias de entrenamiento de PyTorch.

## Casos de uso
- Sugerencia automática del juego en una plataforma de clips: el modelo clasifica los fotogramas de un clip subido y propone un título; si la confianza es baja, se abstiene para no mostrar etiquetas erróneas. Encaja en el flujo nativo de Funkbild, que ya lo integra.
- Moderación y etiquetado de contenido en comunidades de gaming: asignar automáticamente una etiqueta de juego a capturas subidas por usuarios antes de la revisión humana.
- Construcción de un índice buscable de partidas: catalogar automáticamente grabaciones archivadas por título para luego filtrar por juego.
- Estadísticas de contenido en plataformas de vídeo o streaming: analizar lotes de fotogramas para estimar la popularidad relativa de cada juego en un archivo de clips.
- Recomendación basada en afinidad: dado un conjunto de clips de un usuario, detectar los juegos que consume para mejorar recomendaciones o ajustar la interfaz.
- Despliegue en dispositivo cliente o servidor modesto: con un ONNX de 16,7 MiB y ONNX Runtime, puede ejecutarse en CPU en aplicaciones de escritorio como complemento de Funkbild o en un contenedor pequeño sin GPU.
- Enriquecimiento de metadatos con identificadores de tiendas: usar `steamgriddb_id` para cruzar la predicción con catálogos externos y completar portadas o fichas.

## Benchmarks y rendimiento
Resultados declarados por el autor del modelo (`model-index` del modelo y datos de la model card; marcados como no verificados):

| Tarea | Conjunto evaluado | Metrica | Valor |
|---|---|---|---|
| Clasificacion de gameplay | Funkbild v1 held-out screenshots (723 juegos) | Single-frame top-1 | 0,8925 |
| Clasificacion de gameplay | Funkbild v1 held-out screenshots (723 juegos) | Single-frame top-5 | 0,94594 |
| Clasificacion de gameplay | Funkbild v1 held-out screenshots (723 juegos) | Macro F1 | 0,884925 |
| Clasificacion de gameplay | Funkbild v1 held-out clips (1.048 clips, cuatro fotogramas cada uno) | Four-frame top-1 | 0,948473 (994 de 1.048 clips acertados al primer intento) |

Precisión por catálogo comercial (solo sobre las clases de v1 presentes en cada lista, capturas retenidas, antes de aplicar el rechazo):

| Catalogo (2026) | Etiquetas v1 | Precisión top-1 Nano | Capturas evaluadas |
|---|---|---|---|
| Steam most played (12 dic) | 90/91 | 88,5 % | 5.067 |
| Steam 250 most reviewed (13 dic) | 241/247 | 89,1 % | 13.077 |
| Steam 250 top rated (13 dic) | 232/248 | 91,2 % | 11.717 |
| Twitch por horas de visionado (30 dias a 13 dic) | 99/100 | 88,5 % | 5.239 |
| Twitch por canales en directo (30 dias a 13 dic) | 97/100 | 88,5 % | 5.299 |
| Blizzard (mapa del sitio EE. UU.) | 11/12 | 90,8 % | 543 |
| Activision (mapa del sitio EE. UU.) | 7/8 | 82,4 % | 357 |
| Epic most played (principios de diciembre) | 92/97 | 87,6 % | 4.850 |
| Xbox most played EE. UU. | 22/24 | 85,5 % | 1.193 |
| PS5 descargas EE. UU. y Canada (noviembre) | 18/20 | 83,5 % | 978 |
| PS5 descargas Europa (noviembre) | 19/20 | 85,1 % | 1.073 |
| Switch ventas de por vida hasta septiembre | 8/10 | 76,5 % | 310 |
| Switch 2 ventas de por vida hasta septiembre | 6/9 | 72,1 % | 179 |

Nota: la model card indica que los resultados están verificados = false en el model-index y advierte de casos conocidos sin etiqueta propia en v1 (R2 Online, ARK: Survival Ascended, Perfect World, Warcraft Rumble y Call of Duty: Modern Warfare 2 Campaign Remastered) y de que Grand Theft Auto V Enhanced comparte etiqueta con GTA V, por lo que su AppID de Steam no se empareja.

## Requisitos de hardware
- VRAM estimada: al no publicarse recuento de parámetros, la referencia práctica es el tamaño del ONNX (16,7 MiB), lo que permite inferencia en CPU sin problema y ocupación de VRAM mínima en GPU (por debajo de 1 GB con procesos auxiliares de ONNX Runtime).
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) aporta latencia menor, pero el modelo está pensado para ejecutarse en CPU; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: sí, es viable en CPU y en GPUs de consumo muy modestas dado el reducido tamaño del archivo.
- Opciones de despliegue: ONNX Runtime (biblioteca nativa del modelo), integración directa en Funkbild (ajustable por `FUNKBILD_ML_MODEL` o desde *Settings → Administration*), contenedores ligeros o aplicaciones de escritorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de visión.
- Latencia y throughput: no disponibles. El autor no publica medidas de latencia ni de rendimiento.

## Comparativa con modelos similares
Los modelos comparables dentro de la misma familia v1 del autor son v1 Tiny y v1 Full, con la misma cobertura de 723 juegos:

| Modelo | Backbone | Tamano/distribucion | Precisión capturas | Clips | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| v1 Nano (esta ficha) | ConvNeXt Nano | ONNX, 16,7 MiB | Top-1 89,25 % | 994/1.048 top-1 | Apache 2.0 | Hugging Face (zekurio/alloy-game-classifier-v1-nano) |
| v1 Tiny | no disponible | no disponible | Superior a Nano segun el autor | no disponible | no disponible en la informacion | Hugging Face (elster-works/funkbild-game-classifier-v1) |
| v1 Full | ConvNeXt Small | no disponible | Mayor que v1 Tiny segun el autor | no disponible | no disponible en la informacion | Hugging Face (elster-works/funkbild-game-classifier-v1-full) |

No se dispone de datos detallados de v1 Tiny y v1 Full en la informacion proporcionada. Tampoco se conocen otros clasificadores publicos de capturas de gameplay comparables en estas fuentes.

## Limitaciones y advertencias
- Los resultados de benchmarks figuran como no verificados en el model-index; conviene reproducirlos antes de usarlos como base de decisión.
- Precisión notablemente menor en catalogo Nintendo Switch (72,1 %-76,5 %) y Activision (82,4 %), lo que sugiere cobertura o diversidad limitada en esos juegos.
- La cobertura de 723 juegos deja fuera una parte de los catalogos evaluados (por ejemplo, 1 de 91 en Steam most played, 6 de 247 en Steam 250 most reviewed; los juegos sin etiqueta propia en v1 no se clasifican correctamente).
- Juegos que combinan varios títulos en una misma clase (como Pokémon Red y Blue) y casos sin etiqueta dedicada (R2 Online, ARK: Survival Ascended, Perfect World, Warcraft Rumble, Call of Duty: Modern Warfare 2 Campaign Remastered) generan errores sistemáticos o ausencia de `steamgriddb_id`.
- El ID `steamgriddb_id` no lo consume el matcher actual de Funkbild, que sigue emparejando por títulos y alias, por lo que la integración con tiendas puede requerir trabajo adicional.
- Compatibilidad entre versiones: los índices de clase y embeddings son específicos de cada modelo y versión; hay que mantener `model.onnx`, `labels.json` y `model_config.json` de la misma revisión y emparejar por *slug*.
- Posible disparidad entre el identificador del repositorio (`zekurio/alloy-game-classifier-v1-nano`) y las rutas que cita la model card (`elster-works/funkbild-game-classifier-v1-nano`), lo que puede影响了配置 de descarga en Funkbild; verificar la ruta efectiva.
- No hay información sobre sesgos visuales (composición, idioma de la interfaz o plataforma), ni sobre robustez ante resoluciones, recortes o filtros de vídeo fuera del dominio evaluado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda conservar avisos de licencia y revisar los términos de los datos de entrenamiento Funkbild, no documentados en las fuentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zekurio/alloy-game-classifier-v1-nano
- Repositorio Funkbild: https://github.com/elster-works/funkbild
- Modelo base: https://huggingface.co/timm/convnext_nano.in12k
- Hermano v1 Full: https://huggingface.co/elster-works/funkbild-game-classifier-v1-full#choosing-a-v1-model
- Hermano v1 Tiny: https://huggingface.co/elster-works/funkbild-game-classifier-v1
- Coleccion de los tres modelos: https://huggingface.co/collections/elster-works/funkbild-game-classifiers-6b2a9f85add8bd4fbfcaf0d4
- Resultados por juego: `evaluation/games.csv` (en el repositorio del modelo)
- Datos de benchmark: `evaluation/benchmarks.json` (en el repositorio del modelo)
- Receta de entrenamiento: `evaluation/recipe.json` (en el repositorio del modelo)
- Matcher actual de Funkbild: https://github.com/elster-works/funkbild/blob/8c2b44624fa5d7d1ffa0b209833afa0a3a5fc8a1/server/internal/games/match.go
- Steam most played: https://store.steampowered.com/charts/mostplayed
- Steam 250 most reviewed: https://steam250.com/reviews
- Steam 250 top rated: https://steam250.com/top250
- Twitch por horas de visionado: https://www.twitchmetrics.net/games/viewership
- Twitch por canales: https://www.twitchmetrics.net/games/played
- Mapa del sitio de Blizzard/Activision: https://www.blizzard.com/en-us/site-map
- Epic most played: https://store.epicgames.com/collection/most-played?lang=en-US
- Xbox most played EE. UU.: https://www.xbox.com/en-US/games/browse/Popular
- PlayStation Store top descargas noviembre 2026: https://blog.playstation.com/2026/12/07/playstation-store-november-2026s-top-downloads/
- Nintendo Switch software: https://www.nintendo.co.jp/ir/en/finance/software/switch.html
- Nintendo Switch 2 software: https://www.nintendo.co.jp/ir/en/finance/software/index.html
- SteamGridDB League of Legends (ejemplo): https://www.steamgriddb.com/game/1865

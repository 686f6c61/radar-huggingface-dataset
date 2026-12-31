# zekurio/alloy-game-classifier-v2-full

## Resumen

Alloy Game Classifier v2 Full es un clasificador de imágenes especializado en identificar videojuegos a partir de capturas de pantalla o fotogramas de clips de gameplay. Lo publica el usuario zekurio en Hugging Face y se distribuye como grafo ONNX de 51,3 MiB, construido sobre el backbone ConvNeXt Small de `timm` (`convnext_small.fb_in22k_ft_in1k`) preentrenado en ImageNet-22k y afinado para la tarea de reconocimiento de juegos. El modelo cubre 723 etiquetas de juego y está pensado para integrarse en Funkbild, una aplicación que sugiere el título de un juego a partir de un clip subido por el usuario y que puede rechazar la sugerencia cuando la evidencia es débil.

Su relevancia práctica está en que resuelve un problema de clasificación de grano muy fino (más de 700 clases visualmente parecidas, muchas de ellas del mismo género o franquicia) con un modelo de tamaño contenido que cabe en CPU y en tarjetas gráficas de consumo. El autor reporta un 90,99 % de top-1 y un 95,68 % de top-5 sobre 35.479 capturas de validación, y un 95,32 % de top-1 cuando se agregan cuatro fotogramas por clip.

La ficha se refiere al repositorio `zekurio/alloy-game-classifier-v2-full`; la model card incluida en la información disponible corresponde al modelo de la misma familia denominado `funkbild-game-classifier-v1-full`, cuyas métricas se reproducen tal cual en la sección de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ConvNeXt Small (backbone de `timm/convnext_small.fb_in22k_ft_in1k`), grafo exportado a ONNX |
| Parametros totales | no disponible (repo de 0,1 GB; archivo ONNX de 51,3 MiB según la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; el benchmark de clips usa 4 fotogramas por clip) |
| Tipos de cuantizacion | no disponible (el tag `base_model:quantized` aparece en el repo, pero no se detalla el esquema de cuantización) |
| Idiomas soportados | no disponible (no aplica; la salida son etiquetas de juego) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`), acompañado de `labels.json` y `model_config.json` |
| Libreria / runtime | `onnx`, `onnxruntime` |
| Pipeline | image-classification |
| Numero de clases | 723 juegos |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes de una sola etapa basado en ConvNeXt Small, una red convolucional con bloques estilo transformer (convoluciones profundas, normalización LayerNorm y GELU) que parte de pesos preentrenados en ImageNet-22k y afinados en ImageNet-1k (`fb_in22k_ft_in1k` de `timm`). Sobre ese backbone se ha realizado un ajuste fino supervisado para clasificación de 723 juegos, y el resultado se ha exportado a ONNX para inferencia con `onnxruntime`. No hay en la información disponible datos sobre número de tokens, composición del dataset de entrenamiento, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal; ninguno de esos conceptos aplica a un clasificador convolucional de imágenes.

La model card describe el pipeline de uso en Funkbild: el modelo se descarga en el primer uso con tres archivos (`model.onnx`, `labels.json` y `model_config.json`) que deben proceder de la misma revisión, ya que los índices de clase y los embeddings son específicos de cada versión y las etiquetas deben emparejarse entre versiones por *slug*. Para clips, el sistema agrega la predicción de cuatro fotogramas, lo que eleva el top-1 del 90,99 % al 95,32 %. Existen variantes Tiny y Nano con el mismo conjunto de etiquetas y backbones más pequeños, lo que permite elegir el compromiso entre precisión y coste de inferencia.

## Capacidades

- Clasificación de imágenes de gameplay en 723 clases de juego, con salida de etiqueta y puntuación por clase.
- Agregación multi-fotograma: combinando cuatro fotogramas de un mismo clip se obtiene una predicción más fiable que con un solo fotograma.
- Rechazo de sugerencias: el modelo puede declinar la propuesta cuando la evidencia es débil, según indica la model card.
- Inferencia portable vía ONNX Runtime, sin dependencia de PyTorch en producción.
- Emparejamiento de catálogo: `labels.json` y los resultados por juego incluyen `steamgriddb_id` para 700 de los 723 juegos, lo que facilita enlazar etiquetas con catálogos de tiendas.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión generalista, audio ni capacidades multilingües; es un clasificador de imagen cerrado a su conjunto de etiquetas.

## Casos de uso

- Sugerencia de juego en una plataforma de clips: al subir un clip, Funkbild extrae cuatro fotogramas, ejecuta el ONNX y propone el título con su confianza; si la evidencia es débil, el modelo declina y se pide confirmación al usuario.
- Etiquetado automático de un archivo de grabaciones: procesar en lote capturas o fotogramas y asignar el juego a cada archivo para organizar bibliotecas de contenido sin intervención manual.
- Moderación y enrutado de contenido en comunidades de gaming: clasificar capturas publicadas para dirigirlas al foro o canal correcto del juego y detectar contenido fuera de tema.
- Analítica de catálogo para tiendas y agregadores: cruzar las predicciones con `steamgriddb_id` para medir qué juegos aparecen en el contenido subido por los usuarios y detectar títulos ausentes del catálogo.
- Detección de juegos no cubiertos: usar la tasa de rechazo y la confianza baja como señal para identificar títulos populares que faltan en las 723 etiquetas y priorizar su inclusión en futuras versiones.
- Clasificación en el borde o en servidores sin GPU: al ser un ONNX de 51,3 MiB que corre sobre `onnxruntime` en CPU, es viable en contenedores pequeños, portátiles o entornos domésticos donde no se quiere desplegar un stack de PyTorch.
- Enriquecimiento de metadatos en pipelines de medios: asociar a cada fotograma o clip un identificador de juego estable (slug y `steamgriddb_id`) para búsqueda, recomendación y deduplicación.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (modelo de la misma familia, `funkbild-game-classifier-v1-full`); ninguno está marcado como verificado (`verified: false`).

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Gameplay classification | Funkbild v1 held-out screenshots (723 juegos, 35.479 capturas) | Single-frame top-1 | 0,90989 |
| Gameplay classification | Funkbild v1 held-out screenshots (723 juegos) | Single-frame top-5 | 0,956763 |
| Gameplay classification | Funkbild v1 held-out screenshots (723 juegos) | Macro F1 | 0,902529 |
| Gameplay classification | Funkbild v1 held-out clips (1.048 clips, 4 fotogramas cada uno) | Four-frame top-1 | 0,953244 |

Precisión por lista de catálogo declarada por el autor (v1 Full, capturas de validación):

| Lista de catálogo (2026) | Etiquetas v1 | Precision de capturas |
|---|---:|---:|
| Steam most played, 12 de diciembre | 90/91 | 90,6 % de 5.067 |
| Steam 250 most reviewed, 13 de diciembre | 241/247 | 91,2 % de 13.077 |
| Steam 250 top rated, 13 de diciembre | 232/248 | 92,9 % de 11.717 |
| Twitch por horas de visualización (30 días hasta 13 de diciembre) | 99/100 | 90,6 % de 5.239 |
| Twitch por canales en directo (30 días hasta 13 de diciembre) | 97/100 | 90,7 % de 5.299 |
| Juegos de Blizzard, mapa del sitio de EE. UU. | 11/12 | 92,3 % de 543 |
| Juegos de Activision, mapa del sitio de EE. UU. | 7/8 | 83,8 % de 357 |
| Epic most played, principios de diciembre | 92/97 | 89,7 % de 4.850 |
| Xbox most played, EE. UU. | 22/24 | 88,3 % de 1.193 |
| PS5 descargas, EE. UU. y Canada, noviembre | 18/20 | 86,8 % de 978 |
| PS5 descargas, Europa, noviembre | 19/20 | 87,9 % de 1.073 |
| Switch ventas acumuladas hasta septiembre | 8/10 | 78,4 % de 310 |
| Switch 2 ventas acumuladas hasta septiembre | 6/9 | 73,2 % de 179 |

No se han publicado en la información disponible resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada: el archivo ONNX ocupa 51,3 MiB, por lo que la huella de memoria es mínima (del orden de cientos de MB incluyendo buffers de activación con lotes pequeños); no se publican cifras exactas de VRAM.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT), incluidas NVIDIA A100, H100, L4, T4 y RTX 4090; el modelo es lo bastante pequeño como para que la GPU no sea un cuello de botella.
- GPU de consumo: sí, cabe con holgura en cualquier GPU de consumo moderna e incluso en iGPU con soporte de ONNX Runtime; también es viable en CPU.
- Opciones de despliegue: ONNX Runtime (ejecución directa o con `onnxruntime-server`), Funkbild (descarga automática de los tres archivos), y exportación a otros runtimes ONNX compatibles. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Top-1 (capturas) | Top-1 (clips de 4 fotogramas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alloy Game Classifier v2 Full (`zekurio/alloy-game-classifier-v2-full`) | no disponible (ONNX de 51,3 MiB en la model card de la familia) | 723 juegos | 90,99 % (dato de v1 Full) | 95,32 % (dato de v1 Full) | Apache-2.0 | Hugging Face, repo `zekurio/...` |
| Funkbild Game Classifier v1 Full (`elster-works/funkbild-game-classifier-v1-full`) | no disponible | 723 juegos | 90,99 % | 95,32 % | Apache-2.0 (según la model card) | Hugging Face, colección `elster-works/funkbild-game-classifiers` |
| Funkbild Game Classifier v1 Tiny (`elster-works/funkbild-game-classifier-v1`) | backbone menor; no disponible | mismas etiquetas | no disponible | no disponible | no disponible | Hugging Face |
| Funkbild Game Classifier v1 Nano (`elster-works/funkbild-game-classifier-v1-nano`) | backbone menor; no disponible | mismas etiquetas | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparativas con clasificadores de juegos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Las métricas publicadas están declaradas por el autor y marcadas como no verificadas (`verified: false`); conviene reproducirlas antes de usarlas en decisiones de producción.
- La model card adjunta corresponde a `funkbild-game-classifier-v1-full`, no al repositorio `zekurio/alloy-game-classifier-v2-full`; debe confirmarse que las métricas y el comportamiento descritos aplican a esta versión concreta.
- Cobertura incompleta de juegos: en las listas de catálogo evaluadas faltan títulos populares (por ejemplo R2 Online, ARK: Survival Ascended y Perfect World en Twitch; Warcraft Rumble y Call of Duty: Modern Warfare 2 Campaign Remastered en el mapa de Blizzard), y GTA V Enhanced comparte etiqueta con GTA V.
- Precisión más baja en catálogos de consola: 78,4 % en Switch, 73,2 % en Switch 2, 86,8 %–87,9 % en PS5 y 83,8 % en Activision, frente a más del 90 % en Steam y Twitch.
- Riesgo de confusión entre juegos visualmente parecidos, secuelas y franquicias con HUD similar; el rechazo por evidencia débil mitiga el problema, pero no lo elimina.
- `steamgriddb_id` está vacío para 23 de los 723 juegos y para clases que agrupan varios títulos (por ejemplo Pokémon Red y Blue); no debe usarse como identificador universal sin validación.
- Los índices de clase y los embeddings cambian entre revisiones: `model.onnx`, `labels.json` y `model_config.json` deben proceder siempre de la misma revisión, y las etiquetas deben emparejarse por *slug*.
- Los resultados por lista de catálogo corresponden a instantáneas de diciembre de 2026 y a reglas de emparejamiento concretas (AppID exacto en Steam, exclusión de utilidades, lanzadores, overlays y betas); no son directamente extrapolables a otros catálogos.
- Riesgo de deriva temporal: juegos nuevos o con cambios importantes de interfaz tras el entrenamiento no estarán cubiertos y pueden provocar rechazos o clasificaciones erróneas.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución y aviso de cambios; debe conservarse el aviso de licencia del backbone `timm/convnext_small.fb_in22k_ft_in1k` y de los datos de entrenamiento, cuyos términos no se detallan en la información disponible.
- No se documentan sesgos demográficos ni de otro tipo; al tratarse de un clasificador de imágenes de juegos, el riesgo principal es de cobertura y precisión, no de generación de contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zekurio/alloy-game-classifier-v2-full
- Modelo v1 Full de la familia: https://huggingface.co/elster-works/funkbild-game-classifier-v1-full
- Modelo v1 Tiny: https://huggingface.co/elster-works/funkbild-game-classifier-v1
- Modelo v1 Nano: https://huggingface.co/elster-works/funkbild-game-classifier-v1-nano
- Colección Funkbild Game Classifiers: https://huggingface.co/collections/elster-works/funkbild-game-classifiers-6b2a9f85add8bd4fbfcaf0d4
- Repositorio de Funkbild: https://github.com/elster-works/funkbild
- Matcher de juegos en Funkbild: https://github.com/elster-works/funkbild/blob/8c2b44624fa5d7d1ffa0b209833afa0a3a5fc8a1/server/internal/games/match.go
- Backbone base en `timm`: https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k
- Steam most played: https://store.steampowered.com/charts/mostplayed
- Steam250 reviews: https://steam250.com/reviews
- Steam250 top rated: https://steam250.com/top250
- TwitchMetrics por horas de visualización: https://www.twitchmetrics.net/games/viewership
- TwitchMetrics por canales en directo: https://www.twitchmetrics.net/games/played
- Mapa del sitio de Blizzard: https://www.blizzard.com/en-us/site-map
- Epic most played: https://store.epicgames.com/collection/most-played?lang=en-US
- Xbox most played: https://www.xbox.com/en-US/games/browse/Popular
- PS5 top downloads: https://blog.playstation.com/2026/12/07/playstation-store-november-2026s-top-downloads/
- Switch ventas de software: https://www.nintendo.co.jp/ir/en/finance/software/switch.html
- Switch 2 ventas de software: https://www.nintendo.co.jp/ir/en/finance/software/index.html
- SteamGridDB, ejemplo League of Legends: https://www.steamgriddb.com/game/1865

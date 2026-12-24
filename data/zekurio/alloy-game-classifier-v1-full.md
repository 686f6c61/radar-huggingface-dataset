# zekurio/alloy-game-classifier-v1-full

## Resumen

Alloy Game Classifier v1 Full (publicado bajo el ID `zekurio/alloy-game-classifier-v1-full`) es un clasificador de imágenes especializado en identificar videojuegos a partir de capturas de gameplay. Lo desarrolla el usuario zekurio sobre el backbone ConvNeXt Small preentrenado de `timm/convnext_small.fb_in22k_ft_in1k`, y se distribuye como modelo ONNX de 51,3 MiB con soporte de rechazo cuando la evidencia es débil. El modelo reconoce 723 juegos distintos, incluyendo títulos populares como League of Legends, Fortnite, Teamfight Tactics, Hearthstone, Diablo IV, StarCraft II, Escape from Tarkov o Call of Duty: Warzone.

El problema que resuelve es el etiquetado automático de capturas y clips en plataformas de contenido de videojuegos, donde la carga manual es inviable. Alcanza un 90,99% de top-1 en capturas individuales sobre el conjunto de test Funkbild v1 (35.479 imágenes) y un 95,32% de top-1 empleando agregación de cuatro fotogramas por clip (1.048 clips). Es relevante porque los clasificadores de este tipo publicados abiertamente con cobertura de 723 juegos y licencia Apache 2.0 no son comunes, y el empaquetado ONNX lo hace desplegable en servidores sin GPU.

El formato de pesos es exclusivamente ONNX Runtime (tres ficheros: `model.onnx`, `labels.json`, `model_config.json`), y el modelo está pensado para integrarse como backend de sugerencia de juego dentro de la aplicación Funkbild, aunque puede usarse de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt Small (backbone CNN moderno, base `timm/convnext_small.fb_in22k_ft_in1k`) |
| Parámetros totales | no disponible (el repo pesa 0,1 GB y el fichero ONNX son 51,3 MiB; el detalle de parámetros no se publica) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantización | no disponible (solo se distribuye el ONNX de 51,3 MiB) |
| Idiomas soportados | no disponible a nivel de texto; las etiquetas de clase están en inglés en su mayoría |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `labels.json`, `model_config.json`) |

## Arquitectura y entrenamiento

El modelo emplea un backbone ConvNeXt Small, una arquitectura de red convolucional pura que moderniza el diseño de ResNet tomando préstamos de transformers (convoluciones en profundidad con kernel 7x7, activación GELU, LayerNorm y estructura de etapas con profundidades 3-3-27-3). El backbone base es `timm/convnext_small.fb_in22k_ft_in1k`, preentrenado por Facebook/Meta en ImageNet-22k y afinado en ImageNet-1k. Sobre ese backbone se ha realizado un ajuste fino específico para clasificación de 723 clases de juego a partir de capturas de gameplay del catálogo Funkbild v1.

No se han publicado datos sobre el número de tokens (no aplica), la composición exacta del dataset de entrenamiento, ni si hubo etapas de RLHF o DPO. La model card indica únicamente que forma parte de una familia de tres modelos (Full, Tiny, Nano) con las mismas clases y backbones de distinto tamaño, y que existe una "receta de entrenamiento" referenciada en `evaluation/recipe.json`. No se detalla ninguna innovación técnica de decodificación especulativa u optimización de atención, ya que no corresponde a un modelo de lenguaje.

Una particularidad reseñable es la capacidad de **rechazo**: el modelo puede declinar ofrecer una sugerencia cuando la confianza es baja, lo que sugiere una calibración de la capa de salida o un umbral de confianza en postprocesado. La identificación de juegos se complementa con metadatos `steamgriddb_id` en `labels.json` para 700 de los 723 juegos, lo que facilita el enlazado a catálogos externos.

## Capacidades

- Clasificación de imágenes de gameplay en 723 clases de videojuego.
- Rechazo activo de sugerencia cuando la evidencia es débil (evita forzar una clase cuando la captura no es claramente reconocible).
- Agregación multi-fotograma opcional: el autor reporta que pasar de un frame a cuatro frames por clip eleva el top-1 del 90,99% al 95,32%.
- Inferencia vía ONNX Runtime, lo que permite despliegue en CPU o GPU sin depender de PyTorch en producción.
- Cubre los 73 juegos del prototipo original más 650 etiquetas nuevas, con fuerte cobertura de títulos de Steam, Twitch, Epic, Xbox, PlayStation y Blizzard/Activision.
- Soporte de integración con la aplicación Funkbild mediante la variable de entorno `FUNKBILD_ML_MODEL` o el ajuste de administración, y descarga automática de los tres ficheros (`model.onnx`, `labels.json`, `model_config.json`) desde un repositorio versionado (`@v1.0`).
- No ofrece detección de objetos, segmentación, OCR ni descripción de texto; su única salida es la clase de juego y la confianza asociada.

## Casos de uso

- **Organización automática de bibliotecas de capturas de jugadores**: un servicio recibe galerías de screenshots y etiqueta cada imagen con el nombre del juego correspondiente. El top-1 del 90,99% es suficiente para una categorización con revisión manual esporádica, y el rechazo ayuda a no asignar juegos erróneos a imágenes que no sean de gameplay.
- **Sugerencia de juego en plataformas de clips**: al subir un clip, muestrear cuatro fotogramas y agregar las predicciones eleva el top-1 al 95,32%, lo que permite autocompletar el campo "game" en interfaces de publicación sin interacción del usuario.
- **Moderación y clasificación de contenido por categoría de juego**: en un foro o servidor comunitario, el modelo permite filtrar publicaciones de imágenes por juego (por ejemplo, restringir contenido de un título concreto o redirigir a subforos específicos) sin modelos generativos.
- **Analítica de catálogos de streaming de juegos**: los datos de cobertura de la model card (90/91 en Steam most played, 99/100 en Twitch por horas vistas) indican que el modelo sirve para estimar qué juegos dominan un corpus de capturas de una plataforma y segmentar audiencias.
- **Análisis de datasets audiovisuales**: investigación en comunicación digital y estudios de comunidades gamer pueden usar el modelo para clasificar miles de capturas en minutos cuando el reconocimiento exacto (juego concreto) sea necesario frente a categorías genéricas.
- **Integración en pipelines de catalogación de contenidos**: con ONNX Runtime se puede incorporar en un servicio HTTP o worker de cola que procese lotes de imágenes a bajo coste, ya que el modelo de 51,3 MiB cabe en memoria en máquinas modestas y no exige GPU.
- **Motor de búsqueda visual de juegos**: usando la salida del clasificador como filtro previo, un buscador puede sugerir el juego al usuario a partir de una captura para que este confirme o busque más información.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados externamente, `verified: false`) son los siguientes:

| Tarea | Conjunto de evaluación | Métrica | Valor |
|---|---|---|---|
| Clasificación de gameplay | Funkbild v1 held-out screenshots (723 juegos, 35.479 imágenes) | Single-frame top-1 | 0,90989 |
| Clasificación de gameplay | Funkbild v1 held-out screenshots (723 juegos) | Single-frame top-5 | 0,956763 |
| Clasificación de gameplay | Funkbild v1 held-out screenshots (723 juegos) | Macro F1 | 0,902529 |
| Clasificación de gameplay | Funkbild v1 held-out clips (1.048 clips, 4 fotogramas cada uno) | Four-frame top-1 | 0,953244 |

El autor también reporta una precisión global del 90,99% sobre las 35.479 imágenes y 999 de 1.048 clips identificados correctamente, coherentes con las métricas de la tabla.

Cobertura por catálogo (según la model card, snapshot de diciembre de 2026), con la precisión de v1 Full sobre las capturas filtradas de los juegos cubiertos:

| Catálogo | Etiquetas cubiertas (v1 / total) | Precisión v1 Full |
|---|---|---|
| Steam most played | 90/91 | 90,6% de 5.067 |
| Steam 250 most reviewed | 241/247 | 91,2% de 13.077 |
| Steam 250 top rated | 232/248 | 92,9% de 11.717 |
| Twitch por horas vistas | 99/100 | 90,6% de 5.239 |
| Twitch por canales activos | 97/100 | 90,7% de 5.299 |
| Blizzard (site map US) | 11/12 | 92,3% de 543 |
| Activision (site map US) | 7/8 | 83,8% de 357 |
| Epic most played | 92/97 | 89,7% de 4.850 |
| Xbox most played (US) | 22/24 | 88,3% de 1.193 |
| PS5 downloads (US y Canadá) | 18/20 | 86,8% de 978 |
| PS5 downloads (Europa) | 19/20 | 87,9% de 1.073 |
| Switch lifetime sales (sept) | 8/10 | 78,4% de 310 |
| Switch 2 lifetime sales (sept) | 6/9 | 73,2% de 179 |

No se han publicado resultados comparativos frente a otros clasificadores de gameplay de terceros en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la model card. Por las dimensiones del fichero ONNX (51,3 MiB) y la arquitectura ConvNeXt Small, el coste de memoria debería ser muy bajo, del orden de unos cientos de MiB overhead de runtime más la activación de una imagen; no se publican cifras exactas.
- **GPU recomendadas**: no se especifican. Al ser un modelo de 51,3 MiB en ONNX, es compatible con cualquier GPU con soporte ONNX Runtime (CUDA o ROCm) y también con CPU.
- **Cabe en GPU consumer**: sí, por tamano del artefacto cualquier GPU consumer moderna (RTX 3060 en adelante e incluso integradas) puede ejecutar inferencia sin problemas de capacidad de memoria, aunque no hay benchmark publicado.
- **Opciones de despliegue**: ONNX Runtime (runtime oficial implícito por la librería declarada), integración en la aplicación Funkbild que descarga `model.onnx`, `labels.json` y `model_config.json`. No se mencionan soporte de llama.cpp, vLLM, Ollama ni Hugging Face TGI, que no son aplicables a este tipo de modelo clasificador.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

El autor publica dos variantes más de la misma familia con las mismas 723 etiquetas y distintos backbones. No se conocen comparativas con clasificadores de gameplay de otros autores en la información disponible.

| Modelo | Backbone | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| `zekurio/alloy-game-classifier-v1-full` (esta ficha) | ConvNeXt Small | 723 | Apache 2.0 | ONNX en HF, 51,3 MiB |
| `elster-works/funkbild-game-classifier-v1` (Tiny) | Backbone menor (no especificado) | 723 | Apache 2.0 (según colección) | HF |
| `elster-works/funkbild-game-classifier-v1-nano` (Nano) | Backbone mínimo (no especificado) | 723 | Apache 2.0 (según colección) | HF |
| `elster-works/funkbild-game-classifier-poc` (prototipo) | Mismo ConvNeXt Small | 73 | no disponible | HF |

El modelo base `timm/convnext_small.fb_in22k_ft_in1k` es público y está bajo licencia de Hugging Face/timm para uso general, lo que permite auditar el backbone sin restricciones adicionales.

## Limitaciones y advertencias

- **Sesgo de catálogo**: el modelo se entrenó sobre juegos presentes en catálogos occidentales (Steam, Twitch, Epic, Xbox, PlayStation, Blizzard, Activision, Nintendo). Coberturas como Switch (8/10) o PS5 Europa (19/20) son menores, y juegos indie o regiones asiáticas pueden estar infrarrepresentados.
- **Riesgo de confusión entre juegos similares**: con 723 clases y top-1 del 90,99%, existe un 9% aproximado de errores en capturas individuales. La agregación de cuatro fotogramas reduce el error al 4,68%, pero no lo elimina.
- **Rechazo condicionado a un umbral**: la capacidad de rechazo depende de un umbral no publicado; sin acceso al código de postprocesado de Funkbild, el comportamiento exacto en casos límite puede ser difícil de reproducir.
- **Clases combinadas**: el autor advierte que algunas clases agrupan varios juegos (por ejemplo, GTA V y GTA V Enhanced comparten etiqueta), lo que puede generar resultados ambiguos en analíticas finas.
- **Versionado estricto**: la model card insiste en emparejar `model.onnx`, `labels.json` y `model_config.json` de la misma revisión; los índices de clase y embeddings cambian entre versiones. Para fijar una revisión, usar `@v1.0`.
- **No es un modelo generativo**: no responde a preguntas sobre la imagen, no genera texto, no describe escenas y no detecta elementos dentro de la captura; no debe usarse como alternativa a un VLM.
- **Idioma**: pese a la licencia Apache 2.0, no hay garantías sobre la aparición de texto no inglés en las etiquetas ni sobre la sensibilidad cultural de los catálogos.
- **Datos de benchmark no verificados**: las métricas son declaradas por el autor con `verified: false`; no hay publicación independiente ni revisión por pares.
- **Licencia**: Apache 2.0 permite uso comercial y modificación, con las obligaciones estándar de atribución y cesión de patentes; no se han declarado restricciones adicionales.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/zekurio/alloy-game-classifier-v1-full
- Variante Tiny: https://huggingface.co/elster-works/funkbild-game-classifier-v1
- Variante Nano: https://huggingface.co/elster-works/funkbild-game-classifier-v1-nano
- Prototipo original (73 juegos): https://huggingface.co/elster-works/funkbild-game-classifier-poc/tree/d3e1d674dc0a7bffe07274c63bd7aaa06519d93f
- Colección Funkbild Game Classifiers: https://huggingface.co/collections/elster-works/funkbild-game-classifiers-6b2a9f85add8bd4fbfcaf0d4
- Aplicación Funkbild (GitHub): https://github.com/elster-works/funkbild
- Backbone base: https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k
- Steam most played (datos de cobertura): https://store.steampowered.com/charts/mostplayed
- Steam 250 most reviewed: https://steam250.com/reviews
- Steam 250 top rated: https://steam250.com/top250
- Twitch metrics (viewership): https://www.twitchmetrics.net/games/viewership
- Twitch metrics (played): https://www.twitchmetrics.net/games/played
- Blizzard site map: https://www.blizzard.com/en-us/site-map
- Epic Games most played: https://store.epicgames.com/collection/most-played?lang=en-US
- Xbox most played (US): https://www.xbox.com/en-US/games/browse/Popular
- PS5 top downloads (noviembre 2026): https://blog.playstation.com/2026/12/07/playstation-store-november-2026s-top-downloads/
- Nintendo Switch software sales: https://www.nintendo.co.jp/ir/en/finance/software/switch.html
- Nintendo Switch 2 software sales: https://www.nintendo.co.jp/ir/en/finance/software/index.html
- Ficheros de evaluación referenciados por el autor (dentro del repo): `evaluation/benchmarks.json`, `evaluation/games.csv`, `evaluation/recipe.json`
- SteamGridDB (para enlazar juegos por ID): https://www.steamgriddb.com/

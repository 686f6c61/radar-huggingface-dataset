# zekurio/alloy-game-classifier-v1

## Resumen

Alloy Game Classifier v1 (denominado internamente Funkbild Game Classifier v1 Tiny) es un modelo de clasificacion de imagenes basado en ConvNeXt Tiny, desarrollado por el usuario zekurio y orientado a la identificacion automatica de videojuegos a partir de capturas de pantalla o fotogramas de clips de gameplay. Forma parte del proyecto Funkbild, una herramienta open source que sugiere que juego aparece en un clip subido por el usuario.

El modelo reconoce 723 juegos distintos y esta empaquetado en formato ONNX (30,0 MiB) para inferencia con onnxruntime, lo que facilita su despliegue en entornos CPU sin necesidad de GPU. Se deriva del checkpoint timm/convnext_tiny.in12k_ft_in1k y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Su relevancia actual radica en que resuelve un problema concreto de clasificacion visual de alta granularidad (723 clases con apariencia muy similar entre si) con un modelo de apenas 30 MiB, demostrando que un backbone ConvNeXt Tiny ajustado puede alcanzar un 90,3% de top-1 en capturas individuales y un 94,8% cuando se agregan cuatro fotogramas por clip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt Tiny (backbone timm/convnext_tiny.in12k_ft_in1k) |
| Parametros totales | no disponible (el backbone ConvNeXt Tiny ronda los 28 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion por imagen) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el tag base_model:quantized sugiere cuantizacion, sin detalle del esquema) |
| Idiomas soportados | no disponible (clasificacion visual, sin componente textual) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (model.onnx, acompanado de labels.json y model_config.json) |

## Arquitectura y entrenamiento

El modelo emplea un backbone ConvNeXt Tiny, una red convolucional moderna que incorpora diseno inspirado en transformers (kernels grandes 7x7, normalizacion LayerNorm y activaciones GELU). El checkpoint base timm/convnext_tiny.in12k_ft_in1k fue preentrenado en ImageNet-12k y ajustado posteriormente en ImageNet-1k, lo que proporciona una representacion visual robusta antes del ajuste fino sobre el dominio de capturas de videojuegos.

El ajuste fino se realizo sobre el dataset Funkbild v1, que cubre 723 juegos (los 73 del prototipo original mas 650 anadidos). El modelo se exporta a ONNX para inferencia con onnxruntime y es capaz de rechazar una sugerencia cuando la evidencia es debil (mecanismo de rechazo por umbral de confianza). No se dispone de informacion detallada sobre el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas como aumento de datos o destilacion. El autor publica un archivo evaluation/recipe.json con la receta de entrenamiento, pero su contenido no esta incluido en la informacion proporcionada.

## Capacidades

- Clasificacion de imagenes de gameplay en 723 clases de videojuegos.
- Identificacion a partir de una sola captura de pantalla (top-1 del 90,3% en el conjunto de evaluacion).
- Agregacion multi-fotograma: con cuatro fotogramas por clip la precision top-1 sube al 94,8%.
- Rechazo de sugerencias: el modelo puede declinar una prediccion cuando la confianza es baja.
- Salida top-5 para desambiguacion entre juegos visualmente similares (95,0% de acierto en top-5).
- Integracion con la aplicacion Funkbild mediante ajuste de administracion o variable de entorno FUNKBILD_ML_MODEL.
- Inferencia en CPU via onnxruntime, sin requerir GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un clasificador de vision puro).

## Casos de uso

- Sugerencia automatica de juego en Funkbild: al subir un clip, el modelo clasifica los fotogramas y propone el titulo mas probable, con opcion de rechazar si la confianza es insuficiente. Su tamano de 30 MiB permite ejecutarlo en el servidor del propio usuario.
- Moderacion y etiquetado de contenido en plataformas de streaming: permite etiquetar automaticamente clips de gameplay por juego para organizar catalogos, recomendar contenido o filtrar por titulo.
- Analitica de audiencia para creadores: clasificar clips historicos para construir estadisticas de que juegos aparecen en un canal o en un periodo, usando el modo multi-fotograma para reducir errores.
- Indexacion de bibliotecas de capturas: un usuario con miles de screenshots puede clasificarlas por juego para organizarlas o buscarlas, aprovechando la salida top-5 cuando hay ambiguedad.
- Deteccion de juegos en datasets de investigacion: etiquetar automaticamente corpus de imagenes de videojuegos para estudios de vision por computador o de comportamiento de jugadores.
- Filtrado previo en pipelines de computer vision: como etapa de bajo coste en CPU que descarta o etiqueta imagenes antes de pasar a modelos mas pesados, gracias a su huella de 30 MiB y a la ausencia de dependencia de GPU.
- Verificacion de cumplimiento en torneos o eventos: comprobar automaticamente que las capturas enviadas corresponden al juego declarado, con el mecanismo de rechazo como salvaguarda ante imagenes no reconocidas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, verified: false):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Gameplay classification | Funkbild v1 held-out screenshots (723 games) | Single-frame top-1 | 0,903069 |
| Gameplay classification | Funkbild v1 held-out screenshots (723 games) | Single-frame top-5 | 0,95045 |
| Gameplay classification | Funkbild v1 held-out screenshots (723 games) | Macro F1 | 0,895442 |
| Gameplay classification | Funkbild v1 held-out clips (1048 clips, 4 frames each) | Four-frame top-1 | 0,947519 |

Datos adicionales de cobertura y precision por catalogo (segun la model card):

| Catalogo (snapshot 2026) | Etiquetas prototipo | Etiquetas v1 | Precision v1 Tiny en capturas |
|---|---:|---:|---:|
| Steam most played, 12 dic | 42/91 | 90/91 | 89,5% de 5.067 |
| Steam 250 most reviewed, 13 dic | 63/247 | 241/247 | 90,2% de 13.077 |
| Steam 250 top rated, 13 dic | 34/248 | 232/248 | 91,9% de 11.717 |
| Twitch por horas de visionado, 30 dias hasta 13 dic | 28/100 | 99/100 | 89,6% de 5.239 |
| Twitch por canales en directo, 30 dias hasta 13 dic | 35/100 | 97/100 | 89,6% de 5.299 |
| Blizzard games, US site map | 2/12 | 11/12 | 91,5% de 543 |
| Activision games, US site map | 0/8 | 7/8 | 84,9% de 357 |
| Epic most played, principios de diciembre | 19/97 | 92/97 | 88,9% de 4.850 |
| Xbox most played, US | 9/24 | 22/24 | 87,3% de 1.193 |
| PS5 downloads, US y Canada, noviembre | 4/20 | 18/20 | 84,7% de 978 |
| PS5 downloads, Europa, noviembre | 5/20 | 19/20 | 85,4% de 1.073 |
| Switch lifetime sales hasta septiembre | 0/10 | 8/10 | 75,5% de 310 |
| Switch 2 lifetime sales hasta septiembre | 0/9 | 6/9 | 73,7% de 179 |

En clips reales de los juegos originales del prototipo, v1 Tiny identifico 215 de 228 al primer intento, frente a 203 del prototipo. El prototipo supero a Tiny en su prueba original de capturas.

## Requisitos de hardware

- El archivo ONNX pesa 30,0 MiB, por lo que la VRAM/RAM necesaria para inferencia es muy reducida (del orden de cientos de MB incluyendo el runtime).
- No requiere GPU: el autor indica que se ejecuta en CPU con onnxruntime; v1 Nano es aun mas rapido en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en equipos sin GPU dedicada.
- Despliegue: onnxruntime es el runtime de referencia; la integracion principal es la aplicacion Funkbild, que descarga model.onnx, labels.json y model_config.json en el primer uso.
- Latencia y throughput: no disponibles en la informacion proporcionada (el autor solo menciona cualitativamente que v1 Nano fue mas rapido en CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alloy Game Classifier v1 Tiny (este modelo) | ConvNeXt Tiny (cifra exacta no disponible) | 723 juegos | Imagen individual o 4 fotogramas por clip | Apache 2.0 | ONNX, 30,0 MiB |
| Funkbild Game Classifier v1 Full | ConvNeXt Small | 723 juegos | Imagen individual o multi-fotograma | no disponible | Hugging Face (elster-works) |
| Funkbild Game Classifier v1 Nano | no disponible | 723 juegos | Imagen individual o multi-fotograma | no disponible | Hugging Face (elster-works) |
| Funkbild Game Classifier POC (prototipo) | ConvNeXt Small | 73 juegos | Imagen individual | no disponible | Hugging Face (elster-works) |

Los tres modelos v1 cubren los mismos 723 juegos. v1 Full usa el mismo backbone ConvNeXt Small que el prototipo; v1 Nano tiene una descarga menor y fue mas rapido en CPU. No se dispone de cifras de parametros, licencia ni benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (verified: false).
- Cobertura incompleta: faltan etiquetas para R2 Online, ARK: Survival Ascended y Perfect World (listas de Twitch) y para Warcraft Rumble y Call of Duty: Modern Warfare 2 Campaign Remastered (mapa de Blizzard). Grand Theft Auto V Enhanced comparte la etiqueta de GTA V, por lo que su AppID cuenta como no emparejado en Steam.
- La precision cae en juegos de Nintendo Switch (75,5% y 73,7% en los catalogos evaluados), probablemente por menor representacion en el dataset.
- Riesgo de confusion entre juegos visualmente similares de una misma saga o genero; el top-5 y la agregacion multi-fotograma mitigan parcialmente este problema.
- El mecanismo de rechazo puede producir falsos negativos cuando la evidencia es debil pero correcta.
- Los indices de clase y los embeddings son especificos de cada modelo: no se deben mezclar labels.json, model_config.json y model.onnx de revisiones distintas. El emparejamiento de etiquetas entre versiones debe hacerse por slug.
- Si Funkbild tiene cacheado el prototipo de 73 juegos bajo el mismo ID de repositorio, hay que seleccionar la revision v1.0 para descargar la version de 723 juegos en una carpeta de cache separada.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento (posible sobrerrepresentacion de juegos populares de PC y consolas occidentales).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zekurio/alloy-game-classifier-v1
- Repositorio del proyecto Funkbild: https://github.com/elster-works/funkbild
- Prototipo original (73 juegos): https://huggingface.co/elster-works/funkbild-game-classifier-poc/tree/d3e1d674dc0a7bffe07274c63bd7aaa06519d93f
- Modelo v1 Full: https://huggingface.co/elster-works/funkbild-game-classifier-v1-full#choosing-a-v1-model
- Modelo v1 Nano: https://huggingface.co/elster-works/funkbild-game-classifier-v1-nano
- Coleccion de clasificadores Funkbild: https://huggingface.co/collections/elster-works/funkbild-game-classifiers-6b2a9f85add8bd4fbfcaf0d4
- Resultados por juego (evaluation/games.csv): https://huggingface.co/zekurio/alloy-game-classifier-v1/blob/main/evaluation/games.csv
- Benchmarks (evaluation/benchmarks.json): https://huggingface.co/zekurio/alloy-game-classifier-v1/blob/main/evaluation/benchmarks.json
- Receta de entrenamiento (evaluation/recipe.json): https://huggingface.co/zekurio/alloy-game-classifier-v1/blob/main/evaluation/recipe.json
- Backbone base: https://huggingface.co/timm/convnext_tiny.in12k_ft_in1k

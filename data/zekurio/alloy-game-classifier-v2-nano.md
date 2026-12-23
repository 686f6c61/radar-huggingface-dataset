# zekurio/alloy-game-classifier-v2-nano

## Resumen

Alloy Game Classifier v2 Nano (identificador `zekurio/alloy-game-classifier-v2-nano`) es un clasificador de imágenes basado en ConvNeXt Nano, derivado del backbone preentrenado `timm/convnext_nano.in12k` y exportado a ONNX para su ejecución con ONNX Runtime. Su tarea es identificar el videojuego que aparece en una captura de pantalla o en un fotograma de un clip de gameplay, devolviendo una etiqueta entre un catálogo de 723 juegos y pudiendo rechazar la sugerencia cuando la evidencia es débil.

El modelo está pensado para integrarse en Funkbild, una aplicación que sugiere un juego a partir de un clip subido por el usuario. La versión Nano se caracteriza por su tamaño reducido (el archivo ONNX ocupa unos 16,7 MiB), lo que permite inferencia en CPU y despliegue en entornos con recursos limitados sin necesidad de GPU dedicada. Es relevante porque demuestra que un clasificador de 723 clases puede alcanzar alrededor del 89 % de top-1 en capturas individuales con un backbone de menos de 20 MiB.

La ficha se basa en la información pública disponible en Hugging Face y en la model card del autor. La model card describe internamente la versión como `funkbild-game-classifier-v1-nano`, por lo que las métricas declaradas corresponden a esa nomenclatura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt Nano (backbone `timm/convnext_nano.in12k`), exportado a ONNX |
| Parametros totales | no disponible (el archivo ONNX ocupa 16,7 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (el tag `base_model:quantized` indica que el backbone de origen es una variante cuantizada; no se detalla el esquema) |
| Idiomas soportados | no disponible (clasificación de imágenes; las etiquetas son nombres de juegos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, acompañado de `labels.json` y `model_config.json`) |

## Arquitectura y entrenamiento

El modelo emplea una red convolucional ConvNeXt en su variante Nano, partiendo del checkpoint `timm/convnext_nano.in12k` (preentrenado en ImageNet-12k). Sobre ese backbone se ha realizado un ajuste fino para clasificación de gameplay en 723 clases, una por videojuego. El resultado se exporta a ONNX para inferencia con ONNX Runtime, lo que facilita el despliegue en servidores y entornos sin GPU.

La model card no detalla el número de tokens, la composición exacta del dataset de entrenamiento ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables a un clasificador de imágenes). Sí se indica que el catálogo de 723 juegos amplía los 73 del prototipo original con 650 etiquetas nuevas, y que el modelo puede rechazar una sugerencia cuando la evidencia es débil. La evaluación se realizó sobre capturas y clips reservados del conjunto Funkbild v1.

## Capacidades

- Clasificación de imágenes de gameplay en 723 clases de videojuegos.
- Clasificación a nivel de fotograma individual y agregación a nivel de clip (evaluación con cuatro fotogramas por clip).
- Rechazo de sugerencias cuando la confianza es baja (mecanismo de abstención).
- Salida de etiquetas mediante `labels.json`, con identificadores `steamgriddb_id` para 700 de los 723 juegos, lo que permite mapear juegos entre tiendas.
- Inferencia mediante ONNX Runtime, con soporte para ejecución en CPU.
- No dispone de capacidades de generación de texto, razonamiento, tool calling ni agentes; es exclusivamente un clasificador de imágenes.

## Casos de uso

- Sugerencia automática de juego en Funkbild: al subir un clip, el modelo clasifica los fotogramas y propone el juego correspondiente, con opción de abstenerse si la evidencia es débil, integrándose mediante la variable de entorno `FUNKBILD_ML_MODEL` o la configuración de administración.
- Moderación y etiquetado de contenido en plataformas de clips: clasificar automáticamente vídeos de gameplay para asignar categorías de juego y facilitar la búsqueda y el filtrado.
- Organización de bibliotecas de capturas: etiquetar automáticamente colecciones de screenshots por juego para su archivado y recuperación.
- Analítica de catálogo en tiendas o agregadores: detectar qué juegos aparecen en capturas de usuarios para medir popularidad o cobertura de catálogo.
- Detección de juegos en transmisiones en directo: clasificar fotogramas de streams para identificar el título emitido y enlazarlo con metadatos.
- Enriquecimiento de datasets de visión: generar etiquetas preliminares de juego sobre grandes volúmenes de imágenes para su posterior revisión humana.
- Filtrado previo en pipelines de contenido: descartar o enrutar imágenes que no correspondan a gameplay antes de pasarlas a modelos más costosos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| Top-1 por fotograma individual | 0,8925 | Funkbild v1 held-out screenshots (723 juegos) |
| Top-5 por fotograma individual | 0,94594 | Funkbild v1 held-out screenshots (723 juegos) |
| Macro F1 | 0,884925 | Funkbild v1 held-out screenshots (723 juegos) |
| Top-1 con cuatro fotogramas | 0,948473 | Funkbild v1 held-out clips (1048 clips, cuatro fotogramas cada uno) |

La model card también reporta cobertura y precisión por listas de catálogo (Steam, Twitch, Blizzard, Activision, Epic, Xbox, PlayStation y Nintendo), con exactitudes de primer intento que oscilan entre el 72,1 % y el 91,2 % según la lista. Además, en clips reales de los juegos originales, la versión Nano identificó 218 de 228 en el primer intento, frente a 203 del prototipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo ONNX de 16,7 MiB permite inferencia en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; al ser un modelo ConvNeXt Nano exportado a ONNX, puede ejecutarse en cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) y también en CPU.
- Cabe en GPU de consumo: sí, con un consumo de memoria muy reducido; no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (biblioteca `onnx`), integración directa en Funkbild.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Clases | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alloy Game Classifier v2 Nano | ONNX de 16,7 MiB, backbone ConvNeXt Nano | 723 juegos | Imagen (fotograma o clip de 4 fotogramas) | Apache 2.0 | Hugging Face (`zekurio/alloy-game-classifier-v2-nano`) |
| Funkbild Game Classifier v1 Tiny | no disponible | 723 juegos | Imagen | no disponible en la información | Hugging Face (`elster-works/funkbild-game-classifier-v1`) |
| Funkbild Game Classifier v1 Full | backbone ConvNeXt Small | 723 juegos | Imagen | no disponible en la información | Hugging Face (`elster-works/funkbild-game-classifier-v1-full`) |
| Prototipo Funkbild (POC) | no disponible | 73 juegos | Imagen | no disponible en la información | Hugging Face (`elster-works/funkbild-game-classifier-poc`) |

La model card indica que v1 Tiny obtuvo mayor precisión en capturas individuales y que v1 Full emplea el mismo backbone ConvNeXt Small que el prototipo. No se dispone de datos comparativos de parámetros ni de licencias de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Las métricas declaradas están marcadas como no verificadas (`verified: false`) en el model-index.
- El catálogo de 723 juegos no cubre todos los títulos: faltan etiquetas separadas para algunos juegos de las listas de Twitch (R2 Online, ARK: Survival Ascended, Perfect World) y del mapa de Blizzard (Warcraft Rumble y Call of Duty: Modern Warfare 2 Campaign Remastered).
- Grand Theft Auto V Enhanced comparte etiqueta con GTA V, por lo que su AppID cuenta como no emparejado en Steam.
- Los índices de clase y los embeddings son específicos de cada versión del modelo; las etiquetas deben emparejarse por slug entre versiones.
- Deben mantenerse juntos `model.onnx`, `labels.json` y `model_config.json` de la misma revisión.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica como tal en un clasificador, pero sí existe riesgo de clasificación errónea en capturas ambiguas o poco representativas) ni sobre el rendimiento en juegos poco frecuentes o con interfaz muy similar.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución correspondiente.
- La model card no documenta el esquema de cuantización ni el proceso de entrenamiento en detalle, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zekurio/alloy-game-classifier-v2-nano
- Backbone base: https://huggingface.co/timm/convnext_nano.in12k
- Repositorio Funkbild: https://github.com/elster-works/funkbild
- Prototipo original: https://huggingface.co/elster-works/funkbild-game-classifier-poc
- Modelo v1 Full: https://huggingface.co/elster-works/funkbild-game-classifier-v1-full
- Modelo v1 Tiny: https://huggingface.co/elster-works/funkbild-game-classifier-v1
- Colección de clasificadores Funkbild: https://huggingface.co/collections/elster-works/funkbild-game-classifiers-6b2a9f85add8bd4fbfcaf0d4
- Datos de benchmarks: `evaluation/benchmarks.json` (referenciado en la model card)
- Resultados por juego: `evaluation/games.csv` (referenciado en la model card)
- Receta de entrenamiento: `evaluation/recipe.json` (referenciado en la model card)

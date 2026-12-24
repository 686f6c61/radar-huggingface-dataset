# zekurio/alloy-game-classifier-v1-nano

## Resumen

Alloy Game Classifier v1 Nano (publicado como `zekurio/alloy-game-classifier-v1-nano`, y referido en la model card como Funkbild Game Classifier v1 Nano) es un clasificador de imágenes que identifica el videojuego presente en una captura o fotograma de gameplay. Lo mantiene el autor zekurio dentro del proyecto Funkbild, una herramienta que sugiere un juego a partir de un clip subido por el usuario. El modelo reconoce 723 juegos distintos y puede rechazar la sugerencia cuando la evidencia visual es débil.

Técnicamente es un ConvNeXt Nano ajustado a partir del backbone preentrenado `timm/convnext_nano.in12k` y exportado a ONNX para su ejecución con ONNX Runtime. El artefacto pesa unos 16,7 MiB, lo que lo hace apto para inferencia en CPU o en hardware modesto. La versión Nano no es la más precisa por fotograma de la familia v1 (Tiny y Full obtienen mejores resultados en capturas individuales), pero al agregar cuatro fotogramas por clip alcanza un 94,85 % de acierto top-1.

Su relevancia actual reside en que cubre el catálogo de juegos más populares de Steam, Twitch, Epic, Xbox, PlayStation, Nintendo, Blizzard y Activision con un modelo de menos de 17 MB, bajo licencia Apache 2.0 y con un formato de despliegue sencillo. Es un ejemplo de modelo pequeño, especializado y de código abierto pensado para integrarse en un producto concreto en lugar de competir en benchmarks generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt Nano (CNN modernizada, red residual convolucional) |
| Parametros totales | no disponible (el backbone base es `timm/convnext_nano.in12k`; no se declara el recuento exacto tras el ajuste) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX, sin variantes de cuantización declaradas) |
| Idiomas soportados | no disponible (la tarea es de clasificación visual; las etiquetas son nombres de juegos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, junto con `labels.json` y `model_config.json`) |

## Arquitectura y entrenamiento

El modelo se basa en ConvNeXt Nano, la variante pequeña de la familia ConvNeXt, una arquitectura convolucional que adopta decisiones de diseño propias de los transformers (convoluciones depthwise de kernel grande, normalización LayerNorm, activación GELU y menos etapas con más canales por etapa). El punto de partida es el checkpoint `timm/convnext_nano.in12k` y el ajuste se ha realizado sobre el conjunto de datos Funkbild v1, que cubre 723 clases de juegos, incluidas las 73 del prototipo original y 650 clases nuevas.

La model card no detalla el número de tokens ni el proceso de entrenamiento (no se menciona RLHF, DPO ni decodificación especulativa, que por otra parte no aplican a un clasificador). Sí se documenta la receta de entrenamiento en el archivo `evaluation/recipe.json` y los resultados por juego en `evaluation/games.csv`, ambos enlazados desde la model card. El modelo opera por fotograma y, según la documentación, agrega información de hasta cuatro fotogramas por clip para producir la predicción final, lo que explica la diferencia sustancial entre la precisión por fotograma (89,25 % top-1) y por clip (94,85 % top-1).

Una innovación operativa destacable es el mecanismo de rechazo: el modelo puede declinar la sugerencia cuando la confianza es baja, de modo que Funkbild no fuerza una etiqueta errónea. Además, las etiquetas incluyen `steamgriddb_id` para 700 de los 723 juegos, lo que permite mapear los juegos entre tiendas y catálogos externos, y la model card advierte de que los índices de clase y los embeddings son específicos de cada versión del modelo, por lo que las etiquetas deben cruzarse entre versiones por slug y no por índice.

## Capacidades

- Clasificación de imágenes de gameplay en 723 clases de videojuegos.
- Predicción por fotograma individual con top-1 y top-5 (89,25 % y 94,59 % respectivamente sobre capturas de prueba).
- Agregación de cuatro fotogramas por clip para aumentar la precisión hasta el 94,85 % top-1.
- Rechazo de la sugerencia cuando la evidencia visual es insuficiente.
- Cobertura de títulos populares: League of Legends, Fortnite, Teamfight Tactics, Hearthstone, Diablo IV, StarCraft II, ARC Raiders, Escape from Tarkov, Call of Duty: Warzone, entre otros.
- Etiquetas con `steamgriddb_id` para 700 de los 723 juegos, útil para emparejar títulos entre tiendas.
- Ejecución en ONNX Runtime, sin dependencias de frameworks de deep learning pesados.
- No dispone de capacidades de generación de texto, tool calling, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Sugerencia de juego en Funkbild: el modelo es el componente por defecto recomendado para el flujo de subida de clips. Un usuario sube un fragmento de gameplay y el modelo devuelve el juego candidato o lo rechaza si la confianza es baja.
- Clasificación y etiquetado automático de bibliotecas de vídeos: para archivos de grabaciones o transmisiones, ejecutar el modelo sobre varios fotogramas por vídeo permite asignar automáticamente el título sin intervención manual, aprovechando la mejora de precisión al agregar cuatro fotogramas.
- Moderación y organización de contenido en comunidades: identificar qué juego se juega en un vídeo enviado por un usuario permite enrutar el contenido al canal o sección correcta de un foro, Discord o plataforma de vídeo.
- Analítica de audiencia y tendencias: combinado con metadatos de transmisión, el clasificador permite medir qué juegos aparecen en directo y cuánto tiempo se dedica a cada uno, alimentando informes de popularidad.
- Búsqueda visual de juegos: en una tienda o catálogo, permitir que el usuario suba una captura y recupere la ficha del juego correspondiente, usando el `steamgriddb_id` para enlazar con bases de datos externas.
- Detección de duplicados o contenido inapropiado en pipelines de ingestión: antes de almacenar material de vídeo, clasificarlo por juego permite descartar duplicados o aplicar políticas específicas por título.
- Integración en sistemas de recomendación: en un motor de recomendaciones, clasificar los clips consumidos por un usuario refina sus perfiles de interés sin necesidad de etiquetado manual previo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, `verified: false` en la mayoría de las métricas):

| Conjunto de prueba | Métrica | Valor |
|---|---|---|
| Funkbild v1, capturas reservadas (723 juegos) | Single-frame top-1 | 89,25 % |
| Funkbild v1, capturas reservadas (723 juegos) | Single-frame top-5 | 94,59 % |
| Funkbild v1, capturas reservadas (723 juegos) | Macro F1 | 88,49 % |
| Funkbild v1, clips reservados (1048 clips, 4 fotogramas cada uno) | Four-frame top-1 | 94,85 % |

Precisión del modelo Nano por catálogo (capturas reservadas de los juegos que el modelo v1 cubre en cada lista):

| Catálogo (instantánea de 2026) | Jugos v1 cubiertos | Precisión top-1 por captura |
|---|---:|---:|
| Steam más jugados (12 de diciembre) | 90/91 | 88,5 % de 5.067 |
| Steam 250 más reseñados (13 de diciembre) | 241/247 | 89,1 % de 13.077 |
| Steam 250 mejor valorados (13 de diciembre) | 232/248 | 91,2 % de 11.717 |
| Twitch por horas de visualización (30 días hasta el 13 de diciembre) | 99/100 | 88,5 % de 5.239 |
| Twitch por canales en directo (30 días hasta el 13 de diciembre) | 97/100 | 88,5 % de 5.299 |
| Juegos de Blizzard (mapa del sitio de EE. UU.) | 11/12 | 90,8 % de 543 |
| Juegos de Activision (mapa del sitio de EE. UU.) | 7/8 | 82,4 % de 357 |
| Epic más jugados (principios de diciembre) | 92/97 | 87,6 % de 4.850 |
| Xbox más jugados (EE. UU.) | 22/24 | 85,5 % de 1.193 |
| PS5 descargas (EE. UU. y Canadá, noviembre) | 18/20 | 83,5 % de 978 |
| PS5 descargas (Europa, noviembre) | 19/20 | 85,1 % de 1.073 |
| Switch ventas acumuladas hasta septiembre | 8/10 | 76,5 % de 310 |
| Switch 2 ventas acumuladas hasta septiembre | 6/9 | 72,1 % de 179 |

En clips reales de los juegos originales del prototipo, v1 Nano identificó 218 de 228 en el primer intento, frente a 203 del prototipo. Sin embargo, la model card indica que el prototipo superó a Nano en su prueba original de capturas individuales, y que v1 Tiny obtuvo una puntuación más alta en capturas individuales.

## Requisitos de hardware

- VRAM estimada: no se declara de forma explícita; el artefacto ONNX ocupa 16,7 MiB, por lo que la huella de memoria es pequeña (el peso del modelo y las activaciones de una imagen de entrada caben en el orden de cientos de MB como mucho).
- GPU recomendadas: no disponible; al ser un modelo de 16,7 MiB, cualquier GPU con soporte de ONNX Runtime es suficiente y habitualmente va sobrada.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (e incluso en CPU), dado el tamaño del archivo; no hay requisitos declarados.
- Opciones de despliegue: ONNX Runtime (biblioteca declarada en la model card, `library_name: onnx`), integrado en el servidor Funkbild mediante la variable de entorno `FUNKBILD_ML_MODEL` o la configuración de administración; cualquier entorno que ejecute ONNX Runtime (Python, C++, navegador, servidores) es candidato.
- Latencia y throughput: no disponible (no hay datos publicados).

## Comparativa con modelos similares

No hay datos de benchmarks de otros modelos comparables en la información disponible; la comparación pertinente es dentro de la propia familia Funkbild v1, cuyos resultados se detallan a continuación.

| Modelo | Backbone | Etiquetas | Licencia | Notas de rendimiento |
|---|---|---|---|---|
| Funkbild v1 Nano (`zekurio/alloy-game-classifier-v1-nano`) | ConvNeXt Nano | 723 juegos | Apache 2.0 | 89,25 % top-1 por captura; 94,85 % top-1 por clip de 4 fotogramas; 16,7 MiB |
| Funkbild v1 Tiny | no disponible | 723 juegos | no disponible | Mejor precisión que Nano en capturas individuales (según la model card) |
| Funkbild v1 Full | ConvNeXt Small (mismo que el prototipo) | 723 juegos | no disponible | Referencia de la familia v1 |
| Prototipo Funkbild POC (`elster-works/funkbild-game-classifier-poc`) | ConvNeXt Small | 73 juegos | no disponible | 203/228 en clips reales frente a 218/228 de v1 Nano; mejor resultado que Nano en su prueba original de capturas |

No se dispone de comparativas con otros clasificadores de juegos de código abierto ajenos a la familia Funkbild.

## Limitaciones y advertencias

- Rendimiento desigual: los resultados son buenos en juegos populares de Steam y Twitch (en torno al 88-91 %), pero caen en los catálogos de Switch (72-76 %), Activision (82,4 %) y PS5 (83,5 %), por lo que no cabe esperar una precisión homogénea en todo el catálogo.
- Cobertura incompleta: faltan etiquetas separadas para tres juegos de las listas de Twitch (R2 Online, ARK: Survival Ascended y Perfect World) y dos del mapa del sitio de Blizzard (Warcraft Rumble y Call of Duty: Modern Warfare 2 Campaign Remastered); Grand Theft Auto V Enhanced comparte etiqueta con GTA V.
- Cambios entre versiones: los índices de clase y los embeddings son específicos de cada versión del modelo; las etiquetas deben emparejarse por slug entre versiones y nunca mezclar `model.onnx`, `labels.json` y `model_config.json` de revisiones distintas.
- Riesgo de error en capturas ambiguas: cuando el rechazo no se activa, el modelo puede sugerir un juego incorrecto en escenas con poca información visual o interfaces compartidas entre títulos de la misma franquicia.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, pero conviene revisar los términos de los datasets de origen y de las imágenes utilizadas en el entrenamiento, que no se detallan en la model card.
- Resultados no verificados: los benchmarks declarados en la model card no están marcados como verificados de forma independiente y proceden de conjuntos de prueba propios y personalizados (Funkbild v1), no de benchmarks estándar de la comunidad.
- Sesgos y generalización: no hay información sobre la composición demográfica ni sobre la procedencia de las capturas de entrenamiento, por lo que no se conoce su robustez ante resoluciones, idiomas de interfaz o regiones distintas de las del conjunto de datos.

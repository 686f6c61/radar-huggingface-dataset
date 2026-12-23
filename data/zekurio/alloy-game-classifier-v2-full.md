# zekurio/alloy-game-classifier-v2-full

## Resumen

`zekurio/alloy-game-classifier-v2-full` es un modelo de clasificación de imágenes basado en ConvNeXt Small, derivado de `timm/convnext_small.fb_in22k_ft_in1k`, y publicado en formato ONNX para su ejecución con ONNX Runtime. Su tarea es identificar el videojuego que aparece en una captura de pantalla o en un fotograma de gameplay: la model card documenta un clasificador de 723 clases de juegos entrenado por el proyecto Funkbild, que lo utiliza para sugerir el título de un clip subido por el usuario.

El modelo ocupa unos 0,1 GB en el repositorio y el archivo ONNX principal pesa 51,3 MiB, lo que lo hace viable para inferencia en CPU y en GPUs de consumo. Además de la etiqueta predicha, el sistema puede rechazar la sugerencia cuando la evidencia es débil, un mecanismo de abstención relevante en producción para evitar falsos positivos en capturas ambiguas o ajenas al catálogo.

La relevancia práctica está en el equilibrio entre cobertura y coste: 723 juegos cubiertos con un backbone ConvNeXt Small, frente a variantes Tiny y Nano del mismo proyecto con menos capacidad. La licencia Apache 2.0 permite uso comercial y redistribución sin restricciones significativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt Small (backbone `timm/convnext_small.fb_in22k_ft_in1k`) |
| Parámetros totales | no disponible (backbone ConvNeXt Small; el repo ocupa 0,1 GB y el ONNX 51,3 MiB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, imagen de entrada) |
| Tipos de cuantización | no disponible (se distribuye en ONNX; la model card no detalla variantes cuantizadas) |
| Idiomas soportados | no disponible (clasificación visual de juegos; las etiquetas son nombres de juegos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `labels.json`, `model_config.json`) |

## Arquitectura y entrenamiento

El modelo emplea una red convolucional ConvNeXt Small como extractor de características, inicializada desde el checkpoint de `timm/convnext_small.fb_in22k_ft_in1k` (preentrenado en ImageNet-22k y afinado en ImageNet-1k) y adaptada a una tarea de clasificación de 723 clases. La salida se exporta a ONNX para inferencia con ONNX Runtime, lo que permite despliegue sin dependencias de PyTorch en el servidor.

Los datos de entrenamiento proceden del conjunto Funkbild v1, con capturas de pantalla etiquetadas por juego. La model card no detalla el número de tokens ni la composición del dataset de entrenamiento, pero sí el conjunto de evaluación: 35.479 capturas individuales retenidas y 1.048 clips de cuatro fotogramas cada uno. No se documenta si hubo RLHF, DPO ni otras técnicas de ajuste por preferencias, algo esperable en un clasificador supervisado. La innovación operativa más destacable es la capacidad de abstenerse cuando la confianza es baja, junto con la agregación de cuatro fotogramas por clip para mejorar la precisión en vídeo.

## Capacidades

- Clasificación de imágenes en 723 clases de videojuegos, incluyendo títulos como League of Legends, Fortnite, Teamfight Tactics, Hearthstone, Diablo IV, StarCraft II, ARC Raiders, Escape from Tarkov y Call of Duty: Warzone.
- Inferencia sobre capturas individuales (top-1 y top-5) y sobre clips agregando cuatro fotogramas.
- Mecanismo de rechazo: el modelo puede declinar la sugerencia cuando la evidencia es débil.
- Ejecución en ONNX Runtime, sin requerir PyTorch en producción.
- Metadatos por clase: `labels.json` incluye `steamgriddb_id` para 700 de las 723 clases, lo que facilita el cruce con catálogos externos.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Sugerencia automática de juego en una plataforma de clips: Funkbild carga el modelo para etiquetar el clip subido y proponer el título correspondiente; la abstención evita etiquetas erróneas cuando el fotograma no es concluyente.
- Moderación y organización de contenido en comunidades de gaming: clasificar automáticamente capturas y clips para asignar categorías, filtrar contenido fuera de tema o alimentar recomendaciones por juego.
- Indexación de archivos multimedia personales: etiquetar una biblioteca de grabaciones de gameplay para búsqueda por título sin intervención manual.
- Analítica de catálogo en tiendas o agregadores: medir qué juegos aparecen en el contenido generado por usuarios y detectar tendencias por volumen de capturas.
- Enrutamiento de soporte técnico: identificar el juego de una captura enviada por un usuario para dirigir el ticket al equipo o base de conocimiento correctos.
- Etiquetado asistido en pipelines de anotación: preclasificar lotes de imágenes y que un anotador humano revise solo los casos de baja confianza, reduciendo el coste de curación de datasets.
- Verificación de cumplimiento en plataformas de torneos: comprobar que las capturas presentadas corresponden al juego declarado en la inscripción.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto | Métrica | Valor |
|---|---|---|
| Funkbild v1, capturas retenidas (723 juegos) | Top-1 por fotograma | 0,90989 |
| Funkbild v1, capturas retenidas (723 juegos) | Top-5 por fotograma | 0,956763 |
| Funkbild v1, capturas retenidas (723 juegos) | Macro F1 | 0,902529 |
| Funkbild v1, clips retenidos (1.048 clips, 4 fotogramas) | Top-1 por clip | 0,953244 |

Cobertura por catálogo (juegos cubiertos y precisión top-1 sobre capturas retenidas de esos juegos):

| Catálogo | Etiquetas v1 | Precisión v1 Full |
|---|---|---|
| Steam most played (12 dic) | 90/91 | 90,6% de 5.067 |
| Steam 250 most reviewed (13 dic) | 241/247 | 91,2% de 13.077 |
| Steam 250 top rated (13 dic) | 232/248 | 92,9% de 11.717 |
| Twitch por horas de visionado (30 días a 13 dic) | 99/100 | 90,6% de 5.239 |
| Twitch por canales en directo (30 días a 13 dic) | 97/100 | 90,7% de 5.299 |
| Blizzard (mapa del sitio, EE. UU.) | 11/12 | 92,3% de 543 |
| Activision (mapa del sitio, EE. UU.) | 7/8 | 83,8% de 357 |
| Epic most played (principios de diciembre) | 92/97 | 89,7% de 4.850 |
| Xbox most played (EE. UU.) | 22/24 | 88,3% de 1.193 |
| PS5 descargas (EE. UU. y Canadá, noviembre) | 18/20 | 86,8% de 978 |
| PS5 descargas (Europa, noviembre) | 19/20 | 87,9% de 1.073 |
| Switch ventas acumuladas hasta septiembre | 8/10 | 78,4% de 310 |
| Switch 2 ventas acumuladas hasta septiembre | 6/9 | 73,2% de 179 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 51,3 MiB de pesos en ONNX y un backbone ConvNeXt Small, la inferencia cabe holgadamente en cualquier GPU de consumo y también en CPU.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT); no se publican requisitos mínimos específicos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier modelo con al menos 1-2 GB de VRAM disponibles, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: ONNX Runtime (nativo del formato); integración directa en Funkbild mediante la variable de entorno `FUNKBILD_ML_MODEL` o la configuración de administración.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Backbone | Clases | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `zekurio/alloy-game-classifier-v2-full` | ConvNeXt Small | 723 | Apache 2.0 | ONNX | Este modelo; top-1 90,99% en capturas |
| `elster-works/funkbild-game-classifier-v1-full` | ConvNeXt Small | 723 | Apache 2.0 | ONNX | Variante Full del proyecto original con las mismas etiquetas |
| `elster-works/funkbild-game-classifier-v1` (Tiny) | Backbone menor | 723 | Apache 2.0 | ONNX | Mismas etiquetas, menor capacidad |
| `elster-works/funkbild-game-classifier-v1-nano` | Backbone menor | 723 | Apache 2.0 | ONNX | Mismas etiquetas, menor capacidad |
| `elster-works/funkbild-game-classifier-poc` | ConvNeXt Small | 73 | Apache 2.0 | ONNX | Prototipo con cobertura reducida |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- Cobertura incompleta: faltan etiquetas para algunos juegos de las listas de Twitch y Blizzard (R2 Online, ARK: Survival Ascended, Perfect World, Warcraft Rumble, Call of Duty: Modern Warfare 2 Campaign Remastered) y Grand Theft Auto V Enhanced comparte etiqueta con GTA V.
- La precisión cae en plataformas con menor representación en el dataset, como Switch (78,4%) y Switch 2 (73,2%), y en el catálogo de Activision (83,8%).
- Riesgo de confusión entre juegos visualmente similares o con HUD poco característico; el mecanismo de abstención mitiga pero no elimina este riesgo.
- Los índices de clase y los embeddings son específicos de cada modelo: no se deben mezclar `model.onnx`, `labels.json` y `model_config.json` de revisiones distintas, y el emparejamiento entre versiones debe hacerse por slug.
- El modelo no genera texto ni razona sobre la imagen; solo devuelve etiquetas y puntuaciones de confianza.
- No se documentan sesgos específicos ni evaluación de robustez ante capturas modificadas, recortadas o con superposiciones.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zekurio/alloy-game-classifier-v2-full
- Repositorio Funkbild: https://github.com/elster-works/funkbild
- Prototipo original: https://huggingface.co/elster-works/funkbild-game-classifier-poc
- Variante Tiny: https://huggingface.co/elster-works/funkbild-game-classifier-v1
- Variante Nano: https://huggingface.co/elster-works/funkbild-game-classifier-v1-nano
- Colección de clasificadores Funkbild: https://huggingface.co/collections/elster-works/funkbild-game-classifiers-6b2a9f85add8bd4fbfcaf0d4
- Modelo base: https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k

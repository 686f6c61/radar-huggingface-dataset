# zekurio/alloy-game-classifier-v2-nano

## Resumen

Alloy Game Classifier v2 Nano es un modelo de clasificación de imágenes basado en ONNX, desarrollado por zekurio, que identifica el videojuego mostrado en una captura de pantalla. Se trata de un fine-tuning de Ross Wightman's ConvNeXt-Nano (variante `convnext_nano.in12k`), exportado a ONNX opset 18 y optimizado para inferencia en CPU. El modelo reconoce 723 juegos, incluyendo los 73 de la versión v1 y 650 añadidos, y se integra en la herramienta Alloy para sugerir un juego a partir de un clip subido.

Con un tamaño de repositorio de 16,7 MiB y una entrada de `[N, 3, 192, 320]`, el modelo está diseñado para ser ligero y ejecutable en entornos sin GPU. El checkpoint comprimido alcanza una precisión top-1 del 89,25 % y top-5 del 94,59 % sobre 35.479 capturas de retención, con un F1 macro de 0,8849. Su relevancia actual radica en la combinación de un modelo de visión compacto con un pipeline de rechazo basado en umbrales de confianza y energía que permite descartar juegos no soportados.

La licencia Apache 2.0 facilita su uso comercial y su integración en aplicaciones de terceros, aunque el modelo no está pensado como un clasificador general de imágenes, sino específicamente para capturas de gameplay de videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Nano (fine-tuning de `timm/convnext_nano.in12k`) |
| Parametros totales | no disponible (el checkpoint ONNX ocupa 16,7 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen `[N, 3, 192, 320]`) |
| Tipos de cuantizacion | Pesos de proyecciones grandes en 8 bits con escalas por canal; inferencia en float32 |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `convnext_nano.in12k` de Ross Wightman, una red convolucional moderna de la familia ConvNeXt en su variante Nano. Se entrenó durante 18 épocas en una Google Colab A100 con 277.666 imágenes de entrenamiento y 35.433 imágenes de validación para seleccionar el modelo y el tamaño de entrada. Los splits originales de los 73 juegos de v1 se mantuvieron, y los nuevos grupos de subida se asignaron a un único split por juego. Se eliminaron imágenes duplicadas y se filtraron 3.611 fotogramas revisados por contenido fuera de tema.

Las fuentes de datos incluyen Steam Community, Steam Store, clips de Twitch indexados por TwitchMetrics, Medal y galerías específicas de juegos. La exportación a ONNX opset 18 almacena las proyecciones grandes como valores de 8 bits con escalas por canal, mientras que la inferencia se realiza en float32. La verificación de exportación comparó ambas salidas (`logits` y `embedding` de 640 valores) con PyTorch en lotes de 1, 4 y 8 fotogramas. El modelo aplica escalado de temperatura ajustado en validación y umbrales de rechazo (confianza y energía) calibrados con 30 juegos desconocidos para retener al menos el 95 % de las entradas de validación.

## Capacidades

- Clasificación de capturas de pantalla de gameplay en 723 juegos, incluyendo títulos como League of Legends, Fortnite, Teamfight Tactics, Diablo IV, Hearthstone, StarCraft II, ARC Raiders, Escape from Tarkov y Call of Duty: Warzone.
- Procesamiento de 1 a 8 fotogramas de un mismo clip, promediando logits para mejorar la predicción.
- Salida de logits en orden de etiquetas y un embedding unitario de 640 valores por fotograma, útil para comparación y búsqueda.
- Rechazo de entradas mediante umbrales de confianza y energía, devolviendo `None` cuando la predicción no es fiable.
- Escalado de temperatura para calibrar la confianza de las predicciones.
- Exclusión de categorías no deseadas como streams generales (Just Chatting) y utilidades de escritorio (Wallpaper Engine).
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.

## Casos de uso

- Sugerencia automática de juego en la herramienta Alloy: el modelo se integra como backend de clasificación para sugerir un juego a partir de un clip subido, descargándose bajo demanda y configurándose mediante la variable `ALLOY_ML_MODEL`.
- Moderación y etiquetado de contenido en plataformas de streaming: clasificar capturas de gameplay para asignar categorías de juego en pipelines de ingestión de vídeo, aprovechando la ventana de 1 a 8 fotogramas para promediar predicciones y reducir falsos positivos.
- Indexación de bibliotecas de capturas: generar metadatos automáticos de juego para grandes colecciones de imágenes almacenadas, usando el embedding de 640 valores para búsqueda por similitud entre juegos.
- Detección de contenido no soportado: aplicar los umbrales de confianza y energía para descartar capturas que no corresponden a ninguno de los 723 juegos, evitando sugerencias erróneas en producción.
- Clasificación en tiempo real en entornos sin GPU: al ejecutarse en CPU con ONNX Runtime y un checkpoint de 16,7 MiB, es adecuado para servicios ligeros o dispositivos de borde que procesan capturas de forma local.
- Análisis de audiencia y métricas de streaming: agregar clasificaciones por juego sobre clips de Twitch o Medal para construir informes de popularidad por título, usando la salida de logits para obtener distribuciones de probabilidad.
- Integración en pipelines de CI/CD para pruebas de regresión visual: verificar que las capturas generadas por un juego concreto se clasifican correctamente tras cambios en el renderizado o la interfaz.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Single-frame top-1 accuracy | 0,8925 (89,25 %) |
| Single-frame top-5 accuracy | 0,94594 (94,59 %) |
| Macro F1 | 0,884925 (0,8849) |

El conjunto de evaluación es "Alloy v2 held-out screenshots (723 games)" con 35.479 capturas. Tras aplicar los umbrales de confianza y energía, el modelo sugirió un juego para 33.741 imágenes y acertó en 31.215 (92,51 %). En una prueba separada con 30 juegos desconocidos, el modelo rechazó 1.454 de 2.688 entradas (54,09 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime con `CPUExecutionProvider`.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU. El entrenamiento se realizó en una Google Colab A100, pero la inferencia no requiere GPU.
- Cabe en consumer GPU: sí, aunque no es necesario; el checkpoint ONNX ocupa 16,7 MiB y la entrada es de `[N, 3, 192, 320]`.
- Opciones de despliegue: ONNX Runtime (CPU), con configuración de hilos `intra_op_num_threads=2` e `inter_op_num_threads=1` en el ejemplo del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de clasificadores de imágenes de videojuegos, y no se han encontrado alternativas equivalentes en los datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alloy-game-classifier-v2-nano | no disponible (16,7 MiB ONNX) | no aplica | top-1 89,25 %, top-5 94,59 %, F1 0,8849 | Apache 2.0 | Hugging Face |
| alloy-game-classifier-v2 | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| alloy-game-classifier-v1 | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: los datos provienen de Steam Community, Steam Store, Twitch, Medal y galerías específicas, lo que puede introducir sesgos hacia juegos populares en esas plataformas. Los subidores pueden etiquetar mal el contenido o usar cuentas distintas.
- Riesgo de alucinación: los juegos no soportados pueden recibir una coincidencia con alta confianza; el autor recomienda mantener las sugerencias editables. En la prueba con 30 juegos desconocidos, el modelo rechazó el 54,09 % de las entradas, lo que implica que casi la mitad de las entradas de juegos no soportados no se rechazaron.
- Limitaciones de contexto o idioma: no aplica idioma, pero sí la cobertura de juegos: solo 723 títulos. Capturas con miniaturas editadas, menús, superposiciones o secuelas visualmente similares pueden ser difíciles de distinguir.
- Restricciones de licencia para uso comercial: Apache 2.0 permite uso comercial, pero se deben respetar las condiciones de atribución y la licencia del modelo base `timm/convnext_nano.in12k`.
- Caveats para producción: mantener `model.onnx`, `model_config.json` y `labels.json` de la misma revisión; usar el slug para comparar etiquetas entre versiones; cada modelo produce sus propios embeddings. El release no contiene capturas ni vídeos. La verificación de exportación se realizó en lotes de 1, 4 y 8 fotogramas, y el modelo acepta de 1 a 8 fotogramas por clip.

## Enlaces

- Hugging Face: https://huggingface.co/zekurio/alloy-game-classifier-v2-nano
- Repositorio Alloy: https://github.com/zekurio/alloy
- Modelo v1: https://huggingface.co/zekurio/alloy-game-classifier-v1
- Modelo v2: https://huggingface.co/zekurio/alloy-game-classifier-v2
- Modelo base: https://huggingface.co/timm/convnext_nano.in12k/tree/15fd00e9b9a7be75b5cf75286814ddc0e03a45d0
- Lista de juegos y puntuaciones: evaluation/games.csv (en el repositorio del modelo)
- Informe de evaluación: evaluation/evaluation_report.json (en el repositorio del modelo)
- Receta de entrenamiento: evaluation/recipe.json (en el repositorio del modelo)
- Checksums: evaluation/checksums.sha256 (en el repositorio del modelo)
- Ejemplo de SteamGridDB (League of Legends): https://www.steamgriddb.com/game/1865

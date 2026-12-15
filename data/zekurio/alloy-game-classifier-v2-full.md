# zekurio/alloy-game-classifier-v2-full

## Resumen

Alloy Game Classifier v2 Full es un modelo de clasificación de imágenes basado en ConvNeXt Small, desarrollado por zekurio, que identifica a qué videojuego pertenece una captura de pantalla. Forma parte del proyecto Alloy, una herramienta que sugiere el juego correspondiente a un clip subido por el usuario. Reconoce 723 juegos distintos, de los cuales 73 provienen de la versión anterior (v1) y 650 son incorporaciones nuevas.

El modelo se distribuye como un grafo ONNX de 51,3 MiB (opset 18) y se obtiene mediante fine-tuning de `timm/convnext_small.fb_in22k_ft_in1k` sobre 277.666 imágenes de entrenamiento. Frente a la versión v1, amplía la cobertura de juegos y añade un mecanismo de calibración y rechazo para evitar sugerencias de baja confianza. Su relevancia radica en que permite clasificar capturas de gameplay en tiempo real con un modelo compacto que puede ejecutarse en CPU mediante ONNX Runtime.

La entrada es un tensor `pixel_values` de forma `[N, 3, 192, 384]` y la salida incluye `logits` en orden de etiquetas y un `embedding` de 768 valores normalizado por fotograma. La licencia es Apache 2.0 y el repositorio ocupa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt Small (backbone `timm/convnext_small.fb_in22k_ft_in1k`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | pesos de proyecciones grandes almacenados en 8 bits con escalas por canal; inferencia en float32 |
| Idiomas soportados | no disponible (modelo de visión, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18), 51,3 MiB |

## Arquitectura y entrenamiento

El modelo utiliza como backbone ConvNeXt Small preentrenado en ImageNet-22k y ajustado en ImageNet-1k (`fb_in22k_ft_in1k`), sobre el que se realizó un fine-tuning de 18 épocas en una GPU A100 de Google Colab con 277.666 imágenes de entrenamiento y 35.433 imágenes de validación. La selección del modelo y del tamaño de entrada se hizo con el conjunto de validación. Las 73 clases originales de v1 conservaron sus particiones y los nuevos grupos de subida quedaron asignados a una única partición por juego. Se eliminaron imágenes duplicadas y se descartaron 3.611 fotogramas revisados por contenido fuera de tema.

Las fuentes de datos incluyen Steam Community, Steam Store, clips de Twitch indexados por TwitchMetrics, Medal y galerías específicas de juegos. El grafo ONNX (opset 18) almacena las proyecciones grandes como valores de 8 bits con escalas por canal, mientras que la inferencia se ejecuta en float32. La exportación se verificó comparando las dos salidas (`logits` y `embedding`) con PyTorch en lotes de 1, 4 y 8 fotogramas. El modelo aplica escalado de temperatura ajustado sobre validación y umbrales de rechazo por confianza y energía, calibrados para retener al menos el 95 % de las entradas de validación.

## Capacidades

- Clasificación de imágenes de gameplay entre 723 juegos distintos.
- Cobertura de juegos populares como League of Legends, Fortnite, Teamfight Tactics, Diablo IV, Hearthstone, StarCraft II, ARC Raiders, Escape from Tarkov y Call of Duty: Warzone.
- Exclusión explícita de categorías no jugables como Just Chatting o utilidades de escritorio como Wallpaper Engine.
- Procesamiento de lotes de 1 a 8 fotogramas del mismo clip, promediando logits para mejorar la predicción.
- Generación de un embedding de 768 dimensiones por fotograma, útil para búsqueda o agrupamiento.
- Mecanismo de rechazo mediante umbrales de confianza y energía, que puede devolver `None` cuando la predicción no es fiable.
- Ejecución en CPU mediante ONNX Runtime, sin requerir GPU.
- Integración directa con la herramienta Alloy para sugerir juegos a partir de clips subidos.

## Casos de uso

- Sugerencia automática de juego en Alloy: al subir un clip, el modelo clasifica fotogramas del mismo y propone el juego correspondiente con una confianza calibrada; el rechazo evita sugerencias erróneas.
- Moderación y etiquetado de contenido en plataformas de streaming: permite etiquetar automáticamente clips por juego para organizar catálogos, recomendar contenido o filtrar por categoría.
- Indexación de archivos de gameplay: al procesar grabaciones locales, el modelo asigna cada clip a un juego, facilitando la organización de bibliotecas grandes sin etiquetado manual.
- Análisis de tendencias por juego: al clasificar grandes volúmenes de capturas o clips, se pueden medir qué juegos aparecen más en una plataforma o periodo concreto.
- Detección de contenido fuera de tema: el umbral de rechazo permite descartar capturas que no corresponden a ninguno de los 723 juegos, útil en pipelines de curación de datasets.
- Búsqueda visual por similitud: el embedding de 768 dimensiones por fotograma permite construir índices vectoriales para recuperar capturas visualmente parecidas o agrupar clips del mismo juego.
- Automatización de pruebas en herramientas de captura: al integrarse vía ONNX Runtime en CPU, puede ejecutarse en servidores sin GPU para clasificar capturas en tiempo casi real.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Metrica | Valor |
|---|---|
| Single-frame top-1 (723 juegos, 35.479 capturas) | 0,90989 |
| Single-frame top-5 | 0,956763 |
| Macro F1 | 0,902529 |
| Top-1 tras aplicar umbrales de confianza y energia (33.718 imagenes sugeridas) | 0,9423 (31.774 aciertos) |
| Rechazo sobre 30 juegos desconocidos (2.688 entradas) | 62,35 % (1.676 rechazadas) |

El informe de evaluación incluye además una simulación que promedia capturas no relacionadas de cada juego. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU con ONNX Runtime y el grafo ocupa 51,3 MiB.
- GPU recomendadas: no disponible; el autor no especifica GPU concretas para inferencia. El entrenamiento se realizó en una A100 de Google Colab.
- Cabe en GPU de consumo: sí, por el tamaño reducido del grafo; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración nativa en Alloy mediante la variable `ALLOY_ML_MODEL` o la configuración de administración.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Clases | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Alloy Game Classifier v2 Full | ConvNeXt Small | 723 juegos | Apache 2.0 | ONNX (51,3 MiB) | Hugging Face |
| Alloy Game Classifier v2 Standard | backbone menor | 723 juegos | Apache 2.0 | ONNX | Hugging Face |
| Alloy Game Classifier v2 Nano | backbone menor | 723 juegos | Apache 2.0 | ONNX | Hugging Face |
| Alloy Game Classifier v1 | ConvNeXt Small | 73 juegos | Apache 2.0 | ONNX | Hugging Face |

Las tres variantes de v2 comparten las mismas etiquetas, pero difieren en el backbone y en el tamaño del modelo. v1 cubre únicamente 73 juegos. No se dispone de datos de rendimiento de las variantes Standard y Nano en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados.
- Riesgo de confusión entre secuelas visualmente similares, menús, miniaturas editadas y superposiciones (overlays).
- Los subidores pueden etiquetar mal el contenido o usar cuentas distintas, lo que introduce ruido en los datos de entrenamiento.
- Los juegos no soportados pueden recibir una coincidencia con alta confianza; el autor recomienda mantener las sugerencias como editables.
- El rechazo sobre juegos desconocidos es del 62,35 %, por lo que una parte significativa de entradas no soportadas no se descarta.
- El catálogo excluye categorías no jugables como Just Chatting y utilidades de escritorio.
- El modelo no incluye capturas ni vídeos en la release; solo los pesos y archivos de configuración.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento.
- Deben mantenerse sincronizados `model.onnx`, `model_config.json` y `labels.json` de la misma revisión para evitar desalineación de etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/zekurio/alloy-game-classifier-v2-full
- Repositorio Alloy: https://github.com/zekurio/alloy
- Alloy Game Classifier v1: https://huggingface.co/zekurio/alloy-game-classifier-v1
- Alloy Game Classifier v2 Standard: https://huggingface.co/zekurio/alloy-game-classifier-v2
- Alloy Game Classifier v2 Nano: https://huggingface.co/zekurio/alloy-game-classifier-v2-nano
- Backbone timm: https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k/tree/fe6b358aa409414cdb522ae3d43a2c9922f7cc1b

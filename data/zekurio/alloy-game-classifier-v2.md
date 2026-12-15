# zekurio/alloy-game-classifier-v2

## Resumen

Alloy Game Classifier v2 es un modelo de clasificación de imágenes desarrollado por zekurio, pensado para identificar el videojuego que aparece en una captura de pantalla o en un fotograma de un clip de gameplay. Se distribuye como grafo ONNX (opset 18) de 30,0 MiB y reconoce 723 juegos distintos, de los cuales 73 provienen de la versión v1 y 650 son nuevos. Es el modelo por defecto de la aplicación Alloy, que sugiere un juego a partir de un clip subido por el usuario.

El modelo se obtiene mediante fine-tuning de `timm/convnext_tiny.in12k_ft_in1k` de Ross Wightman, una red convolucional ConvNeXt-Tiny preentrenada en ImageNet-12k y afinada en ImageNet-1k. La inferencia se realiza con onnxruntime en float32, con entrada de tamaño fijo `[N, 3, 192, 352]` y salida compuesta por logits en orden de etiquetas y un embedding normalizado de 768 dimensiones por fotograma.

Su relevancia actual radica en que combina un modelo pequeño (30 MiB), licencia Apache 2.0 y una cobertura amplia de juegos con un mecanismo explícito de rechazo (umbrales de confianza y energía) para evitar sugerencias erróneas cuando el contenido no pertenece a ninguno de los 723 juegos del catálogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (red convolucional), exportada a ONNX opset 18 |
| Parametros totales | no disponible (el checkpoint ONNX ocupa 30,0 MiB con proyecciones almacenadas en 8 bits con escalas por canal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen fija `[N, 3, 192, 352]`, hasta 8 fotogramas por clip) |
| Tipos de cuantizacion | pesos grandes almacenados como valores de 8 bits con escalas por canal en el grafo ONNX; inferencia en float32 |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`), acompañado de `model_config.json` y `labels.json` |

## Arquitectura y entrenamiento

El modelo parte de `timm/convnext_tiny.in12k_ft_in1k`, una ConvNeXt-Tiny preentrenada en ImageNet-12k y afinada en ImageNet-1k. Sobre esa base se realizó un fine-tuning de 18 épocas en una Google Colab A100 con 277.666 imágenes de entrenamiento y 35.433 imágenes de validación, usadas para seleccionar el modelo y el tamaño de entrada. Los splits originales de los 73 juegos de v1 se mantuvieron intactos, y los grupos de subida nuevos quedaron asignados a un único split por juego. Se eliminaron imágenes duplicadas y se revisaron manualmente 3.611 fotogramas fuera de tema antes de incluirlos en el entrenamiento.

Las fuentes de datos incluyen Steam Community, Steam Store, clips de Twitch indexados por TwitchMetrics, Medal y galerías específicas de juegos. El grafo ONNX (opset 18) almacena las proyecciones grandes como valores de 8 bits con escalas por canal, mientras que la inferencia se ejecuta en float32. La exportación se verificó comparando ambas salidas (logits y embedding) con PyTorch en lotes de 1, 4 y 8 fotogramas. El modelo aplica escalado de temperatura ajustado sobre validación y dos umbrales de rechazo (confianza y energía) calibrados sobre 30 juegos desconocidos para retener al menos el 95 % de las entradas de validación.

## Capacidades

- Clasificación de imágenes de gameplay entre 723 juegos, incluyendo títulos como League of Legends, Fortnite, Teamfight Tactics, Diablo IV, Hearthstone, StarCraft II, ARC Raiders, Escape from Tarkov y Call of Duty: Warzone.
- Agregación de hasta 8 fotogramas del mismo clip: promedia los logits, aplica escalado de temperatura y devuelve la etiqueta ganadora con su confianza.
- Generación de embeddings de 768 dimensiones normalizados por fotograma, útiles para búsqueda por similitud o agrupación.
- Mecanismo de rechazo doble (umbral de confianza y umbral de energía) que puede devolver `None` cuando la imagen no encaja con ningún juego del catálogo.
- Metadatos de catálogo con identificadores verificados de SteamGridDB para 700 juegos, además de alias por nombre.
- Exclusión explícita de categorías no deseadas como "Just Chatting" o utilidades de escritorio como Wallpaper Engine.
- No dispone de capacidades de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador de imágenes puro.

## Casos de uso

- Sugerencia automática de juego en Alloy: al subir un clip, el modelo clasifica hasta 8 fotogramas del mismo clip, promedia los logits y propone el juego con su confianza; los umbrales de rechazo evitan sugerencias cuando el contenido no pertenece al catálogo.
- Etiquetado masivo de archivos de gameplay: procesar lotes de capturas con onnxruntime en CPU (por ejemplo, con `intra_op_num_threads = 2`) para organizar una biblioteca de clips por juego sin necesidad de GPU.
- Moderación y curación de contenido en plataformas de vídeo: identificar si un clip pertenece a un juego concreto o a una categoría excluida ("Just Chatting", utilidades de escritorio) para aplicar políticas de catálogo.
- Búsqueda por similitud visual: usar el embedding de 768 dimensiones por fotograma para recuperar clips visualmente parecidos dentro de una colección, comparando vectores normalizados.
- Analítica de audiencia en streaming: clasificar clips de Twitch indexados por TwitchMetrics para medir qué juegos dominan en un canal o periodo, aprovechando la cobertura de 723 títulos.
- Integración en pipelines de recomendación: alimentar un sistema de recomendación de juegos con la etiqueta y la confianza devueltas por el modelo, manteniendo las sugerencias editables por el usuario.
- Verificación de catálogos de tiendas o agregadores: contrastar capturas de producto con el catálogo de juegos usando los IDs de SteamGridDB incluidos en `labels.json` para 700 títulos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| Single-frame top-1 | 0,903069 (90,31 %) | Alloy v2 held-out screenshots (723 juegos), 35.479 imágenes |
| Single-frame top-5 | 0,95045 (95,05 %) | Alloy v2 held-out screenshots (723 juegos), 35.479 imágenes |
| Macro F1 | 0,895442 | Alloy v2 held-out screenshots (723 juegos), 35.479 imágenes |

Datos adicionales del informe de evaluación del autor:

| Metrica | Valor | Contexto |
|---|---|---|
| Cobertura tras umbrales | 33.744 de 35.479 imágenes | Se sugirió un juego tras aplicar umbrales de confianza y energía |
| Acierto entre sugerencias | 31.634 de 33.744 (93,75 %) | Precisión condicionada a que el modelo no rechace |
| Tasa de rechazo en juegos desconocidos | 1.466 de 2.688 (54,54 %) | 30 juegos desconocidos separados del conjunto de calibración |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ONNX ocupa 30,0 MiB y la inferencia se ejecuta en float32, por lo que el consumo es reducido y compatible con CPU.
- GPU recomendadas: no se especifican; el autor entrenó en una Google Colab A100, pero la inferencia está pensada para ejecutarse con `CPUExecutionProvider` en onnxruntime.
- Compatibilidad con GPU de consumo: el modelo cabe holgadamente en cualquier GPU de consumo e incluso en CPU, dado su tamaño de 30 MiB y entrada de 192x352 píxeles.
- Opciones de despliegue: onnxruntime (CPU o GPU), con configuración de hilos `intra_op_num_threads = 2` e `inter_op_num_threads = 1` en el ejemplo del autor; integrado en Alloy mediante `ALLOY_ML_MODEL=zekurio/alloy-game-classifier-v2`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alloy-game-classifier-v2 | no disponible (ONNX de 30,0 MiB) | Imagen `[N, 3, 192, 352]`, hasta 8 fotogramas | Top-1 90,31 %, top-5 95,05 %, macro F1 0,8954 (723 juegos) | Apache 2.0 | Hugging Face (zekurio/alloy-game-classifier-v2) |
| alloy-game-classifier-v1 | no disponible | no disponible | no disponible | no disponible | Hugging Face (zekurio/alloy-game-classifier-v1); 73 juegos |
| timm/convnext_tiny.in12k_ft_in1k | no disponible | Clasificación de imágenes genérica (ImageNet) | no disponible en esta ficha | no disponible | Hugging Face (timm) |

No se dispone de datos de benchmarks de v1 ni de `convnext_tiny.in12k_ft_in1k` en la información proporcionada, por lo que la comparación cuantitativa se limita a la cobertura de juegos (723 frente a 73 en v1) y al hecho de que v2 es el release por defecto de Alloy.

## Limitaciones y advertencias

- Sesgos y ruido en los datos: las fuentes (Steam Community, Steam Store, Twitch, Medal, galerías específicas) pueden contener etiquetas erróneas o subidas desde cuentas distintas; los menús, superposiciones, miniaturas editadas y secuelas visualmente parecidas son difíciles de distinguir.
- Riesgo de falsos positivos: los juegos no soportados pueden recibir una coincidencia confiada; el autor recomienda mantener las sugerencias editables por el usuario. En 30 juegos desconocidos el modelo solo rechazó el 54,54 % de las entradas.
- Cobertura limitada al catálogo: solo reconoce 723 juegos; categorías como "Just Chatting" o utilidades de escritorio están excluidas por diseño.
- Métricas no verificadas: los valores del model-index figuran con `verified: false`, es decir, son declaraciones del autor sin validación externa.
- Consistencia de ficheros: `model.onnx`, `model_config.json` y `labels.json` deben provenir de la misma revisión; las etiquetas deben compararse por slug entre releases y cada modelo genera sus propios embeddings.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; no se indican restricciones adicionales en la información disponible.
- Ausencia de datos de texto o idioma: no es aplicable a este modelo, pero conviene no confundirlo con un modelo de lenguaje; no tiene capacidades de generación, tool calling ni razonamiento.
- El repositorio no contiene capturas ni vídeos; el tamaño del repo figura como 0,0 GB en la información de Hugging Face, lo que puede afectar a la descarga si no se solicitan explícitamente los ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zekurio/alloy-game-classifier-v2
- Repositorio de Alloy: https://github.com/zekurio/alloy
- Versión anterior v1: https://huggingface.co/zekurio/alloy-game-classifier-v1
- Modelo base: https://huggingface.co/timm/convnext_tiny.in12k_ft_in1k
- Revisión concreta del modelo base: https://huggingface.co/timm/convnext_tiny.in12k_ft_in1k/tree/aa096f03029c7f0ec052013f64c819b34f8ad790
- Ejemplo de ID de SteamGridDB (League of Legends): https://www.steamgriddb.com/game/1865
- Ficheros de evaluación citados en la model card: `evaluation/games.csv`, `evaluation/evaluation_report.json`, `evaluation/recipe.json`, `evaluation/checksums.sha256` (rutas relativas al repositorio del modelo)

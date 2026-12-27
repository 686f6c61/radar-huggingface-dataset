# zekurio/alloy-game-classifier-poc

## Resumen

Alloy Game Classifier PoC es un clasificador de imágenes basado en ConvNeXt-Small que identifica a qué videojuego de PC corresponde una captura de pantalla, cubriendo un conjunto cerrado de 73 títulos. Lo desarrolla el autor zekurio (con referencias cruzadas al espacio `elster-works`) y se distribuye como un único archivo ONNX de 190,2 MiB, ejecutable con ONNX Runtime en CPU sin dependencias de GPU.

El modelo parte del backbone `timm/convnext_small.fb_in22k_ft_in1k`, preentrenado en ImageNet-22k y ajustado en ImageNet-1k, al que se añade una cabeza de clasificación coseno de 73 clases. Su relevancia es acotada: se trata de una prueba de concepto archivada ("archived", "proof-of-concept") conservada para comparaciones reproducibles, no de un modelo pensado para nuevas instalaciones. El autor remite explícitamente a la colección de 723 juegos (variantes Tiny, Nano y Full) para despliegues nuevos.

La entrada son capturas RGB redimensionadas de forma directa a 224x224 (sin recorte central, para preservar las cuatro esquinas del HUD) y la salida incluye logits de 73 clases más un embedding L2-normalizado de 768 dimensiones. El interés técnico está en su calibración (temperatura 0,797601) y en los umbrales de detección fuera de distribución (energía OOD -5,015806, confianza 0,35), que permiten rechazar juegos no soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Small (`convnext_small.fb_in22k_ft_in1k`) con cabeza de clasificacion coseno |
| Parametros totales | no disponible (el repo ocupa 0,2 GB en ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos ya exportados en ONNX, sin detalle de precision de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18), archivo unico de 190,2 MiB; ejecutable con ONNX Runtime |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional de la familia ConvNeXt, concretamente la variante Small del checkpoint `fb_in22k_ft_in1k` de timm, con una cabeza de clasificacion coseno adaptada a 73 clases. La entrada es un tensor `pixel_values` de tipo `float32` con forma `[batch, 3, 224, 224]` en RGB, redimensionado bicubico directo de la imagen completa a 224x224 (preserva las cuatro esquinas del HUD en lugar de aplicar recorte central) y normalizado con media y desviacion tipica de ImageNet. La salida consta de dos tensores: `logits` (`[batch, 73]`, pre-softmax) y `embedding` (`[batch, 768]`, caracteristicas penultimas L2-normalizadas).

El ajuste se realizo en una GPU NVIDIA L4 de Google Colab durante 20 epocas con precision mixta BF16, Mixup/CutMix, EMA y aumentos especificos de gameplay (recompresion JPEG, desenfoque, borrado aleatorio, sin volteo horizontal). La calibracion se llevo a cabo con 626 capturas de 15 juegos no soportados, fijando temperatura `T = 0,797601`, umbral de confianza 0,35 y umbral de energia OOD -5,015806. La evaluacion agrupa capturas por autor y elimina duplicados perceptuales.

## Capacidades

- Clasificacion de imagenes en 73 clases correspondientes a videojuegos de PC.
- Salida de logits pre-softmax y embedding de 768 dimensiones utilizable para recuperacion o agrupamiento.
- Deteccion de fuera de distribucion (juegos no soportados) mediante puntuacion de energia y umbral de confianza.
- Agregacion multi-fotograma: promediando logits de 3 a 5 fotogramas de un mismo clip se obtiene la prediccion a nivel de clip.
- Entrada RGB de imagen completa a 224x224 con resize bicubico directo.
- No dispone de capacidades de generacion de texto, codigo, vision general multilingue, tool calling ni agentes.

## Casos de uso

- Clasificacion automatica de capturas en bibliotecas de imagenes: el modelo etiqueta cada captura con uno de los 73 juegos en una sola pasada, lo que permite reorganizar colecciones sin metadatos previos.
- Organizacion de clips de gameplay: promediando logits de 3 a 5 fotogramas por clip se alcanza el rendimiento de cuatro fotogramas simulado (99,56% top-1), apto para indexar grabaciones.
- Moderacion o filtrado de contenido de videojuegos: al ejecutarse en CPU con ~50-91 ms por fotograma, puede integrarse en pipelines locales sin GPU para separar contenido de juego de otro tipo.
- Analisis de estudios de mercado sobre generos y títulos: los embeddings de 768 dimensiones permiten agrupar capturas de juegos visualmente cercanos y medir confusiones entre títulos de la misma saga o motor.
- Prototipado de aplicaciones de escritorio: el archivo ONNX unico con ONNX Runtime y `CPUExecutionProvider` simplifica la integracion en herramientas de escritorio sin infraestructura de inferencia.
- Base de comparacion reproducible: al conservarse archivado con pesos, umbrales y orden de etiquetas sin cambios, sirve como referencia historica frente a la coleccion de 723 juegos.
- Filtrado de juegos no soportados: la deteccion OOD por energia (AUROC 0,9073) permite marcar capturas de juegos fuera del conjunto de 73 clases antes de analizarlas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| Precision top-1 (un fotograma) | 0,8947 | Test dividido Funkbild |
| Precision top-5 (un fotograma) | 0,9612 | Test dividido Funkbild |
| F1 macro (un fotograma) | 0,8947 | Test dividido Funkbild |
| Precision top-1 con cuatro fotogramas simulados | 0,9956 | Test dividido Funkbild |
| AUROC de energia OOD (juegos no vistos) | 0,9073 | 15 juegos no soportados |

Ademas, la model card reporta por split: validacion (1.601 muestras) top-1 89,82%, top-3 95,88%, top-5 97,00%, F1 macro 0,8964, ECE 0,0189; test (1.596 muestras) top-1 89,47%, top-3 95,30%, top-5 96,12%, F1 macro 0,8947, ECE 0,0230; simulacion de cuatro fotogramas (1.825 muestras) top-1 99,56% y top-3 99,84%. En una comparacion posterior sobre clips reales, el modelo identifico 203 de 228 clips en 68 de sus 73 juegos.

## Requisitos de hardware

- Inferencia en CPU viable: ~50-91 ms por fotograma y ~167-371 ms por lote de 4 fotogramas en ONNX Runtime sobre un Ryzen 5 5600X.
- No requiere GPU; cualquier GPU consumer acelera la inferencia, pero no hay datos publicados de latencia en GPU.
- Modelo de 190,2 MiB en ONNX, cabe en memoria de cualquier equipo moderno.
- Despliegue con ONNX Runtime (`CPUExecutionProvider` documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Entrenamiento realizado en una NVIDIA L4 de Google Colab, 20 epocas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos comparativos con modelos de clasificacion de gameplay. El propio autor remite a los modelos de su coleccion de 723 juegos (variantes Tiny, Nano y Full, referenciadas como `elster-works/funkbild-game-classifier-v1`), pero no se aportan parametros ni metricas de esas variantes.

## Limitaciones y advertencias

- Cobertura limitada a 73 juegos populares de PC; los juegos no incluidos se detectan mediante energia y umbral de confianza, pero juegos visualmente similares de la misma saga o motor pueden generar falsos positivos con un solo fotograma.
- Modelo archivado ("archived", "proof-of-concept") para comparaciones reproducibles; el autor recomienda modelos de la coleccion de 723 juegos para instalaciones nuevas.
- Las metricas de cuatro fotogramas provienen de una simulacion que agrupa capturas separadas del mismo juego, no de clips reales; en clips reales el rendimiento baja (203 de 228 clips identificados).
- Sesgo por distribucion de datos: las capturas del conjunto de test proceden de un conjunto personalizado con agrupacion por autor y eliminacion de duplicados perceptuales, lo que no garantiza generalizacion a otras fuentes.
- Sin datos sobre sesgos sociales ni de contenido; el modelo no procesa texto ni idioma.
- Licencia MIT, sin restricciones conocidas para uso comercial.
- El modelo no genera texto ni razonamiento; su uso en produccion queda acotado a clasificacion de imagenes.
- No se publican parametros totales ni detalle de cuantizacion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/zekurio/alloy-game-classifier-poc
- Modelos recomendados por el autor (coleccion de 723 juegos): https://huggingface.co/collections/elster-works/funkbild-game-classifiers-6b2a9f85add8bd4fbfcaf0d4
- Variante Tiny: https://huggingface.co/elster-works/funkbild-game-classifier-v1
- Variante Nano: https://huggingface.co/elster-works/funkbild-game-classifier-v1-nano
- Variante Full: https://huggingface.co/elster-works/funkbild-game-classifier-v1-full
- Revision original: https://huggingface.co/elster-works/funkbild-game-classifier-poc/tree/d3e1d674dc0a7bffe07274c63bd7aaa06519d93f
- Backbone base: timm/convnext_small.fb_in22k_ft_in1k (referenciado en la model card)
- Evaluacion: `evaluation/evaluation_summary.md` y `evaluation/evaluation_report.json` (rutas dentro del repositorio)

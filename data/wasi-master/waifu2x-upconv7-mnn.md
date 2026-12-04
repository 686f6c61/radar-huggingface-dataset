# wasi-master/waifu2x-upconv7-mnn

## Resumen

waifu2x UpConv7 en formato MNN es una conversión de los modelos de superresolución 2x de waifu2x, el proyecto original de nagadomi publicado en 2015. Incluye dos variantes con los mismos pesos base: una entrenada para ilustración (artwork) y otra para fotografías. La conversión la ha realizado wasi-master para integrarlas en WM Keyboard, un teclado para Android, y se distribuyen en formato MNN, el runtime de inferencia de Alibaba pensado para dispositivos móviles.

No se trata de un modelo de lenguaje ni de un transformer generativo: es una red convolucional de superresolución de imagen de muy pequeño tamaño (unos 2,2 MB por variante en float32). Su función es duplicar la resolución de una imagen de entrada aplicando un factor 2x, con un recorte de 14 píxeles por lado en la salida, que pasa a tener dimensiones `2(H-14) x 2(W-14)`.

La relevancia de esta ficha es acotada: el modelo tiene 0 descargas y 0 likes en Hugging Face, no publica benchmarks y su interés práctico se limita a quien necesite ejecutar waifu2x dentro de una app móvil con MNN, sin depender de PyTorch ni de ONNX Runtime. Para cualquier otro caso de superresolución conviene valorar alternativas de mayor tamaño y rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de superresolución (waifu2x, variante UpConv7 con 7 capas convolucionales y capas de upconvolución) |
| Parametros totales | no disponible (pesos float32 de 2.212.756 bytes por variante; el número exacto de parámetros no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | solo float32; el autor advierte que el modo float16 de MNN produce píxeles incorrectos |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | MIT, copyright 2015 nagadomi |
| Formato de pesos | `.mnn` (MNN 3.6.1); conversión intermedia vía ONNX desde pesos JSON cargados en PyTorch |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo UpConv7 de waifu2x: una red convolucional que combina capas de convolución con capas de upconvolución (deconvolución) para aprender directamente la función de escalado 2x, en lugar de interpolar y luego refinar. Los pesos originales son los de `noise1_scale2.0x` en el commit `cc385f97a9debfe611316aabfd5d8bb30ba2dbeb` del repositorio de nagadomi, es decir, la variante de eliminación de ruido de nivel 1 con factor de escala 2.0.

El proceso de conversión documentado es: carga de los pesos JSON en PyTorch, exportación a ONNX y conversión con MNN 3.6.1 manteniendo float32. El autor reporta una desviación máxima de 0,0015 en escala 0-1 frente a PyTorch sobre teselas aleatorias, lo que sitúa la conversión dentro de un margen de error numérico aceptable para uso de consumo. No hay información sobre el dataset de entrenamiento original, el número de imágenes ni el régimen de entrenamiento más allá de lo que publique el proyecto waifu2x original; la model card no lo detalla.

## Capacidades

- Superresolución de imagen 2x sobre entradas RGB normalizadas en el rango 0-1, con tensor de entrada `[1, 3, H, W]`.
- Dos variantes especializadas: `art` para ilustración y dibujo, `photo` para fotografías.
- Reducción de ruido de nivel 1 integrada en los pesos (`noise1`), además del escalado.
- Inferencia en dispositivos móviles mediante el runtime MNN.
- No soporta tool calling, agentes, texto, visión semántica ni razonamiento multietapa: es exclusivamente un operador de imagen a imagen.
- Sin capacidades multilingües ni de comprensión de contenido: no interpreta la imagen, solo la escala.

## Casos de uso

- Integración en teclados móviles: es el caso de uso para el que se creó esta conversión, permitir que WM Keyboard escale imágenes pegadas o previsualizadas sin salir de la app y sin cargar un runtime pesado.
- Previsualización de imágenes en apps Android: escalar miniaturas o capturas a resolución de pantalla con un coste de memoria mínimo gracias a los 2,2 MB por variante.
- Reescalado de sprites y arte pixelado en juegos 2D: la variante `art` está entrenada para ilustración y mantiene bordes limpios en gráficos de baja resolución.
- Limpieza de capturas de pantalla o documentos escaneados a baja resolución: la variante `photo` con reducción de ruido nivel 1 mejora imágenes con compresión JPEG visible.
- Procesamiento por lotes offline en servidor ligero: al ser MNN, puede ejecutarse en CPU sin GPU y con un consumo de memoria despreciable, útil para pipelines de reescalado masivo de imágenes pequeñas.
- Prototipado de pipelines de superresolución en entornos con restricciones de dependencias: sirve como baseline rápido para comparar contra modelos mayores antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la desviación máxima de 0,0015 (escala 0-1) frente a la implementación en PyTorch sobre teselas aleatorias, que mide fidelidad de la conversión, no calidad de superresolución (PSNR, SSIM) ni velocidad.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo ocupa unos 2,2 MB de pesos en float32 y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; MNN puede usar aceleración por CPU, GPU móvil o NPU si el runtime lo soporta, pero no se documentan configuraciones concretas.
- Cabe en cualquier dispositivo consumer, incluidos móviles de gama baja: el tamaño de pesos es de 2,2 MB por variante.
- Despliegue: runtime MNN (versión 3.6.1 usada en la conversión); también puede reproducirse la ruta PyTorch u ONNX si se parte de los pesos originales.
- Latencia y throughput: no disponibles. Dependen del tamaño de la imagen de entrada y del backend MNN; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Tamaño de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| waifu2x UpConv7 (esta ficha, MNN) | CNN, waifu2x | 2x | 2,2 MB por variante | MIT | Hugging Face, MNN |
| waifu2x original (nagadomi) | CNN, waifu2x | 2x y otras | no disponible aquí | MIT | GitHub, varios formatos |
| Real-ESRGAN | GAN de superresolución | 2x, 4x | decenas de MB (no disponible el dato exacto aquí) | BSD-3-Clause (según su repo) | Hugging Face, GitHub |
| SwinIR | Transformer de restauración | 2x, 4x | decenas de MB (no disponible el dato exacto aquí) | Apache 2.0 (según su repo) | Hugging Face, GitHub |

La comparación cualitativa: waifu2x UpConv7 es el más ligero y el más antiguo de los cuatro, pensado para móvil; Real-ESRGAN y SwinIR ofrecen mayor calidad perceptiva en fotografía pero con un coste de cómputo y memoria muy superior. No se dispone de cifras de PSNR/SSIM comparativas en la información proporcionada.

## Limitaciones y advertencias

- Solo float32: el modo float16 de MNN produce píxeles incorrectos según el autor; cualquier despliegue debe forzar float32.
- Recorte de bordes: la salida es `2(H-14) x 2(W-14)`, por lo que se pierden 14 píxeles por lado de la entrada; hay que gestionar el padding si se procesan imágenes completas.
- Modelo de 2015: los pesos originales son antiguos y no incorporan las mejoras de las arquitecturas de superresolución posteriores (Real-ESRGAN, SwinIR, etc.).
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad más allá de la fidelidad de la conversión.
- Cero tracción en Hugging Face (0 descargas, 0 likes): sin validación comunitaria ni issues reportados.
- Licencia MIT permisiva, compatible con uso comercial, pero conviene conservar el aviso de copyright de nagadomi.
- Especialización limitada: la variante `art` puede dar resultados pobres en fotografía y viceversa; no hay un modo unificado.
- No procesa texto, no entiende el contenido de la imagen y no tiene capacidades de razonamiento: no debe presentarse como modelo multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/wasi-master/waifu2x-upconv7-mnn
- Repositorio de datos y notas de construcción: https://github.com/wasi-master/wmkeyboard-data/blob/main/models/README.md
- WM Keyboard: https://github.com/wasi-master/wmkeyboard
- waifu2x original de nagadomi: https://github.com/nagadomi/waifu2x
- Commit de los pesos fuente: `cc385f97a9debfe611316aabfd5d8bb30ba2dbeb` en el repositorio de nagadomi
- Runtime MNN: no se proporciona enlace en la información disponible

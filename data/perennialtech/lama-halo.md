# perennialtech/lama-halo

## Resumen

LaMa-Halo es un modelo de inpainting (relleno de zonas borradas) especializado en texto y onomatopeyas (SFX) de manga. Lo desarrolla perennialtech como componente del proyecto Koharu, una herramienta de edición de manga. Se construye sobre `mayocream/lama-manga`, un modelo Big-LaMa de 18 bloques con arquitectura `FFCResNetGenerator`, y le añade una cabeza de pre-detección de halos denominada `HaloDetectorUNet` de 3 niveles.

El conjunto pesa 51,5 millones de parámetros en 872 tensores FP32 y se distribuye en tres formatos: SafeTensors en FP32 para inferencia con PyTorch o LibTorch, y un grafo ONNX dinámico preparado para TensorRT-RTX con recortes de 512x512 a 768x768. El modelo integra el detector de halos y el backbone en una sola pasada, de modo que el usuario puede dar una máscara binaria aproximada y el modelo refina automáticamente el contorno de la zona a rellenar.

Su relevancia práctica está en el nicho del procesado de manga: permite eliminar texto y SFX de las viñetas de forma automática antes de traducir o reentintar, con una licencia MIT permisiva y una interfaz ONNX pensada para despliegue en producción con aceleración por hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Big-LaMa `FFCResNetGenerator` de 18 bloques con cabeza `HaloDetectorUNet` de 3 niveles |
| Parametros totales | 51.454.660 (51,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; recortes de 512x512 a 768x768 en ONNX) |
| Tipos de cuantizacion | FP32 (SafeTensors); FP16 con DFT ortogonales dinámicas en FP32 dentro del grafo ONNX; soporte TensorRT-RTX |
| Idiomas soportados | No disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (FP32) y ONNX (grafo dinámico) |

## Arquitectura y entrenamiento

El modelo hereda el backbone de `mayocream/lama-manga`, un `FFCResNetGenerator` de 18 bloques de tipo Big-LaMa, arquitectura original de `advimman/lama` (licencia Apache-2.0). La innovación de este modelo es la incorporación de `HaloDetectorUNet`, una cabeza de segmentación de 3 niveles que se ejecuta antes del backbone para refinar la máscara de entrada y detectar los halos o bordes residuales que suelen quedar al borrar texto en viñetas.

El grafo ONNX incluido en el repositorio integra el detector de halos en FP32, un backbone FFC con batch-norm plegada en FP16 y DFT ortogonales dinámicas en FP32. Además, aplica un bloqueo monocromo determinista sobre los píxeles pintados y un paso directo exacto de la entrada fuera de la región marcada, de modo que solo se modifica el área indicada por la máscara. No se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; al tratarse de un modelo de imagen, esos conceptos no aplican directamente.

## Capacidades

- Inpainting de imagen a imagen especializado en texto y SFX de manga.
- Detección automática de halos y refinado de máscara mediante `HaloDetectorUNet`.
- Entrada de máscara binaria (`1` = rellenar, `0` = conservar) y mapa de distancia con signo normalizada como pistas auxiliares.
- Conservación exacta de los píxeles fuera de la región marcada (paso directo de la entrada).
- Bloqueo monocromo determinista en los píxeles pintados, útil para fondos de trama o tramas de grises.
- Resolución dinámica en ONNX: recortes de 512x512 a 768x768.
- Inferencia acelerada mediante TensorRT-RTX.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo textual.

## Casos de uso

- Limpieza de viñetas antes de traducir: el modelo elimina el texto original de los bocadillos y deja el fondo reconstruido, listo para superponer la traducción. La máscara binaria permite indicar solo las zonas de texto y el detector de halos evita restos en los bordes.
- Eliminación de onomatopeyas (SFX) integradas en el dibujo: el bloqueo monocromo y el paso directo fuera de la máscara conservan las líneas de tinta del dibujo mientras se rellena el área de la SFX.
- Pipeline de escaneo y restauración de manga: integrado en un flujo de digitalización, el modelo reconstruye zonas dañadas o con manchas usando la máscara como guía.
- Edición interactiva en la aplicación Koharu: el modelo está diseñado para esta herramienta, de modo que el usuario pinta una máscara aproximada y el refinado de halos ajusta el contorno automáticamente.
- Procesado por lotes en servidor con TensorRT-RTX: el grafo ONNX dinámico permite servir recortes de 512x512 a 768x768 con aceleración por GPU en un pipeline de producción.
- Reentintado o recoloreado de páginas: al rellenar zonas de texto con el color o trama de fondo, se obtiene una base limpia sobre la que aplicar color posteriormente.
- Generación de datos de entrenamiento para modelos de segmentación de texto en manga: el modelo puede usarse para producir pares imagen-máscara limpios a partir de páginas escaneadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 51,5 M de parámetros, el peso en FP32 ocupa aproximadamente 206 MB y en FP16 unos 103 MB; la VRAM total depende del tamaño del recorte (512x512 a 768x768) y de los buffers intermedios, pero debería situarse en el rango de 1 a 3 GB.
- GPU recomendadas: cualquier GPU con soporte TensorRT-RTX para el grafo ONNX; para PyTorch/LibTorch, GPUs NVIDIA con CUDA.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU NVIDIA moderna con al menos 4 GB de VRAM (por ejemplo, RTX 3060 o superiores); no se dispone de datos oficiales de compatibilidad verificada.
- Opciones de despliegue: TensorRT-RTX mediante el grafo ONNX incluido, PyTorch o LibTorch con los pesos SafeTensors, y ONNX Runtime para el grafo dinámico.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| LaMa-Halo (este modelo) | 51,5 M | Recortes 512x512 a 768x768 (ONNX dinámico) | MIT | Hugging Face, SafeTensors y ONNX |
| mayocream/lama-manga | No disponible | No disponible | MIT | Hugging Face |
| advimman/lama (Big-LaMa) | No disponible | No disponible | Apache-2.0 | GitHub y Hugging Face |

LaMa-Halo es un fine-tune de `mayocream/lama-manga` con la cabeza de detección de halos añadida; frente a su modelo base, la diferencia principal es el refinado automático de máscara y la exportación ONNX optimizada para TensorRT. Frente a la implementación original de LaMa, LaMa-Halo está especializado en manga y en la eliminación de texto y SFX, mientras que LaMa original es un modelo general de inpainting.

## Limitaciones y advertencias

- Es un modelo de imagen especializado en manga; no es adecuado para inpainting fotorrealista ni para otros dominios sin reentrenamiento.
- No se han publicado evaluaciones cuantitativas de calidad (PSNR, SSIM, FID) en la información disponible.
- El grafo ONNX está pensado para recortes de 512x512 a 768x768; resoluciones fuera de ese rango pueden no estar soportadas o degradar el resultado.
- La máscara de entrada debe ser binaria y el mapa de distancia con signo debe calcularse externamente con la fórmula indicada en la model card; un cálculo incorrecto puede afectar al resultado.
- El bloqueo monocromo determinista puede no ser deseable en fondos a color o con degradados.
- Licencia MIT permisiva, pero el backbone deriva de `advimman/lama` (Apache-2.0) y de `mayocream/lama-manga` (MIT); conviene revisar el fichero NOTICE para atribuciones en uso comercial.
- No dispone de capacidades textuales ni multilingües; no debe usarse como modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/perennialtech/lama-halo
- Modelo base: https://huggingface.co/mayocream/lama-manga
- Arquitectura LaMa original: https://github.com/advimman/lama
- Proyecto Koharu: https://github.com/perennialtech/koharu

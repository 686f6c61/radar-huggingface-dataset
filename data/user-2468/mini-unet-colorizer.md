# User-2468/mini-unet-colorizer

## Resumen

Mini Photo Colorizer v3.0 es un modelo compacto de colorización automática de fotografías en escala de grises, desarrollado por el usuario User-2468 y publicado en Hugging Face bajo el identificador `User-2468/mini-unet-colorizer`. Su objetivo es predecir colores plausibles para fotografías ordinarias sin depender de modelos semánticos externos, servicios de recuperación ni ensamblados, lo que lo hace adecuado para aplicaciones de consumo con requisitos de recursos muy bajos.

El modelo se construye sobre un encoder MobileNetV3 Large preentrenado en ImageNet, una pirámide de características de 128 canales, 16 consultas de color y dos bloques de atención, con un total de 3.994.676 parámetros aprendidos (4.019.082 según los metadatos del Hub). La arquitectura es un U-Net ligero con decodificador basado en paleta compartida y máscaras de asignación espacial, con un residual local acotado.

Es relevante porque demuestra que es posible obtener colorización fotográfica aceptable con menos de cuatro millones de parámetros, lo que permite ejecución en CPU y en GPU de gama baja, y porque publica pesos en safetensors, un grafo ONNX fijo de 256×256 y una exportación cuantizada en texto Base93. La versión v3.0 es la liberación de producción revisada; una continuación de cuatro paletas con 3.995.832 parámetros no fue promovida tras la revisión final del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net ligero con encoder MobileNetV3 Large, piramide de caracteristicas de 128 canales, 16 consultas de color y dos bloques de atencion |
| Parametros totales | 3.994.676 aprendidos (4.019.082 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolucion de red por defecto 256 px de lado maximo, salida hasta 12 megapixeles) |
| Tipos de cuantizacion | Exportacion Base93 en texto (cuantizacion con perdida), ONNX float, checkpoint FP32 en safetensors |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | unlicense |
| Formato de pesos | safetensors, ONNX, exportacion Base93 en texto |

## Arquitectura y entrenamiento

El modelo emplea un encoder MobileNetV3 Large con inicializacion ImageNet V2, del que se descarta el clasificador y se conservan todos los parametros restantes. Sobre las caracteristicas del encoder se construye una piramide de 128 canales que alimenta un decodificador con 16 consultas de color y dos bloques de atencion. El decodificador genera una paleta compartida y mascaras de asignacion espacial con un residual local acotado. El espacio de color de trabajo es Lab: el modelo predice los canales `ab` en float y la luminancia original se conserva, con un modelo lineal local guiado por luminancia para reescalar el color y compresion al gamut sRGB.

El entrenamiento utiliza 16.230 fotografias filtradas procedentes de archivos parquet fijados de Imagenette y COCO, con caracteristicas de encoder preentrenadas en ImageNet y objetivos artisticos generados por DDColor (revision de checkpoint `aa10f72fffc89a6658e37b48556050b4d9a26f63`). PalGAN se cita como referencia para los experimentos de paleta y realismo, pero la implementacion no es una reproduccion. Los scripts de entrenamiento, revisiones de datos y experimentos historicos se conservan bajo `experiments/`. El modelo cuenta con 5.324 parametros de margen por debajo del limite estricto de cuatro millones.

## Capacidades

- Colorizacion automatica de fotografias en escala de grises a partir de una unica imagen de entrada.
- Prediccion de canales `ab` en espacio Lab con conservacion de la luminancia original.
- Salida a resolucion completa de la entrada, manteniendo orientacion y canal alfa, hasta 12 megapixeles.
- Control de saturacion entre 0 y 1,5 (valor por defecto 1,0).
- Control del radio de suavizado a resolucion de red (valores 4, 8 y 16).
- Inferencia en CPU y CUDA mediante API de Python y linea de comandos.
- Grafo ONNX fijo de 256×256 con salida `ab` en float para despliegue sin PyTorch.
- Carga de checkpoints multi-paleta compatibles en el Space de demostracion sin descargar codigo Python arbitrario.
- Exportacion cuantizada en texto Base93 con decodificadores en Python y JavaScript.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Restauracion de albumes familiares digitalizados: el modelo colorea fotografias historicas en escala de grises conservando la resolucion original hasta 12 megapixeles, con control de saturacion para evitar tonos sepia excesivos.
- Aplicacion movil o de escritorio de retoque fotografico: al tener menos de cuatro millones de parametros y ejecutarse en CPU, puede integrarse en un pipeline local sin servidor GPU.
- Procesamiento por lotes en servidor modesto: el grafo ONNX de 256×256 permite desplegar la inferencia con ONNX Runtime en contenedores sin dependencia de PyTorch.
- Demostracion interactiva en Spaces con ZeroGPU: el Space publicado ofrece tres niveles de detalle de entrada (Standard, Detailed, Maximum) y salida PNG a resolucion completa.
- Prototipado de investigacion en colorizacion: los scripts de entrenamiento, revisiones de datos y experimentos quedan versionados, lo que facilita reproducir o extender el pipeline con objetivos DDColor.
- Evaluacion de cuantizacion agresiva: la exportacion Base93 (4.946.819 bytes, 4.949.484 como cadena JSON) permite estudiar el impacto de la cuantizacion con perdida en la fidelidad de color.
- Integracion en visores de archivo o gestores de fotos: la API de Python (`load_colorizer`, `colorize`) y la CLI (`inference.py input.jpg output.png`) simplifican la incorporacion en herramientas de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona metricas auxiliares contra la imagen original a color, revision visual y diagnosticos de retencion de color en `RELEASE_REPORT.md` y `QA.json`, pero no se proporcionan cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el checkpoint de 3,99 millones de parametros; el grafo ONNX fijo de 256×256 reduce aun mas el consumo.
- GPU recomendadas: cualquier GPU con CUDA, incluidas GTX 1060, RTX 3050, RTX 4090, A100 o H100; el modelo no requiere GPU de gama alta.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU de consumo moderna e incluso en GPU integradas.
- Ejecucion en CPU: soportada explicitamente mediante `--device cpu` en la CLI y en la API de Python.
- Opciones de despliegue: PyTorch (`inference.py`), ONNX Runtime con `colorizer.onnx`, Gradio con ZeroGPU (`app.py`), y decodificadores en Python y JavaScript para la exportacion Base93.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio ocupa 25,1 GB, aunque los pesos de inferencia son de pocos megabytes; el tamano se debe a artefactos de entrenamiento y experimentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini Photo Colorizer v3.0 | 3.994.676 aprendidos | Red 256 px, salida hasta 12 MP | Sin benchmarks publicados | unlicense | Hugging Face, ONNX, Base93 |
| DDColor | no disponible | no disponible | no disponible | no disponible | Referencia citada como fuente de objetivos artisticos |
| PalGAN | no disponible | no disponible | no disponible | no disponible | Referencia citada para experimentos de paleta y realismo |

No se dispone de datos comparativos de parametros, contexto, rendimiento ni licencia de DDColor y PalGAN en la informacion proporcionada; se citan unicamente como referencias tecnicas del entrenamiento.

## Limitaciones y advertencias

- Una imagen en escala de grises admite varias colorizaciones igualmente plausibles; las salidas no deben presentarse como hechos historicos recuperados.
- Limitaciones conocidas: elecciones de color apagadas o calidas/sepia, tonos incorrectos en ropa y objetos, sangrado de color residual alrededor de objetos pequenos y resultados pobres en superficies o escenas poco habituales.
- Dominio de evaluacion principal limitado a fotografias ordinarias; quedan fuera danos severos de escaneo, imagenes astronomicas e ilustraciones.
- El modelo no repara arañazos ni reconstruye detalle perdido.
- La consistencia de superficie no equivale a asignar un color uniforme a un objeto con patron.
- Posible solapamiento con el preentrenamiento upstream (ImageNet); la evaluacion no garantiza contenido no visto ni calidad universal.
- La exportacion Base93 es una cuantizacion con perdida; el checkpoint FP32 en safetensors sigue siendo la liberacion estandar de ejecucion.
- La continuacion de cuatro paletas (3.995.832 parametros) no fue promovida por reducir la cobertura de color y dejar las fotografias historicas apagadas.
- La licencia unlicense permite uso comercial sin restricciones, pero no se ofrece garantia alguna sobre la calidad o idoneidad de las salidas.
- La cuantizacion puede introducir pequenas diferencias de luminancia respecto a la entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/User-2468/mini-unet-colorizer
- Space de demostracion: https://huggingface.co/spaces/User-2468/mini-unet-colorizer
- Paper DDColor: https://arxiv.org/abs/2212.11613
- Paper PalGAN: https://arxiv.org/abs/2210.11204
- Documentacion de TorchVision MobileNetV3 Large: https://docs.pytorch.org/vision/0.21/models/generated/torchvision.models.mobilenet_v3_large.html

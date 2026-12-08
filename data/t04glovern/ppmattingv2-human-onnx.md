# t04glovern/ppmattingv2-human-onnx

## Resumen

PP-MattingV2 (human, STDC1, 512) en formato ONNX es una exportación del modelo de matting humano de PaddleSeg, desarrollado por los autores de PaddlePaddle y redistribuido por t04glovern. El modelo resuelve una tarea concreta de segmentación fina: dada una imagen o fotograma de vídeo con una persona, devuelve una máscara alfa (alpha matte) por píxel donde 1 corresponde a la persona y 0 al fondo, con valores intermedios en zonas de transición como el pelo o los bordes de la ropa. Es relevante porque permite eliminar fondos con calidad de recorte profesional sin depender del ecosistema PaddlePaddle: al estar en ONNX, se puede ejecutar con onnxruntime en Python, C++, JavaScript o en el navegador.

La arquitectura subyacente es PP-MattingV2 con backbone STDC1, una red convolucional diseñada específicamente para matting de retratos y optimizada para resoluciones de trabajo en torno a 512 píxeles en el lado corto. La exportación mantiene los pesos originales sin modificar y solo cambia el formato, además de hacer dinámicas las dimensiones de altura y anchura para aceptar entradas de distintos tamaños (múltiplos de 32).

El repositorio tiene un tamaño declarado de 0.0 GB, sin descargas ni likes en el momento de la consulta, y se publicó en diciembre de 2026. La licencia es Apache 2.0, igual que la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN PP-MattingV2 con backbone STDC1 (PaddleSeg) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (solo se distribuye el ONNX en float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 11), entrada float32 `[1, 3, h, w]`, salida float32 `[1, 1, h, w]` |

## Arquitectura y entrenamiento

PP-MattingV2 es una red convolucional para matting de imagen completa, no un transformer. El backbone STDC1 (Short-Term Dense Concatenate) está pensado para extraer características con bajo coste computacional, y la cabeza de matting produce una máscara alfa de un solo canal con valores en [0, 1]. La variante exportada es la especializada en personas (`ppmattingv2-stdc1-human_512`), entrenada por los autores de PaddleSeg sobre datos de retratos humanos. No se dispone de información sobre el número exacto de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicaron etapas de refinamiento específicas más allá de lo que documenta PaddleSeg.

La conversión se realizó con `paddle2onnx==1.0.6` en opset 11, con el checker de ONNX activado. Se hicieron dinámicas las dimensiones de altura y anchura mediante `onnx.tools.update_model_dims` y se eliminaron las entradas `value_info` de tamaño fijo obsoletas. La validación se llevó a cabo con onnxruntime 1.19 en CPU a resoluciones de 288×512, 512×896 y 512×512. El preprocesado de referencia limita el lado corto a 512 y redimensiona cada lado a un múltiplo de 32; para vídeo se recomienda un lado corto de 288 para reducir coste manteniendo una máscara aceptable.

## Capacidades

- Generación de alpha mattes de alta calidad para personas: separa pelo, bordes suaves y zonas semitransparentes del fondo.
- Entrada de imagen RGB normalizada a [-1, 1] mediante `x / 127.5 - 1`, con altura y anchura dinámicas en múltiplos de 32.
- Salida de máscara alfa de un canal en el rango [0, 1], directamente usable como canal de transparencia.
- Procesamiento de fotogramas de vídeo: el mismo modelo sirve para extracción de fondos en tiempo real si se ajusta la resolución.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo puramente visual de segmentación.
- No tiene capacidades multilingües ni de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá del matting de personas.

## Casos de uso

- Eliminación de fondos en fotografía de retrato: se pasa la imagen redimensionada a múltiplos de 32 (por ejemplo 512×896) y se usa la máscara alfa como canal de transparencia para generar PNG con fondo transparente.
- Sustitución de fondo en videollamadas o streaming: procesando cada fotograma a 288×512 se obtiene una máscara por frame que permite componer al sujeto sobre un fondo virtual con coste moderado en CPU.
- Edición de vídeo y postproducción: integración en pipelines de composición (por ejemplo con FFmpeg o OpenCV) para aislar al sujeto y aplicar corrección de color o efectos solo sobre la persona.
- Generación de avatares y contenido para redes sociales: recorte automático de retratos para stickers, miniaturas o material promocional sin intervención manual.
- Preprocesado para otros modelos de visión: la máscara alfa permite recortar al sujeto antes de pasarlo a un modelo de reconocimiento facial, reidentificación o análisis de pose, reduciendo ruido de fondo.
- Aplicaciones web en el navegador: al ser ONNX, se puede ejecutar con onnxruntime-web en el cliente para funciones de recorte de fondo sin enviar imágenes a un servidor, lo que ayuda a la privacidad.
- Automatización de catálogos de moda o retratos corporativos: procesado por lotes de fotografías de personas para homogeneizar fondos en fichas de producto o directorios de empleados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; al ser una CNN STDC1 con entrada en torno a 512×288 o 512×896 y pesos en float32, el consumo es moderado y cabe holgadamente en GPUs de consumo, aunque no se especifica una cifra exacta.
- GPU recomendadas: cualquier GPU con soporte CUDA para onnxruntime (por ejemplo RTX 3060, RTX 4090, A100, H100); también funciona en CPU, tal como se validó con onnxruntime 1.19.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con al menos unos pocos GB de VRAM; no se dispone de cifra oficial.
- Opciones de despliegue: onnxruntime (Python, C++, C#, JavaScript), onnxruntime-web para navegador, y cualquier runtime compatible con ONNX (por ejemplo TensorRT, OpenVINO) previa conversión.
- Latencia y throughput estimados: no disponibles; la model card solo confirma que se validó en CPU a 288×512, 512×896 y 512×512 sin reportar tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-MattingV2 human STDC1 512 (este) | CNN matting (PaddleSeg) | RGB dinámica, múltiplos de 32 | Alpha matte 1 canal | Apache 2.0 | ONNX en HF |
| PP-MattingV2 original (PaddleSeg) | CNN matting (PaddleSeg) | Fija según configuración | Alpha matte | Apache 2.0 | Pesos Paddle en repositorio PaddleSeg |
| Modelos de matting tipo RVM / RobustVideoMatting | CNN recurrente para vídeo | Vídeo RGB | Alpha matte por frame | no disponible en esta ficha | Repositorios propios |
| Segmentación semántica genérica (p. ej. DeepLab) | CNN segmentación | RGB | Máscara de clases | variable | Múltiples |

No se dispone de datos de rendimiento comparativo en la información proporcionada, por lo que la comparación se limita a aspectos de formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Especializado en personas: el modelo está entrenado para matting humano y no se espera buen rendimiento en objetos, animales o escenas sin personas.
- Resolución de trabajo limitada: el preprocesado de referencia fija el lado corto a 512; entradas mucho mayores pueden degradar la máscara o requerir redimensionado.
- Restricción de forma: altura y anchura deben ser múltiplos de 32; si no se cumple, la inferencia falla o produce resultados incorrectos.
- Riesgo de bordes imperfectos en pelo muy fino, movimiento rápido en vídeo o fondos con colores similares a la ropa.
- No hay información sobre sesgos demográficos, de tono de piel o de iluminación en el entrenamiento; conviene validar en el dominio de producción.
- Licencia Apache 2.0 permite uso comercial, pero los pesos son obra de los autores de PaddlePaddle y deben conservarse los avisos de atribución correspondientes.
- Repositorio con 0 descargas y sin validación comunitaria: no hay evidencia pública de robustez en producción más allá de las pruebas del autor.
- No incluye cuantizaciones ni versiones optimizadas (por ejemplo INT8), por lo que el despliegue en dispositivos muy limitados requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t04glovern/ppmattingv2-human-onnx
- Repositorio PaddleSeg (matting): https://github.com/PaddlePaddle/PaddleSeg/tree/release/2.9/Matting
- Pesos originales de inferencia: https://paddleseg.bj.bcebos.com/matting/models/deploy/ppmattingv2-stdc1-human_512.zip
- Herramienta de conversión paddle2onnx: https://github.com/PaddlePaddle/Paddle2ONNX
- onnxruntime: https://github.com/microsoft/onnxruntime

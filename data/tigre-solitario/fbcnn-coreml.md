# tigre-solitario/FBCNN-CoreML

## Resumen

FBCNN-CoreML es la conversion a Core ML del modelo FBCNN (Flexible Blind JPEG Artifacts Removal) en su variante a color, desarrollado originalmente por Jiaxi Jiang, Kai Zhang y Radu Timofte y publicado en ICCV 2021. El modelo realiza restauracion de imagen eliminando artefactos de compresion JPEG (bloques y ruido) de forma "ciega", es decir, sin conocer a priori la calidad de compresion de la imagen. Esta conversion, obra del usuario tigre-solitario, empaqueta los pesos originales en un ML Program optimizado para ejecutarse en el Neural Engine de dispositivos Apple (iPhone, iPad y Mac).

La relevancia actual radica en que permite ejecutar localmente y con aceleracion hardware una tarea de restauracion de imagen que tradicionalmente requiere modelos pesados de vision en servidor. El paquete incluye una interfaz de doble entrada (imagen y factor de calidad) y doble salida (imagen limpia y estimacion de calidad), lo que facilita pipelines de procesado por tiles de 512 x 512 con coherencia entre bloques adyacentes.

No se dispone de datos sobre numero de parametros, contexto (no aplica al ser un modelo de imagen) ni idiomas, ya que se trata de un modelo de vision image-to-image y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de restauracion de imagen FBCNN (variante color), convertida a Core ML ML Program |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada por tiles de 512 x 512) |
| Tipos de cuantizacion | pesos y sumas en half-float (float16); entrada y salida en float32 |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML ML Program (`.mlpackage.zip`), 0,3 GB de tamano de repo |

## Arquitectura y entrenamiento

FBCNN es una red de restauracion de imagen disenada para eliminar artefactos de compresion JPEG de forma flexible y ciega. La innovacion principal del trabajo original (Jiang, Zhang y Timofte, ICCV 2021) es la capacidad de estimar la calidad JPEG de la imagen de entrada y condicionar el proceso de restauracion a un factor de calidad configurable (`qf = 1 - calidad_JPEG / 100`), de modo que un mismo modelo cubre distintos niveles de compresion sin reentrenar. La arquitectura se compone de un encoder que produce la estimacion de calidad (`qf_pred`) y un modulo de restauracion que usa esa informacion junto con el `qf` proporcionado por el usuario para limpiar la imagen.

La conversion a Core ML mantiene los pesos originales de `fbcnn_color.pth` (release v1.0) sin cambios mas alla del formato. La entrada es un tensor `image` de forma 1 x 3 x 512 x 512 en float32 (RGB, rango 0 a 1) y un tensor `qf` de forma 1 x 1 en float32. Las salidas son `clean` (1 x 3 x 512 x 512, RGB 0 a 1) y `qf_pred` (1 x 1). No se dispone de informacion sobre el dataset de entrenamiento original (numero de imagenes, composicion) en la informacion proporcionada.

## Capacidades

- Eliminacion de artefactos de compresion JPEG (bloques y ruido) en imagenes a color.
- Restauracion ciega: estima la calidad JPEG de la entrada mediante `qf_pred` sin conocerla a priori.
- Control flexible del nivel de limpieza mediante el parametro `qf` (un valor mayor implica limpieza mas agresiva).
- Procesado por tiles de 512 x 512 con solapamiento, pensado para imagenes de mayor resolucion.
- Ejecucion acelerada en Neural Engine de Apple, con precision half-float en pesos y sumas.
- No dispone de capacidades de generacion de texto, codigo, tool calling, agentes ni multilingues, al ser un modelo de vision image-to-image.

## Casos de uso

- Limpieza de fotos en apps de edicion para iOS y macOS: el modelo se integra como ML Program y se ejecuta en el Neural Engine, permitiendo restaurar fotos comprimidas con JPEG en el propio dispositivo sin enviar datos a la nube.
- Recuperacion de imagenes historicas o de baja calidad: se puede aplicar a fotografias almacenadas con compresion alta para reducir bloques visibles antes de reescalarlas o imprimirlas.
- Preprocesado en pipelines de vision por computador: reducir artefactos JPEG antes de alimentar modelos de deteccion o segmentacion que se degradan con imagenes muy comprimidas.
- Procesado por lotes en servidores Mac: usando tiles de 512 x 512 con solapamiento y un `qf` comun calculado por mediana de `qf_pred`, se puede limpiar un archivo completo de imagenes manteniendo coherencia entre tiles.
- Restauracion en apps de mensajeria o redes sociales: limpiar imagenes reenviadas y recomprimidas varias veces antes de mostrarlas o guardarlas.
- Digitalizacion de documentos escaneados en JPEG: mejorar la legibilidad reduciendo artefactos de bloque alrededor de texto y bordes.
- Herramienta de escritorio para fotografia: integrar el modelo en un flujo de edicion en Mac para limpiar fotos antes de exportarlas a otros formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado por el autor es una comprobacion de fidelidad frente al modelo PyTorch original: 52 dB de PSNR en una imagen de 1536 x 2048 procesada por tiles, tanto en Neural Engine como en GPU, sin diferencias visibles.

## Requisitos de hardware

- El modelo esta disenado para ejecutarse en el Neural Engine de dispositivos Apple (iPhone, iPad y Mac) mediante Core ML.
- Tamano del paquete: 0,3 GB, con pesos en half-float, lo que reduce el uso de memoria frente a la version float32.
- Entrada por tiles de 512 x 512, por lo que la memoria de trabajo depende del numero de tiles procesados simultaneamente.
- No se dispone de datos sobre VRAM, GPU recomendadas (A100, H100, RTX 4090) ni latencia o throughput estimados, ya que el modelo esta orientado a hardware Apple y no a GPUs NVIDIA.
- Opciones de despliegue: Core ML en iOS, iPadOS y macOS; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FBCNN-CoreML (este) | Restauracion JPEG, Core ML | no disponible | no aplica (tiles 512 x 512) | Apache-2.0 | Hugging Face (Core ML) |
| FBCNN original (PyTorch) | Restauracion JPEG, PyTorch | no disponible | no aplica | Apache-2.0 | GitHub jiaxi-jiang/FBCNN |
| Otros modelos de eliminacion de artefactos JPEG | Restauracion de imagen | no disponible | no aplica | no disponible | no disponible |

La comparativa se limita a la version original en PyTorch del mismo modelo, ya que no se dispone de informacion sobre alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una conversion del modelo original, hereda las limitaciones de FBCNN: puede introducir suavizado excesivo en imagenes con texturas finas si el `qf` es demasiado alto.
- El procesado por tiles requiere solapamiento y un `qf` comun (por ejemplo, mediana de `qf_pred`) para evitar discontinuidades entre tiles adyacentes.
- No se dispone de informacion sobre sesgos del modelo ni sobre su comportamiento en dominios especificos (imagenes medicas, satelitales, etc.).
- Riesgo de alucinacion de detalle: como todo modelo de restauracion, puede reconstruir texturas que no estaban en la imagen original.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda mantener la atribucion a los autores originales (Jiang, Zhang y Timofte).
- El modelo esta restringido a hardware Apple con soporte Core ML; no es directamente desplegable en GPUs NVIDIA ni en entornos Linux sin conversion adicional.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre el rendimiento en imagenes no JPEG o con compresiones distintas.

## Enlaces

- Hugging Face: https://huggingface.co/tigre-solitario/FBCNN-CoreML
- Codigo y pesos originales: https://github.com/jiaxi-jiang/FBCNN
- Paper original (ICCV 2021): "Towards Flexible Blind JPEG Artifacts Removal", Jiaxi Jiang, Kai Zhang, Radu Timofte.

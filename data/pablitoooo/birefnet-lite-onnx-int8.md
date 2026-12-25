# pablitoooo/birefnet-lite-onnx-int8

## Resumen

BiRefNet-lite ONNX INT8 es una exportación cuantizada del modelo BiRefNet_lite de Peng Zheng et al., diseñada para segmentación dicotómica de imagen de alta resolución y, en particular, para eliminación de fondos. El repositorio lo publica el usuario pablitoooo y no es una versión oficial de los autores originales; su propósito declarado es servir como motor de eliminación de fondos en el dispositivo dentro de la aplicación Lapis para Android.

El artefacto principal es un único fichero ONNX de 47.428.513 bytes (`bilite-dc-w8.onnx`) que almacena los pesos grandes en INT8 por canal y los pequeños en FP16, reconvirtiéndolos a FP32 con nodos estándar de ONNX en tiempo de carga. La consecuencia práctica es una descarga reducida mientras el cómputo sigue siendo en FP32, sin reentrenamiento. Independientemente de la nomenclatura "INT8" del identificador, la inferencia no se ejecuta en INT8.

Su relevancia radica en que ofrece un modelo de segmentación de 44,2 MB de una familia reconocida (BiRefNet) en un formato portable y ejecutable con ONNXRuntime, lo que facilita el despliegue en móvil y en entornos sin framework de deep learning, siempre que se acepten las condiciones de la licencia MIT y de los datasets de entrenamiento originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-lite (Bilateral Reference Network), red de segmentación dicotómica de imágenes; exportación ONNX opset 19 con operador nativo DeformConv |
| Parametros totales | No disponible en la información proporcionada (tamaño del fichero ONNX: 47.428.513 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada de imagen `[1, 3, H, W]` con H y W múltiplos de 64 (el uso declarado es 512 x 512) |
| Tipos de cuantizacion | Pesos grandes en INT8 por canal y pesos pequeños en FP16, reconvertidos a FP32 al cargar; la computación es FP32 |
| Idiomas soportados | No disponible (modelo de visión, sin componente lingüístico) |
| Licencia | MIT, copyright (c) 2024 ZhengPeng |
| Formato de pesos | ONNX (`bilite-dc-w8.onnx`), SHA-256 `0e09ca2fa4af5e2332f6b0140a6de4a6deb0c64414cfc6709fc6a98bb3c4d9f1` |

## Arquitectura y entrenamiento

La arquitectura corresponde a BiRefNet-lite, la variante ligera de BiRefNet ("Bilateral Reference for High-Resolution Dichotomous Image Segmentation", Zheng et al., CAAI Artificial Intelligence Research, vol. 3, 9150038, 2024; arXiv:2401.03407). El export ONNX procede de `senty-au/BiRefNet_lite-ONNX-dynamic` (revisión `173d6359`, licencia MIT), que utiliza el operador nativo `DeformConv` en opset 19 y cuyos tensores de pesos son idénticos bit a bit a los de la release ONNX oficial del autor.

No se ha realizado reentrenamiento ni ajuste fino en esta conversión: el cambio consiste en almacenar los tensores grandes en INT8 por canal y los pequeños en FP16, insertando nodos estándar de ONNX que los devuelven a FP32 durante la carga. El modelo original fue entrenado por los autores de BiRefNet sobre datasets de terceros, incluido DIS5K, con sus propias condiciones de uso. No se dispone en la información proporcionada de detalles sobre número de tokens, composición del dataset, ni técnicas de alineación como RLHF o DPO (no aplicables en un modelo de segmentación).

Interfaz de la exportación: entrada `input_image` de forma `[1, 3, H, W]` en float32, RGB normalizada con división por 255 y media `[0.485, 0.456, 0.406]` y desviación estándar `[0.229, 0.224, 0.225]` de ImageNet; salida `output_image` de forma `[1, 1, H, W]` con logits, a los que hay que aplicar una sigmoide para obtener la máscara alfa.

## Capacidades

- Segmentación dicotómica de imagen de alta resolución (foreground/background) a partir de una imagen RGB.
- Eliminación de fondos sobre imágenes estáticas, con salida de máscara alfa mediante sigmoide sobre los logits.
- Resolución de entrada flexible: H y W deben ser múltiplos de 64; el uso declarado es 512 x 512.
- Inferencia con ONNXRuntime en dispositivos con recursos limitados, gracias al peso de 47.428.513 bytes.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión descriptiva, tool calling, ni capacidades de agente o multi-turno: es un modelo puramente de imagen a máscara.
- No hay soporte multilingüe ni de audio o vídeo documentado.

## Casos de uso

- Eliminación de fondos en aplicaciones móviles Android: es el uso declarado por el autor, en la aplicación Lapis, ejecutando el grafo ONNX con ONNXRuntime en el dispositivo a partir de una entrada de 512 x 512 y aplicando sigmoide a los logits de salida.
- Procesado por lotes en servidor sin framework de deep learning: el fichero ONNX se puede servir con cualquier runtime compatible con opset 19 y DeformConv, reduciendo el peso de la imagen de contenedor frente a una instalación de PyTorch.
- Generación de recortes de producto en pipelines de comercio electrónico: segmentar la imagen de catálogo, aplicar la máscara alfa y recomponer sobre fondo blanco o transparente para subir variantes a la tienda.
- Automatización de imágenes de perfil y miniaturas: extraer la máscara del sujeto y sustituir el fondo antes de publicar, con la ventaja de un modelo 47 MB apto para ejecución en CPU.
- Preprocesado para otros modelos visuales: aislar el objeto principal y recortar el bounding box de la máscara para alimentar clasificadores o un segmentador semántico posterior con menos ruido de fondo.
- Edición fotográfica interactiva en el navegador o en escritorio: usar ONNXRuntime Web o local para mostrar una vista previa del recorte sin enviar la imagen a un servidor, reduciendo el coste de infraestructura.
- Conexión con ruedas de sustitución de fondo en tiempo real basadas en GPU: reutilizar el grafo ONNX en ONNXRuntime GPU para entornos de transmisión, siempre que se verifique el soporte de DeformConv en el proveedor de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del fichero de pesos: 47.428.513 bytes (aproximadamente 45,2 MiB). Como los pesos se reconvierten a FP32 en carga, el consumo de memoria es mayor que el tamaño del fichero; el valor exacto no está disponible en la información proporcionada.
- Entrada de referencia del uso declarado: 512 x 512 píxeles; H y W deben ser múltiplos de 64.
- GPU recomendadas: no disponible. El uso declarado es en dispositivo dentro de una aplicación Android (Lapis), lo que implica ejecución en CPU o en aceleradores móviles vía ONNXRuntime.
- Cabe en GPU de consumo: no disponible; por tamaño de fichero y modelo lite es previsible que sí, pero la información proporcionada no aporta mediciones.
- Opciones de despliegue: ONNXRuntime (CPU o proveedores de ejecución GPU), ONNXRuntime Web y los bindings de ONNXRuntime en Android. Requiere compatibilidad con opset 19 y con el operador `DeformConv`, no soportado por todos los backends.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pablitoooo/birefnet-lite-onnx-int8 | No disponible (fichero ONNX de 47.428.513 bytes) | Imagen `[1,3,H,W]`, H y W múltiplos de 64; uso a 512 x 512 | No disponible | MIT | Repositorio en Hugging Face, 0 descargas y 0 likes en la información proporcionada |
| ZhengPeng7/BiRefNet_lite | No disponible | No disponible | No disponible | MIT | Repositorio oficial del autor; de él deriva este export |
| senty-au/BiRefNet_lite-ONNX-dynamic | No disponible | Export ONNX dinámico, opset 19 | No disponible | MIT | Repositorio de Hugging Face (revisión `173d6359`); origen de los pesos de este fichero |

No se dispone de datos de benchmarks en la información proporcionada que permitan comparar el rendimiento frente a otros segmentadores (por ejemplo, variantes de U2-Net o SAM). Las columnas con "no disponible" no pueden completarse sin medir digitalmente las releases.

## Limitaciones y advertencias

- Modelo puramente de segmentación: no genera texto ni descripciones, y no tiene utilidad fuera de tareas de máscara alfa o segmentación binaria.
- El repositorio no es una versión oficial de los autores de BiRefNet; el soporte y las garantías dependen del autor del export (pablitoooo).
- Riesgo de degradación en la máscara cuando la imagen contiene objetos finos, cabello, transparencias o fondos similares al sujeto; no hay mediciones publicadas en la información disponible.
- Los datos de entrenamiento originales incluyen datasets de terceros, entre ellos DIS5K, con sus propias condiciones; es obligatorio revisarlas antes de un uso comercial de los pesos.
- La licencia MIT cubre los pesos de BiRefNet, pero no necesariamente la combinación con los conjuntos de datos subyacentes ni con otras dependencias, que este export no documenta.
- La nomenclatura "INT8" del identificador es engañosa: el fichero almacena pesos en INT8 y FP16, pero la inferencia se ejecuta en FP32 tras la reconversión, por lo que no ofrece la velocidad propia de INT8.
- Requiere opset 19 y el operador `DeformConv`; runtimes o proveedores de ejecución sin ese operador no podrán cargar el grafo.
- H y W deben ser múltiplos de 64; las entradas con otras dimensiones fallarán o exigirán redimensionado previo, lo que puede alterar la calidad de la máscara.
- La normalización debe ser exactamente la documentada (RGB/255, media `[0.485, 0.456, 0.406]`, desviación `[0.229, 0.224, 0.225]`); cualquier desviación produce logits incorrectos.
- Hay que aplicar sigmoide a la salida antes de usar la máscara; los logits no son probabilidades.
- Sesgos conocidos en conjuntos de datos de imagen (representación desigual de sujetos, iluminación, etnias y contextos escénicos): no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pablitoooo/birefnet-lite-onnx-int8
- Modelo base oficial: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Export ONNX de origen: https://huggingface.co/senty-au/BiRefNet_lite-ONNX-dynamic
- Paper de BiRefNet: https://arxiv.org/abs/2401.03407

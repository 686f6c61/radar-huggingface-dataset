# sec-11/manga-sfx-detector

## Resumen

Manga SFX Detector es un modelo de deteccion de objetos en formato ONNX desarrollado por sec-11, especializado en localizar efectos de sonido (SFX / onomatopeyas) japonesas en paginas de manga, junto con bocadillos de dialogo, texto dentro de bocadillos y texto libre fuera de ellos. El modelo no realiza OCR: su salida son unicamente cajas delimitadoras con una puntuacion de confianza por clase.

Se trata de un fine-tuning de ogkalu/comic-text-and-bubble-detector (RT-DETR-v2, Apache-2.0) al que se anade la clase `sfx`. El repositorio incluye dos detectores (`fast.onnx` a 640x640 y `detailed.onnx` a 960x960, ambos de ~172 MB) y un verificador ResNet-18 (`checker.onnx`, ~45 MB) que puntua cada candidato `sfx` para separar rotulacion de dibujo. Segun la propia model card, el detector base solo detectaba alrededor del 9% de los efectos de sonido, por lo que esta variante cubre una carencia concreta en pipelines de traducion y digitalizacion de manga.

Es relevante para desarrolladores que construyan herramientas de manga (procesado de paginas, limpieza, indexacion o traduccion asistida) y necesiten un componente ligero, ejecutable en CPU o GPU con `onnxruntime`, que aislar las onomatopeyas antes de pasar a un OCR o a un modelo de traducion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector RT-DETR-v2 (fine-tune de ogkalu/comic-text-and-bubble-detector) + verificador ResNet-18 para la clase `sfx` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por objetos, no es un LLM) |
| Tipos de cuantizacion | no disponible (pesos ONNX en precision de exportacion; ~172 MB por detector) |
| Idiomas soportados | japonés (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`fast.onnx`, `detailed.onnx`, `checker.onnx`) |

## Arquitectura y entrenamiento

El modelo se apoya en tres componentes: dos detectores RT-DETR-v2 exportados a ONNX (`fast.onnx` con entrada 640x640 y `detailed.onnx` con entrada 960x960) que predicen cajas para las clases `bubble`, `text_bubble`, `text_free` y `sfx`, y un verificador `checker.onnx` (ResNet-18, entrada 224x224) que puntua cada candidato `sfx` a partir de un recorte de 3 canales que combina contexto, recorte ajustado y mascara binaria de la caja.

En inferencia, el detector propone cajas con un umbral inicial bajo (`0.08`) para `sfx`; cada candidato pasa por el verificador y la puntuacion combinada se calcula en espacio logit (`detector + 0.7 * checker >= -1.69`). A continuacion se eliminan duplicados solapados. La variante `detailed` se entreno adicionalmente a 960x960 con onomatopeyas dibujadas sinteticas del tamano de un panel. No se informa en la model card del numero de tokens, composicion exacta del dataset ni uso de RLHF/DPO, al tratarse de un detector y no de un modelo generativo.

## Capacidades

- Deteccion de cajas delimitadoras para cuatro clases: `bubble` (contorno de bocadillo), `text_bubble` (texto dentro del bocadillo), `text_free` (texto libre o narracion) y `sfx` (onomatopeyas dibujadas a mano).
- Salida con coordenadas en pixeles `[x0, y0, x1, y1]` y puntuacion de confianza por deteccion.
- Verificacion especifica de candidatos `sfx` mediante el checker ResNet-18 para reducir falsos positivos.
- Umbral configurable para las clases `bubble`, `text_bubble` y `text_free` mediante el argumento `threshold`.
- Dos perfiles de inferencia seleccionables: `fast` (640x640) y `detailed` (960x960).
- Ejecucion en CPU o GPU con `onnxruntime` / `onnxruntime-gpu`.
- Envoltorio minimo en Python (`sfx_detector.py`) con dependencias limitadas a `numpy`, `pillow` y `onnxruntime`.
- No realiza OCR ni reconoce el contenido textual; solo localiza regiones.

## Casos de uso

- Limpieza previa a traducion automatica: localizar y aislar cajas `sfx` y `text_bubble` para que un pipeline de inpainting o redibujado elimine el texto original antes de la traducion.
- Indexacion y catalogacion de paginas de manga: generar un indice de regiones de texto y onomatopeyas por pagina para sistemas de busqueda o analisis editorial.
- Preprocesado para OCR japones: pasar solo los recortes de `text_bubble` y `text_free` a un OCR especializado, reduciendo coste y ruido frente a aplicar OCR a la pagina completa.
- Herramientas de asistencia a traductores humanos: mostrar al traductor las cajas identificadas y ordenar el trabajo por regiones, con `fast` para vistas rapidas y `detailed` para paginas con rotulacion estilizada grande.
- Reconstruccion de paginas en apps de lectura digital: detectar bocadillos y efectos para recortar, reordenar o superponer traducciones manteniendo el diseno original.
- Analisis de estilo y densidad de onomatopeyas: extraer estadisticas por titulo o capitulo (numero de `sfx` por pagina, tamano medio de caja) para estudios de mercado o investigacion sobre manga japones clasico frente a moderno.
- Prototipado rapido en entornos sin GPU: gracias a que los pesos estan en ONNX y el wrapper solo depende de `numpy`, `pillow` y `onnxruntime`, se puede ejecutar en portatiles o en contenedores ligeros.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan `fast` (640x640) y `detailed` (960x960), ambos con `checker.onnx`. Los conjuntos de prueba no se usaron en entrenamiento. Se considera que un efecto se encuentra si al menos la mitad de su area queda cubierta por una caja de tamano razonable.

| Conjunto de prueba | Metrica | Fast | Detailed |
|---|---|---:|---:|
| Manga clasico (100 paginas, 111 SFX) | Efectos encontrados | 81% (90/111) | 76% (84/111) |
| Manga clasico (100 paginas, 111 SFX) | Cajas falsas por pagina | 0.52 | 0.54 |
| Manga moderno (25 paginas, 5 titulos, 43 SFX) | Efectos encontrados | 81% (35/43) | 98% (42/43) |
| Manga moderno (25 paginas, 5 titulos, 43 SFX) | Cajas falsas por pagina | 0.16 | 0.12 |

Como referencia adicional, la model card indica que el detector base sin la clase `sfx` detectaba aproximadamente el 9% de los efectos de sonido en el conjunto clasico.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card. Los pesos ocupan ~172 MB por detector y ~45 MB el verificador, por lo que se puede ejecutar en CPU y en cualquier GPU consumer con varios cientos de MB de VRAM libres.
- GPUs recomendadas: no se especifican; al ser un modelo ONNX pequeno es apto para GPU consumer (por ejemplo, RTX 3060 o superiores) y tambien para inferencia en CPU.
- Compatibilidad con GPU consumer: si, `onnxruntime-gpu` actua como sustituto directo para ejecucion en CUDA.
- Opciones de despliegue: `onnxruntime` (CPU) y `onnxruntime-gpu` (CUDA); el repo incluye `sfx_detector.py` como envoltorio minimo y soporta uso por linea de comandos generando JSON por stdout.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Clase | Contexto / enfoque | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sec-11/manga-sfx-detector | Detector de objetos ONNX | 4 clases (`bubble`, `text_bubble`, `text_free`, `sfx`), entradas 640x640 y 960x960 | 81-98% de SFX encontrados segun conjunto | Apache-2.0 | Hugging Face |
| ogkalu/comic-text-and-bubble-detector | Detector RT-DETR-v2 base | 3 clases sin `sfx`, entradas tipicas de deteccion de texto | ~9% de SFX en conjunto clasico | Apache-2.0 | Hugging Face |
| mayocream/manga-layout (dataset) | Dataset de anotacion de layout | Anotaciones de layout de manga | no aplica (dataset) | CC BY 4.0 | Hugging Face |

No se han identificado otros detectores publicos equivalentes en la informacion disponible.

## Limitaciones y advertencias

- Los conjuntos de prueba son pequenos y fueron etiquetados por Claude, sin verificacion por un lector nativo de japones.
- Las cifras publicadas pueden ser ligeramente optimistas: la seleccion del checkpoint `detailed` y el ajuste de la regla de supresion de duplicados se hicieron tras inspeccionar los conjuntos de prueba.
- Sensibilidad al estilo grafico: el rendimiento puede caer en estilos muy distintos a los del entrenamiento.
- Errores frecuentes: rotulacion muy fina o diminuta puede escaparse, y elementos decorativos como estrellas, hojas o lineas de velocidad pueden ser detectados como `sfx`.
- No realiza OCR: si el pipeline necesita el texto transcrito, es obligatorio incorporar un modelo OCR posterior.
- Recomendacion operativa del autor: dividir las dobles paginas en paginas simples antes de la inferencia.
- No se gana uso comercial adicional a la licencia Apache-2.0; los creditos de datos de entrenamiento provienen de Pepper&Carrot (David Revoy, CC BY 4.0) y del dataset mayocream/manga-layout (CC BY 4.0), lo que anade obligaciones de atribucion sobre los datos originales.
- El repo no publica parametros exactos ni detalles de cuantizacion mas alla de los ficheros ONNX incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sec-11/manga-sfx-detector
- Modelo base: https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- Dataset de anotaciones de layout: https://huggingface.co/datasets/mayocream/manga-layout
- Pepper&Carrot (fuente de datos de entrenamiento): https://www.peppercarrot.com
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

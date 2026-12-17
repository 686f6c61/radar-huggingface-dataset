# strangelab/BiRefNet-lite-rembg-ONNX-CPU

## Resumen

BiRefNet-lite-rembg-ONNX-CPU es una versión optimizada para ejecución en CPU del modelo de segmentación y matting de imagen BiRefNet_lite, publicada por el usuario strangelab y empaquetada para la librería rembg mediante ONNX Runtime. Su propósito es la eliminación de fondos (background removal) y la generación de máscaras alfa de alta calidad sin necesidad de GPU, reduciendo el consumo de memoria y el tiempo de inferencia respecto al paquete estándar de rembg.

El modelo se apoya en la arquitectura BiRefNet (Bilateral Reference Network), una red de segmentación de imagen de doble rama diseñada para matting de alta precisión, en su variante "lite", de menor tamaño. La contribución principal de esta ficha no es el modelo base sino el empaquetado ONNX afinado para CPU: según los datos declarados por el autor, reduce el pico de memoria residente un 46,29 % respecto a rembg estándar (4,8696 GB frente a 9,0667 GB) y multiplica por 2,19 la velocidad de generación de máscara (2,2634 s frente a 4,955 s de mediana), con una diferencia máxima de 1 nivel en la máscara alfa y cero píxeles con desviación superior a dos niveles en una muestra de 18 fotos.

Es relevante ahora porque permite integrar eliminación de fondos de calidad en entornos sin GPU (portátiles, servidores CPU, contenedores ligeros, procesos por lotes offline) con un peso de repositorio de 0,2 GB y licencia MIT, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (Bilateral Reference Network), variante lite; exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | ONNX Runtime en CPU; el autor compara FP32 y FP16 en variantes de terceros; cuantizaciones int8 no documentadas |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutado con ONNX Runtime; integrado en rembg) |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentación de imagen basada en transformer jerárquico con referencias bilaterales, pensada para matting de alta precisión de objetos y bordes suaves. La variante lite reduce la profundidad y el ancho de los bloques respecto a BiRefNet completo, lo que permite su despliegue en CPU con un pico de memoria inferior a 5 GB. El modelo original fue entrenado por ZhengPeng7 sobre datasets de segmentación e imagen-matting; los detalles concretos de composición del dataset, número de tokens o imágenes y uso de técnicas de ajuste no están disponibles en la información proporcionada.

La innovación de esta ficha concreta es el empaquetado: exportación a ONNX, integración en rembg 2.0.93 y ajuste para ONNX Runtime 1.32.0 en CPU con dos hilos. El autor mide el rendimiento sobre Apple M4 con 18 fotos seleccionadas de AIM-500, demostrando que la versión CPU mantiene la calidad alfa del modelo estándar (error medio de alfa en imagen completa de 0,0226446 en ambas versiones, diferencia máxima de 1 nivel) mientras reduce sustancialmente memoria y latencia.

## Capacidades

- Eliminación de fondo de fotografías: genera una máscara alfa que separa el sujeto del fondo.
- Image matting con bordes suaves: preserva transparencias parciales (pelo, cristal, bordes difuminados), con un error medio de borde de 0,1620 en la muestra medida.
- Generación de máscaras de segmentación de objetos (pipeline image-segmentation).
- Ejecución completamente offline en CPU mediante ONNX Runtime, sin dependencias de GPU.
- Integración directa con la librería rembg (versión 2.0.93 en las mediciones).
- Bajo consumo de memoria: pico de 4,8696 GB frente a 9,0667 GB de rembg estándar en la misma prueba.
- No dispone de capacidades de texto, visión general, tool calling, agentes ni multilingüismo; es un modelo puramente de imagen.

## Casos de uso

- Procesamiento por lotes offline en servidores CPU: eliminar fondos de catálogos de producto en un contenedor sin GPU usando rembg; el pico de 4,87 GB cabe en instancias modestas y la latencia mediana de 2,26 s por imagen permite procesar miles de fotos por noche.
- Aplicaciones de escritorio y portátiles: integrar eliminación de fondo en herramientas de edición de imagen que se ejecutan en el equipo del usuario (macOS, Windows, Linux) sin depender de la nube, aprovechando la licencia MIT y el tamaño de 183 MB del archivo ONNX.
- Automatización de flujos de diseño y marketing: generar recortes de sujetos para composiciones publicitarias, banners y redes sociales dentro de pipelines de CI/CD de contenido, donde la previsibilidad de la memoria (menos de 5 GB) simplifica el dimensionado de los runners.
- Preprocesado para otros modelos de visión: obtener máscaras alfa limpias antes de alimentar modelos de clasificación, detección o generación de imagen, reduciendo el ruido de fondo en el pipeline.
- Privacidad y cumplimiento normativo: procesar fotografías de personas o documentos sensibles localmente sin enviar imágenes a servicios externos, algo relevante en sectores sanitarios, legales o de recursos humanos.
- Prototipado rápido y demos: al no requerir GPU, permite a desarrolladores e investigadores probar y validar el matting de BiRefNet en entornos de desarrollo básicos antes de escalar a versiones mayores.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), medidos sobre AIM-500, 18 fotos de test seleccionadas, rembg 2.0.93, ONNX Runtime 1.32.0 CPU con dos hilos en Apple M4:

| Metrica | Esta version CPU | rembg estandar | Dynamic (senty-au) | ONNX Community FP16 | WebGPU FP32 (wonfy) | WebGPU FP16 (jiabins0303) |
|---|---|---|---|---|---|---|
| Tamano de archivo (bytes) | 182.853.554 | 224.005.088 | 180.839.545 | 114.538.221 | 244.836.004 | 114.834.127 |
| Pico de memoria residente (GB) | 4,8696 | 9,0667 | 4,7136 | 9,2311 | 10,036 | 9,5978 |
| Tiempo mediano de mascara (s) | 2,2634 | 4,955 | 2,2642 | 6,8391 | 3,8583 | 5,1088 |
| Error medio de alfa, imagen completa (0-1) | 0,0226446 | 0,0226446 | 0,02343053 | 0,02263625 | 0,0226446 | 0,02263625 |
| Error medio de alfa en bordes suaves (0-1) | 0,16200149 | 0,16200153 | 0,16348884 | 0,1619501 | 0,16200153 | 0,1619501 |
| Cambio maximo respecto a estandar (0-255) | 1 | 0 | 195 | 5 | 0 | 5 |
| Pixels con diferencia mayor de 2 niveles | 0 | 0 | 2.060.256 | 900 | 0 | 900 |

Métricas agregadas declaradas: 18 fotos de test, 29.288.520 píxeles de máscara, 477 valores alfa cambiados respecto al estándar, 4 máscaras idénticas exactas, reducción del 46,291 % en pico de memoria residente y ratio de 2,1892 entre el tiempo mediano del estándar y el de esta versión.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecución en CPU.
- Memoria RAM: pico de 4,8696 GB medido en Apple M4 con dos hilos; se recomienda un mínimo de 6 GB de RAM libre para operar con margen.
- GPU: no necesaria; no se documenta uso de GPU para esta versión concreta.
- Cabe en cualquier equipo de consumo con al menos 6 GB de RAM (portátiles Apple M4, equipos x86 con 8 GB o más).
- Despliegue: rembg 2.0.93 con ONNX Runtime 1.32.0 en CPU; también podría ejecutarse con otros runtimes ONNX, aunque no está documentado por el autor.
- Latencia: mediana de 2,2634 s por máscara en Apple M4 con dos hilos; el throughput exacto por hora no está disponible, pero se deduce aproximadamente 1.500 imágenes por hora por hilo en ese hardware.
- Alternativas de despliegue como vLLM, llama.cpp, Ollama o TGI no aplican a este modelo de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-lite-rembg-ONNX-CPU (esta ficha) | no disponible | no aplica | Pico 4,87 GB, 2,26 s mediana, MAE alfa 0,0226 | MIT | Hugging Face, rembg |
| rembg estandar (BiRefNet lite) | no disponible | no aplica | Pico 9,07 GB, 4,96 s mediana, MAE alfa 0,0226 | MIT (base) | rembg |
| Dynamic (senty-au) | no disponible | no aplica | Pico 4,71 GB, 2,26 s mediana, MAE alfa 0,0234; cambio maximo 195 niveles | no disponible | Hugging Face |
| ONNX Community FP16 | no disponible | no aplica | Pico 9,23 GB, 6,84 s mediana, MAE alfa 0,0226; 900 píxeles alterados | no disponible | Hugging Face |
| WebGPU FP32 (wonfy) | no disponible | no aplica | Pico 10,04 GB, 3,86 s mediana, MAE alfa 0,0226 | no disponible | Hugging Face |

La versión de esta ficha destaca por combinar uno de los picos de memoria más bajos (4,87 GB, solo superado por la variante Dynamic con 4,71 GB) con la fidelidad más alta respecto al estándar (cambio máximo de 1 nivel y cero píxeles alterados más de dos niveles), mientras que la variante Dynamic, pese a su ligera ventaja en memoria, introduce cambios máximos de 195 niveles y 2.060.256 píxeles alterados.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados; la muestra es pequeña (18 fotos de AIM-500), por lo que la generalización a otros dominios no está garantizada.
- El modelo está especializado en eliminación de fondo y matting; no ofrece generación de texto, razonamiento, visión general ni otras capacidades de los modelos de lenguaje.
- No hay información sobre sesgos del modelo base, comportamiento con imágenes de personas, objetos transparentes o fondos complejos más allá de la muestra medida.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base ZhengPeng7/BiRefNet_lite y de los datasets de entrenamiento originales.
- El pico de memoria de 4,87 GB puede ser problemático en entornos con menos de 6 GB de RAM; en servidores con muchos procesos concurrentes habrá que limitar la concurrencia.
- La latencia de 2,26 s por imagen en Apple M4 con dos hilos puede ser mayor en CPUs x86 más antiguas o con menos núcleos; no se documentan mediciones en otras plataformas.
- No se documenta soporte de cuantización int8 ni de aceleración por GPU para esta versión concreta.
- No se dispone de información sobre el número de parámetros del modelo ni sobre la composición exacta del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/BiRefNet-lite-rembg-ONNX-CPU
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Librería rembg: https://github.com/danielgatis/rembg
- ONNX Runtime: https://onnxruntime.ai/
- Dataset AIM-500: https://huggingface.co/datasets/nobg/AIM-500

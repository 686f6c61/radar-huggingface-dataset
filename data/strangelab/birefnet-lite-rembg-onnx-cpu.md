# strangelab/BiRefNet-lite-rembg-ONNX-CPU

## Resumen

BiRefNet-lite-rembg-ONNX-CPU es una conversión optimizada del modelo BiRefNet_lite (de ZhengPeng7) publicada por el usuario strangelab, orientada a la eliminación de fondos y generación de máscaras alfa directamente en CPU mediante ONNX Runtime. El modelo base BiRefNet_lite es una variante ligera de la familia BiRefNet (Bilateral Reference Network), diseñada para segmentación de alta precisión con bordes suaves, y aquí se ha reempaquetado para su uso con la librería rembg.

La relevancia de esta versión radica en su reducción drástica de requisitos: según los datos del autor, el archivo ONNX ocupa 182,8 MB frente a los 224,0 MB de la versión estándar de rembg, y el pico de memoria residente baja de 9,07 GB a 4,87 GB (un 46,3 % menos) en CPU. En las mismas condiciones de prueba, el tiempo mediano por máscara pasa de 4,96 s a 2,26 s, manteniendo una fidelidad prácticamente idéntica a la versión original (diferencia máxima de 1 nivel sobre 255 y cero píxeles con desviación superior a 2 niveles).

El paquete está pensado para despliegues en entornos sin GPU: servidores modestos, contenedores, edge computing y navegador mediante ONNX Runtime Web con WebAssembly. La licencia es MIT, lo que facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (Bilateral Reference Network) en variante lite, exportada a ONNX |
| Parametros totales | nos disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | ONNX en punto flotante de 32 bits (versión principal); la información menciona variantes externas en FP16 y dinámica, pero no cuantizaciones enteras |
| Idiomas soportados | no disponible (procesamiento de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (compatible con ONNX Runtime, ONNX Runtime Web y WebAssembly); tamaño del repo 0,2 GB, archivo principal 182 853 554 bytes |

## Arquitectura y entrenamiento

El modelo es una adaptación del BiRefNet_lite de ZhengPeng7, una red neuronal convolucional de segmentación de imágenes basada en el diseño BiRefNet con referencias bilaterales para refinar los bordes de las máscaras. Este repositorio no reentrena ni modifica los pesos originales: se limita a exportar y empaquetar el modelo para su uso con rembg y ONNX Runtime en CPU. Los pesos originales se conservan con una fidelidad casi exacta respecto a la versión estándar de rembg (diferencia máxima de 1 nivel de alfa sobre 255 en el conjunto de evaluación recogido en la model card).

La model card no detalla la composición del dataset de entrenamiento, el número de tokens o muestras ni si se empleó RLHF/DPO (conceptos que, por otra parte, no aplican a un modelo de segmentación). Tampoco se documenta técnica de decodificación especulativa ni mecanismos de atención específicos más allá de los propios del BiRefNet original. El foco técnico de esta publicación es la optimización de inferencia: la versión presentada emplea el grafo exportado por defecto con el ejecutor de ONNX Runtime, sin aplicar transformaciones agresivas que degraden la precisión, y está validada en entornos con dos hilos de ejecución sobre Apple M4, además de ser compatible con ONNX Runtime Web y WebAssembly para despliegue en navegador.

## Capacidades

- Eliminación de fondo automática de imágenes con generación de máscara alfa suave.
- Segmentación de primer plano y matting fino, con calidad de bordes tratada mediante la métrica edge MAE incluida en la model card.
- Ejecución íntegra en CPU, sin necesidad de GPU ni de frameworks de deep learning pesados.
- Despliegue en navegador mediante ONNX Runtime Web y WebAssembly.
- Compatible con el pipeline declarado `image-segmentation` y con la librería `rembg` (integrada en su flujo habitual).
- Generación de máscaras independientes de una sola pasada, sin modo «thinking» ni capacidades textuales, de razonamiento o de tool calling, que no aplican a este modelo.

## Casos de uso

- **Automatización de catálogos de comercio electrónico**: recorte de las fotos de producto para generar fondos blancos o transparentes en lote. El modelo ofrece ~2,3 s por imagen en CPU y calidad de bordes suficiente para productos con pelo, tejidos o superficies translúcidas, con un pico de memoria por debajo de 5 GB.
- **Procesamiento de imágenes en servidores sin GPU**: empresas que no pueden costear GPU dedicadas obtienen inferencia en CPU con una huella reducida a la mitad respecto a la versión estándar de rembg (4,87 GB frente a 9,07 GB), lo que permite ejecutar varios procesos concurrentes en máquinas modestas.
- **Aplicaciones web en el navegador**: mediante ONNX Runtime Web y WebAssembly, un editor de imágenes puede eliminar fondos en el cliente sin enviar datos personales a servidores. El archivo de 182,8 MB es razonable para un modelo de este tipo y su descarga puede cachearse.
- **Procesado por lotes de avatares y fotos de perfil**: redes sociales, foros o plataformas de RR. HH. pueden limpiar fondos de fotografías de usuarios; la ejecución en CPU facilita el escalado horizontal con contenedores sin GPU.
- **Pipelines de edición fotográfica y diseño gráfico**: integración en scripts con Python y rembg para aislar personas u objetos y componerlos sobre plantillas; la salida de máscara alfa se combina directamente con librerías como Pillow o OpenCV.
- **Preprocesado de datasets de visión artificial**: separar regiones de interés en conjuntos de imágenes antes de aplicar otro modelo (clasificación, detección o generación). Al mantener una fidelidad casi exacta respecto a la versión estándar (diferencia máxima de 1 nivel y cero píxeles con desviación superior a 2 niveles), el cambio es transparente para el pipeline.
- **Despliegue en dispositivos edge y entornos de baja memoria**: el pico de memoria de 4,87 GB y el modelo de 0,2 GB encajan en servidores de gama media o en entornos de contenedor con límites estrictos de memoria.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el model-index, evaluados sobre 18 fotos seleccionadas del conjunto de test de nobg/AIM-500, con rembg 2.0.93, ONNX Runtime 1.32.0 en CPU, dos hilos y Apple M4. No se han publicado resultados de benchmarks en la información disponible más allá de estos.

| Variante | Tamaño (bytes) | Pico de RSS (GB) | Tiempo mediano (s) | Whole MAE | Edge MAE | Máx. delta vs stock | Píxeles >2 niveles |
|---|---|---|---|---|---|---|---|
| Este modelo (CPU) | 182 853 554 | 4,8696 | 2,2634 | 0,0226446 | 0,16200149 | 1 | 0 |
| Stock rembg | 224 005 088 | 9,0667 | 4,955 | 0,0226446 | 0,16200153 | 0 | 0 |
| senty-au dynamic | 180 839 545 | 4,7136 | 2,2642 | 0,02343053 | 0,16348884 | 195 | 2 060 256 |
| ONNX Community FP16 | 114 538 221 | 9,2311 | 6,8391 | 0,02263625 | 0,1619501 | 5 | 900 |
| wonfy WebGPU FP32 | 244 836 004 | 10,036 | 3,8583 | 0,0226446 | 0,16200153 | 0 | 0 |
| jiabins0303 WebGPU FP16 | 114 834 127 | 9,5978 | 5,1088 | 0,02263625 | 0,1619501 | 5 | 900 |

Métricas agregadas del test (18 fotos, 29 288 520 píxeles en total):

| Métrica | Valor |
|---|---|
| Fotos evaluadas | 18 |
| Píxeles totales de máscara | 29 288 520 |
| Valores alfa cambiados respecto a stock | 477 |
| Máscaras exactamente iguales a stock | 4 de 18 |
| Reducción de pico de RSS vs stock | 46,291 % |
| Ratio de tiempo mediano stock / nuevo | 2,1892 |

## Requisitos de hardware

- **VRAM**: no aplica; el modelo está pensado para CPU y no requiere GPU.
- **Memoria RAM**: pico de memoria residente de 4,8696 GB según la medida del autor (dos hilos, Apple M4). Es recomendable disponer de al menos 6 GB para dejar margen al sistema operativo y al código de aplicación.
- **CPU**: no se especifican requisitos mínimos; las pruebas usan dos hilos en Apple M4, por lo que procesadores con más núcleos pueden mejorar el throughput linealmente hasta el límite de cómputo del grafo.
- **GPU**: no necesita GPU; variantes alternativas del ecosistema (WebGPU FP32 y WebGPU FP16) permiten aceleración pero con peores cifras de memoria y tiempos en las pruebas del autor.
- **Opciones de despliegue**: librería rembg (Python), ONNX Runtime 1.32.0 o superior (CPU), ONNX Runtime Web y WebAssembly para navegador. No se proporcionan datos de vLLM, llama.cpp ni TGI, ya que no son aplicables a un modelo de segmentación.
- **Latencia y throughput estimados**: mediana de 2,2634 s por máscara en las condiciones de prueba (dos hilos, Apple M4). Con más núcleos, la latencia puede reducirse; no hay throughput oficial medido.

## Comparativa con modelos similares

| Modelo | Tamaño | Pico de memoria | Tiempo mediano | Calidad (whole MAE / edge MAE) | Licencia | Dispositivo |
|---|---|---|---|---|---|---|
| BiRefNet-lite-rembg-ONNX-CPU (esta versión) | 182,9 MB | 4,87 GB | 2,26 s | 0,0226 / 0,1620 | MIT | CPU |
| Stock rembg (BiRefNet_lite) | 224,0 MB | 9,07 GB | 4,96 s | 0,0226 / 0,1620 | MIT | CPU |
| ONNX Community FP16 | 114,5 MB | 9,23 GB | 6,84 s | 0,0226 / 0,1620 | MIT (como base) | CPU |
| wonfy WebGPU FP32 | 244,8 MB | 10,04 GB | 3,86 s | 0,0226 / 0,1620 | MIT (como base) | WebGPU |
| jiabins0303 WebGPU FP16 | 114,8 MB | 9,60 GB | 5,11 s | 0,0226 / 0,1620 | MIT (como base) | WebGPU |

Los modelos comparados no tienen pesos ni arquitectura alternativos: todos derivan de BiRefNet_lite de ZhengPeng7. No se dispone de referencias externas en la información proporcionada para comparar con otras familias de eliminación de fondo (por ejemplo, U2-Net o similares) mediante cifras verificadas, por lo que esa comparativa no está disponible.

## Limitaciones y advertencias

- **Licencia**: MIT, permisiva para uso comercial; aun así, conviene revisar las condiciones de la licencia de BiRefNet_lite original (ZhengPeng7) y de los pesos base antes de redistribuir.
- **Dependencia de la librería rembg**: el modelo está empaquetado para el pipeline de rembg; usarlo fuera de esa librería requiere gestionar directamente el grafo ONNX, las transformaciones de entrada y la normalización de la máscara de salida.
- **Sesgos**: no se documentan en la model card sesgos de ningún tipo, pero, al ser un modelo de segmentación, la calidad puede degradarse en escenas con fondos complejos, objetos semitransparentes (cristal, agua, pelo fino) o condiciones de iluminación extremas; no hay métricas desglosadas por tipo de imagen.
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto; sí conviene validar visualmente la máscara en aplicaciones críticas, ya que la métrica edge MAE de 0,162 indica un error apreciable en los bordes suaves.
- **Evaluación parcial**: las cifras de benchmarks provienen de solo 18 fotos seleccionadas manualmente del conjunto de test de AIM-500 y están marcadas como no verificadas (`verified: false`); no representan el rendimiento medio sobre el dataset completo.
- **Consumo de memoria**: pese a la mejora del 46 % respecto a la versión estándar, 4,87 GB de pico de RSS es considerable para servidores muy limitados; si el límite de RAM es de 4 GB o inferior, el modelo no cabrá.
- **Rendimiento dependiente de la CPU**: las cifras de tiempo se obtuvieron con dos hilos en Apple M4; en CPUs más lentas la latencia puede multiplicarse.
- **Sin capacidades textuales ni multimodales**: no procesa prompts ni lenguajes; todas las consultas que apunten a idiomas o contexto textual son no disponibles por diseño.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/strangelab/BiRefNet-lite-rembg-ONNX-CPU
- Modelo base BiRefNet_lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Conjunto de evaluación citado (nobg/AIM-500): referencia en la model card, sin URL explícita en la información disponible
- Variantes externas mencionadas en la model card (senty-au dynamic, ONNX Community FP16, wonfy WebGPU FP32, jiabins0303 WebGPU FP16): nombres citados sin URL disponible en la búsqueda

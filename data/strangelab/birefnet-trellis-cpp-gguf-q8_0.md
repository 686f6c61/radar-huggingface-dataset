# strangelab/BiRefNet-trellis.cpp-GGUF-Q8_0

## Resumen

BiRefNet-trellis.cpp-GGUF-Q8_0 es una cuantizacion en formato GGUF (Q8_0 mixto) del modelo de segmentacion y matting de imagen BiRefNet, publicada por el usuario strangelab para su uso como paso de recorte de fondo (cutout) dentro del pipeline de reconstruccion 3D trellis.cpp / TRELLIS.2. El modelo base es ZhengPeng7/BiRefNet, una red de segmentacion binaria de alta resolucion orientada a matting de primer plano y eliminacion de fondo.

La relevancia practica de esta ficha es el ahorro de espacio y memoria: el archivo Q8_0 ocupa 261,1 MB frente a los 882,7 MB del F32 original y 443,6 MB de la conversion a F16, lo que reduce el peso del paso de recorte dentro de un bundle de reconstruccion 3D. Segun los datos declarados por el autor, la calidad de segmentacion se mantiene practicamente identica al modelo en F32 y F16 en un conjunto de 30 fotografias de prueba.

El modelo tiene 220.674.162 parametros y se distribuye bajo licencia MIT. No es un modelo de lenguaje: no genera texto ni codigo, y su unica funcion es producir mascaras alfa de primer plano a partir de imagenes RGB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentacion de imagen BiRefNet (modelo base ZhengPeng7/BiRefNet); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 220.674.162 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | Q8_0 mixto (formato GGUF); el autor compara tambien F32, F16 y un umbral blanco trivial |
| Idiomas soportados | no disponible (no aplica: entrada de imagen, salida de mascara) |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria gguf, orientado a trellis.cpp) |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentacion de imagen de proposito general disenada para matting de primer plano y eliminacion de fondo, con una salida de mascara alfa a resolucion de la imagen de entrada. Esta ficha no documenta la arquitectura interna del modelo base (bloques, atencion, decodificador) ni los datos de entrenamiento, el numero de tokens o imagenes, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion destacable de esta publicacion concreta es la cuantizacion a Q8_0 mixto en GGUF para trellis.cpp 0.8.1. El autor indica que la comparativa de 30 fotografias se realizo con una compilacion local que reutiliza los mismos valores interpolados entre canales de salida en una unica operacion de CPU, verificada contra el codigo de la release sin modificar sobre una foto de prueba separada, con pixeles identicos para cada archivo. El modelo se ejecuta en Apple M4 con un tiempo nativo de 129,9 s por una foto de prueba aislada y un pico de RSS de 3.873.390.592 bytes (aproximadamente 3,87 GB).

## Capacidades

- Segmentacion de imagen y generacion de mascaras alfa de primer plano (image-matting).
- Eliminacion de fondo (background-removal) sobre fotografias RGB.
- Generacion de recortes de objeto (object cutouts) para alimentar el paso de reconstruccion 3D de trellis.cpp / TRELLIS.2.
- Salida de mascara alfa con umbral de opacidad al 50% para calcular el solapamiento de primer plano (IoU).
- Ejecucion nativa en CPU dentro de trellis.cpp, sin necesidad de otros modelos para el paso de recorte.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision multimodal conversacional ni capacidades multilingues: es un modelo puramente de vision para segmentacion.
- No dispone de modo de pensamiento (thinking mode), audio ni video.

## Casos de uso

- Recorte de fondo en pipelines de reconstruccion 3D: el modelo se usa como paso previo de cutout antes de generar un objeto 3D con TRELLIS.2; al ocupar 261,1 MB en lugar de 882,7 MB, reduce el tamano del bundle de pesos y la memoria residente del paso de segmentacion.
- Eliminacion de fondo en lotes de fotografias de producto: se procesan imagenes RGB y se obtiene una mascara alfa por imagen; el autor reporta 22 de 30 fotografias con IoU de al menos 0,90, lo que lo hace adecuado para catalogos con fondos limpios y objetos opacos.
- Generacion de mascaras para edicion y composicion de imagen: la mascara alfa generada puede alimentar herramientas de composicion, retoque o cambio de fondo en un flujo de produccion grafico.
- Preprocesado en aplicaciones de captura 3D desde movil o escritorio: al ejecutarse en CPU con trellis.cpp en Apple M4, puede integrarse en una aplicacion local que recorta el objeto antes de reconstruirlo, sin depender de GPU dedicada.
- Automatizacion de recortes en servidores sin GPU: la version Q8_0 permite desplegar el paso de segmentacion en maquinas con CPU y memoria limitada, dado su tamano de archivo de 261,1 MB y su pico de RSS de aproximadamente 3,87 GB en la prueba del autor.
- Control de calidad en pipelines de vision: comparar la mascara producida por el modelo con un umbral blanco trivial (que obtiene 0,361 de solapamiento medio y 0,372 de error alfa) permite detectar imagenes donde el modelo falla, como objetos transparentes.
- Filtrado previo de imagenes para datasets de entrenamiento: generar mascaras de primer plano para recortar objetos y construir conjuntos de imagenes segmentadas de forma automatica.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados) sobre 30 fotografias reservadas de nobg/AIM-500, con trellis.cpp 0.8.1 en Apple M4. El solapamiento de primer plano es IoU al 50% de opacidad (mayor es mejor); el error alfa es el error absoluto medio en escala 0-1 (menor es mejor).

| Metodo | Tamano de archivo | Solapamiento medio | Error alfa | Fotos con IoU >= 0,90 (de 30) | Tiempo nativo (s) | RSS pico (bytes) |
|---|---:|---:|---:|---:|---:|---:|
| Stock F32 | 882.749.024 B (882,7 MB) | 0,81239 | 0,02810 | 22 | 142,601 | 4.966.776.832 |
| Conversion F16 | 443.571.008 B (443,6 MB) | 0,81239 | 0,02810 | 22 | 138,339 | 3.825.926.144 |
| Q8_0 mixto | 261.094.208 B (261,1 MB) | 0,81249 | 0,02810 | 22 | 129,900 | 3.873.390.592 |
| Umbral blanco | 0 B | 0,36121 | 0,37235 | 0 | 0,283 | 72.794.112 |

Notas del autor: los tres modelos aprendidos alcanzaron el 90% de solapamiento en las mismas 22 de 30 fotos y fallaron en los seis objetos transparentes; Q8 obtuvo un solapamiento medio de 0,192 en esas seis. La mayor perdida de Q8 frente al stock en cualquier foto fue de 0,00043 o menos. Q8 tuvo mayor solapamiento que el stock en 18 fotos y menor en 12, con un cambio medio de +0,00010 y un intervalo bootstrap del 95% de -0,00003 a +0,00030 con 10.000 remuestreos. Los tiempos corresponden a una foto de prueba aislada distinta de las 30 de evaluacion.

## Requisitos de hardware

- VRAM/ram estimada para inferencia: el autor reporta un pico de RSS de 3.873.390.592 bytes (aproximadamente 3,87 GB) con Q8_0 en Apple M4; el F16 usa aproximadamente 3,83 GB y el F32 aproximadamente 4,97 GB.
- GPU recomendadas: no disponible; la evaluacion documentada se realizo en CPU sobre Apple M4 con trellis.cpp.
- Cabe en GPU de consumo: no disponible; no hay datos de ejecucion en GPU en la informacion proporcionada.
- Opciones de despliegue: trellis.cpp 0.8.1 (release v0.8.1 y commit c0bed38c1578f7e36e3e50c8ff1e38fa0d47583f); el formato es GGUF, pero no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 129,9 s por foto en Q8_0, 138,3 s en F16 y 142,6 s en F32, medidos en una foto de prueba aislada en Apple M4; no se reporta throughput para lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-trellis.cpp-GGUF-Q8_0 (esta ficha) | 220.674.162 | no aplica (vision) | IoU medio 0,81249; error alfa 0,02810 en 30 fotos | MIT | Hugging Face, 261,1 MB |
| BiRefNet F16 (conversion del mismo modelo) | 220.674.162 | no aplica (vision) | IoU medio 0,81239; error alfa 0,02810 en 30 fotos | MIT | Hugging Face, 443,6 MB |
| BiRefNet F32 (stock) | 220.674.162 | no aplica (vision) | IoU medio 0,81239; error alfa 0,02810 en 30 fotos | MIT | Hugging Face, 882,7 MB |
| Umbral blanco (control trivial) | 0 | no aplica | IoU medio 0,36121; error alfa 0,37235 en 30 fotos | no aplica | no aplica |

No se dispone de datos de otros modelos de segmentacion comparables (por ejemplo, variantes de matting o segmentacion de proposito general) en la informacion proporcionada.

## Limitaciones y advertencias

- Los objetos transparentes son un punto debil documentado: los tres modelos aprendidos fallaron en las seis fotos de objetos transparentes del conjunto de evaluacion; Q8 obtuvo un solapamiento medio de 0,192 en esas seis. El autor recomienda revisar a mano los objetos transparentes.
- La evaluacion se basa en 30 fotografias y en una unica foto de prueba para los tiempos; los resultados no estan verificados y pueden no generalizar a otros dominios de imagen.
- El modelo solo realiza el paso de recorte; una reconstruccion 3D completa requiere el resto de pesos de TRELLIS.2.
- Si la imagen ya tiene fondo transparente, debe usarse la mascara alfa existente en lugar de este modelo.
- La compilacion local usada en la comparativa de 30 fotos no es la release sin modificar; la equivalencia de pixeles solo se verifico en una foto de prueba.
- No hay datos sobre sesgos, riesgo de alucinacion en el sentido de modelos de lenguaje, ni sobre el comportamiento con imagenes fuera de distribucion.
- La licencia MIT permite uso comercial, pero el modelo base ZhengPeng7/BiRefNet debe verificarse por separado; en la informacion proporcionada solo consta la licencia MIT de esta publicacion.
- El rendimiento en GPU no esta documentado; las cifras de tiempo y memoria corresponden a CPU en Apple M4.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/BiRefNet-trellis.cpp-GGUF-Q8_0
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet
- Bundle por defecto de trellis2-gguf: https://huggingface.co/ilintar/trellis2-gguf/tree/b351a711f70feb136c98297c501a69b28586e594
- trellis.cpp release v0.8.1: https://github.com/pwilkin/trellis.cpp/releases/tag/v0.8.1
- trellis.cpp commit usado: https://github.com/pwilkin/trellis.cpp/tree/c0bed38c1578f7e36e3e50c8ff1e38fa0d47583f
- Metodo de comparativa y evaluacion: https://huggingface.co/strangelab/BiRefNet-trellis.cpp-GGUF-Q8_0#cutout-quality-on-30-photos

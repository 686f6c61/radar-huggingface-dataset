# Stelath/merry-maps-14m-onnx

## Resumen

Merry Maps 14M ONNX es un modelo generativo de imagen a imagen desarrollado por el usuario Stelath. Su función es transformar una fotografía de calle en una escena de Nochebuena en una sola pasada, añadiendo nieve, guirnaldas y luces cálidas en ventanas. Además de la imagen nevada, devuelve la misma escena con las luces atenuadas (`unlit`) y un mapa de profundidad relativa (`depth`). La aplicación Merry Maps lo ejecuta de forma local en el navegador mediante WebGPU.

Se trata de un modelo compacto de 14,7 millones de parámetros, destilado del modelo Merry Maps 30M, que conserva 6 de los 12 bloques del lector de profundidad y omite las dos etapas más gruesas del pintor. El archivo ONNX ocupa 15,4 MB y funciona con ONNX Runtime en CPU; una vista de 1.024 × 1.024 se procesa en 0,6 segundos en un Apple M1 Pro con CPU nativa. Es relevante por su eficiencia extrema y su enfoque educativo o personal: al cabe en el navegador, permite añadir efectos navideños sin escribir ningún dato en servidores externos.

La arquitectura combina un estimador de profundidad adaptado de Depth Anything V2 Small con un generador basado en MI-GAN. El modelo se entrenó con 3.853 ejemplos sintéticos creados a partir de vistas de calle de Panoramax, ediciones invernales producidas por Qwen Image 2.1 Turbo y estimaciones de profundidad de DA360.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN de imagen a imagen (pintor basado en MI-GAN) + lector de profundidad adaptado de Depth Anything V2 Small |
| Parametros totales | 14,7 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; resolución de entrada fija de 1.024 × 1.024 píxeles |
| Tipos de cuantizacion | Pesos almacenados en 8 bits que se descomprimen a float16 dentro del grafo ONNX |
| Idiomas soportados | No aplica (modelo de imagen; no procesa texto) |
| Licencia | `other` / `component-specific-terms` (condiciones específicas por componente; ver enlace en el repositorio) |
| Formato de pesos | ONNX (archivo único `merry-maps-14m.onnx`, 15,4 MB) |

## Arquitectura y entrenamiento

La red se compone de dos módulos acoplados. Por un lado, un lector de profundidad derivado de Depth Anything V2 Small que comparte características en cuatro escalas; en esta versión de 14M se conservan 6 de los 12 bloques del lector original. Por otro, un pintor basado en MI-GAN que opera a 512 × 512 y que después pasa por tres capas de convolución que refinan la imagen a resolución completa utilizando la fotografía original como referencia.

El entrenamiento se realizó con 3.853 ejemplos construidos a partir de vistas de calle del proyecto Panoramax, ediciones invernales generadas por Qwen Image 2.1 Turbo y estimaciones de profundidad de DA360. El autor indica que el mayor reto fue la colocación de las guirnaldas: la pérdida por píxel penalizaba guirnaldas plausibles situadas a unos pocos píxeles del objetivo, por lo que se redujo esa penalización cerca de las guirnaldas. No se dispone de información sobre el uso de RLHF, DPO o técnicas de alineación adicionales.

## Capacidades

- Generación de imagen a imagen: transforma una fotografía de calle en una escena nevada con luces cálidas en las ventanas en una sola pasada.
- Salida múltiple: devuelve tres tensores (`winter`, `unlit` y `depth`) a partir de una única entrada RGB de 1 × 3 × 1.024 × 1.024.
- Efecto de iluminación controlable: la aplicación puede encender o atenuar las luces mezclando `unlit` sobre `winter`; restando `unlit` de `winter` se obtiene un mapa de luz RGB.
- Estimación de profundidad relativa: el tensor `depth` tiene forma 1 × 1 × 256 × 256; su exponenciación produce distancias relativas (amarillo para lo cercano, azul oscuro para lo lejano).
- Ejecución local en navegador mediante WebGPU y soporte en CPU con ONNX Runtime.
- No dispone de capacidades de texto, código, razonamiento, tool calling ni agentes; es exclusivamente un modelo de imagen.
- No se ha documentado soporte multilingüe (no aplica).

## Casos de uso

- Aplicación web educativa o lúdica de transformación navideña: el modelo cabe en 15,4 MB y corre en el navegador, por lo que permite a un usuario subir una foto de su calle y verla convertida en Nochebuena sin enviar datos a un servidor.
- Prototipado de efectos de iluminación: al devolver `winter` y `unlit` de forma simultánea, un desarrollador puede construir un control deslizante que encienda las luces de forma gradual, útil en demos interactivas o instalaciones tipo tarjeta navideña.
- Extracción de mapas de profundidad para composición: el tensor `depth` permite generar desplazamientos de paralaje o efectos de niebla en postproducción a partir de fotografías de calle, sin necesitar un modelo de profundidad independiente.
- Filtros de realidad aumentada en el navegador: la inferencia con WebGPU y la reducida huella en memoria lo hacen apto para experiencias en tiempo casi real en pequeñas aplicaciones web.
- Generación de material gráfico temático: para ilustraciones de bajo presupuesto, tarjetas navideñas o fondos para vídeos, transformando fotos propias con acabado invernal.
- Investigación sobre modelos generativos de bajo coste: sirve como ejemplo reproducible de destilación de un modelo GAN y de integración de un lector de profundidad compartido en un único grafo ONNX, útil para estudios sobre eficiencia de imagen a imagen.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandarizados (FID, PSNR, etc.). Solo se aportan medidas de rendimiento de inferencia:

| Metrica | Merry Maps 14M | Merry Maps 30M |
|---|---:|---:|
| Parametros | 14,7 millones | 30,8 millones |
| Tamano ONNX | 15,4 MB | 31,7 MB |
| Vista 1.024 × 1.024 en CPU de M1 Pro | 0,6 s | 1,1 s |
| Bloques del lector de profundidad | 6 | 12 |

No se han publicado resultados de benchmarks comparativos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo cabe cómodamente en memoria. Para cuantización int8 de 14,7M parámetros se puede estimar un consumo de 1–2 GB en pico incluyendo tensores intermedios, aunque el autor no publica cifras exactas.
- GPU recomendadas: no requiere GPU; el ejemplo oficial funciona en CPU con 2 hilos. En navegador se ejecuta con WebGPU sobre cualquier GPU compatible (Apple M1 Pro en CPU: 0,6 s).
- Cabe en GPU de consumo sin problema; incluso puede ejecutarse en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime (incluido en el ejemplo), y aplicaciones WebGPU personalizadas como la de merrymaps.co. No se mencionan vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia estimada: 0,6 segundos por imagen de 1.024 × 1.024 en CPU de M1 Pro con ONNX Runtime 1.32.0 y 2 hilos. El rendimiento en navegador depende del dispositivo y del motor de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Merry Maps 14M ONNX | 14,7 M | 1.024 × 1.024 fija | 0,6 s en CPU M1 Pro | component-specific-terms | Hugging Face |
| Merry Maps 30M ONNX | 30,8 M | 1.024 × 1.024 fija | 1,1 s en CPU M1 Pro | component-specific-terms | Hugging Face |
| Depth Anything V2 Small | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay disponibles otros modelos comparables de transformación navideña de calles en la información proporcionada. El propio modelo base de 30M es la única alternativa directa.

## Limitaciones y advertencias

- Es un modelo especializado en un único efecto estacional (nieve y luces navideñas) y en fotografías de calles; fuera de ese dominio los resultados pueden ser pobres.
- El autor advierte que la versión de 14M puede dispersar más luces sueltas sobre paredes lisas en comparación con el modelo de 30M.
- La salida de profundidad es relativa: para obtener metros absolutos es necesario calibrar. El tensor `depth` tiene una resolución de 256 × 256, inferior a la imagen generada.
- Riesgo de artefactos o colocación imprecisa de guirnaldas, reconocido por el propio autor durante el entrenamiento.
- No se documentan sesgos ni evaluación de sesgos; debe asumirse que el modelo reproduce los sesgos de las fotografías de Panoramax y de las ediciones generadas por Qwen.
- Restricciones de licencia: la licencia es `other` con nombre `component-specific-terms`; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial, ya que puede haber condiciones por componente.
- La resolución de entrada está fijada a 1.024 × 1.024; las fotos deben recortarse a cuadrado.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño informado es 0,0 GB, lo que sugiere un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Stelath/merry-maps-14m-onnx
- Descarga directa del ONNX: https://huggingface.co/Stelath/merry-maps-14m-onnx/resolve/main/merry-maps-14m.onnx?download=true
- Licencia: https://huggingface.co/Stelath/merry-maps-14m-onnx/blob/main/LICENSE
- Colección de ambos modelos: https://huggingface.co/collections/Stelath/merry-maps-6b32d5a3a4e4fb5989fac20d
- Aplicación Merry Maps: https://merrymaps.co/
- Modelo base: https://huggingface.co/Stelath/merry-maps-30m-onnx
- Fotografía de ejemplo (Tacoma) en Panoramax: https://explore.panoramax.fr/?pic=babb1dd4-e8f3-4957-a08c-f60e3c94878c
- Fotografía de ejemplo (Lyon) en Panoramax: https://explore.panoramax.fr/?pic=adb3edbe-d4f1-415f-9348-5d796809c225
- Fotografía de ejemplo (jardines de Tacoma) en Panoramax: https://explore.panoramax.fr/?pic=f47a332c-d881-423b-891f-eb158860949b
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia Ouverte 2.0 del Gobierno francés: https://alliance.numerique.gouv.fr/licence-ouverte-open-licence/

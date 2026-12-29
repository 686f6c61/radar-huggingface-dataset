# Stelath/merry-maps-30m-onnx

## Resumen

Merry Maps 30M es un modelo generativo de imagen a imagen especializado en transformar fotografías de calles en escenas navideñas: añade nieve, guirnaldas y luz cálida en las ventanas. Lo publica el usuario Stelath en Hugging Face y lo acompaña de una aplicación web (Merry Maps) que lo ejecuta localmente en el navegador mediante WebGPU. Con 30,8 millones de parámetros y un ONNX de 31,7 MB, es un modelo deliberadamente pequeño pensado para inferencia en dispositivo, no en servidor.

La entrada es una imagen RGB de 1.024 × 1.024 y la salida no es una sola: el modelo devuelve tres tensores en una pasada. `winter` es la escena nevada con las luces encendidas, `unlit` es la misma escena con la luz cálida atenuada —restar una de otra da un mapa de luz RGB utilizable para animar un encendido progresivo— y `depth` es un mapa de profundidad relativa de 256 × 256 en escala logarítmica. Según el autor, el entrenamiento se apoyó en ediciones invernales generadas con Qwen Image 2.1 Turbo sobre fotografías de Panoramax.

Es relevante para desarrolladores porque muestra un patrón de despliegue poco habitual: un GAN de un solo paso, exportado a ONNX con pesos almacenados en 8 bits y desempaquetados a float16 dentro del grafo, que corre en CPU a 1,1 s por vista en un M1 Pro y funciona en navegador sin GPU dedicada. No es un modelo de propósito general: hace una transformación muy concreta y hay que valorar si la licencia de términos por componente encaja con el uso previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN de un paso; lector de profundidad derivado de Depth Anything V2 Small (12 bloques) + pintor basado en MI-GAN con refinado convolucional a resolución completa |
| Parametros totales | 30,8 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, entrada fija de 1.024 × 1.024) |
| Tipos de cuantizacion | Pesos grandes almacenados en 8 bits y desempaquetados a float16 en el grafo; tensores de E/S en float32 |
| Idiomas soportados | No disponible |
| Licencia | other, con nombre "component-specific-terms" (enlace a LICENSE en el repositorio) |
| Formato de pesos | ONNX (`merry-maps-30m.onnx`, 31,7 MB uno de los archivos); tamaño total del repositorio 0,1 GB |

## Arquitectura y entrenamiento

El modelo adapta un lector de profundidad basado en Depth Anything V2 Small (12 bloques) para que comparta características a cuatro escalas con un pintor derivado de MI-GAN. El pintor opera a 512 × 512 y después tres capas convolucionales refinan la imagen a resolución completa condicionadas por la foto original. La salida se descompone en los tres tensores mencionados: imagen invernal iluminada, imagen con luz atenuada y mapa de profundidad relativa.

El autor indica que se generaron 3.853 ejemplos de entrenamiento a partir de vistas de calle de Panoramax, ediciones invernales producidas con Qwen Image 2.1 Turbo y estimaciones de profundidad de DA360. El problema técnico principal que se describe fue decidir dónde colocar una guirnalda: la pérdida por píxel penalizaba guirnaldas plausibles situadas a pocos píxeles del objetivo, por lo que se redujo esa penalización cerca de las guirnaldas y se compararon las distribuciones de color y textura. Se empleó un crítico R3GAN2 sobre pares de recortes completos. No se mencionan en la model card fases de RLHF o DPO, que en un modelo de imagen de este tipo no serían el mecanismo habitual.

## Capacidades

- Traducción de imagen a imagen en un solo paso: convierte una foto de calle en escena navideña con nieve, guirnaldas y luz cálida en ventanas.
- Generación conjunta de una variante con las luces atenuadas (`unlit`), apta para interpolación y animación de encendido.
- Estimación de profundidad relativa con salida logarítmica (`depth`, 256 × 256); la distancia absoluta en metros requiere calibración.
- Mapa de luz RGB derivable por resta de salidas (`winter` menos `unlit`), según documenta el autor.
- Inferencia local en navegador mediante implementación propia con WebGPU.
- Inferencia en CPU con ONNX Runtime, con ejemplo oficial en Python de pocas líneas.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni conversación multilingüe.

## Casos de uso

- Decoración navideña de catálogos inmobiliarios o de turismo: procesar fotografías de fachadas y calles en lote para ofrecer variantes estacionales sin sesión de fotografía adicional, aprovechando que el modelo resuelve cada imagen en un solo pase.
- Animación de encendido de luces en aplicaciones web: usar `winter` y `unlit` como extremos de un blend y el mapa de luz por resta para animar el encendido, con la ventaja de que todo ocurre en el cliente sin llamadas a servidor.
- Postales y productos personalizados: aplicar la transformación a fotos enviadas por el usuario final dentro de una aplicación de escritorio o navegador, donde el modelo cabe en 31,7 MB de descarga.
- Efecto de profundidad para visores 2.5D: emplear el mapa `depth` para aplicar parallax o desplazamiento de cámara en un visor interactivo, teniendo en cuenta que la salida es de 256 × 256 y logarítmica.
- Demostraciones educativas de GANs condicionados y exportación ONNX: el modelo es lo bastante pequeño y está lo bastante documentado como para usarse como ejemplo reproducible en talleres de despliegue en navegador con WebGPU.
- Filtros estacionales en aplicaciones móviles o de escritorio sin GPU: al correr en CPU con pocos hilos y en tiempos de orden de un segundo por imagen, encaja en dispositivos de gama media donde otros modelos generativos no son viables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas (FID, LPIPS, PSNR, IoU de profundidad ni similares). Los únicos datos numéricos de rendimiento que aporta son tiempos de inferencia y comparativas internas entre las dos tallas del modelo:

| Metrica | Merry Maps 14M | Merry Maps 30M |
|---|---:|---:|
| Parametros | 14,7 millones | 30,8 millones |
| Descarga ONNX | 15,4 MB | 31,7 MB |
| Una vista de 1.024 × 1.024 en CPU M1 Pro | 0,6 s | 1,1 s |
| Bloques del lector de profundidad | 6 | 12 |

Los tiempos proceden de ejecuciones nativas en CPU sobre un Mac, con ONNX Runtime 1.32.0 y dos hilos; el autor advierte de que en navegador la velocidad depende del dispositivo y del motor de inferencia.

## Requisitos de hardware

- VRAM: el ejemplo oficial funciona en CPU con `CPUExecutionProvider`, por lo que no se requiere VRAM dedicada. Los pesos se guardan en 8 bits y se desempaquetan a float16 en el grafo; el repositorio completo ocupa 0,1 GB y el archivo ONNX 31,7 MB.
- GPU recomendadas: no se publican recomendaciones de GPU. Cualquier dispositivo capaz de ejecutar WebGPU o ONNX Runtime con backend GPU es candidato conceptual, sin datos de rendimiento aportados.
- Cabe en GPU de consumo: en la práctica el modelo está diseñado para ejecutarse en CPU o en el cliente; no hay cifras publicadas para tarjetas concretas como RTX 4090, A100 o H100.
- Opciones de despliegue: ONNX Runtime (CPU en el ejemplo oficial, 2 hilos); implementación propia con WebGPU en la aplicación Merry Maps; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 1,1 s por vista de 1.024 × 1.024 en CPU de un M1 Pro con ONNX Runtime 1.32.0 y dos hilos (frente a 0,6 s de la versión de 14M). No hay datos de throughput en GPU ni en navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento medido | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Merry Maps 30M (Stelath) | 30,8 M | Imagen 1.024 × 1.024, salida triple (winter/unlit/depth) | 1,1 s/vista en CPU M1 Pro (ONNX Runtime, 2 hilos) | component-specific-terms | Hugging Face, ONNX; app web merrymaps.co |
| Merry Maps 14M (Stelath) | 14,7 M | Imagen 1.024 × 1.024, mismas tres salidas con 6 bloques de profundidad | 0,6 s/vista en CPU M1 Pro | component-specific-terms | Hugging Face, ONNX |
| Otros modelos de image-to-image estacional | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay en la información proporcionada datos de modelos externos comparables; la única comparativa documentada es entre las dos tallas publicadas por el mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card, salvo la observación de que el entrenamiento proviene de fotografías de Panoramax y ediciones generadas con Qwen Image 2.1 Turbo, lo que puede condicionar el estilo arquitectónico y de iluminación de las escenas.
- Alucinación visual: el objetivo es ornamental, por lo que la colocación de guirnaldas, nieve y luces es generativa. El propio autor describe haber tenido que ajustar la pérdida para evitar guirnaldas plausibles pero desplazadas; conviene revisar cualitativamente los resultados antes de publicarlos como fotografías.
- Dominio limitado: está entrenado y expuesto para vistas de calle en encuadre cuadrado de 1.024 × 1.024; la model card no documenta comportamiento en interiores, retratos, texto en carteles ni resolución distinta.
- Profundidad relativa: el tensor `depth` es distancia logarítmica relativa a 256 × 256; obtener metros absolutos exige calibración externa.
- Licencia: el modelo se publica bajo términos específicos por componente, enlazados en el archivo LICENSE del repositorio. No se detalla en la model card si el uso comercial está permitido, por lo que hay que leer ese archivo antes de integrarlo en producción. Las fotografías de ejemplo tienen sus propias licencias (CC BY-SA 4.0 y Licencia Ouverte 2.0).
- Idiomas: no aplica ni está documentado; cualquier texto presente en la escena se procesa como contenido visual.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día; no hay evidencia publicada de validación por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Stelath/merry-maps-30m-onnx
- Descarga directa del ONNX de 30M: https://huggingface.co/Stelath/merry-maps-30m-onnx/resolve/main/merry-maps-30m.onnx?download=true
- Versión de 14M: https://huggingface.co/Stelath/merry-maps-14m-onnx
- Colección con ambos modelos: https://huggingface.co/collections/Stelath/merry-maps-6b32d5a3a4e4fb5989fac20d
- Aplicación web: https://merrymaps.co/
- Archivo de licencia: https://huggingface.co/Stelath/merry-maps-30m-onnx/blob/main/LICENSE
- Fotografía de ejemplo (Tacoma): https://explore.panoramax.fr/?pic=babb1dd4-e8f3-4957-a08c-f60e3c94878c
- Fotografía de ejemplo (Lyon): https://explore.panoramax.fr/?pic=adb3edbe-d4f1-415f-9348-5d796809c225
- Licencia CC BY-SA 4.0 de las fotos de ejemplo: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia Ouverte 2.0: https://alliance.numerique.gouv.fr/licence-ouverte-open-licence/

# strangelab/manga-ocr-base-fp16-safetensors

## Resumen

`strangelab/manga-ocr-base-fp16-safetensors` es una conversion a media precision (FP16) del modelo `kha-white/manga-ocr-base`, un sistema de reconocimiento optico de caracteres (OCR) especializado en texto japones dentro de vinetas de manga. El modelo original lo desarrollo kha-white y esta pensado para extraer texto de recortes de bocadillos y paneles; esta version, publicada por Strange Lab, no reentrena ni modifica la arquitectura, sino que almacena los pesos existentes en FP16 para reducir el tamano de descarga de 444,14 MB a 222,04 MB.

La arquitectura es un encoder-decoder de vision (vision-encoder-decoder) con 111.005.952 parametros, integrable en la libreria transformers con pipeline `image-to-text`. Su unico idioma soportado es el japones (ja) y su licencia es Apache 2.0, heredada del modelo base. Esta disenado para funcionar como motor OCR dentro de herramientas del ecosistema manga como Manga OCR, Mokuro y OwOCR, no como un modelo generativo de proposito general.

Su relevancia actual es practica: permite desplegar OCR de manga japones en entornos con recursos limitados (CPU, Apple silicon, contenedores) reduciendo a la mitad el peso de los pesos, manteniendo practicamente identicas las transcripciones. Segun la model card, los pesos compactos coincidieron con el texto del modelo original en 112 de 112 recortes de un titulo y en 79 de 80 recortes de artistas distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (transformers) |
| Parametros totales | 111.005.952 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (almacenamiento de pesos); computo FP32 opcional via configuracion |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un vision-encoder-decoder: un codificador visual procesa la imagen del recorte de texto y un decodificador genera la transcripcion en japones. Esta version no introduce cambios arquitectonicos ni de entrenamiento respecto a `kha-white/manga-ocr-base`; Strange Lab se limita a convertir los pesos existentes a almacenamiento de media precision (FP16). El modelo base fue entrenado por kha-white para reconocimiento de texto en manga japones, aunque los detalles de composicion del dataset, numero de tokens y posibles fases de ajuste no se recogen en la informacion disponible.

La innovacion tecnica de este checkpoint es la reduccion de tamano (222,04 MB frente a 444,14 MB) y su comportamiento en CPU. La model card documenta un detalle relevante: en Apple silicon (M4), el checkpoint publico usa FP16 por defecto y resulto mas lento (350 ms por recorte en una prueba de cuatro recortes; 227,0 s para un capitulo de 56 paginas) que una copia local reconfigurada a computo FP32 (120 ms por recorte; 81,2 s para el mismo capitulo), con registros de pagina identicos y un pico de memoria de 2,13 GiB frente a 1,89 GiB. Es decir, el ahorro principal es de descarga y almacenamiento, no necesariamente de velocidad en CPU.

## Capacidades

- Reconocimiento optico de caracteres (OCR) de texto japones en recortes de imagenes de manga (bocadillos, paneles, signos de puntuacion).
- Conversion imagen-a-texto mediante el pipeline `image-to-text` de transformers.
- Integracion como motor OCR en Manga OCR (libreria `manga-ocr`), Mokuro y OwOCR.
- Procesamiento por recorte individual o por pagina completa cuando se combina con el detector de Mokuro.
- Ejecucion en CPU (`force_cpu=True`) y en Apple silicon, ademas de GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking; es un OCR especializado.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Digitalizacion de mangas japoneses: extraer el texto de cada bocadillo de un volumen escaneado usando Mokuro con este checkpoint como lector, generando transcripciones por pagina y habilitando busquedas o traduccion posterior.
- Traduccion asistida de manga: obtener el texto japones de los recortes y pasarlo a un sistema de traduccion; el OCR actua como primer eslabon del pipeline.
- Lectura accesible: generar capas de texto seleccionable o lectores de pantalla para personas con dificultades visuales sobre obras en japones.
- Procesamiento por lotes en servidores modestos: al ocupar 222,04 MB de pesos, cabe en contenedores pequenos y en maquinas sin GPU, reduciendo costes de almacenamiento y despliegue.
- Herramientas de escritorio para fansubbing y escaneo: integracion en OwOCR con un watcher de carpetas que convierte imagenes de entrada en ficheros `.txt` de salida de forma automatizada.
- Investigacion en vision por computador: uso como baseline ligero de OCR japones para comparar detectores, normalizacion de texto o pipelines de lectura de comics.
- Archivado y catalogacion de colecciones: indexar texto de mangas para busqueda interna en bibliotecas digitales o repositorios personales.

## Benchmarks y rendimiento

Los datos disponibles en la model card son comparaciones de fidelidad de transcripcion y tiempos, no benchmarks academicos estandar (MMLU, HumanEval, etc.).

| Prueba | Resultado |
|---|---|
| Recortes de un titulo (112 recortes) | Coincidencia con el modelo original en 112 de 112 |
| Recortes de 80 artistas (JMangaBench Read) | Coincidencia en 79 de 80; una diferencia de un caracter de edicion |
| Referencias completas normalizadas | Ambos modelos coinciden en 50 referencias |
| Tamano de pesos | 222,04 MB (frente a 444,14 MB del original) |
| Cache de modelo en disco | 222,14 MB (frente a 444,24 MB) |
| Tiempo por recorte en Apple M4 CPU (4 recortes) | 350 ms (FP16 por defecto) frente a 105 ms del original |
| Tiempo por recorte en Apple M4 CPU con copia FP32 | 120 ms, manteniendo las cuatro lecturas |
| Capitulo de 56 paginas en Apple M4 CPU | 227,0 s (FP16) frente a 81,2 s (copia FP32); 677 lineas identicas |
| Memoria pico en Apple M4 CPU | 1,89 GiB (FP16) frente a 2,13 GiB (FP32) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 111 millones de parametros en FP16 los pesos ocupan aproximadamente 0,22 GB, por lo que cabe en cualquier GPU consumer con 2 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o similar queda sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 2060, RTX 3060, etc.).
- Ejecucion en CPU: soportada y documentada (`force_cpu=True`); en Apple M4 se midieron 350 ms por recorte con FP16 por defecto y 120 ms con copia FP32.
- Memoria RAM: pico de 1,89 GiB (FP16) y 2,13 GiB (FP32) en la prueba de un capitulo completo en CPU.
- Opciones de despliegue: libreria `manga-ocr`, `mokuro`, `owocr` (extra `owocr[mangaocr]`), transformers con pipeline `image-to-text`; tambien disponible via `hf download` para uso local.
- Latencia y throughput: los unicos datos publicados son los de la tabla anterior (Apple M4 CPU); no hay cifras de throughput en GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/manga-ocr-base-fp16-safetensors | 111.005.952 | No disponible | OCR manga japones, pesos FP16 | Apache 2.0 | Hugging Face |
| kha-white/manga-ocr-base | No disponible en la informacion | No disponible | OCR manga japones, pesos originales | Apache 2.0 | Hugging Face |
| Modelos OCR genericos (p. ej. TrOCR, PaddleOCR) | No disponible | No disponible | OCR multilingue general | Varía | Varía |

La comparacion mas directa es con el modelo base `kha-white/manga-ocr-base`: misma arquitectura y mismos resultados de transcripcion en las pruebas citadas, con la mitad de tamano de pesos pero peor latencia en CPU con la configuracion FP16 por defecto. Para alternativas OCR genericas no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo reconoce japones; no es un modelo multilingue.
- Es un OCR especializado en manga: no genera texto libre, no razona, no hace tool calling ni soporta agentes.
- El comportamiento del modelo original en recortes vacios se mantiene; conviene usar Manga OCR sobre recortes de texto o el detector de Mokuro para paginas completas.
- En CPU con FP16 por defecto puede ser mas lento que el modelo original; se recomienda la copia local reconfigurada a FP32 para uso en Apple silicon.
- Riesgo de errores en tipografias atipicas, texto vertical complejo, furigana o ruido en la imagen; la model card documenta una discrepancia de un caracter en 1 de 80 recortes.
- No se documentan sesgos especificos ni tasas de alucinacion, aunque al ser un OCR el riesgo principal es la transcripcion erronea, no la invencion de contenido.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribucion a kha-white y a los contribuidores de Manga OCR.
- El checkpoint se publico con fechas de creacion y actualizacion de 2026 en la informacion disponible; verificar la revision concreta antes de fijar dependencias en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/manga-ocr-base-fp16-safetensors
- Modelo base: https://huggingface.co/kha-white/manga-ocr-base
- Checkpoint upstream concreto: https://huggingface.co/kha-white/manga-ocr-base/tree/aa6573bd10b0d446cbf622e29c3e084914df9741
- Datos de benchmark y configuracion de pruebas: benchmark.json (en el repositorio del modelo)
- Manga OCR (libreria): https://github.com/kha-white/manga-ocr
- Mokuro: https://github.com/kha-white/mokuro
- OwOCR: https://github.com/AuroraWright/owocr
- Configuracion de OwOCR: https://github.com/AuroraWright/owocr/blob/0339f3412bf68c2385e88b59f4c59e4e1c2fe946/owocr_config.ini
- JMangaBench Read: https://github.com/muscgab/JMangaBench_Read/tree/2b9162cf7ce398b829da0306b8c6d252d23f8061
- Ejemplo Ace Attorney (meikiocr): https://github.com/rtr46/meikiocr/blob/4d1d41f71c1cb1467963e2584eee88f83d4041b8/README.md
- Fuente del benchmark: https://www.densho810.com/free/

# strangelab/manga-ocr-base-fp16-safetensors

## Resumen

Manga OCR Base fp16 safetensors es una conversion a formato Safetensors y a almacenamiento en media precision (FP16) del modelo original Manga OCR Base de kha-white, un sistema de reconocimiento optico de caracteres especializado en texto japones presente en viñetas de manga. El modelo resuelve un problema muy concreto: la transcripcion automatica de globos de dialogo, onomatopeyas y texto auxiliar en paginas de manga, un dominio donde los OCR genericos fallan por la mezcla de tipografias, orientaciones verticales y furigana. La conversion la firma el usuario strangelab y mantiene intacta la licencia Apache 2.0 del modelo original.

Arquitectura vision-encoder-decoder con 111.005.952 parametros totales, orientada a la tarea image-to-text y entrenada exclusivamente para japones. La aportacion de esta variante no es funcional sino de empaquetado: reduce el peso de descarga de 444,14 MB a 222,04 MB almacenando los pesos en FP16, manteniendo el mismo comportamiento de reconocimiento que el original en las pruebas realizadas por el autor. Es relevante para quienes despliegan pipelines de traduccion o digitalizacion de manga (por ejemplo, con Mokuro) y necesitan reducir el espacio en disco y el ancho de banda de descarga sin cambiar el modelo subyacente.

El modelo se publico a finales de noviembre de 2026 y, a fecha de la informacion disponible, acumula 64 descargas y ningun like, lo que lo situa como una variante de nicho dentro del ecosistema de Manga OCR. No incorpora mejoras de precision ni de velocidad por si misma; de hecho, el autor documenta que en CPU Apple silicon el cargador puede promover los pesos a FP16 y ralentizar la inferencia frente a una copia configurada explicitamente en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (transformer) |
| Parametros totales | 111.005.952 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (almacenamiento de pesos); computo FP32 opcional via configuracion |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una conversion directa del checkpoint kha-white/manga-ocr-base, por lo que hereda su arquitectura vision-encoder-decoder: un codificador visual que procesa el recorte de imagen y un decodificador de texto que genera la transcripcion japonesa. Con 111 millones de parametros, es un modelo compacto disenado para ejecutarse en CPU y en hardware de consumo, no para competiciones de benchmarks generales. La unica modificacion respecto al original es el almacenamiento de los pesos en FP16, que reduce el tamano del repositorio a 0,2 GB.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, si hubo ajuste por RLHF o DPO) corresponden al modelo original y no se reproducen en la model card de esta conversion; la model card remite explicitamente a la del modelo upstream para esa informacion. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor si documenta un aspecto practico relevante: en sus pruebas con Transformers 5.23.0 sobre CPU Apple silicon, el cargador utilizo FP16, mientras que en pruebas anteriores en CPU los pesos se promovian a FP32; para forzar computo FP32 hay que editar el campo `dtype` del `config.json` a `float32` en una copia local.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre recortes de imagen que contienen texto japones, incluyendo globos de dialogo, texto vertical y signos de puntuacion.
- Transcripcion de texto manga con tipografias y estilos propios del medio, tarea para la que el modelo original fue especificamente entrenado.
- Integracion con la libreria Manga OCR mediante `MangaOcr`, aceptando el identificador del repositorio como origen de pesos.
- Integracion con Mokuro para el procesado de volumenes completos, usando el detector de Mokuro y este modelo como lector.
- Salida image-to-text de una sola pasada; no se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues: el modelo esta etiquetado unicamente para japones.
- No se documentan modos especiales como thinking mode, vision adicional, audio ni generacion de codigo.

## Casos de uso

- Digitalizacion de volumenes de manga: Mokuro detecta las cajas de texto de cada pagina y este modelo las transcribe, permitiendo generar capas de texto seleccionable sobre la imagen original para lectura, busqueda o traduccion posterior.
- Traduccion asistida de manga: el texto japones extraido por el modelo se envia a un traductor automatico, de modo que el OCR actua como primera etapa del pipeline; su especializacion en tipografia manga reduce errores frente a OCR genericos.
- Creacion de corpus para investigacion en procesamiento de lenguaje japones: transcripcion masiva de obras para construir datasets de texto coloquial, onomatopeyas y registro informal que no aparecen en corpus formales.
- Accesibilidad: generacion de texto alternativo y capas de lectura para lectores con discapacidad visual o para herramientas de texto a voz que lean el manga en japones.
- Catalogacion y busqueda en bibliotecas digitales: indexar el contenido textual de una coleccion de manga para permitir busquedas por dialogo o personaje sin intervencion manual.
- Despliegue en entornos con recursos limitados: al pesar 222 MB en FP16, el modelo cabe en portatiles y equipos sin GPU dedicada, lo que permite ejecutar el OCR en local sin enviar imagenes a servicios externos, algo relevante por derechos de autor y privacidad.
- Procesado por lotes en CPU: el autor documenta el procesado del primer capitulo de 56 paginas de una obra en 227,0 segundos con FP16 y 81,2 segundos con FP32 en un M4, con un pico de memoria residente de 1,89 GiB y 2,13 GiB respectivamente.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K), pero si una evaluacion cualitativa de equivalencia respecto al modelo original:

| Prueba | Resultado |
|---|---|
| 112 recortes reales de texto y puntuacion de seis paginas de una obra | Transcripcion identica al modelo original |
| 80 recortes confirmados por humanos de 80 artistas (JMangaBench Read) | Texto identico en 79 de 80 recortes; una diferencia con reduccion de un caracter en el recuento de edicion |
| 50 referencias completas tras normalizacion del benchmark | Ambos modelos coinciden |
| Volumen de 56 paginas (primer capitulo de *Give My Regards to Black Jack*), Mokuro 0.2.5, Manga OCR 0.1.16, Transformers 5.23.0, M4 CPU | 227,0 s con FP16 y 81,2 s con copia local en FP32; 677 lineas reconocidas identicas en ambos casos |

No se han publicado resultados de benchmarks estandar adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo es lo bastante pequeno para ejecutarse en CPU; en GPU, con 111 millones de parametros en FP16, la huella de pesos ronda los 0,22 GB, por lo que cualquier GPU con 2 GB o mas de memoria es suficiente.
- GPU recomendadas: no se especifican en la model card; por tamano, funciona en cualquier GPU consumer moderna (RTX 3060 en adelante) y en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer con al menos 2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: libreria `manga-ocr` (clase `MangaOcr`), Mokuro 0.2.5, y Transformers 5.23.0 como cargador subyacente. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: en CPU Apple M4, 227,0 s para 56 paginas con FP16 y 81,2 s con FP32; pico de memoria residente de 1,89 GiB (FP16) y 2,13 GiB (FP32). No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| strangelab/manga-ocr-base-fp16-safetensors | 111.005.952 | no disponible | ja | Apache 2.0 | safetensors (FP16) | Hugging Face, 64 descargas |
| kha-white/manga-ocr-base | 111.005.952 (mismo checkpoint) | no disponible | ja | Apache 2.0 | pesos originales (444,14 MB de descarga) | Hugging Face, modelo upstream de referencia |
| OCR genericos multimodales (p. ej. modelos vision-language de proposito general) | no disponible | no disponible | multilingue | variable | variable | no disponible |

La comparacion relevante es contra el modelo original: misma arquitectura, mismos parametros y mismo comportamiento en las pruebas documentadas, con la unica diferencia del almacenamiento en FP16 y la reduccion de tamano de descarga a la mitad. No se dispone de datos de benchmarks frente a otros sistemas de OCR en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para japones; no debe esperarse un rendimiento util en otros idiomas.
- Esta pensado para recortes de texto individuales; el autor advierte de que el comportamiento por defecto sobre recortes vacios sigue aplicandose, por lo que conviene usar el detector de Mokuro para paginas completas en lugar de pasar la pagina entera al modelo.
- La evaluacion de equivalencia se realizo con cajas de texto proporcionadas, no con deteccion automatica, lo que limita la extrapolacion de los resultados a pipelines completos.
- En CPU Apple silicon con Transformers 5.23.0 el cargador puede usar FP16 y ralentizar la inferencia (227,0 s frente a 81,2 s en FP32 en la prueba del autor); para produccion en CPU conviene forzar FP32 editando `config.json`.
- No se documentan sesgos especificos, pero al ser un modelo entrenado sobre manga japones puede reflejar el registro coloquial, las onomatopeyas y las convenciones graficas del medio, con posibles errores en tipografias atipicas o texto muy estilizado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la prueba de JMangaBench muestra una discrepancia de un caracter en 80 recortes, lo que sugiere una tasa de error baja en ese conjunto, pero no es una garantia general.
- Licencia Apache 2.0, que permite uso comercial y modificacion con atribucion; el autor recuerda que el credito del modelo corresponde a kha-white y a los contribuidores de Manga OCR.
- El repositorio tiene muy poca traccion (64 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que no hay historial de uso en produccion ni soporte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/manga-ocr-base-fp16-safetensors
- Modelo original: https://huggingface.co/kha-white/manga-ocr-base
- Revision concreta del modelo original citada en la model card: https://huggingface.co/kha-white/manga-ocr-base/tree/aa6573bd10b0d446cbf622e29c3e084914df9741
- Benchmark JMangaBench Read: https://github.com/muscgab/JMangaBench_Read/tree/2b9162cf7ce398b829da0306b8c6d252d23f8061
- Fuente del benchmark de rendimiento: https://www.densho810.com/free/
- Libreria Manga OCR: se instala con `pip install manga-ocr` (no se proporciona URL directa en la informacion disponible)
- Mokuro: se instala con `pip install mokuro` (no se proporciona URL directa en la informacion disponible)

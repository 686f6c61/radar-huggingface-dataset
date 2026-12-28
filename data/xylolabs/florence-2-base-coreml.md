# Xylolabs/Florence-2-base-CoreML

## Resumen
Florence-2-base-CoreML es un empaquetado en Core ML con cuantizacion int8 de Florence-2-base de Microsoft, distribuido por Xylolabs y optimizado para ejecutarse en el Apple Neural Engine. Su proposito es ofrecer un modelo vision-lenguaje compacto (234 MB) para macOS que permita describir imagenes, detectar objetos y leer texto sin salir del entorno local de Apple.

El modelo hereda las tareas de Florence-2-base: subtitulado de imagenes, deteccion de objetos, localizacion de frases, regiones, OCR y resaltado de texto. El empaquetado Core ML reduce el peso y permite ejecucion en Neural Engine, CPU o GPU de Apple silicon con latencias del orden de 190 ms para una leyenda de 15 tokens y 324 ms para 44 tokens de deteccion en un M4.

Es relevante ahora porque demuestra que un modelo vision-lenguaje de la familia Florence-2 puede cuantizarse a int8 para el Neural Engine manteniendo la precision del original en FP32 dentro de intervalos de confianza del 95%, lo que facilita despliegues locales en portatiles y equipos de escritorio con Apple silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-lenguaje derivada de Florence-2-base (transformer) empaquetada en Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; la model card indica que un prompt admite hasto 32 tokens |
| Tipos de cuantizacion | int8 (Core ML) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Core ML (paquete compilable, 234 MB) |

## Arquitectura y entrenamiento
El paquete se construye a partir de `microsoft/Florence-2-base` (commit `5ca5edf5bd01`) mediante cuantizacion int8 y exportacion a Core ML. La model card no detalla la arquitectura interna, los datos de entrenamiento, ni si el modelo original utilizo RLHF o DPO; solo indica que es un empaquetado cuantizado del modelo base de Microsoft. El paquete se compila la primera vez que se ejecuta (unos 30 segundos en M4) y los arranques posteriores tardan alrededor de 1 segundo.

El script `florence.py` realiza decodificacion greedy (el autor indica que el ejemplo original usa busqueda con 3 haces). Las tareas disponibles son `caption` por defecto, `detail`, `paragraph`, `regions`, `detect`, `ocr`, `ocr-boxes`, `find "..."` y `ground "..."`.

## Capacidades
- Generacion de leyendas de imagen (subtitulado) en formato breve y detallado (`detail`, `paragraph`).
- Deteccion de objetos con cajas en pixeles (izquierda, arriba, derecha, abajo) para las clases de COCO.
- Localizacion de frases (`find "a red bicycle"`) y de expresiones (`ground "a man with a dog"`).
- Reconocimiento de texto (OCR) y OCR con cajas (`ocr`, `ocr-boxes`).
- Descripcion de regiones de la imagen.
- Soporte de prompts de hasta 32 tokens.
- Inferencia en Neural Engine, CPU y GPU de Apple silicon mediante Core ML.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, multimodalidad adicional (audio) o modo de razonamiento.

## Casos de uso
- Indexado local de fotos en macOS: el modelo puede generar leyendas y detectar objetos en lotes de imagenes usando el Neural Engine, con ~190 ms por leyenda de 15 tokens en M4, para construir un buscador semantico sin conexion.
- Accesibilidad en portatiles Apple: generar descripciones detalladas (`detail`, `paragraph`) de imagenes para lectores de pantalla, ejecutandose en local y sin enviar datos a la nube.
- Extraccion de texto en capturas y documentos: usar `ocr` y `ocr-boxes` para obtener palabras y sus cajas en pixeles en flujos de digitalizacion documental sobre macOS.
- Automatizacion de catalogos de producto: ejecutar `detect` y `find` sobre imagenes de inventario para identificar articulos y localizar descripciones concretas dentro de la escena.
- Asistencia en edicion fotografica: localizar objetos (`ground`) y regiones (`regions`) para alimentar herramientas de seleccion o recorte en aplicaciones nativas.
- Pipelines de moderacion visual y control de calidad: combinar subtitulado y deteccion para clasificar imagenes en dispositivos con Apple silicon, aprovechando la ejecucion en Neural Engine para no depender de servidores.

## Benchmarks y rendimiento
El autor publica una comparativa del paquete int8 ejecutado en el Neural Engine de un Apple M4 frente al Florence-2-base original en FP32 con la misma decodificacion greedy, con intervalos de confianza del 95%:

| Conjunto de prueba | Metrica | Original FP32 | Paquete int8 | Diferencia |
|---|---|---|---|---|
| COCO val2017, 1.000 imagenes | Objetos, box AP | 29,61 | 29,82 | +0,21 [-0,30; +0,56] |
| COCO val2017, 1.000 imagenes | Leyendas, CIDEr | 138,73 | 138,87 | +0,14 [-0,51; +0,86] |
| HierText, 400 imagenes | Texto, palabras encontradas | 41,12 % | 40,79 % | -0,33 [-0,63; -0,03] |

Nota del autor: el box AP solo cuenta respuestas que usan las clases de COCO, y muchas imagenes de HierText contienen mas texto del que el modelo incluye en una respuesta.

Tiempo mediano por respuesta completa en un Apple M4 sobre 40 imagenes de COCO:

| Tarea | Neural Engine | CPU | GPU |
|---|---:|---:|---:|
| Leyenda, 15 tokens | 190 ms | 336 ms | 364 ms |
| Objetos, 44 tokens | 324 ms | 499 ms | 563 ms |

## Requisitos de hardware
- Entorno de ejecucion: Apple silicon con macOS 15 o posterior.
- Consumo de memoria: el paquete pesa 234 MB; el repo completo ocupa 0,2 GB. El uso de VRAM o memoria unificada no se detalla en la informacion disponible.
- Unidades de ejecucion: Neural Engine (opcion mas rapida segun la tabla del autor), CPU y GPU de Apple silicon.
- No aplica a GPU consumer de NVIDIA ni a CUDA: es un paquete Core ML para Apple.
- Despliegue: `coremltools`, `tokenizers`, `numpy`, `pillow` y `huggingface_hub`; el script `florence.py` se descarga con `hf download`.
- Arranque: la primera ejecucion compila el paquete (~30 s en M4); las siguientes tardan ~1 s.
- Latencia y throughput: 190 ms para leyenda de 15 tokens y 324 ms para deteccion de 44 tokens en Neural Engine de M4; no se proporcionan cifras de throughput ni de otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Florence-2-base-CoreML | no disponible (peso int8 de 234 MB) | prompts de hasta 32 tokens | MIT | Core ML int8 | Hugging Face (0 descargas, 0 likes en la informacion disponible) |
| microsoft/Florence-2-base | no disponible en la informacion proporcionada | no disponible | MIT | safetensors (no confirmado aqui) | Hugging Face / Microsoft |
| Florence-2-large | no disponible en la informacion proporcionada | no disponible | MIT (segun el proyecto Florence-2) | no disponible | Hugging Face / Microsoft |

No se dispone en la informacion proporcionada de datos de otros empaquetados Core ML equivalentes ni de cifras de rendimiento de los modelos frente a los que comparar.

## Limitaciones y advertencias
- La cuantizacion int8 produce una perdida pequena pero medible en OCR: -0,33 puntos porcentuales en palabras encontradas en HierText, con intervalo [-0,63; -0,03] que excluye el cero.
- El modelo base Florence-2-base esta entrenado principalmente para tareas de vision-lenguaje; no se documentan idiomas soportados ni comportamiento multilingue.
- La decodificacion del script es greedy, mas rapida que la busqueda con 3 haces del ejemplo original, lo que puede reducir la calidad en algunas respuestas.
- Los prompts estan limitados a 32 tokens, lo que restringe instrucciones largas o consultas complejas.
- El modelo solo se ejecuta en Apple silicon con macOS 15 o superior; no es portable a CUDA, Linux o Windows.
- No se publican datos sobre sesgos, tasas de alucinacion ni comportamiento fuera de las tareas de vision documentadas.
- Licencia MIT: permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio, asi como la licencia del modelo base de Microsoft.
- El empaquetado lo publica un tercero (Xylolabs) y no Microsoft; no hay validacion independiente en la informacion disponible.

## Enlaces
- Repositorio del modelo: https://huggingface.co/Xylolabs/Florence-2-base-CoreML
- Modelo base: https://huggingface.co/microsoft/Florence-2-base
- Repositorio de referencia de Xylolabs mencionado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de rendimiento: BENCHMARKS.md (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
- Aviso legal: NOTICE (en el repositorio del modelo)
- No se incluyen en la informacion proporcionada papers, blogs, demos ni repositorios adicionales.

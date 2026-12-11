# sorryhyun/paddleocr-vl-1.8-manga-ft

## Resumen

PaddleOCR-VL-1.8 manga crop reader es un ajuste fino del modelo PaddleOCR-VL-1.8 de PaddlePaddle, desarrollado por el usuario sorryhyun y publicado en Hugging Face. Se trata de un lector OCR especializado en texto de manga que opera a nivel de recorte (crop) y no de pagina completa: lee dialogos y efectos de sonido dispuestos en vertical u horizontal en japones (incluido furigana), coreano y chino, y devuelve un bloque multilinea con saltos de linea entre sus lineas. El modelo esta disenado para emparejarse con un detector de texto externo que le proporcione los recortes.

La innovacion principal es que lee recortes cuatro veces mas pequenos que el modelo base, manteniendo la misma tarea y etiquetas, con aproximadamente el doble de recortes procesados por segundo. Incorpora 741 tokens propios (incluidas las etiquetas de marcado de ruby, caracteres coreanos hangul, kanji y kana) alojados en las filas libres del vocabulario del modelo base, lo que reduce el numero de tokens necesarios para representar texto japones y coreano. Se distribuye fusionado en un unico directorio cargable directamente con transformers.

El modelo se publica bajo licencia Apache 2.0 y esta pensado para pipelines de digitalizacion y traduccion de manga, doujinshi y comics en idiomas del este asiatico, donde el OCR generico suele fallar por la mezcla de texto vertical, furigana y onomatopeyas estilizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (torre de vision NaViT + proyector + 18 capas de decoder ERNIE) |
| Parametros totales | no disponible (pesos en bf16 de 1,8 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en bf16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | japones (ja), coreano (ko), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `v1/`, bf16) |

## Arquitectura y entrenamiento

El modelo parte de PaddleOCR-VL-1.8 y aplica un ajuste fino sobre su tarea `OCR:`. La arquitectura combina una torre de vision NaViT con un proyector y 18 capas de decoder ERNIE completamente ajustadas. El ajuste se realizo mediante LoRA (r 64, alpha 128) sobre la torre de vision y el proyector, mientras que las 18 capas del decoder se afinaron por completo. El resultado se fusiona en un unico directorio, sin necesidad de descargar el modelo base ni cargar adaptadores PEFT por separado.

Una innovacion destacable es la ampliacion del vocabulario con 741 tokens propios alojados en las filas libres del vocabulario del modelo base (que mantiene sus 103.424 filas). Estos tokens incluyen las etiquetas de marcado `<rt>` y `</rt>`, simbolos como el corazon y el signo de enfado, y 737 caracteres que el tokenizador base representaba en tokens de bytes UTF-8 (431 hangul, 267 kanji, 34 kana y 5 otros). Esto reduce el coste de tokenizacion: por ejemplo, `ふざけるな！` pasa de 9 a 5 tokens y `괜찮겠지?` de 11 a 5. Ademas, el procesador fija un suelo de pixeles (`min_pixels`, `size.shortest_edge`) en 28.224 px, un cuarto del valor del modelo base (112.896), lo que reduce el coste de la torre de vision a 192 tokens por recorte frente a los 634 del modelo base en los recortes de test de Manga109. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Lectura OCR de texto principal en recortes de manga mediante el prompt `OCR:`, con una linea por columna impresa (de derecha a izquierda) o por fila.
- Lectura de texto secundario mediante el prompt `OCR2:`: dialogos mas pequenos, efectos de sonido y textos accesorios en orden de lectura; devuelve `""` cuando no hay ninguno.
- Manejo de furigana (ruby) en japones: escribe la lectura entre las etiquetas `<rt>` y `</rt>` justo despues del tramo de kanji al que pertenece.
- Lectura de texto dispuesto vertical u horizontalmente.
- Soporte multilingue de japones, coreano y chino.
- Procesamiento por lotes de recortes con ordenacion por area para eficiencia.
- No se mencionan en la informacion disponible capacidades de tool calling, agentes, vision general mas alla de OCR, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de manga y doujinshi: el modelo recibe recortes generados por un detector de texto y devuelve el texto de cada globo o cartela, lo que permite reconstruir el guion de una pagina completa para archivo o traduccion.
- Traduccion automatica asistida de manga japones: el marcado de furigana con etiquetas `rt` permite separar la lectura del kanji y alimentar motores de traduccion con la lectura correcta, mejorando la desambiguacion de terminos.
- Extraccion de efectos de sonido y onomatopeyas: el prompt `OCR2:` recupera los textos pequenos y SFX que un OCR convencional descarta, util para catalogacion o para el rotulado de traducciones.
- Procesamiento de comics coreanos (manhwa) y chinos (manhua): el vocabulario ampliado con 431 hangul y 267 kanji reduce el numero de tokens por caracter, lo que abarata el procesamiento por lotes de grandes volumenes.
- Pipelines de localizacion editorial: integrado con un detector de texto y un motor de traduccion, el modelo puede procesar lotes de recortes a doble velocidad que la version anterior, reduciendo el coste por pagina en flujos de produccion.
- Investigacion en OCR de texto vertical y furigana: sirve como componente de referencia para experimentos sobre lectura de texto estilizado, ya que el modelo documenta el formato de salida y el suelo de pixeles empleado.
- Construccion de datasets anotados: la salida estructurada con saltos de linea y marcado de ruby facilita la generacion de corpus alineados imagen-texto para entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que el modelo procesa aproximadamente el doble de recortes por segundo que la version anterior y que reduce el coste de la torre de vision a 192 tokens por recorte frente a los 634 del modelo base en los recortes de test de Manga109, sin cifras absolutas de precision o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan 1,8 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo; se recomienda al menos 6-8 GB de VRAM para el modelo, el procesador de imagenes y lotes de recortes.
- GPU recomendadas: cualquier GPU moderna con soporte bf16; para lotes grandes (el ejemplo de la model card usa `batch_size=64`) se aconsejan A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 de 12 GB en adelante; el limite practico lo marca el tamano del lote de imagenes.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor` (atencion SDPA); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no se proporcionan cifras absolutas; la model card afirma aproximadamente el doble de recortes por segundo que la version 1.6 y recomienda ordenar los recortes por area antes de agruparlos en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| sorryhyun/paddleocr-vl-1.8-manga-ft | no disponible (1,8 GB bf16) | no disponible | ja, ko, zh | Apache 2.0 | Lector de recortes de manga con ruby y vocabulario ampliado |
| sorryhyun/paddleocr-vl-1.6-manga-lora | no disponible | no disponible | ja, ko, zh | no disponible | Predecesor en formato LoRA; misma tarea con recortes 4x mayores |
| PaddlePaddle/PaddleOCR-VL-1.8 | no disponible | no disponible | multilingue | no disponible | Modelo base general de OCR; suelo de pixeles 112.896 y 634 tokens de torre por recorte |

## Limitaciones y advertencias

- El modelo lee recortes, no paginas completas: requiere un detector de texto externo que segmente la pagina en recortes antes de la inferencia.
- Solo cubre japones, coreano y chino; no se documenta soporte para otros idiomas.
- El marcado de ruby sigue las convenciones de la impresion, por lo que la agrupacion de etiquetas puede variar entre obras y requerir postprocesado.
- El suelo de pixeles de 28.224 px implica que la mayoria de recortes se reescalan hacia arriba, lo que puede afectar a la fidelidad en imagenes de muy baja resolucion.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- El repositorio tiene muy pocas descargas (1) y likes (2) en el momento de la consulta, por lo que su validacion en produccion es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Predecesor (LoRA 1.6): https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora
- Imagen de ejemplo de la model card: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft/resolve/main/assets/ocr_main_sub.png

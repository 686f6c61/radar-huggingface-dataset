# saikchan/surya-mon-ocr

## Resumen

Surya LoikMon OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en mon impreso (código de idioma `mnw`), desarrollado por el usuario saikchan mediante ajuste fino con LoRA sobre Surya OCR 2.5 de datalab-to. Resuelve la digitalización de texto en escritura mon, un idioma con recursos escasos que los OCR generalistas no cubren con fiabilidad, y lo hace sobre páginas completas —incluidas maquetaciones a dos y tres columnas y tablas con líneas— así como sobre recortes de una línea o un párrafo.

El modelo se apoya en la arquitectura de Surya OCR 2.5, etiquetada en el Hub como `qwen3_5`, con 689.356.864 parámetros totales y un repositorio de 5,5 GB (los pesos en formato safetensors, 1,4 GB de disco para el modelo según la model card). Acepta páginas que mezclan mon con algo de birmano e inglés, y devuelve el texto en HTML que después se limpia a texto plano.

Su relevancia actual es práctica: la versión 5 reporta entre el 98,1 % y el 99,0 % de precisión de carácter en conjuntos de prueba reales, con 699 de 704 celdas de tabla completamente correctas en su conjunto de 76 páginas. El autor publica además el código de entrenamiento y una aplicación web para convertir libros a Word, PDF o EPUB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; etiqueta del Hub `qwen3_5` con modelo de visión y modelo de lenguaje (fine-tuning LoRA sobre Surya OCR 2.5) |
| Parametros totales | 689.356.864 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors; no se mencionan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Mon (`mnw`), birmano (`my`), inglés (`en`) |
| Licencia | OpenRAIL (`openrail`), con enlace a `LICENSE` |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Surya OCR 2.5, un modelo `image-text-to-text` con codificador de visión y modelo de lenguaje. El ajuste se realizó con LoRA de rango 32 y alpha 64 aplicado tanto al modelo de lenguaje como al codificador de visión, con los adaptadores fusionados en los pesos finales. La tarea se formula como generación guiada por el prompt `OCR this block image to HTML.`, con decodificación voraz (`do_sample=False`) y hasta 4600 tokens nuevos para páginas completas; la salida incluye etiquetas HTML de párrafo y tabla que el script del autor elimina.

En cuanto a los datos, la versión 2 se entrenó con 80.000 imágenes de línea generadas por ordenador y después con 10.000 imágenes de párrafo también sintéticas mezcladas con líneas. La model card menciona `wikimedia/wikipedia` como dataset y describe 76 páginas de cuatro libros cuyas otras páginas sí se usaron en el entrenamiento, lo que explica el 99,95 % de precisión en ese conjunto. No se detalla el número total de tokens de entrenamiento ni el uso de RLHF o DPO; tampoco se describe ninguna innovación técnica propia más allá del ajuste LoRA. La model card señala que la escritura manuscrita no se ha entrenado ni probado.

## Capacidades

- OCR de páginas completas de mon impreso, con soporte para maquetaciones de dos y tres columnas.
- Reconocimiento de tablas con líneas regladas: cada fila se devuelve como una línea con celdas separadas por `|`, y el modelo emite HTML de tabla (`<table><tr><td>…`).
- OCR de recortes de una sola línea o de un párrafo.
- Páginas mixtas con mon combinado con algo de birmano e inglés.
- Salida estructurada en HTML de párrafos y tablas, fácil de limpiar a texto plano.
- Interfaz por línea de comandos (`mon_ocr.py`) con modo `--page`, salida `--json` en JSONL y selección de dispositivo (`cuda`, `mps`, `cpu`).
- Interfaz de Python mediante la clase `MonOCR` con métodos `read_page` y `read`.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; no es un modelo conversacional pese a la etiqueta `conversational` del Hub.

## Casos de uso

- Digitalización de libros en mon: el modelo lee páginas completas y devuelve el texto columna a columna con párrafos separados, por lo que puede alimentar directamente un pipeline de conversión a Word, PDF o EPUB como el que el autor incluye en su repositorio.
- Preservación de patrimonio documental: los archivos de publicaciones en mon pueden procesarse por lotes con `--json` para generar JSONL con una entrada por imagen, lo que facilita la indexación posterior en un buscador.
- Extracción de tablas de publicaciones impresas: las tablas con líneas regladas se devuelven con estructura de filas y columnas; en el conjunto de 76 páginas del autor, 699 de 704 celdas se recuperaron íntegras y en la posición correcta.
- Procesamiento de recortes para corpus de investigación lingüística: los recortes de línea o párrafo alcanzan un 98,9 % de precisión de carácter en material impreso real, adecuado para construir corpus anotados con revisión humana posterior.
- Integración en aplicaciones web de lectura: el modelo se puede cargar una sola vez con `MonOCR()` y servir peticiones de imagen a texto, como hace la aplicación de navegador del autor.
- Digitalización de documentos bilingües mon-birmano-inglés: admite páginas que mezclan las tres escrituras, útil en administración o publicaciones comunitarias de Myanmar.
- Verificación de OCR existente: la salida en HTML y JSON permite comparar fila a fila con transcripciones previas y detectar discrepancias en tablas o párrafos.

## Benchmarks y rendimiento

Precisión de carácter (100 % menos tasa de error de carácter), sin contar espacios, según la model card. Todas las imágenes son externas al entrenamiento salvo donde se indica.

| Conjunto de prueba | Versión 3 | Versión 5 (esta) |
|---|---|---|
| 4 páginas reales completas (4.936 caracteres) | 99,0 % | 99,0 % |
| 24 recortes de material impreso real (1.233 caracteres) | 98,5 % | 98,9 % |
| 10 recortes nuevos con impresión en negrita, decorativa o desgastada (266 caracteres) | 96,2 % | 98,1 % |
| 16 páginas de libro corregidas (unos 21.500 caracteres) | 98,4 % | 98,0 % |
| 76 páginas de cuatro libros con otras páginas en el entrenamiento (137.504 caracteres) | – | 99,95 % |
| Celdas de tabla completamente correctas en esas 76 páginas (704 celdas) | – | 699 |

Advertencias del autor sobre estas cifras: las dos últimas filas reflejan el rendimiento esperable en libros cuyos tipos y maquetación ya vieron durante el entrenamiento, no en material nuevo; los conjuntos son pequeños y se usaron para elegir entre versiones, por lo que pueden estar ligeramente optimistas. En seis páginas corregidas con texto exacto disponible, la versión 5 presenta un 0,16 % de errores frente al 1,17 % del propio texto corregido. Las comillas curvas y rectas, y los guiones largos y cortos, se consideran equivalentes. No hay comparación con otros modelos en la información disponible.

Rendimiento de inferencia según el autor: entre 20 y 55 segundos por página en una GPU de Apple.

## Requisitos de hardware

- Disco: aproximadamente 1,4 GB para el modelo, más las dependencias de Python (el repositorio del Hub ocupa 5,5 GB en total).
- VRAM estimada: no disponible de forma explícita; con 689 millones de parámetros se sitúa en el rango de unos pocos GB en precisión completa si se carga en GPU.
- GPU: el script usa una GPU NVIDIA, una GPU de Apple (MPS) o la CPU, según lo que detecte; se puede forzar con `--device cuda`, `mps` o `cpu`. La model card no recomienda modelos concretos de GPU (A100, H100, RTX 4090 u otros).
- La GPU es opcional; la CPU funciona pero es más lenta.
- Aceleración opcional: `flash-linear-attention` en NVIDIA mejora la velocidad sin cambiar los resultados.
- Despliegue: el autor proporciona `mon_ocr.py`, descargable con `hf download saikchan/surya-mon-ocr mon_ocr.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisito crítico de dependencias: `transformers` debe ser exactamente la versión 5.17.0; la 5.18 y posteriores cargan mal el tokenizador y producen caracteres rotos. Se requiere Python 3.10 o superior.
- Latencia: 20 a 55 segundos por página en GPU de Apple; el throughput en otras plataformas no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| saikchan/surya-mon-ocr | 689.356.864 | mon, birmano, inglés | openrail | Hugging Face, 146 descargas | Ajuste LoRA de Surya OCR 2.5 para mon |
| datalab-to/surya-ocr-2.5 (modelo base) | No disponible en la información | Multilingüe según su propia ficha, no detallado aquí | No disponible en la información | Hugging Face | OCR generalista sobre el que se hace el ajuste; no se detalla su precisión en mon |
| Versión 3 de Surya Mon OCR | No disponible | mon | openrail (según este repositorio) | Misma dirección del Hub antes del renombrado | Precisión ligeramente inferior en recortes (98,5 % frente a 98,9 %) y superior en páginas corregidas (98,4 % frente a 98,0 %) |

No se dispone de datos de otros modelos de OCR específicos para mon en la información proporcionada.

## Limitaciones y advertencias

- No se ha entrenado ni probado con escritura manuscrita: solo mon impreso.
- Escaneos antiguos con transparencia del reverso del papel pueden devolver resultados inservibles.
- Repetición en bucle ocasional: 1 de cada 28 escaneos antiguos en las pruebas del autor; la solución indicada es recortar la imagen en partes más pequeñas.
- Confusión entre letras de aspecto similar, como `ဝ်` y `ၚ်`, o `ွ` y `္ပ`, y entre la `င` birmana y la `ၚ` mon; el modelo escribe `င` como `ၚ` porque la mayoría de fuentes las dibujan igual.
- Letras y dígitos de aspecto parecido (`ဝ` frente a `၀`) se desambiguan por el contexto vecino y pueden fallar.
- Una grafía poco frecuente puede sustituirse por otra más común de aspecto similar.
- Las tablas sin líneas se devuelven como texto; las celdas combinadas aparecen como celdas vacías.
- Las filas de puntos antes del número de página y los puntos dentro de números como 1.5.7 se tratan de forma imperfecta.
- Los saltos de línea dentro de un párrafo no se conservan en su mayoría.
- Las métricas de los conjuntos de 76 páginas y de las páginas corregidas están sesgadas por el entrenamiento o por la corrección: no son representativas de material nuevo.
- Riesgo de alucinación en imágenes degradadas: los escaneos con mala calidad devuelven texto incorrecto o ilegible, por lo que el autor recomienda revisión humana de cualquier texto importante.
- Para resultados correctos hay que fijar el prompt exacto (`OCR this block image to HTML.`), redimensionar las imágenes como hace `fitted_size`, ampliar las páginas pequeñas a unos 2 millones de píxeles y usar decodificación voraz; desviarse de estos ajustes degrada la salida.
- La licencia OpenRAIL impone restricciones de uso (incluido el uso comercial) según sus términos de uso responsable; hay que consultar el archivo `LICENSE` del repositorio antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saikchan/surya-mon-ocr
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2.5
- Código de entrenamiento y aplicación web: https://github.com/NaiSaikChan/mon-ocr
- Dataset citado en la model card: wikimedia/wikipedia (conjunto del Hub, sin enlace directo en la información proporcionada)

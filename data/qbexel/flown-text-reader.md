# qbexel/flown-text-reader

## Resumen

`qbexel/flown-text-reader` no es un modelo de lenguaje, sino un espejo de distribucion (mirror) de cinco ficheros de los modelos OCR de PaddlePaddle, concretamente de la familia PP-OCRv6. El repositorio lo mantiene el usuario Qbexel para garantizar que la funcion *Find private info* de su aplicacion Flown pueda descargar siempre los pesos, ya que cada fichero es una copia byte a byte de lo publicado por PaddlePaddle, sin modificaciones.

El contenido incluye un modelo de deteccion de texto (`PP-OCRv6_tiny_det_onnx`) y dos modelos de reconocimiento (`PP-OCRv6_tiny_rec_onnx` y `PP-OCRv6_small_rec_onnx`), todos en formato ONNX listos para inferencia. El detector tiny ocupa 1,78 MB y el reconocedor small 21,16 MB, lo que situa el conjunto en el rango de los pocos megabytes, apto para ejecucion en CPU y en dispositivos con recursos limitados.

Su relevancia es practica: ofrece una via estable y verificable (con SHA-256 documentado por fichero) para integrar OCR en pipelines de extraccion de texto sin depender de la disponibilidad del repositorio original. No aporta innovacion algorítmica propia; el merito tecnico corresponde a PaddleOCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de deteccion y reconocimiento de texto de PaddleOCR (PP-OCRv6), exportadas a ONNX |
| Parametros totales | no disponible (expresado en tamano de fichero: 1,78 MB det tiny; 4,46 MB rec tiny; 21,16 MB rec small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo OCR, no generativo) |
| Tipos de cuantizacion | no disponible (los ficheros ONNX se distribuyen sin cuantizar de forma explicita) |
| Idiomas soportados | no disponible en la model card (PP-OCRv6 de PaddlePaddle es multilingue, pero el repositorio no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`inference.onnx`) mas ficheros de configuracion `inference.yml` |

## Arquitectura y entrenamiento

El repositorio agrupa tres componentes de la familia PP-OCRv6 de PaddlePaddle: un detector de cajas de texto (tiny) y dos reconocedores (tiny y small). La deteccion localiza regiones de texto en la imagen y el reconocimiento transcribe el contenido de cada region. Los ficheros `inference.yml` acompanan a cada reconocedor con la configuracion de preprocesado y el diccionario de caracteres necesario para la decodificacion.

No se documenta en este repositorio ningun detalle sobre el entrenamiento (numero de tokens, composicion del dataset, tecnicas de destilacion o cuantizacion). Toda esa informacion corresponde a las publicaciones originales de PaddleOCR, que el autor referencia mediante `NOTICE` con repositorios y commits exactos. La unica garantia tecnica anadida por este repositorio es la integridad: se listan tamano y SHA-256 de cada fichero para verificacion.

## Capacidades

- Deteccion de regiones de texto en imagenes (modelo `det` tiny).
- Reconocimiento optico de caracteres sobre recortes de texto (modelos `rec` tiny y small).
- Ejecucion en formato ONNX, compatible con runtimes como ONNX Runtime sin dependencia de PaddlePaddle en inferencia.
- Dos niveles de calidad/velocidad en reconocimiento: tiny (4,46 MB) para maxima ligereza y small (21,16 MB) para mayor precision.
- Verificacion de integridad por SHA-256 antes del uso.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un componente OCR.

## Casos de uso

- Extraccion de texto de documentos escaneados: se encadena el detector tiny para localizar lineas y el reconocedor small para transcribirlas, obteniendo texto plano de facturas, contratos o formularios.
- Digitalizacion de capturas de pantalla en aplicaciones de escritorio: el tamano reducido (menos de 30 MB en total) permite empaquetar los modelos dentro de la propia aplicacion Flown y ejecutarlos en local sin red.
- Deteccion de informacion sensible: la funcion *Find private info* de Flown usa el OCR para localizar numeros de tarjeta, DNIs o correos en imagenes y despues aplicar reglas o modelos de clasificacion.
- Procesamiento por lotes en servidores sin GPU: los modelos ONNX se ejecutan en CPU con ONNX Runtime, adecuados para pipelines de digitalizacion masiva donde el coste por imagen importa.
- Preprocesado para pipelines RAG sobre documentos fisicos: el OCR convierte PDFs escaneados en texto indexable antes de pasarlo a un modelo de embeddings.
- Verificacion reproducible en entornos regulados: al fijar commits y hashes, un equipo de auditoria puede reconstruir exactamente el mismo binario que usa la aplicacion, algo relevante en entornos con requisitos de trazabilidad.
- Aplicaciones moviles o embebidas: el modelo de deteccion de 1,78 MB cabe en dispositivos con memoria muy limitada, permitiendo OCR en el borde sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; los tres modelos suman menos de 30 MB en disco y operan en CPU.
- GPU recomendadas: no necesarias. Cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 en adelante) aceleraria el procesamiento por lotes, pero no es un requisito.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo e incluso en CPU de gama baja.
- Despliegue: ONNX Runtime (CPU o GPU), con integracion directa en aplicaciones de escritorio, moviles o servidores. No aplica vLLM, llama.cpp ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `qbexel/flown-text-reader` (PP-OCRv6 tiny/small ONNX) | Deteccion + reconocimiento OCR | 1,78 MB + 4,46 MB + 21,16 MB | Apache 2.0 | Hugging Face (mirror) |
| `PaddlePaddle/PP-OCRv6_tiny_det_onnx` | Deteccion OCR | 1,78 MB | Apache 2.0 | Hugging Face (original) |
| `PaddlePaddle/PP-OCRv6_small_rec_onnx` | Reconocimiento OCR | 21,16 MB | Apache 2.0 | Hugging Face (original) |
| Tesseract (referencia de OCR clasico) | OCR completo | orden de decenas de MB | Apache 2.0 | Repositorios del proyecto |

La comparativa se limita a los originales de PaddlePaddle, de los que este repositorio es copia literal; no se dispone de datos de rendimiento para comparar con alternativas como Tesseract o EasyOCR.

## Limitaciones y advertencias

- No es un modelo propio: cualquier error o limitacion de PP-OCRv6 se hereda sin posibilidad de correccion por parte de Qbexel.
- La model card no declara idiomas soportados; no debe asumirse cobertura multilingue sin verificar los diccionarios de los ficheros `inference.yml`.
- No hay datos publicados de precision (CER/WER) ni de velocidad en este repositorio.
- El reconocimiento depende de la calidad de la imagen y del preprocesado; textos manuscritos o documentos muy degradados pueden producir errores de transcripcion.
- Riesgo de alucinacion bajo en el sentido generativo, pero el reconocedor puede producir caracteres incorrectos en regiones ambiguas.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar el `NOTICE` y la atribucion a PaddlePaddle.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; su mantenimiento depende de un unico autor, lo que supone un riesgo de disponibilidad a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qbexel/flown-text-reader
- Modelo original de deteccion: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det_onnx
- Modelo original de reconocimiento tiny: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec_onnx
- Modelo original de reconocimiento small: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Proyecto PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR

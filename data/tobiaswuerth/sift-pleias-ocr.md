# tobiaswuerth/sift-pleias-ocr

## Resumen

sift-pleias-ocr es un paquete de pesos derivado de PleIAs/Pleias-OCR, publicado por el usuario tobiaswuerth el 30 de diciembre de 2026, que convierte el modelo original de reconocimiento óptico de caracteres (OCR) en una colección de grafos ONNX ejecutables con ONNX Runtime. El paquete está pensado para integrarse como lector de líneas dentro de sift, un motor de búsqueda local desarrollado por el mismo autor: un detector que localiza las líneas de texto de una página y un reconocedor que transcribe cada línea.

El mecanismo de distribución es peculiar: sift descarga el repositorio por el nombre del modelo, verifica la integridad de cada fichero con el checksum de la release y ejecuta los grafos con ONNX Runtime. El identificador de la versión del paquete es el hash de su contenido (`4c702c3e719f60e2308c6ac35e5cb47bf16b88e0caef97d60b2a62adb9a064ff`), lo que permite verificar que los pesos servidos coinciden exactamente con los empaquetados.

El modelo no ha sido reentrenado: los pesos provienen del repositorio base `PleIAs/Pleias-OCR`, en la revisión `62cdc1b3e666d80e03c27183315808670ab22a9c`. El empaquetador extrajo dos grafos ONNX (detector y reconocedor base) y la lista de letras del reconocedor, y añadió a este último los pasos de selección de la letra y su medida de confianza. El paquete se distribuye bajo licencia MIT, pero sus especificaciones formales (arquitectura, parámetros, contexto) no están documentadas en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX de detector y reconocedor derivado de PleIAs/Pleias-OCR) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de OCR línea a línea, sin contexto textual documentado) |
| Tipos de cuantización | ONNX (el modelo base está marcado como `base_model:quantized:PleIAs/Pleias-OCR`; cuantización exacta no disponible) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX Runtime (detector.onnx, recogniser.onnx, letters.json, package.json, reference.json) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de PleIAs/Pleias-OCR más allá de su pipeline de OCR. El paquete de sift reorganiza el modelo en dos etapas: un detector que marca la posición de las líneas de texto en una página y un reconocedor que lee cada línea, operando sobre un recorte horizontal de altura fija (el alto del recorte está definido en `package.json`). El recogniser añade, sobre el modelo base, los pasos de selección de cada letra y el cálculo de la confianza, y trabaja con el vocabulario de letras concreto listado en `letters.json`.

Los pesos no se han reentrenado: el packer tomó los grafos ONNX publicados del modelo base y los integra. Se excluyen otras partes de Pleias-OCR, entre ellas el módulo para partituras musicales, que tiene licencia y aviso propios. El repositorio incluye `reference.json`, con el texto de una línea de prueba contra el que se verifica cada carga del modelo. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO).

## Capacidades

- Detección de líneas de texto en una página (documento escaneado, página de libro o imagen de texto).
- Reconocimiento de texto línea a línea con salida de confianza por letra.
- Extracción de texto de imágenes como pipeline `image-to-text`.
- Ejecución local mediante ONNX Runtime, sin dependencia de servicios externos.
- Verificación de integridad en tiempo de carga mediante checksum y línea de referencia.
- Integración como componente de búsqueda y elaboración de índice en sift.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión general más allá del OCR.

## Casos de uso

- Indexación de PDFs y escaneos en un buscador local: el paquete se integra en sift para detectar líneas y transcribirlas antes de construir el índice, sin salida a la red.
- Digitalización de archivo documental: el detector segmenta cada página en líneas y el reconocedor las transcribe, con confianza por letra para revisar las zonas dudosas.
- Extracción de texto de libros digitalizados a bajo coste: al ejecutarse por ONNX Runtime sobre CPU, sirve para lotes grandes en máquinas sin GPU dedicada.
- Preprocesado de corpus para entrenamiento o análisis: genera transcripciones limpias de imágenes que alimentan pipelines posteriores de procesamiento de lenguaje natural.
- OCR embebido en aplicaciones de escritorio: el formato ONNX y el tamaño reducido del paquete permiten incluirlo en un instalador local sin servicio externo.
- Verificación de calidad mediante `reference.json`: en CI o en el arranque de la aplicación, se comprueba que los grafos dan la salida esperada antes de procesar documentos reales.
- Integración en pipelines de extracción documental con revisión humana: la confianza por letra permite enrutar líneas con puntuación baja a revisores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB según Hugging Face (peso de los grafos no desglosado).
- GPU recomendadas: no disponible; ONNX Runtime permite ejecución en CPU y, en su caso, en GPU compatible.
- Ejecución en GPU de consumo: no documentada; al ser un pipeline de OCR de tamaño modesto y en ONNX, es plausible en CPU sin GPU dedicada, pero no consta ninguna medición.
- Despliegue: ONNX Runtime como único backend documentado; la integración se hace a través de sift, no de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sift-pleias-ocr | no disponible | no disponible | MIT | Hugging Face, paquete ONNX |
| PleIAs/Pleias-OCR (base) | no disponible | no disponible | MIT | Hugging Face |
| Otros modelos OCR de similar categoría | no disponible | no disponible | no disponible | no disponible |

La información disponible no permite comparar el rendimiento de este paquete con el modelo base ni con alternativas de OCR de la misma categoría, ya que no se han publicado métricas. La principal diferencia documentada es operativa: el paquete de sift está reducido a los grafos de detector y reconocedor y se verifican por checksum al cargar, mientras el modelo base contiene además el módulo de partituras.

## Limitaciones y advertencias

- No se han documentado los idiomas soportados: la lista de letras está en `letters.json`, pero no se especifica qué alfabetos o idiomas cubre.
- El paquete no es el modelo completo: se han omitido componentes de PleIAs/Pleias-OCR, en particular el relacionado con partituras musicales, que tiene licencia y aviso propios.
- El repositorio base no contiene fichero de licencia para el modelo; el `LICENSE` de este paquete es el texto MIT con el editor del paquete como titular, y `NOTICE` indica la revisión y lo tomado. Conviene revisar la licencia y el aviso del modelo base antes de uso comercial.
- Este repositorio no está afiliado ni avalado por el editor de PleIAs/Pleias-OCR.
- El modelo está diseñado para OCR línea a línea; no se documentan capacidades de comprensión de documento, layout complejo ni razonamiento sobre el texto.
- No se conoce el tamaño de los pesos; el uso en producción debe medirse antes de asignar presupuesto de memoria.
- Riesgo de alucinación en la transcripción de zonas con ruido o texto poco legible: el modelo no procede de entrenamiento generativo documentado, pero no hay resultados de evaluación que lo confirmen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tobiaswuerth/sift-pleias-ocr
- Modelo base: https://huggingface.co/PleIAs/Pleias-OCR
- Repositorio sift: https://github.com/tobiaswuerth/sift

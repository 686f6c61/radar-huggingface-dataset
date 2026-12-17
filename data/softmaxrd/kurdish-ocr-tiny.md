# SoftMaxRD/Kurdish-OCR-Tiny

## Resumen

SoftMax Kurdish OCR Tiny es un modelo OCR especializado en kurdo sorani (escritura arabe) desarrollado por SoftMax, derivado de Indra OCR y Surya OCR de Datalab. Resuelve el reconocimiento de texto en documentos kurdos, un idioma con escasa cobertura en herramientas OCR convencionales, y lo hace con un modelo pequeno (pesos ONNX de 35 MB) que puede ejecutarse en CPU y en dispositivos moviles.

El modelo se distribuye como un lector de lineas (`weights/rec_rtl.onnx`) que procesa imagenes y PDF, devolviendo texto en orden de lectura. El repositorio completo ocupa aproximadamente 0.1 GB. Soporta kurdo sorani (ckb), arabe (ar) e ingles (en) segun los metadatos de la model card.

Su relevancia actual radica en la combinacion de tamano reducido, ejecucion sin GPU y precision declarada alta en documentos reales (99.4% de precision media a nivel de caracter y 97.3% a nivel de palabra en las tres muestras publicadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo OCR de reconocimiento de lineas, basado en Surya/Indra OCR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX, 35 MB para `rec_rtl.onnx`) |
| Idiomas soportados | kurdo sorani (ckb), arabe (ar), ingles (en) |
| Licencia | Datalab OpenRAIL-M (`license: other`, `license_name: datalab-openrail-m`) |
| Formato de pesos | ONNX (`weights/rec_rtl.onnx`) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna, el numero de parametros ni el proceso de entrenamiento en la informacion disponible. La model card indica que el modelo esta basado en Indra OCR y Surya OCR de Datalab, y que el lector de lineas para kurdo y los cambios del pipeline son obra de SoftMax. El modelo se ejecuta mediante ONNX Runtime, lo que sugiere una arquitectura de red neuronal exportada a ONNX, pero no se especifica si es un transformer, una CNN o un hibrido.

No hay informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla del pipeline de lectura de lineas y el soporte de escritura de derecha a izquierda (RTL).

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre documentos en kurdo sorani con escritura arabe.
- Lectura de lineas de texto en orden de lectura correcto para escritura RTL.
- Procesamiento de imagenes y PDF (el script `run_ocr.py` acepta PDF como entrada y genera una carpeta de salida).
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Tamano reducido apto para dispositivos moviles (pesos de 35 MB).
- Soporte declarado de arabe e ingles ademas de kurdo sorani.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Digitalizacion de libros de texto escolares en kurdo: el modelo procesa paginas impresas modernas a 300 dpi con precision declarada del 100% en caracteres y palabras, lo que lo hace adecuado para convertir material educativo en texto editable.
- Archivado de documentos historicos mecanografiados: en escaneos antiguos de baja calidad (tipo 1992) mantiene un 98.2% de precision en caracteres y 91.8% en palabras, util para digitalizar hemerotecas y archivos administrativos kurdos.
- Procesamiento de imagenes comprimidas o de baja resolucion: con imagenes de 90 dpi y compresion JPEG fuerte mantiene el 100% de precision declarada, lo que permite extraer texto de capturas y fotos de documentos.
- Integracion en aplicaciones moviles: al ejecutarse en CPU con ONNX Runtime y pesar 35 MB, puede incrustarse en apps de escaneo de documentos para usuarios de kurdo sorani.
- Extraccion de texto de PDF en pipelines de datos: el script incluido lee PDF directamente y produce texto en orden de lectura, facilitando la ingestion de documentos en bases de datos o motores de busqueda.
- Traduccion o analisis posterior de documentos kurdos: al generar texto limpio y ordenado, sirve como paso previo a modelos de traduccion o de procesamiento de lenguaje natural para kurdo.
- Digitalizacion de actas y documentos parlamentarios: la muestra de calidad media corresponde a un texto parlamentario mecanografiado, escenario realista para digitalizar archivos institucionales.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de precision sobre tres muestras reales de documentos:

| Calidad | Imagen | Precision en caracteres | Precision en palabras |
|---|---|---|---|
| Alta | pagina de libro escolar impreso moderno, 300 dpi | 100.0% | 100.0% |
| Media | escaneo mecanografiado antiguo de 1992 | 98.2% | 91.8% |
| Baja | imagen pequena de 90 dpi con compresion JPEG fuerte | 100.0% | 100.0% |
| Media | | 99.4% | 97.3% |

Las puntuaciones ignoran las diferencias entre ڕ/ر y ڵ/ل porque la impresion antigua no las marca de forma consistente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo esta disenado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; no se documenta uso de GPU.
- Cabe en cualquier equipo consumer: los pesos del lector de lineas ocupan 35 MB y el repositorio completo 0.1 GB.
- Opciones de despliegue: ONNX Runtime con Python (`pip install onnxruntime numpy opencv-python pypdfium2 pymupdf`) y el script `run_ocr.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card solo indica que es "pequeno y rapido" y apto para telefonos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoftMax Kurdish OCR Tiny | no disponible (pesos ONNX de 35 MB) | no disponible | 99.4% caracteres / 97.3% palabras en 3 muestras propias | Datalab OpenRAIL-M | Hugging Face |
| Indra OCR (Datalab) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Surya OCR (Datalab) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | GitHub |

La comparativa se limita a los modelos citados como base en la model card; no se dispone de datos de rendimiento ni de especificaciones de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de precision publicadas provienen de solo tres muestras propias, no de un conjunto de evaluacion independiente; deben interpretarse con cautela.
- Las puntuaciones ignoran diferencias entre ڕ/ر y ڵ/ل, por lo que la precision real en esos caracteres puede ser menor.
- No hay informacion sobre sesgos conocidos ni sobre el comportamiento del modelo fuera del dominio de documentos kurdos.
- Riesgo de alucinacion en OCR: no se documenta, pero al ser un modelo de reconocimiento de texto, los errores tipicos son sustituciones de caracteres, no invencion de contenido.
- La licencia Datalab OpenRAIL-M incluye restricciones de uso; es necesario revisar el archivo `LICENSE` antes de un uso comercial.
- El modelo no esta respaldado por Datalab, segun indica la propia model card.
- No se documentan limitaciones de longitud de contexto ni de idioma mas alla de los idiomas soportados declarados.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SoftMaxRD/Kurdish-OCR-Tiny
- Indra OCR (modelo base): https://huggingface.co/datalab-to/indra-ocr
- Surya OCR (repositorio base): https://github.com/datalab-to/surya

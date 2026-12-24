# zhou0708/PaddleOCR-VL-1.8

## Resumen

PaddleOCR-VL-1.8 es un modelo multimodal de extraccion de documentos (image-to-text / OCR) de la familia PaddleOCR-VL, publicado por el usuario zhou0708 en Hugging Face y basado en la arquitectura ERNIE4.5 segun las etiquetas del repositorio. Su proposito es convertir imagenes de documentos en texto estructurado: layout, tablas, formulas, graficos, sellos y localizacion de texto (spotting).

El checkpoint ocupa 1,9 GB en el Hub y los metadatos declaran 958.588.736 parametros, lo que situa al modelo en el rango de aproximadamente mil millones de parametros, un tamano que permite inferencia en GPU de consumo. Se distribuye con pesos en safetensors y requiere codigo propio (custom_code) para cargarse desde la libreria PaddleOCR.

Es relevante porque combina cobertura multilingue (en, zh y otros idiomas), soporte de conversacion image-text-to-text y licencia Apache 2.0, lo que facilita su uso comercial en pipelines de digitalizacion documental. La model card esta en estado de borrador, con comentarios TODO sobre la licencia y el modelo base, y no incluye datos de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERNIE4.5 (transformer multimodal para image-to-text); detalles de la backbone no disponibles |
| Parametros totales | 958.588.736 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no detalla variantes GGUF ni INT8) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 (identificador apache-2.0; la propia model card marca la cadena de licencia como pendiente de confirmar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card etiqueta el modelo con ERNIE4.5, PaddleOCR y PaddlePaddle, y lo clasifica como image-text-to-text con tareas de ocr, document-parse, layout, table, formula, chart, seal y spotting. No se describe en el material disponible la composicion del conjunto de entrenamiento, el numero de tokens, ni si se aplico RLHF o DPO.

Un comentario TODO del autor indica que el modelo base de PaddleOCR-VL-1.8 es PaddleOCR-VL-1.6, del que partiria el entrenamiento de la version 1.8. El repositorio requiere `custom_code`, lo que implica que la carga no se realiza con una clase estandar de Transformers y que debe usarse la libreria PaddleOCR. La referencia `arxiv:2612.04209` aparece en las etiquetas del Hub, pero el contenido del articulo no esta disponible en la informacion proporcionada.

## Capacidades

- Extraccion de texto de imagenes de documentos (OCR) en ingles, chino y otros idiomas multilingues.
- Analisis de layout: deteccion y ordenacion de regiones, bloques y elementos de pagina.
- Reconocimiento de tablas y extraccion de estructura tabular.
- Reconocimiento de formulas matematicas y de graficos.
- Deteccion de sellos y spotting (localizacion de texto con su posicion).
- Dialogo image-text-to-text conversacional, segun las etiquetas del repositorio.
- Integracion con PaddlePaddle y la libreria PaddleOCR.
- No disponible: soporte explicito de tool calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Digitalizacion masiva de archivos: procesar imagenes de facturas, contratos y formularios para obtener texto y layout estructurado, aprovechando el analisis de layout y el reconocimiento de tablas.
- Extraccion de tablas financieras: convertir imagenes de estados contables en filas y columnas parseables para carga en bases de datos o hojas de calculo.
- Conversion de articulos cientificos a texto con formulas: el soporte de formulas y graficos permite reconstruir contenido tecnico a partir de paginas escaneadas.
- Gestion documental con sellos y firmas: la capacidad de deteccion de sellos es util en verificacion de contratos, certificados y documentos administrativos.
- Procesamiento multilingue de documentos: con soporte de en y zh y otros idiomas, es adecuado para organizaciones que tramitan documentacion mixta en español, ingles y chino.
- Asistente conversacional sobre documentos escaneados: el pipeline image-text-to-text permite preguntas multi-turno sobre el contenido de una imagen de documento.
- Automatizacion de archivo legal y notarial: extraccion de estructura de escrituras con spotting para localizar y validar campos clave.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 958,6 millones de parametros, en FP16 los pesos ocupan aproximadamente 1,9 GB; en cuantizaciones de 8 bits aproximadamente 1 GB y en 4 bits alrededor de 0,5 GB, sin contar el coste de las activaciones y del procesamiento de imagen.
- GPU recomendadas: el tamano del modelo es compatible con GPUs de consumo; se espera un rendimiento holgado en tarjetas con 8 GB o mas de VRAM. No hay datos de rendimiento en A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en modelos con 6-8 GB de VRAM o superiores, aunque no se dispone de mediciones confirmadas.
- Opciones de despliegue: la libreria nativa es PaddleOCR con PaddlePaddle y custom_code; no se dispone de variantes GGUF para llama.cpp ni de soporte documentado en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8 | 958.588.736 | no disponible | no disponible | Apache 2.0 | Hub (zhou0708) y repos oficiales PaddlePaddle referenciados |
| PaddleOCR-VL-1.6 | no disponible en la informacion | no disponible | no disponible | Apache 2.0 segun la model card citada | Hub y ModelScope (PaddlePaddle) |
| Alternativas OCR-VLM de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la propia familia PaddleOCR-VL, ya que la informacion proporcionada no incluye datos de modelos de OCR-vision similares.

## Limitaciones y advertencias

- La model card es un borrador con comentarios TODO sobre la cadena de licencia y el modelo base, por lo que conviene verificar la licencia y la trazabilidad antes de uso comercial.
- No se han publicado benchmarks ni comparativas de calidad, lo que impide evaluar el rendimiento frente a otras soluciones de OCR.
- No se especifica la longitud de contexto, por lo que el manejo de documentos muy largos o conversaciones extensas no esta cuantificado.
- Como modelo de vision-lenguaje, existe riesgo de alucinacion en texto de baja resolucion, sellos o formulas complejas.
- El modelo requiere codigo propio y la libreria PaddleOCR, lo que anade dependencias de despliegue frente a modelos compatibles con Transformers estandar.
- El repositorio tiene 0 descargas y 0 likes, y esta publicado por un usuario individual; no hay evidencia de adopcion ni mantenimiento.
- La cobertura multilingue se anuncia generica ("multilingual") sin lista cerrada de idiomas, por lo que el soporte concreto en español no esta confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/zhou0708/PaddleOCR-VL-1.8
- Repositorio oficial de la familia (referenciado en la model card): https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- ModelScope (referenciado): https://modelscope.cn/models/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Reference arXiv citada en las etiquetas: arxiv:2612.04209

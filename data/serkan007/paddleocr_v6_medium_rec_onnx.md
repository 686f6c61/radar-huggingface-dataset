# Serkan007/PaddleOCR_v6_medium_rec_onnx

## Resumen

PaddleOCR v6 medium rec ONNX es la version exportada a ONNX del modelo de reconocimiento de texto (text recognition) perteneciente a la familia PP-OCRv6 de PaddleOCR, publicada por el usuario Serkan007 a partir de los pesos oficiales de PaddlePaddle. Resuelve el problema de transcribir texto contenido en imagenes de linea (recortes de deteccion) a cadenas de caracteres, y forma parte de la rama de reconocimiento del pipeline OCR completo: deteccion de cajas, recorte y reconocimiento.

El modelo se presenta como la variante "medium" de la familia PP-OCRv6, que segun la model card abarca desde 1,5 M hasta 34,5 M de parametros y que, segun el autor, supera a modelos de vision-lenguaje de escala de miles de millones de parametros en tareas OCR. La publicacion en formato ONNX busca facilitar el despliegue en entornos sin PaddlePaddle, usando ONNX Runtime en CPU, GPU o aceleradores.

Es relevante ahora porque ofrece una alternativa ligera y con licencia Apache 2.0 para reconocimiento de texto en ingles y chino, con un tamano de repositorio de 0,1 GB, lo que permite integrarlo en aplicaciones de digitalizacion documental, pipelines de extraccion de datos y sistemas embebidos donde un VLM grande resulta inviable por coste o latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto de PaddleOCR (PP-OCRv6, variante medium); arquitectura interna exacta no disponible |
| Parametros totales | no disponible (la model card cita un rango de la familia de 1,5 M a 34,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de linea, no generativo) |
| Tipos de cuantizacion | no disponible (exportacion ONNX; se desconoce si incluye variantes cuantizadas) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de su pertenencia a la familia PP-OCRv6 de PaddleOCR, orientada al reconocimiento de texto en imagenes. Se trata de un modelo de vision especializado en image-to-text para lineas de texto, no de un transformer generativo de proposito general, por lo que no dispone de ventana de contexto ni de mecanismos de atencion de largo alcance en el sentido habitual de los LLM.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, attention linear, etc.). La model card unicamente enmarca el modelo en la familia PP-OCRv6 y destaca la comparacion con modelos VLM de gran escala en tareas OCR.

## Capacidades

- Reconocimiento de texto (OCR) sobre imagenes de linea en ingles y chino.
- Conversion de imagen a texto (pipeline image-to-text) orientada a transcripcion de recortes de texto.
- Integracion en pipelines OCR completos junto a modulos de deteccion de texto de PaddleOCR.
- Ejecucion mediante ONNX Runtime, lo que permite despliegue fuera del ecosistema PaddlePaddle.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision general, audio ni modo de razonamiento (thinking).

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo reconoce lineas de texto en ingles y chino procedentes de recortes generados por un detector previo, permitiendo reconstruir el contenido textual de facturas, formularios y contratos.
- Extraccion de datos en pipelines ETL: al exportarse a ONNX, puede ejecutarse con ONNX Runtime dentro de servicios de procesamiento por lotes que convierten imagenes en texto estructurado antes de cargarlo en una base de datos.
- Lectura de matriculas, etiquetas y codigos en entornos industriales: su tamano reducido (repositorio de 0,1 GB) permite desplegarlo en dispositivos con recursos limitados para reconocer texto en imagenes de camara.
- Procesamiento de documentacion multilingue ingles-chino: adecuado para entornos con contenido bilingue, como comercio internacional o documentacion tecnica de proveedores asiaticos.
- Digitalizacion de archivos historicos o administrativos en chino: el soporte nativo de zh facilita la transcripcion de documentos que otros modelos centrados en ingles no cubren.
- Preprocesamiento para sistemas RAG sobre documentos escaneados: el texto reconocido puede alimentar un indice de busqueda o un sistema de recuperacion aumentada, usando el modelo como etapa de OCR ligera.
- Integracion en aplicaciones moviles o de escritorio: la exportacion ONNX y el bajo peso permiten incluir el reconocimiento de texto en clientes sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el rango de parametros de la familia (1,5 M a 34,5 M) el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requieren A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), integracion en pipelines de PaddleOCR; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI, que no estan orientados a modelos de reconocimiento de texto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PaddleOCR v6 medium rec ONNX (este modelo) | no disponible (familia 1,5 M-34,5 M) | no aplica | en, zh | Apache 2.0 | ONNX |
| PP-OCRv6 medium rec (oficial PaddlePaddle) | no disponible (misma familia) | no aplica | en, zh | Apache 2.0 | Paddle |
| Tesseract OCR | no disponible | no aplica | multiple | Apache 2.0 | varios |
| EasyOCR | no disponible | no aplica | multiple | Apache 2.0 | PyTorch |

La comparacion cuantitativa de rendimiento entre estas alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en reconocimiento de lineas de texto; no es un modelo generativo ni un chatbot, por lo que no debe emplearse para tareas fuera del OCR.
- Solo soporta oficialmente ingles y chino; el rendimiento en otros idiomas no esta garantizado.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos de PaddleOCR podria heredar sesgos de sus datasets de origen, no detallados.
- Riesgo de alucinacion: en modelos OCR se traduce en errores de transcripcion o caracteres inventados en imagenes de baja calidad; no se han publicado tasas de error.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos de los pesos originales de PaddlePaddle y citar la procedencia.
- El repositorio es una publicacion de un tercero (Serkan007) a partir de pesos oficiales; la trazabilidad y el mantenimiento no estan garantizados.
- No se dispone de informacion sobre cuantizaciones, latencia ni requisitos exactos de memoria, lo que dificulta planificar el despliegue en produccion sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Serkan007/PaddleOCR_v6_medium_rec_onnx
- Modelo oficial de referencia: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_onnx
- Modelo oficial Paddle: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- Repositorio PaddleOCR en GitHub: https://github.com/PaddlePaddle/PaddleOCR
- Perfil de X de PaddlePaddle: https://x.com/PaddlePaddle

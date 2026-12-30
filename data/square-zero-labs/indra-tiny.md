# square-zero-labs/indra-tiny

## Resumen

`square-zero-labs/indra-tiny` es un repositorio de Hugging Face que redistribuye un unico artefacto ONNX denominado `det.onnx`, descrito por el autor como "Indra Tiny line detector". Segun la model card, el archivo es una copia sin modificar (`det.onnx`) procedente del repositorio `datalab-to/indra-tiny`, publicado en el commit `3ad0f39b22b21028792139f257a80986b51ea51b`. No se trata, por tanto, de un modelo de lenguaje generativo, sino de un detector de lineas empaquetado en formato ONNX para inferencia.

El modelo se distribuye bajo licencia Apache 2.0 y el repositorio figura con un tamano de 0,0 GB, lo que indica que el peso binario no aparece reflejado en los metadatos disponibles o que el artefacto es de muy pequeno tamano. El repositorio no registra descargas ni likes, y no declara pipeline, idiomas ni arquitectura en la informacion proporcionada.

Su relevancia actual es limitada pero concreta: ofrece un artefacto ONNX listo para ejecutarse con ONNX Runtime en tareas de deteccion de lineas (por ejemplo, segmentacion de lineas de texto o trazos en imagenes), sin necesidad de cargar frameworks de entrenamiento. Al ser una redistribucion de un modelo de Datalab, su interes practico depende del modelo original y de la licencia del proyecto de origen, por lo que conviene verificar ambos antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion de lineas exportada a ONNX (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE en la informacion disponible) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`det.onnx`) |

## Arquitectura y entrenamiento

La informacion disponible solo identifica el artefacto como `det.onnx`, un archivo ONNX correspondiente a un detector de lineas. La model card no detalla la arquitectura interna (tipo de backbone, capas, entradas y salidas exactas), el numero de parametros ni si el modelo incluye cabeceras de segmentacion o deteccion basadas en CNN o Transformer.

Tampoco se documentan el proceso de entrenamiento, los datos utilizados, el numero de tokens o imagenes, ni tecnicas de ajuste como RLHF o DPO, que no aplican a un modelo de este tipo. La unica referencia tecnica es que el archivo procede sin modificaciones del repositorio `datalab-to/indra-tiny`, en un commit concreto, y que la redistribucion mantiene la licencia Apache 2.0 del origen.

## Capacidades

- Deteccion de lineas en imagenes mediante inferencia ONNX, segun la descripcion del autor ("Indra Tiny line detector").
- Ejecucion con ONNX Runtime en CPU o GPU, sin dependencias de frameworks de entrenamiento.
- Integracion en pipelines de procesamiento de imagen y documento.
- No se documentan capacidades de generacion de texto, razonamiento, codigo o matematicas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues ni modos especiales (thinking, vision generativa o audio).
- Cualquier otra capacidad depende del modelo original de Datalab y no esta disponible en la ficha.

## Casos de uso

- Extraccion de lineas de texto en documentos escaneados: el modelo se carga con ONNX Runtime y se aplica sobre imagenes de pagina para localizar lineas, como paso previo a un OCR o a un analisis de maquetacion. Es adecuado porque el artefacto ONNX es ligero y portable.
- Preprocesado en pipelines de digitalizacion de formularios: se detectan lineas de escritura o trazos para segmentar regiones antes de enviar cada recorte a un motor de reconocimiento, reduciendo el ruido en la entrada.
- Procesamiento de croquis y dibujos tecnicos: deteccion de trazos lineales en imagenes de planos o esquemas, con inferencia local en servidores sin GPU.
- Analisis de documentos historicos o manuscritos: localizacion de lineas de renglon para tareas de transcripcion asistida, donde el detector actua como modulo de segmentacion independiente.
- Integracion en aplicaciones de escritorio o moviles mediante ONNX Runtime: el formato ONNX permite desplegar el detector en entornos con recursos limitados, sin cargar librerias de deep learning completas.
- Validacion y benchmarking de infraestructura de inferencia: al ser un modelo pequeno, sirve como prueba de humo para verificar que ONNX Runtime, CUDA o TensorRT funcionan correctamente en un entorno de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un artefacto ONNX de detector de lineas, lo esperable es un consumo reducido, pero no se documenta cifra alguna.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no se documenta; el uso de ONNX Runtime permite ejecucion en CPU y en GPU compatibles con CUDA, pero sin datos de rendimiento confirmados.
- Opciones de despliegue: ONNX Runtime (CPU y GPU) es la via directa; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| square-zero-labs/indra-tiny | Detector de lineas ONNX | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| datalab-to/indra-tiny | Detector de lineas (origen) | no disponible | no disponible | Apache 2.0 (segun la model card) | Hugging Face |
| Alternativas de deteccion de lineas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con otros detectores de lineas.

## Limitaciones y advertencias

- Es una redistribucion sin modificaciones de un archivo de `datalab-to/indra-tiny`; no hay informacion sobre mejoras, versionado ni mantenimiento por parte de `square-zero-labs`.
- La model card remite a "See LICENSE"; conviene verificar la licencia del proyecto de origen para confirmar que Apache 2.0 es aplicable a todos los componentes y datos asociados.
- No hay documentacion de sesgos, dominio de entrenamiento ni condiciones de uso previstas, por lo que el rendimiento fuera del dominio original es desconocido.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion de lineas, sin metricas publicadas que lo cuantifiquen.
- No se documentan requisitos de entrada (tamano de imagen, normalizacion, canales) ni formato de salida, lo que obliga a inspeccionar `det.onnx` antes de integrarlo.
- El repositorio figura con 0 descargas, 0 likes y 0,0 GB de tamano, senales de que el binario puede no estar presente o de que el repositorio es reciente y no validado.
- Para uso comercial, la licencia Apache 2.0 permite el uso, pero deben cumplirse las obligaciones de atribucion y aviso de cambios, y verificarse la licencia del origen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/square-zero-labs/indra-tiny
- Repositorio de origen: https://huggingface.co/datalab-to/indra-tiny
- Commit de origen citado: https://huggingface.co/datalab-to/indra-tiny/blob/3ad0f39b22b21028792139f257a80986b51ea51b/det.onnx

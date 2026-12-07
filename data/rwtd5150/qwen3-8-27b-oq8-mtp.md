# rwtd5150/Qwen3.8-27B-oQ8-mtp

## Resumen

Qwen3.8-27B-oQ8-mtp es una cuantizacion de 8 bits del modelo Qwen/Qwen3.8-27B, publicada por el usuario rwtd5150. No se trata de un modelo entrenado desde cero, sino de una redistribucion de los pesos del modelo base de Qwen en formato oQ (cuantizacion afin de 8 bits con tamano de grupo 64), orientada especificamente al ecosistema Apple Silicon mediante el runtime oMLX. El repositorio conserva tanto los componentes de vision como la cabeza MTP (multi-token prediction) del modelo original, lo que permite decodificacion especulativa sin configuracion adicional.

El modelo resuelve un problema practico: ejecutar un modelo denso de aproximadamente 27.800 millones de parametros en equipos con memoria unificada de 32 a 64 GB, manteniendo entrada multimodal de texto, imagen y video. Su ventana de contexto declarada es de 262.144 tokens, lo que lo situa en la gama alta de contexto largo dentro de su categoria de tamano.

Es relevante ahora porque combina tres piezas poco habituales en un mismo checkpoint: cuantizacion de 8 bits de calidad, retencion de la cabeza MTP para acelerar la decodificacion y soporte nativo de vision. La distribucion se hace bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, segun tag `qwen3_5`), con cabeza MTP para decodificacion especulativa |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | oQ, 8 bits, cuantizacion afin, group size 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato oQ), compatible con `transformers` y oMLX |
| Tamano del repositorio | 30,0 GB (pesos ~28 GB) |
| Modalidades de entrada | Texto, imagen y video (componentes de vision retenidos) |
| Runtime requerido | oMLX v0.7 o superior (soporte de oQ y MTP) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen3.5, con aproximadamente 27.800 millones de parametros. El checkpoint no incluye informacion sobre el proceso de entrenamiento del modelo base: no se detallan el numero de tokens, la composicion del corpus ni las fases de alineacion (RLHF, DPO u otras) en la informacion disponible. Cualquier dato sobre el preentrenamiento debe consultarse en el repositorio upstream de Qwen.

La innovacion tecnica de esta publicacion es la combinacion de dos elementos. Por un lado, la cuantizacion oQ de 8 bits con group size 64, que reduce el peso de los pesos a unos 28 GB manteniendo los componentes de vision intactos. Por otro lado, la retencion de la cabeza MTP, que habilita decodificacion especulativa de forma nativa: el modelo predice varios tokens por paso y un mecanismo de verificacion los acepta o rechaza, lo que incrementa el throughput de decodificacion sin degradar la distribucion de salida. Esta cabeza solo funciona en runtimes que la soportan explicitamente, como oMLX v0.7 o superior.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Entrada multimodal: acepta texto, imagenes y video, ya que los componentes de vision se conservan en la cuantizacion.
- Decodificacion especulativa mediante la cabeza MTP, con aceleracion del decode en runtimes compatibles.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.8-27B, si bien no se documentan evaluaciones especificas en esta ficha.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no documentado en la model card de esta cuantizacion; debe verificarse en el repositorio del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente para esta version cuantizada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo cabe en equipos de 32 GB con contexto moderado y en 64 GB para contexto largo, lo que permite desplegar un asistente privado sin conexion a servicios en la nube.
- Analisis de documentos e imagenes en escritorio: gracias a la retencion de los componentes de vision, se puede usar para extraer informacion de capturas, diagramas o documentos escaneados directamente en un Mac Studio o MacBook con memoria unificada suficiente.
- Procesamiento de video de vigilancia o contenido audiovisual: la entrada de video permite resumir o describir secuencias, adecuado para flujos de trabajo offline donde la privacidad es prioritaria.
- Investigacion sobre decodificacion especulativa: la cabeza MTP retenida convierte este checkpoint en un banco de pruebas para medir el impacto de la decodificacion especulativa en throughput y latencia sobre hardware Apple.
- Prototipado de aplicaciones con contexto largo: la ventana de 262.144 tokens permite cargar bases de codigo, transcripciones extensas o expedientes completos en una sola pasada, util para pruebas de concepto sin infraestructura GPU dedicada.
- Servicio compatible con la API de OpenAI en local: al poder servirse mediante oMLX y apuntar un cliente compatible con OpenAI, se integra en pipelines existentes que ya consumen esa interfaz, reduciendo el coste de migracion.
- Evaluacion comparativa de cuantizaciones: sirve para contrastar la calidad de oQ8 frente a otras cuantizaciones del mismo modelo base en tareas de vision y texto.

## Benchmarks y rendimiento

La model card incluye mediciones de throughput realizadas en un Mac Studio M3 Ultra con 512 GB de memoria unificada, oMLX v0.7.3, MTP activado, valores por defecto del servidor, 256 tokens generados y media de 3 ejecuciones:

| Longitud de prompt (pp) | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|
| 1024 | 410,4 | 59,6 |
| 4096 | 435,3 | 50,1 |
| 32768 | 385,0 | 70,6 |
| 131072 | 270,5 | 42,9 |

El autor senala que el decode no es monotono respecto a la longitud de contexto y que la caida en pp4096 se reprodujo en las tres ejecuciones. La variabilidad del prefill es baja (coeficiente de variacion inferior o igual al 0,6 %). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: los pesos ocupan aproximadamente 28 GB; se recomienda un minimo de 32 GB para contexto corto y 64 GB para contexto largo.
- Hardware medido: Mac Studio M3 Ultra con 512 GB de memoria unificada.
- Cabe en GPU de consumo: no se documenta soporte para GPUs NVIDIA o AMD; el formato oQ esta orientado a Apple Silicon mediante oMLX.
- Opciones de despliegue: oMLX v0.7 o superior. No se garantiza compatibilidad con llama.cpp, vLLM, Ollama o TGI, ya que requieren soporte del formato oQ y de la cabeza MTP.
- Throughput medido: prefill entre 270,5 y 435,3 tok/s y decode entre 42,9 y 70,6 tok/s segun la longitud de prompt, en el hardware indicado.
- Latencia: no se publican mediciones de latencia por peticion; puede estimarse a partir del throughput de decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-oQ8-mtp (esta ficha) | 27,78 mil millones (denso) | 262.144 | Texto, imagen, video | Apache 2.0 | oQ 8 bits, oMLX |
| Qwen/Qwen3.8-27B (modelo base) | 27,78 mil millones (denso) | 262.144 | Texto, imagen, video | Apache 2.0 | Safetensors sin cuantizar, `transformers` |
| Otras cuantizaciones del mismo base (GGUF, MLX estandar) | 27,78 mil millones | 262.144 | Segun componentes retenidos | Apache 2.0 | GGUF / MLX, llama.cpp u Ollama |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La comparativa se limita a parametros, contexto, modalidad y licencia.

## Limitaciones y advertencias

- La cuantizacion de 8 bits puede introducir una degradacion leve de calidad frente al modelo base sin cuantizar; no se documenta una evaluacion cuantitativa de esta perdida.
- El modelo solo es utilizable en runtimes que soporten el formato oQ y la cabeza MTP (oMLX v0.7 o superior); fuera de ese ecosistema el checkpoint no carga.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas especificas de esta cuantizacion; deben asumirse las del modelo base Qwen3.8-27B.
- La ventana de 262.144 tokens exige memoria adicional para la cache KV; en equipos de 32 GB el contexto practico sera muy inferior al maximo declarado.
- El rendimiento medido corresponde a un unico hardware (M3 Ultra con 512 GB); en equipos con menos memoria unificada el throughput y el contexto disponible seran menores.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del repositorio upstream de Qwen por si existieran condiciones adicionales.
- El repositorio tiene un numero muy bajo de descargas (54) y ningun "like", por lo que no cuenta con validacion comunitaria amplia.
- No se documentan capacidades de tool calling ni de agente para esta version; conviene verificarlas antes de usarla en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rwtd5150/Qwen3.8-27B-oQ8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B

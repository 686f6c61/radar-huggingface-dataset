# zelusmeetai/Infinity-Parser3-Preview-Q4_0-GGUF

## Resumen

Infinity-Parser3-Preview-Q4_0-GGUF es una cuantizacion pura en Q4_0 del modelo infly/Infinity-Parser3-Preview, publicada por el usuario zelusmeetai. Se distribuye en formato GGUF para su uso con llama.cpp y esta pensada para despliegue on-device, con especial enfasis en el backend Qualcomm Hexagon (NPU) de llama.cpp. El repositorio incluye ademas un proyector de imagen en F16, lo que indica que el modelo base tiene capacidades multimodales.

El modelo base, de aproximadamente 1.882 millones de parametros segun los metadatos del Hub, se plantea como un parser multimodal conversacional. La relevancia de esta publicacion es practica: los GGUF previamente disponibles mezclan tipos de cuantizacion, y el backend Hexagon de llama.cpp requiere bloques Q4_0 homogeneos, por lo que esta version cubre ese nicho de despliegue.

La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales conocidas. No obstante, la model card de esta cuantizacion no documenta capacidades, benchmarks ni datos de entrenamiento del modelo original, por lo que buena parte de la ficha debe marcarse como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal con proyector de imagen; arquitectura del LLM no documentada) |
| Parametros totales | 1.881.825.088 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro para los pesos; proyector de imagen en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Ficheros del repositorio:

| Fichero | Tamano | SHA-256 |
|---|---|---|
| Infinity-Parser3-Preview-Q4_0.gguf | 1.071.378.112 B | 3712608d3c23dbfdfa62de48acd75456fbccf903afb29da56bca8e94b0ca77e4 |
| mmproj-infly_Infinity-Parser3-Preview-f16.gguf | 668.227.104 B | 430eea3b480bbdee3c74205296184d534bcf04726bf8fad678b69f5862aed36e |

Tamano total del repositorio: 1,7 GB.

## Arquitectura y entrenamiento

La arquitectura del modelo base no esta documentada en la informacion disponible. La presencia de un fichero mmproj indica un diseno multimodal con proyector de imagen, compatible con el flujo de trabajo de llama.cpp para modelos vision-lenguaje (como LLaVA o variantes similares). El numero de parametros del Hub (1.881.825.088) sugiere un modelo de aproximadamente 1,9 mil millones de parametros, aunque no se especifica si incluye el proyector o si es un modelo denso o MoE.

El proceso de cuantizacion si esta documentado: se parte del fichero infly_Infinity-Parser3-Preview-Q8_0.gguf del repositorio bartowski/infly_Infinity-Parser3-Preview-GGUF (commit 6cd6df8af74f1c657548e7701f972bc769ce22b3), y se ejecuta llama-quantize de la release b13368 de llama.cpp con los parametros --allow-requantize --pure para obtener Q4_0. El proyector de imagen se copia sin cambios desde el mismo repositorio y commit. No hay informacion sobre datos de entrenamiento, tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO).

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational" en el Hub).
- Procesamiento de imagenes mediante el proyector mmproj en F16 (capacidades multimodales inferidas de la presencia del fichero, no documentadas explicitamente).
- Compatibilidad con llama.cpp y con el backend Qualcomm Hexagon (NPU).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Uso de tabla de importancia para cuantizacion (etiqueta "imatrix").
- Tool calling, function calling, razonamiento multi-paso, modo thinking, audio y capacidades especificas de codigo o matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivos con NPU Qualcomm Hexagon: esta es la razon de ser de la cuantizacion. El formato Q4_0 puro es requisito del backend Hexagon de llama.cpp, por lo que el modelo puede desplegarse en moviles o placas con Snapdragon para ejecucion local sin GPU dedicada.
- Procesamiento local de documentos con imagenes: al incluir un proyector multimodal, puede utilizarse para extraer texto o interpretar capturas y documentos escaneados en un dispositivo sin conexion a la nube.
- Asistentes conversacionales on-device: con 1,9 mil millones de parametros y cuantizacion de 4 bits, el modelo ocupa alrededor de 1 GB, lo que permite ejecutar un asistente conversacional en memoria de un dispositivo de consumo.
- Validacion y self-test de GPU con llama.cpp: segun la model card, el autor necesitaba pesos Q4_0 homogeneos para su prueba automatica de GPU, por lo que este fichero sirve como referencia para verificar la correcta ejecucion del backend.
- Integracion en pipelines de llama.cpp con endpoints compatibles: la etiqueta endpoints_compatible indica que puede servirse a traves de servidores compatibles con la API de llama.cpp, util para pruebas de integracion.
- Pruebas comparativas de cuantizacion: al ser una cuantizacion reproducible (comando documentado y checksums publicados), es util como punto de referencia para medir degradacion Q4_0 frente a Q8_0 o F16 en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos Q4_0 ocupa 1.071.378.112 bytes (aproximadamente 1,0 GB) y el proyector F16 unos 668 MB; la inferencia solo de texto requiere en torno a 1,1-1,5 GB de memoria, y con vision se anade el proyector (total en torno a 1,7-2,2 GB), estimaciones basadas en el tamano de los ficheros incluyendo overhead de contexto KV, no verificadas.
- GPU recomendadas: no disponibles de forma especifica; para un modelo de este tamano cualquier GPU con mas de 2 GB de VRAM es suficiente.
- GPU de consumo: cabe con holgura en GTX 1660, RTX 3050/3060/4060, RTX 4090 y similares; tambien en dispositivos con NPU Qualcomm Hexagon mediante el backend correspondiente de llama.cpp.
- Opciones de despliegue: llama.cpp (incluido llama-server con endpoints compatibles), y cualquier runtime que consuma GGUF; Ollama y vLLM no estan documentados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Infinity-Parser3-Preview-Q4_0-GGUF (este) | 1.881.825.088 | no disponible | Q4_0 puro | Apache-2.0 | Cuantizacion pura Q4_0 con mmproj F16, orientada a Hexagon NPU |
| infly/Infinity-Parser3-Preview (base) | no disponible | no disponible | no disponible | Apache-2.0 (segun la cuantizacion) | Modelo original; datos tecnicos no disponibles |
| bartowski/infly_Infinity-Parser3-Preview-GGUF | no disponible | no disponible | Q8_0 y otras | no disponible | Fuente de esta cuantizacion; tipos mixtos |

No se dispone de informacion sobre otros modelos comparables de la misma categoria y tamano en la informacion proporcionada.

## Limitaciones y advertencias

- La model card de esta cuantizacion no documenta sesgos del modelo base, idiomas soportados ni comportamiento esperado; el riesgo de alucinacion no puede evaluarse con los datos disponibles.
- La cuantizacion Q4_0 reduce la precision de forma apreciable frente a Q8_0 o F16; no hay datos publicados sobre la degradacion resultante en calidad conversacional o vision.
- La etiqueta imatrix sugiere el uso de tabla de importancia, pero la model card no detalla si se aplico durante esta cuantizacion ni con que calibracion.
- No se documenta la longitud de contexto; en despliegues con contextos largos hay que verificar el limite real del modelo base.
- El proyector mmproj en F16 ocupa 668 MB, un peso considerable para despliegue en dispositivos muy restringidos de memoria.
- La licencia Apache-2.0 permite uso comercial, pero no se han verificado terminos adicionales del modelo base infly/Infinity-Parser3-Preview mas alla de lo declarado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica una validacion comunitaria practicamente nula.
- No hay informacion sobre el comportamiento del modelo con tool calling ni con agentes; no debe asumirse soporte.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/zelusmeetai/Infinity-Parser3-Preview-Q4_0-GGUF
- Modelo base: https://huggingface.co/infly/Infinity-Parser3-Preview
- Cuantizaciones de referencia de bartowski: https://huggingface.co/bartowski/infly_Infinity-Parser3-Preview-GGUF
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp

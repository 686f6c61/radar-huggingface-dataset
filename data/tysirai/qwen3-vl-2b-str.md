# tysirai/Qwen3-VL-2B-STR

## Resumen

tysirai/Qwen3-VL-2B-STR es un modelo alojado (hosted) publicado por TysirAI que envuelve el modelo Qwen/Qwen3-VL-2B-Instruct para la tarea de reconocimiento de texto en escena (scene text recognition, STR). No se trata de un modelo entrenado desde cero: el autor declara explícitamente un uso zero-shot de los pesos originales de Qwen3-VL-2B-Instruct, cargados desde su repositorio de Hugging Face en un commit concreto, sin copiar los pesos. El contenedor define una interfaz de entrada (imágenes) y dos salidas (etiquetas de texto y un indicador booleano de limpieza).

El modelo subyacente, Qwen3-VL-2B-Instruct, es un modelo de lenguaje y visión (VLM) de 2 mil millones de parámetros desarrollado por el equipo Qwen de Alibaba, descrito en el informe técnico Qwen3-VL (arXiv:2511.21631, 2025). La relevancia de esta ficha radica en que muestra un patrón de empaquetado de modelos: reutilizar un VLM genérico como componente de una tarea específica mediante configuración de decodificación, en lugar de reentrenar. Es útil para quien quiera evaluar si un VLM pequeño de 2B puede sustituir a pipelines OCR clásicos en reconocimiento de texto en escena.

La información disponible es escasa: el repositorio tiene 0.0 GB, 0 descargas y 0 likes, y la model card no detalla composición del dataset de entrenamiento (marcada como "undisclosed"), idiomas soportados ni resultados de benchmarks de la tarea STR. Todo lo que se afirma sobre el modelo base procede del linaje declarado hacia Qwen3-VL-2B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en Qwen3-VL-2B-Instruct (transformer multimodal, detalles exactos no disponibles en la informacion proporcionada) |
| Parametros totales | 2B (según el nombre del modelo base; no confirmado en la informacion proporcionada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 en la evaluacion de fidelidad; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo, pesos y modelo base); datos de entrenamiento: undisclosed |
| Formato de pesos | safetensors (tag del repo); los pesos se cargan externamente desde Qwen/Qwen3-VL-2B-Instruct |

## Arquitectura y entrenamiento

El modelo es un contenedor hosted de la libreria tysirai que, en tiempo de ejecucion, carga los pesos de Qwen/Qwen3-VL-2B-Instruct desde su repositorio original en el commit 89644892e4d85e24eaac8bacfd4f463576704203. No hay entrenamiento propio: la tarea STR se aborda en modo zero-shot. La configuracion declarada sigue los ajustes del estudio DeepTextRecognition (DTR): decodificacion greedy, un maximo de 16 tokens nuevos, pesos en bfloat16 y eliminacion de espacios en blanco y de los caracteres `'.,\!?` en ambos extremos de la respuesta.

La arquitectura interna corresponde, por tanto, a la del VLM Qwen3-VL-2B-Instruct, descrito en el informe tecnico arXiv:2511.21631. La model card no aporta detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; el campo de datos de entrenamiento figura como "undisclosed". Tampoco se documentan innovaciones tecnicas propias del contenedor mas alla del postprocesado de la salida y la restriccion de longitud de generacion.

## Capacidades

- Reconocimiento de texto en escena (STR) zero-shot a partir de imagenes, devolviendo etiquetas de texto en la salida `text:labels`.
- Salida booleana de limpieza (`text:clean`) por elemento del lote, indicando si el texto extraido paso el filtro de caracteres.
- Procesamiento por lotes: la interfaz declara dimension de lote B tanto en la entrada de imagenes como en las salidas.
- Decodificacion determinista (greedy) con limite de 16 tokens nuevos, adecuada para cadenas cortas.
- Capacidades del modelo base Qwen3-VL-2B-Instruct (vision y lenguaje) potencialmente presentes, aunque la interfaz publicada solo expone la tarea STR.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada para este contenedor.

## Casos de uso

- Digitalizacion de tickets y recibos: enviar la imagen del ticket al modelo y usar `text:labels` para extraer las cadenas de texto; el limite de 16 tokens lo hace apto para lineas cortas y el indicador `text:clean` permite descartar lecturas con ruido.
- Lectura de carteles y senalizacion en imagenes capturadas por camara: el modelo devuelve la etiqueta de texto de la escena en una sola pasada, sin pipeline OCR separado.
- Preprocesado en pipelines de documentos: usar la salida booleana `text:clean` como filtro de calidad antes de pasar el texto a un extractor de entidades o a un indice de busqueda.
- Verificacion de matriculas o codigos alfanumericos en imagenes: con decodificacion greedy y eliminacion de puntuacion en los extremos, la salida queda normalizada para comparacion exacta.
- Etiquetado asistido de datasets de STR: procesar lotes de imagenes y usar las predicciones como preetiquetas que un humano revisa, reduciendo el coste de anotacion.
- Pruebas de regresion de pipelines OCR: la tabla de fidelidad declara tolerancias atol=0 y rtol=0 para `text:labels`, lo que permite comparar salidas exactas entre versiones del entorno.
- Evaluacion comparativa de VLMs pequenos frente a motores OCR clasicos en tareas de texto en escena, usando el contenedor como referencia reproducible en el commit fijado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la fidelidad del contenedor respecto a la salida esperada:

| Salida | atol | rtol |
|---|---|---|
| `text:labels` | 0 | 0 |

Esta tabla indica coincidencia exacta en la evaluacion de fidelidad, no una medida de precision de reconocimiento sobre un conjunto de test publico.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de 2B en bfloat16 se situa en el orden de pocos GB, pero la cifra no esta confirmada en la informacion proporcionada.
- GPU recomendadas: la evaluacion de fidelidad se realizo en una NVIDIA L4 con bfloat16; no se documentan otras GPU.
- GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: la unica via documentada es la libreria tysirai (`tysirai.load("hf://tysirai/Qwen3-VL-2B-STR@v1")`); soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles. La model card advierte que un VLM puede responder de forma distinta en otro dispositivo o version de libreria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen3-VL-2B-STR | 2B (base) | no disponible | STR zero-shot | Apache-2.0 | Hugging Face (hosted) |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | VLM general | Apache-2.0 | Hugging Face |
| Motores OCR clasicos (p. ej. Tesseract) | no aplica | no aplica | OCR/STR | variable | amplia |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no se entrena para STR: es un uso zero-shot de un VLM general, por lo que la precision en texto en escena puede ser inferior a la de motores OCR especializados.
- Limite de 16 tokens nuevos por respuesta: no apto para parrafos largos o multiples lineas en una sola llamada.
- El postprocesado elimina espacios en blanco y los caracteres `'.,\!?` en los extremos, lo que puede alterar textos que dependan de esa puntuacion.
- La salida `text:clean` es un indicador de filtro, no una medida de confianza calibrada; no se documenta su semantica exacta.
- Datos de entrenamiento no declarados ("undisclosed"), lo que impide evaluar sesgos, cobertura linguistica o procedencia de los datos.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta verificado.
- La fidelidad se midio en una NVIDIA L4 con bfloat16; los resultados pueden variar en otro hardware o version de libreria.
- Licencia Apache-2.0 para codigo y pesos, permisiva para uso comercial, pero sujeta a las condiciones del modelo base Qwen3-VL-2B-Instruct.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-2B-STR
- Pesos originales: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Commit de los pesos externos: 89644892e4d85e24eaac8bacfd4f463576704203
- Paper de referencia: Bai et al., Qwen3-VL Technical Report, arXiv:2511.21631, 2025 (https://arxiv.org/abs/2511.21631)

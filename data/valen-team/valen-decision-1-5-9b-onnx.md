# Valen-Team/Valen-Decision-1.5-9B-ONNX

## Resumen

Valen-Decision-1.5-9B-ONNX es la exportacion a ONNX Runtime del modelo Valen-Decision-1.5-9B, desarrollado por Valen-Team. Se trata de un modelo multimodal de 9.000 millones de parametros, derivado de Qwen/Qwen3.5-9B, especializado en tareas de decision estructurada: clasificar mensajes de clientes, comprobar si imagenes cumplen requisitos y localizar elementos mediante preguntas de tipo bbox sobre imagenes y fotogramas de video.

A diferencia de un LLM generativo convencional, el modelo devuelve salidas tipadas estrictas (predicados, elecciones, puntuaciones y cajas delimitadoras) con probabilidades calibradas, lo que lo hace adecuado para su insercion directa en pipelines de automatizacion sin postprocesado de texto libre. El repositorio contiene exclusivamente los grafos ONNX (backbone, embedding, vision, decision y grounding) y se ejecuta con ONNX Runtime sin necesidad de PyTorch ni Transformers, a traves de los SDK oficiales de Python y JavaScript.

La relevancia actual del lanzamiento radica en que ofrece tres variantes de precision (fp32, q8-mlp y cuda-fp16) con una fidelidad verificada frente al modelo nativo: el 100 % de coincidencia en decisiones en las pruebas publicadas en la model card. El modelo se distribuye bajo licencia Apache 2.0 y cuenta con articulo asociado (arXiv:2612.19976).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5, con grafos separados de backbone, embedding, vision, decision y grounding (custom code) |
| Parametros totales | 9B (segun el identificador del modelo; no se detalla el desglose en la informacion disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, q8-mlp (MLP en 8 bits weight-only, resto FP32), cuda-fp16 (backbone y embedding en FP16, vision y cabezas en FP32) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos bajo `onnx/`, con SHA256 en `valen_onnx.json`) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B como backbone y le anade cabezas de decision y grounding especificas. La exportacion ONNX descompone la inferencia en cinco grafos: backbone, embedding, vision, decision y grounding. Las preguntas de tipo predicado, eleccion, puntuacion y bbox se resuelven en una misma peticion, de modo que el grounding graph responde consultas de localizacion (bbox `[x1, y1, x2, y2]` y point `[x, y]` normalizados a 0-1) junto al resto de tipos de pregunta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica explicitamente que los datos de entrenamiento de Valen-Decision-1.5 no son publicos. Si se publica el codigo de entrenamiento en el repositorio de GitHub de Valen-Team, lo que permite reentrenar o afinar el modelo con datos propios. El modelo incluye una malla de validacion (`validation.json`) que compara cada variante ONNX con el modelo nativo en FP32 sobre CPU.

## Capacidades

- Clasificacion de mensajes de clientes mediante preguntas de tipo predicado con probabilidades calibradas.
- Preguntas de eleccion y de puntuacion (score) sobre texto e imagenes.
- Comprension de imagen y texto (pipeline image-text-to-text).
- Localizacion de objetos en imagenes con preguntas de tipo bbox, devolviendo caja, punto y confianza normalizados.
- Identificacion de acciones en fotogramas de video.
- Salidas tipadas y estructuradas (structured output), sin necesidad de parsear texto libre.
- Procesamiento en una unica peticion de preguntas heterogeneas (predicado, eleccion, puntuacion y bbox).
- Ejecucion local con ONNX Runtime mediante SDK de Python y JavaScript/Node.js.
- Estado compartido (tag shared-state) entre las preguntas de una misma peticion.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Enrutado de tickets de atencion al cliente: el modelo evalua si un mensaje contiene una solicitud de cambio de direccion, devolucion o reclamacion mediante preguntas de tipo predicado, y el sistema utiliza la probabilidad resultante para asignar el ticket a la cola adecuada. La salida tipada evita reglas fragiles basadas en expresiones regulares.
- Moderacion y cribado de imagenes de producto: se formulan preguntas de tipo predicado o eleccion sobre la imagen (por ejemplo, si cumple los requisitos de catalogo) y se descartan automaticamente los envios que no superan el umbral.
- Etiquetado de fotogramas de video: el modelo identifica acciones en fotogramas extraidos y genera etiquetas estructuradas para indexacion o busqueda dentro de un catalogo multimedia.
- Automatizacion de soporte en local sin GPU: la variante q8-mlp (19,81 GB de descarga) permite ejecutar la inferencia en CPU con ONNX Runtime, adecuada para entornos con requisitos de privacidad estrictos donde los mensajes no pueden salir de la infraestructura.
- Grounding visual en flujos de inspeccion: las preguntas bbox localizan objetos concretos (por ejemplo, un articulo defectuoso) y devuelven coordenadas normalizadas que se pueden proyectar sobre la imagen original para resaltar la region.
- Integracion en servicios Node.js: el SDK de JavaScript permite incorporar la decision estructurada directamente en backends Node sin dependencia de Python, lo que simplifica el despliegue en arquitecturas ya basadas en JavaScript.
- Clasificacion por lotes en pipelines de datos: el procesamiento offline con ONNX Runtime y la reutilizacion de cache de los SDK facilitan el etiquetado masivo de conversaciones o imagenes historicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye una tabla de validacion que compara cada variante ONNX con el modelo nativo en FP32 sobre CPU:

| Variante | Dispositivo | Pruebas | Resultado |
|---|---|---|---|
| fp32 | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de video), 215 numeros | Concordancia de decision 100,00 %; MAE de probabilidad 1,1e-06, maximo 1,9e-05 |
| q8-mlp | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de video), 215 numeros | Concordancia de decision 100,00 %; MAE de probabilidad 0,00054, maximo 0,013 |
| cuda-fp16 | GPU NVIDIA, CUDA | Peticiones de texto, imagen y bbox, 44 numeros | Concordancia de decision 100,00 %; MAE de probabilidad 0,00023, maximo 0,00098; error maximo de caja 0,0002 |

Tamanos de descarga por variante: fp32 33,71 GB, q8-mlp 19,81 GB y cuda-fp16 17,83 GB (el repositorio completo ocupa 91,2 GB).

## Requisitos de hardware

- VRAM estimada: no se publica una cifra de VRAM; como referencia, los tamanos de descarga de las variantes son 33,71 GB (fp32), 19,81 GB (q8-mlp) y 17,83 GB (cuda-fp16), a los que hay que sumar el estado de ejecucion y los bufferes de ONNX Runtime.
- GPU recomendadas: la model card menciona el uso de `CUDAExecutionProvider` con la variante cuda-fp16 en GPU NVIDIA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no disponible. Dado el tamano de las variantes, no se documenta su encaje en GPU de consumo.
- Opciones de despliegue: SDK de Python `valen-sdk[onnx]==0.5.1` (extra `cuda` para GPU) y SDK de JavaScript `@valen-team/sdk@0.4.0`, ejecutando sobre ONNX Runtime (`onnxruntime-node@1.30.0` en Node). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Alternativa sin GPU ni descarga: API gratuita y demo web de Valen, y Space de playground con modelos de 0.8B, 2B y 4B.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables de la misma categoria en la informacion disponible. Como referencia interna del propio lanzamiento, se puede comparar con el modelo nativo Valen-Decision-1.5-9B, frente al cual las variantes ONNX muestran una concordancia de decision del 100 % en las pruebas publicadas; el modelo nativo requiere PyTorch y Transformers, mientras que la exportacion ONNX solo necesita ONNX Runtime. Existen versiones de menor tamano (0.8B, 2B y 4B) accesibles a traves del Space de Valen-API, pero no se dispone de sus especificaciones detalladas.

## Limitaciones y advertencias

- Los datos de entrenamiento no son publicos, por lo que no se pueden evaluar sesgos de composicion del dataset ni posibles contaminaciones.
- No se documenta la longitud de contexto soportada ni los idiomas cubiertos, lo que limita la planificacion de casos de uso multilingues o de documentos largos.
- Como todo modelo derivado de un LLM, existe riesgo de que las probabilidades de decision esten mal calibradas en dominios alejados de los datos de entrenamiento; las pruebas de validacion solo cubren 13 recetas del Cookbook y un conjunto reducido de numeros.
- La ejecuccion requiere codigo personalizado (`custom-code`) y los SDK de Valen, no directamente Transformers con un pipeline estandar de ONNX.
- El repositorio es muy pesado (91,2 GB totales), aunque el SDK descarga solo la variante seleccionada.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales especificas del autor.
- No se documentan capacidades de tool calling ni de razonamiento multi-paso; el modelo esta orientado a decisiones estructuradas, no a generacion de texto libre.
- En la informacion disponible no se indican requisitos minimos de memoria ni latencias, lo que dificulta estimar costes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Articulo arXiv: https://arxiv.org/abs/2612.19976
- Hugging Face Papers: https://huggingface.co/papers/2612.19976
- API y demo web: https://valen-team.github.io/
- Space playground: https://huggingface.co/spaces/Valen-Team/Valen-API
- Repositorio de entrenamiento: https://github.com/Valen-Team/Valen
- SDK de Python: https://github.com/valen-team/valen-sdk-python
- SDK de JavaScript: https://github.com/valen-team/valen-sdk-js
- Guia ONNX: https://valen-team.github.io/docs/valen/onnx/
- Cookbook: https://valen-team.github.io/cookbook/

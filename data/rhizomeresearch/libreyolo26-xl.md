# RhizomeResearch/libreyolo26-xl

## Resumen

RhizomeResearch/libreyolo26-xl es una conversion a JAX/Equinox de los pesos LibreYOLO26xl, un detector de objetos de la familia LibreYOLO26 orientado a vision por computador. El modelo esta pensado para integrarse en Meristax, la libreria multimodal de RhizomeResearch basada en JAX y Equinox, y resuelve la necesidad de disponer de pesos YOLO ejecutables en el ecosistema JAX sin depender de PyTorch en tiempo de inferencia.

El checkpoint procede del modelo base LibreYOLO/LibreYOLO26xl (revision c01b674) y pesa 221,7 MB en formato safetensors, con 55.395.644 parametros totales segun los metadatos del Hub. La entrada esperada es una imagen RGB de 3 x 640 x 640 en float32, en rango [0, 1] y con letterbox aplicado. El modelo se publica bajo licencia Apache 2.0, heredada del proyecto upstream, y no ha registrado descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26: backbone HGNetv2 con cuello CSP-PAFPN y cabeza especifica de deteccion; conversion Jam/Equinox |
| Parametros totales | 55.395.644 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision sin contexto textual); entrada de 3 x 640 x 640 px |
| Tipos de cuantizacion | no disponible (safetensors en float32/float16 segun carga; el autor indica que se puede usar dtype= al cargar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (upstream LibreYOLO26; no la licencia MIT/Apache-2.0 de Meristax) |
| Formato de pesos | safetensors (layout de parametros JAX/Equinox) |

## Arquitectura y entrenamiento

La arquitectura LibreYOLO26 empareja un backbone HGNetv2 con un cuello CSP-PAFPN y una cabeza especifica de tarea; en tareas densas emplea NMS por clase. La familia cubre deteccion COCO, segmentacion de instancias, pose, deteccion orientada DOTA, clasificacion ImageNet y preentrenamiento Objects365, pero esta variante `xl` corresponde a la cabeza de deteccion de objetos sobre COCO. La conversion a Meristax conserva las estadisticas de batch sin fusionar y las ramas auxiliares entrenables.

No se han publicado en la informacion disponible los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO). El proceso de conversion, en cambio, si esta documentado: los pesos se convirtieron al layout de Portugal JAX/Equinox de Meristax y se almacenaron como safetensors. El config.json incluye una validacion con replay de la cabeza en doble precision, diferencias en float32 y la deriva propia de la fusion de PyTorch. Frente a la implementacion upstream, el error maximo absoluto es de 0,062 y el error medio absoluto de 0,000589. La carga verifica cada fichero contra su digest SHA-256 y el modelo toma un unico ejemplo sin lote (hay que usar `jax.vmap` para lotes).

## Capacidades

- Deteccion de objetos en imagenes RGB de 640 x 640 (entrada float32 con letterbox en [0, 1]).
- Inferencia en JAX/Equinox sin dependencia de PyTorch en tiempo de ejecucion.
- Carga con control de integridad SHA-256 de los pesos.
- Seleccion de precision y dispositivo al cargar (`dtype=`, `device=`).
- Ejecucion batcheada mediante `jax.vmap`.
- No dispone de capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni vision-lenguaje; es un modelo puramente de vision para deteccion.

## Casos de uso

- Deteccion de objetos en pipelines JAX: usar `meristax.from_pretrained("RhizomeResearch/libreyolo26-xl")` y alimentar imagenes 640 x 640; adecuado cuando el resto del stack ya es JAX/JIT y se quiere evitar PyTorch.
- Prototipado de vision por computador en entornos TPU o aceleradores compatibles con JAX: la carga directa con `device=` permite desplegar en aceleradores sin reescribir el pipeline.
- Benchmarking y validacion de conversiones de modelos YOLO: la doble precision y los errores documentados (max 0,062, medio 0,000589) sirven como referencia para medir la fidelidad de conversiones JAX/Equinox.
- Investigacion academica con modelos Apache 2.0: la licencia permite uso comercial y modificacion, util para trabajos que requieran redistribucion de pesos derivados.
- Deteccion sobre el conjunto COCO en entornos de investigacion: el modelo esta entrenado para deteccion COCO y usa NMS por clase, lo que encaja con evaluaciones estandar.
- Integracion en sistemas de conteo o localizacion de objetos en imagenes fijas: al ser un detector `xl` de 55 millones de parametros, prioriza precision sobre velocidad, apropiado para procesamiento por lotes offline mas que para tiempo real estricto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la comparacion numerica de la conversion frente a la implementacion upstream: error maximo absoluto 0,062 y error medio absoluto 0,000589.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 55,4 millones de parametros y 221,7 MB de pesos en disco, el modelo cabe holgadamente en cualquier GPU consumer con al menos 2-4 GB de VRAM en precision estandar.
- GPU recomendadas: no disponibles; el modelo es agnostico de hardware al ejecutarse en JAX, por lo que puede correr en NVIDIA, TPU y, con XLA, en CPU.
- GPU consumer: cabe en cualquier GPU consumer moderna (RTX 3060, 4090, etc.) dado el tamano reducido de los pesos, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: libreria Meristax (JAX/Equinox); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son stacks de LLM y no aplican a este detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26xl (upstream, PyTorch) | 55.395.644 | 3 x 640 x 640 | referencia; la conversion tiene MAE 0,000589 | Apache 2.0 | Hugging Face `LibreYOLO/LibreYOLO26xl` |
| RhizomeResearch/libreyolo26-xl (JAX) | 55.395.644 | 3 x 640 x 640 | error max 0,062, MAE 0,000589 frente a upstream | Apache 2.0 | Hugging Face (esta ficha) |
| Otras variantes LibreYOLO26 (detection, segmentation, pose, DOTA, classification) | no disponible | no disponible | no disponible | Apache 2.0 | repositorio LibreYOLO26 |

## Limitaciones y advertencias

- Es una conversion no oficial: los autores de LibreYOLO26 no la respaldan y no se implica ningun aval.
- La licencia es la de LibreYOLO26 (Apache 2.0), no la de Meristax (MIT/Apache-2.0); conviene revisar la version vigente en upstream porque los terminos pueden cambiar.
- La entrada esta fijada a 3 x 640 x 640 con letterbox en [0, 1]; no se documenta soporte para otras resoluciones.
- No existe informacion sobre sesgos del dataset ni sobre riesgo de alucinacion en deteccion (falsos positivos/negativos) en la documentacion disponible.
- La precision de la conversion introduce diferencias frente a PyTorch (maximo 0,062 en salidas), lo que puede afectar a aplicaciones sensibles a pequenos desplazamientos de caja.
- No se documentan idiomas (no aplica) ni cuantizaciones disponibles; el despliegue en entornos sin JAX requiere portar los pesos.
- Requiere la libreria Meristax con soporte LibreYOLO26; sin ella el checkpoint no se puede cargar.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-xl
- Modelo base upstream: https://huggingface.co/LibreYOLO/LibreYOLO26xl
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE

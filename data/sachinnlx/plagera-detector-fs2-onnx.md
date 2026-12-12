# sachinnlx/plagera-detector-fs2-onnx

## Resumen

PlagEra det-fs2 es un clasificador de texto binario derivado de `fakespot-ai/roberta-base-ai-text-detection-v1`, un modelo RoBERTa-base ajustado para distinguir texto escrito por humanos de texto generado por IA. El autor, sachinnlx, ha realizado un segundo ajuste fino (2 epocas) sobre un corpus depurado de HC3, resumenes de OpenAlex e introducciones de Wikipedia, enfrentando originales humanos contra reescrituras generadas por IA. El resultado se ha exportado a ONNX en cuantizacion int8 para su uso con transformers.js, lo que permite ejecutar la inferencia en el navegador o en Node.js sin GPU.

El modelo resuelve un problema acotado: la deteccion de contenido sintetico en espanol e ingles dentro del ecosistema PlagEra, donde se emplea en un ensemble mixto al 30% junto con el modelo base. No es un modelo generativo ni un asistente: es un clasificador de secuencia con dos etiquetas (0 = humano, 1 = IA) y una ventana de contexto heredada de RoBERTa-base, de 512 tokens.

Su relevancia actual radica en el despliegue ligero: al estar en formato ONNX int8 y disenado para transformers.js, ocupa aproximadamente 0,1 GB en el repositorio y puede integrarse en aplicaciones web de deteccion de plagio o moderacion de contenido sin infraestructura de servidor dedicada. La licencia Apache-2.0 facilita su uso comercial, aunque la informacion publicada sobre el modelo es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) |
| Parametros totales | no disponible (RoBERTa-base tiene ~125 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa-base soporta 512 tokens, no confirmado) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | no disponible (el corpus de entrenamiento incluye HC3, OpenAlex y Wikipedia, sin detalle de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) para transformers.js |

## Arquitectura y entrenamiento

El modelo parte de `fakespot-ai/roberta-base-ai-text-detection-v1`, un encoder RoBERTa-base con cabeza de clasificacion binaria. Sobre esa base, el autor ha aplicado un segundo ajuste fino de 2 epocas con un dataset depurado compuesto por HC3, resumenes de OpenAlex e introducciones de Wikipedia, emparejando textos humanos con reescrituras generadas por IA. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, la proporcion de clases ni si se aplicaron tecnicas de RLHF o DPO (no aplicables, en principio, a un clasificador).

La innovacion tecnica principal no esta en el entrenamiento sino en el empaquetado: la exportacion a ONNX con cuantizacion int8 y la integracion con transformers.js permiten ejecutar el clasificador en entornos JavaScript sin backend de Python. El modelo se usa en produccion dentro de PlagEra como parte de un ensemble, ponderado al 30% junto con el modelo base, lo que sugiere que el autor lo considera un componente complementario y no un detector autonomo.

## Capacidades

- Clasificacion binaria de texto: distingue entre texto humano (etiqueta 0) y texto generado por IA (etiqueta 1).
- Deteccion de contenido sintetico en textos tipo articulo, resumen cientifico o introduccion enciclopedica, segun el corpus de entrenamiento.
- Ejecucion en navegador y Node.js mediante transformers.js y ONNX Runtime Web.
- Inferencia en CPU sin GPU gracias a la cuantizacion int8.
- Integracion en ensembles: disenado para combinarse con el modelo base de fakespot-ai.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: no documentada; el corpus incluye HC3, que tiene subconjuntos en varios idiomas, pero la model card no especifica cuales.

## Casos de uso

- Moderacion de contenido en plataformas web: el clasificador puede puntuar textos enviados por usuarios directamente en el navegador con transformers.js, marcando posibles generaciones por IA antes de enviarlos al servidor y reduciendo la carga backend.
- Deteccion de plagio academico en PlagEra: el modelo se integra en el ensemble de la aplicacion (30% de peso) para senalar resumenes o introducciones sospechosas de haber sido reescritas con IA.
- Filtrado de resenas y opiniones: al haberse entrenado con datos de HC3 (que incluye dialogos y respuestas generadas), puede aplicarse a la deteccion de resenas sinteticas en comercio electronico, aunque con validacion previa.
- Verificacion editorial en publicaciones: clasificacion de abstracts o introducciones enviadas a revistas o blogs para detectar reescrituras automaticas antes de la revision humana.
- Extension de navegador o widget cliente: al ser un modelo ONNX int8 de ~0,1 GB, puede distribuirse como parte de una extension que marque contenido generado por IA en paginas web.
- Pipeline de curacion de datasets: uso como filtro para descartar textos generados por IA al construir corpus de entrenamiento o evaluacion, aprovechando su bajo coste de inferencia en CPU.
- Prototipado rapido en JavaScript: equipos que trabajan con Node.js pueden incorporar deteccion de IA sin montar un servicio Python, usando el modelo como dependencia en transformers.js.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la mayoria de despliegues; el modelo ONNX int8 esta pensado para CPU. En GPU, el peso ronda los 0,1 GB, por lo que cabria en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: no necesarias; cualquier GPU moderna (RTX 3060 en adelante) puede ejecutarlo, pero el diseno apunta a inferencia en CPU.
- Consumer GPU: si, cabe en cualquier GPU consumer e incluso en moviles y navegadores.
- Opciones de despliegue: transformers.js (principal), ONNX Runtime (Web, Node.js, Python), y conversion a otros runtimes ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder base con contexto corto, se espera latencia de milisegundos por muestra en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| PlagEra det-fs2 (este modelo) | no disponible (~125 M heredados de RoBERTa-base) | no disponible (512 en RoBERTa-base) | Deteccion humano/IA | Apache-2.0 | ONNX int8 |
| fakespot-ai/roberta-base-ai-text-detection-v1 | ~125 M | 512 | Deteccion humano/IA | Apache-2.0 (segun la model card de este modelo) | safetensors / PyTorch |
| Modelos de deteccion de IA tipo GPTZero | no disponible (propietario) | no disponible | Deteccion humano/IA | Propietaria | API |

La comparacion con detectores comerciales como GPTZero no es posible en terminos de parametros ni licencia, ya que son sistemas cerrados. Frente a su modelo base, la diferencia principal es el formato (ONNX int8 para transformers.js) y el ajuste adicional de 2 epocas; no hay datos publicados que permitan afirmar que mejora al base en solitario, y de hecho el autor lo usa en ensemble al 30%.

## Limitaciones y advertencias

- Informacion muy escasa: la model card no documenta dataset exacto, numero de tokens, idiomas, metricas ni limitaciones, lo que dificulta evaluar su fiabilidad.
- Sesgo de dominio: entrenado con HC3, OpenAlex y Wikipedia, puede rendir peor en generos como codigo, poesia, conversacion informal o textos tecnicos no representados.
- Riesgo de falsos positivos y falsos negativos: como todo detector de texto IA, puede marcar textos humanos como sinteticos y viceversa; no debe usarse como prueba definitiva en contextos academicos o disciplinarios.
- Ventana de contexto limitada (heredada de RoBERTa-base, 512 tokens): textos mas largos deben truncarse o dividirse, lo que puede degradar la clasificacion.
- Idioma no documentado: no se especifica que idiomas cubre el ajuste fino; el uso en espanol no esta garantizado.
- Uso en ensemble: el autor lo emplea con un peso del 30% junto al modelo base, lo que sugiere que por si solo no se considera suficiente.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento (HC3, OpenAlex) pueden tener sus propias condiciones que conviene verificar.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad ni reportes de uso independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sachinnlx/plagera-detector-fs2-onnx
- Modelo base: https://huggingface.co/fakespot-ai/roberta-base-ai-text-detection-v1
- transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime: https://onnxruntime.ai/
- Dataset HC3: https://huggingface.co/datasets/Hello-SimpleAI/HC3
- OpenAlex: https://openalex.org/

# rexmhall09/tintype-pocket

## Resumen

Tintype Pocket es el miembro de menor tamano de la familia Tintype, un conjunto de modelos de difusion de texto con mascara (masked diffusion) desarrollados por rexmhall09. A diferencia de los modelos autorregresivos clasicos, que generan token a token de izquierda a derecha, Tintype desarrolla un pasaje completo en oleadas paralelas, lo que permite fijar palabras en cualquier posicion, rellenar huecos entre dos textos o disolver y reescribir cualquier fragmento manteniendo ambos lados en contexto.

El modelo tiene 149,7 millones de parametros, una ventana de contexto de 256 tokens y una arquitectura de transformer de difusion bidireccional nativa con RoPE y activaciones GeGLU. Esta disenado para ejecutarse en navegador y movil, con una version cuantizada a 4 bits en ONNX de unos 122 MB que funciona en CPU.

Su relevancia actual radica en que propone una alternativa practica a la generacion autorregresiva para tareas de escritura creativa e infilling, con soporte de despliegue local sin servidor a traves de una interfaz web que corre en el navegador. La familia se completa con Tintype Portrait (396M) y Tintype Folio (1.0B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con mascara bidireccional nativa (RoPE, GeGLU) |
| Parametros totales | 149,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | BF16 (safetensors) y 4 bits (ONNX) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, ~299 MB) y ONNX (4 bits, ~122 MB) |

Datos adicionales de arquitectura: 22 capas, 12 cabezas de atencion, `d_model = 768`, `d_ff = 1152` en GeGLU. Vocabulario de 50.368 tokens con BPE a nivel de byte; tokens especiales `[CLS]` = 50281, `[SEP]` = 50282 y `[MASK]` = 50284.

## Arquitectura y entrenamiento

Tintype Pocket emplea un transformer de difusion de texto con mascara de tipo bidireccional nativo, no un modelo autorregresivo adaptado. La generacion se realiza en pasos discretos de difusion: el modelo parte de una secuencia con posiciones enmascaradas (`[MASK]`) y las desenmascara de forma iterativa en oleadas paralelas. La API `develop_ids` recibe un lienzo con tokens fijos, huecos enmascarados y tokens de prefijo y sufijo, y devuelve los tokens generados junto con un mapa de oleadas (`wave_map`). El metodo `bridge` de la libreria auxiliar encapsula el caso de rellenar un hueco entre dos textos.

La arquitectura usa RoPE para codificacion posicional y GeGLU como activacion en las capas feed-forward. El entrenamiento se basa en el objetivo de denoising de difusion con mascara: se enmascaran porciones arbitrarias del texto y el modelo aprende a reconstruirlas condicionado al resto, lo que habilita de forma natural el infilling bidireccional y la edicion local de fragmentos.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en paralelo mediante difusion discreta con mascara, con control del numero de pasos (`steps`) y parametros de muestreo (`temperature`, `top_p`).
- Infilling y relleno de huecos: fijar prefijo y sufijo y generar el fragmento intermedio.
- Edicion local: disolver y reescribir cualquier tramo manteniendo ambos lados como contexto.
- Anclaje de palabras en posiciones arbitrarias dentro del pasaje.
- Escritura creativa en ingles (etiqueta `creative-writing`).
- Ejecucion en navegador mediante ONNX cuantizado a 4 bits y en CPU con bajo consumo de memoria.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio o modo de pensamiento.

## Casos de uso

- Escritura creativa asistida en navegador: el modelo genera y reescribe pasajes delimitados por prefijo y sufijo con control de temperatura, y al ser ONNX de 122 MB puede ejecutarse integramente en el cliente sin servidor.
- Autocompletado contextual en editores de texto: dado un cursor con texto antes y despues, el modelo rellena el hueco mediante `bridge`, aprovechando que conserva ambos lados en contexto en vez de solo el prefijo.
- Generacion de subtitulos o frases de longitud fija: fijando un numero exacto de posiciones enmascaradas se obtiene un texto de longitud controlada, util para interfaces con espacio limitado.
- Correccion y reescritura local de parrafos: seleccionar un tramo, pasarlo a posiciones enmascaradas y regenerarlo manteniendo las frases vecinas como anclas.
- Prototipado educativo de tecnicas de difusion de texto: la API `develop_ids` devuelve un `wave_map` que expone que tokens se resolvieron en cada oleada, util para explicar el muestreo por difusion.
- Generacion sin conexion en dispositivos moviles: el peso cuantizado de 122 MB y la ventana de 256 tokens lo hacen viable en telefonos y equipos sin GPU dedicada para completar frases o parrafos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16 con safetensors: aproximadamente 300 MB de pesos mas activaciones para una ventana de 256 tokens; manejable en CPU y en cualquier GPU consumer.
- Inferencia con ONNX 4 bits: unos 122 MB de pesos, apta para entorno de navegador y moviles.
- GPUs recomendadas: no se especifican en la model card; una GPU consumer de gama media o alta (por ejemplo RTX 4090 o similar) es sobradamente suficiente por tamano del modelo, pero no hay datos oficiales al respecto.
- Despliegue: Transformers con `trust_remote_code=True`, ONNX para navegador y la libreria auxiliar `tintype` instalable desde GitHub. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tintype Pocket | 149,7 M | 256 | Difusion con mascara bidireccional | Apache-2.0 | Hugging Face |
| Tintype Portrait | 396 M | no disponible | Difusion con mascara bidireccional | no disponible | Hugging Face |
| Tintype Folio | 1.0 B | no disponible | Difusion con mascara bidireccional | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento ni de modelos alternativos de difusion de texto de este rango de tamano en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no hay informacion de capacidades multilingues.
- La ventana de contexto es de 256 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Existe riesgo de alucinacion y de incoherencias, como en cualquier modelo generativo de 150 M de parametros; no se han publicado estudios de evaluacion.
- No hay informacion sobre sesgos, composicion del dataset ni filtros de contenido aplicados.
- El uso de `trust_remote_code=True` ejecuta codigo propio del autor; conviene auditar el repositorio antes de desplegarlo en produccion.
- La licencia Apache-2.0 permite uso comercial con atribucion y sin restricciones adicionales relevantes.
- El modelo es de publicacion muy reciente (creado el 30 de diciembre de 2026) con 0 descargas y 0 likes registrados, por lo que no existen evidencias independientes de estabilidad ni de calidad en produccion.
- No se ha publicado informacion sobre el proceso de entrenamiento ni datos de evaluacion que permitan compararlo con modelos autorregresivos de tamano equivalente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rexmhall09/tintype-pocket
- Interfaz web: https://tintype.rexmhall.com
- Repositorio GitHub: https://github.com/rexmhall09/tintype
- Tintype Portrait: https://huggingface.co/rexmhall09/tintype-portrait
- Tintype Folio: https://huggingface.co/rexmhall09/tintype-folio

# tysirai/Florence-2-large-STR

## Resumen

Florence-2-large-STR es un modelo alojado (hosted) publicado por TysirAI que expone la tarea de reconocimiento de texto en escena (scene text recognition, STR) mediante una interfaz tipada sobre los pesos originales de Florence-2-large. No se trata de un entrenamiento nuevo: el repositorio no contiene pesos (tamano del repo de 0.0 GB) y el grafo carga los pesos de `florence-community/Florence-2-large` en el commit `4271c66b88cd`, por lo que el modelo subyacente es el VLM de Microsoft Research presentado en el paper Florence-2 (Xiao et al., CVPR 2024, arXiv:2311.06242).

El valor anadido del repositorio es la encapsulacion: define un contrato de entrada (`images`, tipo image) y dos salidas (`text:labels` como texto y `text:clean` como tensor booleano por muestra), con una configuracion de decodificacion fija tomada del estudio DeepTextRecognition (DTR): decodificacion greedy, maximo de 16 tokens nuevos, pesos en bfloat16 y limpieza de espacios en blanco y de los caracteres `'.,\!?` en los extremos de la respuesta.

Es relevante ahora porque permite invocar un VLM consolidado para STR zero-shot a traves de una API uniforme (`tysirai.load(...)`), sin gestionar prompts ni postprocesado. Conviene tener presente que el modelo es una capa de conveniencia sobre Florence-2-large: sus capacidades reales, sesgos y limitaciones son las del modelo base, y su utilidad practica queda acotada a la tarea de lectura de texto en imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en Florence-2-large (transformer vision-language con encoder de vision y decoder de lenguaje unificado); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la configuracion de referencia usa bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento no revelados |
| Formato de pesos | safetensors (tag del repo); los pesos no se copian, se cargan desde `florence-community/Florence-2-large` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es un grafo hosted que referencia los pesos de Florence-2-large en un commit concreto y los ejecuta con una receta fija de inferencia. Florence-2, descrito en el paper arXiv:2311.06242, es un modelo vision-language unificado que trata tareas de vision como generacion secuencial de texto; la model card no aporta detalles adicionales sobre la arquitectura interna, el numero de tokens de entrenamiento ni la composicion del dataset.

No se documenta RLHF, DPO ni ninguna fase de alineamiento adicional en este repositorio. La innovacion tecnica declarada es la envoltura: interfaz tipada con salidas `text:labels` y `text:clean`, decodificacion greedy con limite de 16 tokens nuevos, bfloat16 y una normalizacion de la respuesta (eliminacion de espacios y de `'.,\!?` en los extremos). La model card indica que los datos de entrenamiento no se revelan y que la fidelidad de las salidas se verifico en una GPU NVIDIA L4 con bfloat16, advirtiendo que otro dispositivo o version de libreria puede producir respuestas distintas.

## Capacidades

- Reconocimiento de texto en escena (STR) zero-shot sobre imagenes, devolviendo el texto detectado en `text:labels`.
- Salida de calidad/limpieza por muestra en `text:clean` (tensor booleano), util para filtrar lecturas poco fiables.
- Procesamiento por lotes: la interfaz declara dimension de batch `B` tanto en la entrada como en las salidas.
- Normalizacion integrada de la respuesta: recorte de espacios y de los caracteres `'.,\!?` en los extremos.
- Inferencia en bfloat16 con decodificacion greedy y limite de 16 tokens nuevos.
- Capacidades heredadas de Florence-2-large (deteccion, captioning, grounding, etc.) no se exponen en esta interfaz; solo se declara la tarea `str/recognition`.
- Soporte de tool calling, agentes, modo thinking, audio o vision adicional: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de tickets y facturas: enviar la imagen del documento al modelo y usar `text:labels` como transcripcion del texto de escena; el limite de 16 tokens nuevos lo hace adecuado para cadenas cortas (importes, fechas, numeros de referencia) mas que para parrafos completos.
- Lectura de matricula o identificadores en imagenes de camara: el modelo devuelve la cadena leida en una sola llamada, y `text:clean` permite descartar automaticamente las lecturas marcadas como no limpias antes de enviarlas a un sistema posterior.
- Control de calidad en pipelines de OCR: usar `text:clean` como senal de confianza por muestra para decidir si se acepta la lectura del VLM o se deriva a un OCR determinista.
- Extraccion de rotulos en imagenes de producto o estanteria: procesar lotes de imagenes (`images` con dimension B) y obtener las etiquetas de texto en una unica inferencia.
- Preprocesado para busqueda multimodal: transcribir el texto visible en imagenes de un catalogo para indexarlo y permitir busquedas por texto sobre el contenido visual.
- Prototipado rapido de funciones STR: al cargarse con `tysirai.load("hf://tysirai/Florence-2-large-STR@v1")`, sirve para validar una tarea de lectura de texto sin escribir prompts ni postprocesado propio, antes de decidir si se integra Florence-2-large directamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de fidelidad declarada es la comparacion de la salida `text:labels` contra un conjunto de referencia (`fidelity`) con tolerancias `atol = 0` y `rtol = 0`, es decir, coincidencia exacta; no se aportan cifras de exactitud, MMLU, HumanEval ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo base se ejecuta en bfloat16 y la fidelidad se verifico en una NVIDIA L4 (24 GB), lo que sugiere que cabe en GPU de gama profesional con al menos esa memoria, aunque no se confirma el consumo exacto.
- GPU recomendadas: NVIDIA L4 (entorno de referencia); A100 y H100 son opciones razonables por memoria, pero no estan validadas en la model card.
- GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Florence-2-large-STR | no disponible (hereda Florence-2-large) | no disponible | STR zero-shot con interfaz tipada | MIT (pesos), Apache-2.0 (codigo) | Hosted via `tysirai` |
| florence-community/Florence-2-large | no disponible en la informacion proporcionada | no disponible | VLM multitarea (incluye OCR/STR) | MIT | Pesos en Hugging Face |
| Otros modelos STR/VLM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante es contra el propio modelo base: este repositorio anade la interfaz tipada, el limite de 16 tokens y la normalizacion de salida, pero no mejora las capacidades del VLM subyacente. No se dispone de datos para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier mejora o regresion respecto a Florence-2-large se debe a la receta de decodificacion, no a nuevos pesos.
- El limite de 16 tokens nuevos restringe la salida a cadenas cortas; textos largos o parrafos quedaran truncados.
- La limpieza de `'.,\!?` en los extremos puede eliminar puntuacion legitima del texto reconocido.
- La model card advierte que las respuestas pueden variar segun dispositivo o version de libreria; la fidelidad solo se verifico en NVIDIA L4 con bfloat16.
- Riesgo de alucinacion inherente a un VLM generativo: puede producir texto plausible que no aparezca en la imagen; `text:clean` es una senal auxiliar, no una garantia.
- Sesgos: no documentados en la informacion proporcionada; al heredarse de Florence-2-large, aplican los del modelo base.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue del reconocimiento.
- Datos de entrenamiento no revelados, lo que dificulta evaluar procedencia y posibles sesgos del modelo base.
- Licencia MIT para los pesos y Apache-2.0 para el codigo, pero la licencia de los datos de entrenamiento queda sin declarar; conviene revisar la licencia de `florence-community/Florence-2-large` antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Repositorio del modelo: https://huggingface.co/tysirai/Florence-2-large-STR
- Pesos originales: https://huggingface.co/florence-community/Florence-2-large
- Paper de Florence-2: https://arxiv.org/abs/2311.06242

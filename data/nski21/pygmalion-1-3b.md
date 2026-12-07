# nski21/pygmalion-1.3b

## Resumen

Pygmalion 1.3B es un modelo de lenguaje conversacional de tipo proof-of-concept desarrollado por el usuario nski21 y publicado bajo el paraguas del proyecto PygmalionAI. Se trata de un fine-tuning del modelo base pythia-1.3b-deduped de EleutherAI, orientado especificamente a la generacion de dialogos con personajes (roleplay). El modelo se distribuye con licencia AGPL-3.0 y solo soporta ingles.

El modelo resuelve el problema de mantener conversaciones multi-turno con una persona definida por el usuario, empleando un formato de prompt estructurado que incluye una descripcion de personaje (persona), un historial de dialogo y el turno del usuario. Con 1.515.311.488 parametros (aproximadamente 1.300 millones, segun la arquitectura GPT-NeoX), es lo suficientemente pequeno como para ejecutarse en una unica GPU de 24 GB, lo que lo convierte en una opcion accesible para prototipado e investigacion.

Su relevancia actual es principalmente historica y educativa: representa una de las primeras iteraciones del ecosistema Pygmalion para modelos de roleplay de tamano reducido, y sirve como referencia para entender las tecnicas de fine-tuning conversacional aplicadas sobre modelos base tipo Pythia. No obstante, el propio autor advierte que el modelo no es apto para menores y que puede generar contenido explicito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only), base pythia-1.3b-deduped |
| Parametros totales | 1.515.311.488 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Pythia-1.3B soporta 2048 tokens, pero no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, GPTQ ni AWQ) |
| Idiomas soportados | en (ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tambien se referencia pytorch y tensorboard en los tags) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GPT-NeoX, un transformer decoder-only con atencion causal estandar, heredada directamente de pythia-1.3b-deduped de EleutherAI. No incorpora innovaciones arquitectonicas propias: el trabajo del autor consiste en un fine-tuning supervisado sobre el modelo base, sin que la model card mencione tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

El conjunto de datos de fine-tuning consistio en 56 MB de datos de dialogo recopilados de multiples fuentes, que incluyen conversaciones reales y parcialmente generadas por maquina. El entrenamiento se realizo con ColossalAI (una version ligeramente modificada de su ejemplo de fine-tuning para OPT) durante aproximadamente 11,4 millones de tokens, en 5440 pasos, sobre una unica GPU de 24 GB, con una duracion total de poco menos de 21 horas. No se detalla la composicion exacta del dataset ni si se aplicaron filtros de calidad o deduplicacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con capacidad de mantener contexto a partir del historial de dialogo incluido en el prompt.
- Interpretacion de personajes (roleplay) mediante un formato de prompt con seccion de persona, historial de dialogo y turno del usuario.
- Generacion de dialogos condicionada por ejemplos de conversacion incluidos en el historial, lo que permite guiar el estilo y el tono del personaje.
- Capacidad de producir contenido explicito (X-rated) en determinadas circunstancias, segun advierte el propio autor.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Prototipado de chatbots de personaje: el modelo puede generar respuestas coherentes en conversaciones multi-turno usando el formato de persona e historial, lo que permite construir demos de roleplay con una unica GPU de 24 GB.
- Investigacion sobre fine-tuning conversacional: sirve como caso de estudio reproducible de como adaptar un modelo base Pythia a dialogos con 56 MB de datos y 11,4 millones de tokens de entrenamiento.
- Generacion de dialogos para videojuegos o narrativa interactiva: el formato de persona e historial facilita integrar el modelo en motores de dialogo donde cada personaje tiene una ficha de personalidad definida.
- Experimentacion academica con modelos pequenos: su tamano (1.500 millones de parametros) permite ejecutar experimentos de evaluacion y ablacion en hardware de consumo o en una sola GPU de datacenter.
- Generacion de guiones y dialogos creativos: el modelo puede producir intercambios conversacionales de ficcion en ingles, utiles como borrador para escritura creativa.
- Pruebas de robustez y sesgos en modelos conversacionales: al ser un proof-of-concept con contenido explicito documentado, resulta util para estudiar comportamientos indeseados como repeticiones o salidas inapropiadas en entornos controlados de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3 GB para los pesos (1.515 millones de parametros a 2 bytes por parametro), mas memoria para el contexto y el estado de activaciones; en la practica, entre 4 y 6 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,5-2 GB para los pesos, mas overhead.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 0,8-1 GB para los pesos, mas overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; el entrenamiento original se realizo en una unica GPU de 24 GB. GPU de datacenter como A100 o H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090; tambien en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: al ser un modelo GPT-NeoX con pesos safetensors, es compatible con librerias como transformers, vLLM y TGI; para cuantizacion y ejecucion en CPU se requeriria convertir los pesos a GGUF, algo que no se documenta en la informacion disponible. El autor proporciona un notebook con interfaz Gradio para uso interactivo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Pygmalion 1.3B (nski21) | 1.515.311.488 | no disponible | AGPL-3.0 | en | Fine-tuning conversacional de pythia-1.3b-deduped; proof-of-concept |
| pythia-1.3b-deduped (EleutherAI) | ~1.300 millones | 2048 tokens | Apache-2.0 | en | Modelo base sin fine-tuning conversacional; suite de investigacion con checkpoints intermedios |
| Pygmalion 6B / 7B (PygmalionAI) | ~6.000-7.000 millones | no disponible en esta informacion | no disponible en esta informacion | en | Iteraciones posteriores del proyecto, de mayor tamano y presumiblemente mejor calidad conversacional |

La comparativa se limita a estos modelos porque la informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas de alternativas. No se dispone de resultados de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo no es apto para menores y que puede generar contenido explicito (X-rated) en determinadas circunstancias.
- Tendencia documentada a quedarse atascado repitiendo frases o incluso oraciones completas; el autor atribuye este comportamiento a los datos de entrenamiento.
- Riesgo de alucinacion y de respuestas incoherentes, propio de un modelo de 1.300 millones de parametros entrenado con un volumen reducido de datos (56 MB, 11,4 millones de tokens).
- Solo soporta ingles; no se documentan capacidades multilingues.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso comercial o la integracion en servicios en red puede requerir la publicacion del codigo fuente derivado. Es imprescindible revisar las condiciones antes de un despliegue en produccion.
- No se documenta la longitud de contexto efectiva del fine-tuning; el modelo base Pythia soporta 2048 tokens, pero el comportamiento conversacional mas alla de ese limite no esta garantizado.
- El formato de prompt es rigido (persona, historial, turno del usuario); desviarse de el degrada la calidad de las respuestas.
- No hay evidencia de evaluaciones de seguridad, sesgos o alineacion en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nski21/pygmalion-1.3b
- Modelo base pythia-1.3b-deduped: https://huggingface.co/EleutherAI/pythia-1.3b-deduped
- Repositorio ColossalAI: https://github.com/hpcaitech/ColossalAI
- Ejemplo de fine-tuning OPT de ColossalAI: https://github.com/hpcaitech/ColossalAI/blob/78509124d32b63b7fc36f6508e0576a326d51422/examples/language/opt/run_clm.py
- Notebook con interfaz Gradio de PygmalionAI: https://github.com/PygmalionAI/gradio-ui/blob/master/notebooks/GPU.ipynb

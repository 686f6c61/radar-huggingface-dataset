# tysirai/InternVL3-8B-Age

## Resumen

InternVL3-8B-Age es un modelo publicado por el usuario tysirai dentro de la plataforma TysirAI, que empaqueta el modelo multimodal InternVL3-8B de OpenGVLab para una tarea concreta: la estimacion de edad a partir de recortes de rostros alineados. No se trata de un modelo entrenado desde cero ni de un fine-tuning, sino de un grafo de inferencia que carga los pesos originales de OpenGVLab/InternVL3-8B-hf en un commit fijo y aplica un prompt especifico (age_integer_v1) con decodificacion greedy para extraer un entero de edad de la respuesta del VLM.

El modelo base, InternVL3, es un vision-language model de 8.000 millones de parametros desarrollado por OpenGVLab (Shanghai AI Laboratory), descrito en el paper arXiv:2504.10479 de 2025. InternVL3 combina un encoder visual con un modelo de lenguaje de la familia Qwen, y en esta ficha se utiliza exclusivamente en modo zero-shot para la tarea de edad, sin datos de entrenamiento adicionales declarados.

La relevancia de esta publicacion es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el tamano del repo es de 0.0 GB (los pesos no se copian, se cargan externamente) y los datos de entrenamiento estan sin revelar. Es util como ejemplo de empaquetado de tareas sobre TysirAI, pero no constituye una contribucion de modelado nueva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (InternVL3: encoder visual + LLM Qwen) |
| Parametros totales | 8.000 millones (modelo base InternVL3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (pesos cargados en bf16); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other (Qwen license) para pesos; Apache-2.0 para el codigo |
| Formato de pesos | safetensors (cargados desde OpenGVLab/InternVL3-8B-hf, commit 259a3b64) |

## Arquitectura y entrenamiento

El modelo subyacente es InternVL3-8B, un vision-language model que empareja un encoder visual con un modelo de lenguaje de la familia Qwen. La publicacion de tysirai no entrena ni ajusta los pesos: el grafo carga los pesos originales desde el repositorio de OpenGVLab en el commit 259a3b64a14623c0ec91a045cb43f7c5af5fa6af y ejecuta inferencia zero-shot con un prompt fijo (age_integer_v1), decodificacion greedy, un maximo de 8 tokens nuevos y pesos en bfloat16. La edad se obtiene como el primer entero de la respuesta; si la respuesta no contiene ningun numero, se cuenta como fallo y no se puntua.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que los datos de entrenamiento estan declarados como undisclosed. Tampoco se documentan innovaciones tecnicas adicionales en esta publicacion mas alla del empaquetado de la tarea.

## Capacidades

- Estimacion de edad a partir de recortes de rostros alineados, devolviendo un entero en el campo age:years.
- Salida auxiliar text:clean de tipo booleano que indica si la respuesta textual del modelo se considera limpia.
- Inferencia zero-shot sobre el VLM base, sin ajuste especifico para la tarea.
- Capacidades multimodales heredadas de InternVL3-8B (vision y lenguaje), aunque en este empaquetado solo se expone la tarea de edad.
- Soporte de tool calling / function calling: no disponible en esta interfaz.
- Soporte de agentes y razonamiento multi-paso: no disponible en esta interfaz.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): vision heredada del modelo base; no se documentan otras.

## Casos de uso

- Moderacion de edad en plataformas: el modelo recibe recortes de rostros alineados y devuelve una edad estimada que puede usarse como senal auxiliar en flujos de verificacion, siempre con supervision humana.
- Analitica demografica agregada: procesar lotes de caras para estimar distribuciones de edad en estudios de audiencia, con la salvedad de que la precision no esta documentada.
- Preprocesado en pipelines de reconocimiento facial: usar la edad estimada como metadato adicional junto a embeddings de identidad, aprovechando que la entrada es un recorte alineado.
- Investigacion en estimacion de edad: servir como linea base zero-shot de un VLM de 8B frente a modelos especializados, dado que el empaquetado fija prompt y decodificacion.
- Pruebas de integracion de TysirAI: validar el flujo de carga de pesos externos y la interfaz de slots (images de tipo face, salidas age:years y text:clean) en entornos de desarrollo.
- Filtrado previo en conjuntos de imagenes: descartar o etiquetar rostros por rango de edad antes de un procesamiento mas costoso, aceptando el riesgo de error del enfoque zero-shot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla de fidelidad del empaquetado (output age:years con atol 0 y rtol 0 sobre el conjunto fidelity), que mide reproducibilidad numerica del grafo, no precision de la estimacion de edad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 8.000 millones de parametros en bfloat16 requiere del orden de 16 GB solo para pesos, mas memoria para el encoder visual y el contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, GPUs de 24 GB o mas (A100, H100, RTX 4090) son las candidatas habituales.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bf16, aunque no esta confirmado en la documentacion.
- Opciones de despliegue: la interfaz documentada es la libreria tysirai (tysirai.load con hf://tysirai/InternVL3-8B-Age@v1); no se documentan vLLM, llama.cpp, Ollama ni TGI para este empaquetado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/InternVL3-8B-Age | 8.000 M | no disponible | Edad zero-shot sobre InternVL3-8B | other (Qwen license) | Hugging Face, 0 descargas |
| OpenGVLab/InternVL3-8B-hf | 8.000 M | no disponible | VLM general | other (Qwen license) | Hugging Face (modelo base) |
| Modelos especializados en estimacion de edad | no disponible | no disponible | Edad | variable | no disponible en la informacion |

La comparativa con alternativas especializadas en estimacion de edad no puede completarse con los datos disponibles.

## Limitaciones y advertencias

- Datos de entrenamiento no revelados (undisclosed), lo que impide auditar sesgos de edad, genero o etnia.
- Enfoque zero-shot: no hay evidencia publicada de precision en estimacion de edad; la tabla de fidelidad solo garantiza reproducibilidad del grafo.
- La salida se limita al primer entero de la respuesta; respuestas sin numero se cuentan como fallo y no se puntuan, lo que puede infraestimar el rendimiento real.
- La fidelidad se verifico en CUDA con caras dibujadas; un VLM puede responder de forma distinta en otra GPU o version de libreria.
- La entrada debe ser el recorte de rostro alineado del prefijo de protocolo; otras entradas pueden degradar el resultado.
- Licencia de pesos "other (Qwen license)": es necesario revisar los terminos de la licencia Qwen antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Riesgo de alucinacion inherente a los VLM: el modelo puede producir un entero plausible sin base visual solida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/InternVL3-8B-Age
- Pesos originales: https://huggingface.co/OpenGVLab/InternVL3-8B-hf
- Paper de InternVL3: arXiv:2504.10479 (Zhu et al., 2025)

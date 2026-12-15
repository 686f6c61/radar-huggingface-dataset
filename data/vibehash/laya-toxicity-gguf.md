# VibeHash/laya-toxicity-GGUF

## Resumen

laya-toxicity-GGUF es la version cuantizada en formato GGUF del modelo laya-toxicity, un clasificador de texto binario que determina si un comentario es aceptable ("fine") o toxico ("toxic") segun el corpus Civil Comments. Lo desarrolla el usuario VibeHash sobre la arquitectura Laya de Convai Innovations, un modelo de tipo "decision model" que evalua el prompt completo en un unico pase hacia adelante y devuelve una probabilidad para cada opcion de respuesta.

El modelo cuenta con aproximadamente 421 millones de parametros y se distribuye en dos ficheros GGUF (BF16 de 844 MB y Q8_0 de 449 MB) pensados para ejecutarse con llama.cpp mediante el endpoint `/v1/systemone`. Su relevancia practica reside en que permite desplegar un filtro de toxicidad determinista y de baja latencia en entornos locales o con CPU, aplicando un umbral de decision calibrado de 0,9729.

La ficha se centra en la variante GGUF; los resultados de evaluacion, la metodologia de medicion y las limitaciones detalladas se remiten a la model card del modelo base VibeHash/laya-toxicity.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Laya (modelo de decision de Convai Innovations; detalles internos no disponibles) |
| Parametros totales | 421.029.889 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en el modelo base (el modelo trunca a la longitud de entrenamiento); llama.cpp procesa el texto completo |
| Tipos de cuantizacion | BF16 (844 MB) y Q8_0 (449 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Laya, un modelo de Convai Innovations publicado bajo Apache 2.0, especializado en tareas de decision: en lugar de generar texto libre, evalua el estado (el texto de entrada) frente a una pregunta con opciones predefinidas y devuelve una distribucion de probabilidad sobre esas opciones en un solo forward pass. La variante GGUF se ha convertido con `convert_hf_to_gguf.py` (build b13269 de llama.cpp) y cuantizado con `llama-quantize`.

El entrenamiento del modelo base se realizo sobre el corpus Civil Comments para la tarea de clasificacion de toxicidad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card indica que los detalles de datos de entrenamiento figuran en el fichero `NOTICE` y en la model card del modelo base.

## Capacidades

- Clasificacion binaria de toxicidad: devuelve probabilidad para las opciones "fine" y "toxic" en un unico pase.
- Evaluacion de decision estructurada: el endpoint `/v1/systemone` acepta un estado (texto) y un objeto de preguntas con instrucciones, tipo "choice" y criterios.
- Aplicacion de umbral calibrado: el autor recomienda actuar solo cuando la probabilidad alcance o supere 0,9729 y derivar el resto a revision humana o a un fallback.
- Ejecucion local con llama.cpp: compatible con `llama-server` en CPU y GPU.
- Procesamiento por lotes: el prompt completo se evalua en un solo batch, por lo que conviene ajustar `-b` y `-ub` a la longitud maxima del texto.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Moderacion de comentarios en plataformas web: el modelo clasifica cada comentario como "fine" o "toxic" en un pase; aplicando el umbral 0,9729 se automatiza la moderacion de los casos claros y se escala el resto a revision humana.
- Filtrado previo en pipelines de ingest de datos: antes de entrenar modelos sobre comentarios de usuario, se descartan los textos toxicos para reducir ruido y riesgo en el dataset.
- Revision de contenido en foros y comunidades: integrado en el backend mediante llama.cpp, permite filtrar publicaciones en tiempo real con baja latencia y sin dependencia de APIs externas.
- Sistemas de alerta en atencion al cliente: clasificar mensajes entrantes para detectar abuso hacia agentes y activar protocolos de escalado.
- Analisis de toxicidad en investigacion social: clasificar grandes volumenes de comentarios (Civil Comments y similares) para estudios de incivilidad y discurso de odio, con resultados reproducibles al ejecutarse localmente.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse con llama.cpp en CPU, permite clasificar texto sensible sin enviar datos a servicios en la nube.
- Puerta de calidad en sistemas de generacion aumentada: filtrar respuestas o entradas toxicas antes de que lleguen a un LLM generativo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta una verificacion de equivalencia entre la version GGUF y el modelo original sobre los primeros 300 comentarios de entrenamiento retenidos de Civil Comments, evaluados con `llama-server` en CPU frente a `laya.load`:

| Comparacion | Coincidencia de respuesta | Diferencia de confianza (mediana) | Diferencia de confianza (maxima) |
|---|---|---|---|
| BF16 frente a original | 300 de 300 | 0,0001 | 0,06 |
| Q8_0 frente a original | 300 de 300 | 0,0001 | 0,06 |

Las diferencias que cambian una respuesta se producen en textos puntuados cerca de un empate. Ademas, el modelo base trunca a 512 tokens, mientras que llama.cpp lee el texto completo, por lo que pueden aparecer discrepancias en textos muy largos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,9 GB para BF16 y 0,5 GB para Q8_0, mas el espacio de activaciones y el contexto configurado.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU, como demuestra la verificacion del autor con `llama-server`.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) y en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`) con el endpoint `/v1/systemone`, build b13269 o posterior. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Configuracion recomendada: `llama-server -hf VibeHash/laya-toxicity-GGUF:Q8_0 -c 4096 -b 4096 -ub 4096`, ajustando el tamano de batch a la pregunta y al texto mas largo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A nivel estructural, la alternativa mas directa es el propio modelo base VibeHash/laya-toxicity en formato de pesos original, con el que la variante GGUF mantiene equivalencia casi total segun la verificacion del autor.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-toxicity-GGUF (este) | 421 M | 512 tokens (modelo base) | GGUF (BF16, Q8_0) | Apache 2.0 | Hugging Face, llama.cpp |
| laya-toxicity (base) | 421 M | 512 tokens | Pesos originales | Apache 2.0 | Hugging Face |
| Otros clasificadores de toxicidad | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo se entrena sobre Civil Comments, por lo que hereda los sesgos de dicho corpus.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las probabilidades pueden ser poco fiables en textos cercanos a un empate; el autor recomienda no actuar por debajo del umbral 0,9729.
- Limitacion de contexto: el modelo base trunca a 512 tokens; llama.cpp lee el texto completo, lo que puede generar discrepancias en textos muy largos respecto al modelo original.
- Idiomas: no se especifican idiomas soportados; el entrenamiento sobre Civil Comments sugiere predominio del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el fichero `NOTICE` con los datos de entrenamiento.
- Caveat de produccion: el umbral debe aplicarse manualmente, ya que llama.cpp devuelve las probabilidades sin umbralizar; ademas, la pregunta debe formularse exactamente como en `questions.json` (misma instruccion y mismas opciones en el mismo orden).
- Requiere una build reciente de llama.cpp (b13269 o posterior) para el endpoint `/v1/systemone`.
- El modelo no es generativo ni soporta tool calling, agentes o razonamiento multi-paso.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/VibeHash/laya-toxicity-GGUF
- Modelo base: https://huggingface.co/VibeHash/laya-toxicity
- Modelo Laya de Convai Innovations: https://huggingface.co/convaiinnovations/laya
- llama.cpp: https://github.com/ggml-org/llama.cpp

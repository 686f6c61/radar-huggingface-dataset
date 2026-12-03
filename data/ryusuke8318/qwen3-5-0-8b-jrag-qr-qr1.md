# ryusuke8318/Qwen3.5-0.8B-JRAG-QR-qr1

## Resumen

Qwen3.5-0.8B-JRAG-QR-qr1 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318. Se trata de un modelo especializado de muy pequeno tamano (873 millones de parametros) disenado especificamente para una tarea concreta dentro de un pipeline de generacion aumentada por recuperacion (RAG): la reescritura de la segunda pregunta en consultas de dos saltos sobre la Wikipedia en japones. El modelo actua como un "reescribidor" (qr1) que recibe una pregunta de segundo nivel junto con el nombre de entidad identificado en el primer nivel, y devuelve un JSON con la pregunta reescrita.

El modelo se ha entrenado mediante SFT (supervised fine-tuning) con LoRA sobre el modelo base y posteriormente se han fusionado los pesos. El conjunto de entrenamiento es un corpus sintetico de 2.020 ejemplos generados por reglas y codigo (sin generacion por LLM ni correccion manual), construido a partir de datasets de QA japoneses como JSQuAD, JaQuAD, JEMHopQA y auto-wiki-qa, todos ellos bajo licencias CC BY-SA. El modelo no incluye en el entrenamiento el conjunto de evaluacion ni los ficheros de preguntas del concurso.

Es relevante ahora porque ilustra un patron muy concreto y creciente: modelos pequenos y altamente especializados que se integran como componentes de un sistema mayor (en este caso, un pipeline RAG de dos etapas) en lugar de intentar resolver toda la tarea con un unico modelo grande. Su licencia Apache-2.0 y su reducido tamano lo hacen facilmente desplegable, aunque su utilidad queda acotada a la tarea para la que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tarea image-text-to-text / text-generation) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre datos en japones) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,87 mil millones de parametros. Sobre esta base se aplico un ajuste fino supervisado (SFT) con LoRA, cuyos pesos se fusionaron posteriormente en el modelo final. No se dispone de informacion sobre el rango de LoRA, la tasa de aprendizaje, el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de lo indicado en la model card.

El entrenamiento utilizo un corpus sintetico de 2.020 ejemplos de "cadenas" (preguntas de dos saltos) generadas mediante reglas y plantillas de codigo, sin intervencion de LLM ni correccion manual. Las fuentes de datos fueron JSQuAD (JGLUE), JaQuAD, JEMHopQA, cl-nagoya/auto-wiki-qa y el conjunto de chunks distribuido en el concurso, todos bajo licencias CC BY-SA. El modelo se entreno durante 3 epocas. La tarea es de formato estricto: la entrada es una pregunta de segundo nivel junto con el nombre de entidad identificado en el primer nivel, y la salida es un JSON con la forma `{"answer": <pregunta reescrita>, "chunk_id": null}`. No se dispone de informacion sobre si hubo RLHF, DPO u otras tecnicas de alineacion adicionales.

## Capacidades

- Reescritura de preguntas de segundo salto en consultas de dos etapas para RAG sobre Wikipedia en japones.
- Generacion de salida estructurada en JSON con el formato exacto esperado por el notebook de inferencia del concurso.
- Condicionamiento sobre el nombre de entidad identificado en la primera etapa de recuperacion.
- Generacion de texto y conversacion (heredadas del modelo base Qwen3.5-0.8B).
- Capacidad image-text-to-text heredada del modelo base (segun los tags del repositorio).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; el modelo cubre un unico paso dentro de un pipeline externo.
- Capacidades multilingues: no disponibles; el entrenamiento se realizo sobre datos en japones.
- Modo thinking: no disponible.

## Casos de uso

- Reescritura de consultas en pipelines RAG de dos saltos: el modelo recibe la pregunta de segundo nivel y la entidad del primer salto, y devuelve una consulta reescrita lista para el recuperador. Es su proposito principal y el unico para el que fue entrenado.
- Componente de un sistema de busqueda sobre Wikipedia japonesa: se integra como paso intermedio entre la primera recuperacion y la segunda, mejorando la precision de la consulta antes de lanzar la busqueda final.
- Generacion de consultas estructuradas en JSON: al devolver siempre el mismo esquema, se puede encadenar directamente con parsers y validadores sin post-procesado complejo.
- Prototipado rapido de pipelines RAG en entornos con recursos limitados: con menos de 1.000 millones de parametros, se puede desplegar en GPU de consumo para experimentar con arquitecturas de dos etapas.
- Investigacion sobre descomposicion de preguntas: sirve como referencia de como un modelo pequeno especializado puede resolver una subtarea concreta de razonamiento multi-salto sin necesidad de un LLM grande.
- Educacion y docencia: ejemplo practico de fine-tuning con LoRA sobre un modelo base pequeno para una tarea de formato estricto, util en cursos de NLP y RAG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en precision completa (fp32), alrededor de 0,9 GB en fp16/bf16 y en torno a 0,5 GB en cuantizacion de 4 bits. Estimaciones basadas en el numero de parametros; no confirmadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; A100, H100 o RTX 4090 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers (libreria indicada en el repositorio), vLLM, llama.cpp, Ollama y TGI (compatibilidad no confirmada por el autor, pero el formato safetensors es compatible con el ecosistema transformers).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-QR-qr1 | 873 M | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | apache-2.0 | Hugging Face |
| Modelos especializados en reescritura de consultas para RAG | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa de rendimiento con alternativas de la misma categoria. El modelo base Qwen/Qwen3.5-0.8B es la referencia natural, ya que este ajuste parte de el y solo modifica su comportamiento para la tarea de reescritura.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de reescritura de preguntas de segundo salto en japones, su rendimiento no esta garantizado y probablemente degrade respecto al modelo base.
- Entrenamiento exclusivamente sobre datos sinteticos generados por reglas: puede no generalizar a distribuciones de preguntas reales distintas de las plantillas usadas.
- Sesgos conocidos: no disponibles; al entrenarse sobre datasets de QA japoneses, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: el modelo puede generar preguntas reescritas que no correspondan semanticamente a la consulta original, especialmente con entidades poco frecuentes.
- Limitaciones de contexto o idioma: no se dispone de informacion sobre la longitud de contexto; el entrenamiento se realizo en japones, por lo que el uso en otros idiomas no esta soportado.
- Restricciones de licencia: el modelo se distribuye bajo Apache-2.0, pero los datasets de entrenamiento (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa) estan bajo CC BY-SA 3.0/4.0, lo que puede imponer obligaciones de atribucion y compartir-igual sobre los datos derivados.
- Para produccion: conviene validar el formato JSON de salida con un parser estricto y monitorizar la tasa de reescrituras invalidas; el modelo no incluye mecanismos de alineacion adicionales mas alla del SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-QR-qr1
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/

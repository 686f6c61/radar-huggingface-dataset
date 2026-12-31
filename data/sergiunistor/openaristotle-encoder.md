# SergiuNistor/openaristotle-encoder

## Resumen

OpenAristotle Encoder es un conjunto de adaptadores LoRA publicados por SergiuNistor sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, orientados a un flujo neuro-simbolico de representacion de conocimiento y razonamiento. En lugar de un unico modelo generalista, el repositorio agrupa pares de adaptadores por dataset: un `corpus_encoder` que transforma pasajes de texto en hechos y reglas Prolog, y un `query_writer` que busca esos hechos por palabra clave y redacta una clausula Prolog capaz de responder a la pregunta.

La propuesta es relevante para investigadores interesados en razonamiento simbolico asistido por LLM, ya que separa la extraccion de conocimiento de la resolucion de la consulta y delega la inferencia final en un motor Prolog. Se distribuyen cuatro pares de adaptadores entrenados sobre WikiTennis, MuSiQue, 2WikiMultiHopQA y MoreHopQA, todos con rango 32 y alfa 64, entrenados con SFT y refinados con GRPO.

El repositorio ocupa 2,1 GB, se distribuye bajo licencia MIT y emplea formato safetensors con la libreria PEFT. La fecha de creacion y ultima actualizacion es el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptadores LoRA de rango 32 sobre un modelo base de 4B; el repositorio pesa 2,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion del modelo base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores LoRA, libreria peft) |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA de rango 32 y alfa 64 aplicado sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros de la familia Qwen3 en su variante instruct. El entrenamiento combina una fase de supervised fine-tuning (SFT) seguida de optimizacion con GRPO (Group Relative Policy Optimization).

El flujo neuro-simbolico divide el trabajo en dos roles. El `corpus_encoder` convierte pasajes textuales en hechos y reglas Prolog, y el `query_writer` realiza una busqueda por palabra clave sobre esos hechos y genera una unica clausula Prolog como respuesta. Los adaptadores se han especializado por dataset: WikiTennis, MuSiQue, 2WikiMultiHopQA y MoreHopQA, lo que implica que su comportamiento esta calibrado para la estructura de preguntas y corpus de cada conjunto.

## Capacidades

- Transformacion de pasajes textuales en hechos y reglas Prolog mediante el adaptador `corpus_encoder`.
- Generacion de consultas Prolog a partir de preguntas en lenguaje natural mediante el adaptador `query_writer`.
- Busqueda por palabra clave sobre la base de hechos generada antes de construir la clausula.
- Razonamiento simbolico delegado en un motor Prolog para responder preguntas.
- Soporte de question answering sobre corpus de tipo WikiTennis, MuSiQue, 2WikiMultiHopQA y MoreHopQA.
- Herencia de las capacidades de generacion de texto del modelo base Qwen3-4B-Instruct-2507 (no detalladas en la informacion disponible).
- Adaptadores especializados por dataset, lo que permite seleccionar el par adecuado al dominio.

## Casos de uso

- Razonamiento multi-salto sobre MuSiQue: se carga el par `musique/corpus_encoder` y `musique/query_writer` para convertir los documentos del corpus en hechos Prolog y generar consultas que un motor Prolog resuelve encadenando varios saltos.
- Preguntas de comparacion y multi-entidad sobre 2WikiMultiHopQA: el flujo permite extraer relaciones entre entidades en hechos Prolog y responder preguntas que requieren combinar informacion de multiples articulos.
- Analisis de dominio deportivo con WikiTennis: el par `tennis/` transforma fichas y trayectorias de tenistas en reglas Prolog consultables, utiles para consultas estructuradas sobre resultados y estadisticas.
- Evaluacion de metodologias neuro-simbolicas: el repositorio incluye un script `eval.py` para reproducir experimentos por dataset, util en investigacion comparativa frente a pipelines de RAG clasico.
- Base de conocimiento auditable en produccion: al materializar el conocimiento como hechos y reglas Prolog, es posible inspeccionar el razonamiento paso a paso, algo ventajoso en sectores que exigen trazabilidad.
- Generacion de reglas para sistemas expertos: el `corpus_encoder` puede reutilizarse como extractor de reglas Prolog a partir de documentacion tecnica antes de validacion humana.
- Integracion con agentes: el flujo encaja en arquitecturas de agentes que necesitan consultar una base simbolica, en linea con los proyectos OpenAristotle y Agent Knowledge Protocol enlazados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio contiene adaptadores LoRA (2,1 GB) y requiere cargar el modelo base Qwen3-4B-Instruct-2507, para el que no se especifica cuantizacion.
- GPU recomendadas: no disponibles; el modelo base de 4B parametros es compatible con GPU de gama alta de consumo, aunque no se detalla en la informacion.
- Compatibilidad con consumer GPU: no confirmada en la informacion disponible.
- Opciones de despliegue: PEFT sobre el modelo base; el autor proporciona un flujo de evaluacion con `hf download` y `eval.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada corresponde a un conjunto de adaptadores especializados y no incluye datos comparativos con otros modelos o sistemas neuro-simbolicos.

## Limitaciones y advertencias

- Especializacion por dataset: los adaptadores se han entrenado para WikiTennis, MuSiQue, 2WikiMultiHopQA y MoreHopQA, por lo que su uso fuera de esos dominios no esta validado.
- Dependencia del modelo base: el rendimiento final depende de Qwen/Qwen3-4B-Instruct-2507, cuyos requisitos y cuantizaciones no se detallan.
- Idiomas soportados no disponibles: no hay informacion sobre cobertura multilingue.
- Longitud de contexto no disponible: no se especifica la ventana maxima soportada.
- Riesgo de alucinacion: aunque el razonamiento final se delega en Prolog, la fase de extraccion de hechos y de generacion de consultas puede introducir errores que propaguen resultados incorrectos.
- Estado del repositorio: con 0 descargas y 0 likes en el momento de la consulta, se trata de un artefacto reciente sin validacion externa publicada.
- Sin benchmarks publicados en la informacion disponible, no es posible verificar su calidad frente a alternativas.
- Licencia MIT: permisiva para uso comercial, siempre que se conserve el aviso de copyright; se recomienda revisar la licencia del modelo base Qwen3-4B-Instruct-2507.
- Incertidumbre sobre la documentacion: la referencia al paper enlazado y los detalles de entrenamiento (SFT mas GRPO) provienen unicamente de la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SergiuNistor/openaristotle-encoder
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/SergiuNistor/openaristotle-encoder-data
- Paper: https://www.alphaxiv.org/abs/2612.towards-fully-symbolic-knowledge-representation-and-reasoning-with-llms
- Codigo de entrenamiento y evaluacion: https://github.com/SergiuDeveloper/openaristotle-encoder
- Proyecto relacionado OpenAristotle: https://github.com/SergiuDeveloper/OpenAristotle
- Agent Knowledge Protocol: https://agent-knowledge-protocol.com

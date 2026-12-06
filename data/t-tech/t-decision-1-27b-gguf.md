# t-tech/T-Decision-1-27B-GGUF

## Resumen

T-Decision-1-27B-GGUF es la version cuantizada en formato GGUF del modelo T-Decision-1-27B, desarrollado por t-tech. No es un modelo generativo al uso, sino un "decision model" disenado para recibir un contexto y una o varias preguntas y devolver una salida estructurada: seleccion de una opcion entre varias, respuesta si/no con probabilidad asociada, o puntuacion de una respuesta segun una rubrica. La familia comparte un mismo formato de entrada y salida en cinco tamanos distintos.

El modelo se orienta a tareas de clasificacion, reranking, enrutamiento (routing), seleccion de herramientas y evaluacion calibrada, con soporte multimodal (texto e imagen) y salida tipada estructurada. Esta pensado para los idiomas ruso e ingles, y su licencia Apache 2.0 facilita la integracion en productos comerciales.

La relevancia actual del modelo radica en su enfoque: en lugar de competir en generacion abierta, se especializa en producir decisiones calibradas y estructuradas, lo que lo hace adecuado para pipelines de agentes, sistemas de moderacion, evaluacion automatica y orquestacion de herramientas. La version GGUF permite ejecutarlo con llama.cpp en hardware mas modesto que los pesos completos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion bidireccional (bidirectional-attention), orientado a decision/classification; tag qwen3.8 en la model card |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no detalladas en la informacion disponible); generado con imatrix |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 93,4 GB); modelo base en safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un decision model con atencion bidireccional, lo que lo diferencia de los transformers causales habituales: la atencion bidireccional permite que cada token del contexto atienda a todo el contexto, algo coherente con tareas de clasificacion, reranking y evaluacion donde la representacion global importa mas que la generacion autoregresiva. El tag "qwen3.8" sugiere una base derivada de la familia Qwen, aunque la informacion disponible no detalla la composicion exacta del entrenamiento.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona calibracion (calibration) y salida estructurada tipada (image-text-to-typed-output) como caracteristicas del diseno, y la version GGUF se genero con imatrix, tecnica de cuantizacion que optimiza la matriz de importancia para preservar calidad en precisiones reducidas.

## Capacidades

- Seleccion de opcion: dado un contexto y una lista de opciones, el modelo elige la mas adecuada.
- Respuesta si/no con probabilidad: devuelve una decision binaria acompanada de una probabilidad calibrada.
- Puntuacion por rubrica: evalua una respuesta segun criterios definidos y asigna una puntuacion.
- Clasificacion y reranking: ordena candidatos o asigna etiquetas a textos.
- Enrutamiento (routing) y seleccion de herramientas (tool-selection): decide que herramienta o accion corresponde a una peticion.
- Multimodal: procesa imagen y texto combinados (tag image-text-to-typed-output, vision).
- Salida estructurada tipada: produce resultados en formato estructurado y tipado.
- Soporte bilingue ruso-ingles.
- Compatible con llama.cpp y con endpoints compatibles (endpoints_compatible).

## Casos de uso

- Moderacion de contenido: clasificar comentarios o publicaciones en categorias de toxicidad, NSFW o temas sensibles, aprovechando las capacidades de clasificacion y los bancos de evaluacion del modelo en estas areas.
- Enrutamiento de peticiones en agentes: decidir que herramienta, skill o subagente debe atender una consulta entrante, gracias a su capacidad de tool-selection y routing.
- Reranking en busqueda y RAG: reordenar documentos candidatos recuperados por un buscador vectorial segun su relevancia para la consulta, con salida calibrada.
- Evaluacion automatica de respuestas: puntuar respuestas de otros modelos segun una rubrica, util para pipelines de evaluacion y control de calidad.
- Clasificacion de documentos empresariales: etiquetar tickets, correos o resenas por categoria, sentimiento o intencion, con soporte de salida estructurada.
- Deteccion de PII y datos sensibles: identificar y clasificar entidades personales en textos, apoyandose en las tareas de token BIO y PII incluidas en su indice de evaluacion.
- Decisiones binarias calibradas en produccion: aprobar o rechazar solicitudes con una probabilidad asociada, integrable en flujos automatizados.

## Benchmarks y rendimiento

La model card describe el "T Decision Index", con 52 bancos de prueba en ruso y 54 en ingles, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, routing y clasificacion, retrieval y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, seguridad y politica). Sin embargo, en la informacion proporcionada no se incluyen los valores numericos de los resultados de estos bancos.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~26,9 mil millones de parametros, una cuantizacion Q4 requiere aproximadamente 15-16 GB de VRAM; Q5 en torno a 18-19 GB; Q8 alrededor de 28-29 GB. Los valores exactos dependen de la variante GGUF concreta, no detallada en la informacion disponible.
- GPU recomendadas: para cuantizaciones altas, A100 40/80 GB o H100; para Q4/Q5, RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden ser suficientes.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas para cuantizaciones Q4/Q5; en GPUs de 16 GB podria requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y servidores compatibles con endpoints; el tag endpoints_compatible indica compatibilidad con APIs de inferencia estandar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Decision-1-27B-GGUF | ~26,9 B | no disponible | Decision, clasificacion, reranking, multimodal | Apache 2.0 | GGUF en Hugging Face |
| Modelos generativos de ~27 B (p. ej. familia Qwen de ese tamano) | ~27 B | variable | Generacion abierta | variable | safetensors/GGUF |
| Clasificadores especializados (BERT/RoBERTa) | 0,1-0,4 B | 512 tokens tipico | Clasificacion pura | variable | amplia |

La comparativa directa con modelos de decision especializados no esta disponible en la informacion proporcionada. Frente a clasificadores pequenos, T-Decision-1-27B ofrece mayor capacidad de razonamiento y multimodalidad a costa de un consumo de recursos mucho mayor; frente a modelos generativos del mismo tamano, se distingue por su salida estructurada y calibrada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datos publicos rusos e ingleses, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: aunque orientado a decisiones, un modelo de este tamano puede producir salidas erroneas o mal calibradas en dominios fuera de su distribucion de entrenamiento.
- Limitaciones de idioma: solo ruso e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no se especifica, lo que impide planificar casos de uso con documentos muy largos.
- Licencia: Apache 2.0 permite uso comercial, pero la model card advierte que la responsabilidad de incorporar el modelo a soluciones industriales o comerciales recae en quien lo despliega, y que el usuario debe supervisar y ajustar el modelo para cumplir estandares eticos y de seguridad.
- Produccion: conviene validar la calibracion de las probabilidades en el dominio concreto antes de usarlas para decisiones automatizadas criticas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/t-tech/T-Decision-1-27B-GGUF
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-27B

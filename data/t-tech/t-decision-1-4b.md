# t-tech/T-Decision-1-4B

## Resumen

T-Decision-1-4B es un modelo de decisión desarrollado por t-tech (T-Bank), un fine-tune del modelo base Qwen/Qwen3.5-4B orientado especificamente a tareas de clasificacion, enrutamiento y puntuacion estructurada. A diferencia de los modelos generativos convencionales, su proposito es recibir un contexto y una o varias preguntas, y devolver una opcion seleccionada, una respuesta si/no con probabilidad asociada, o una puntuacion segun una rubrica. Forma parte de la familia T-Decision-1, que comparte formato de entrada y salida entre cinco tamanos distintos.

El modelo esta especializado en ruso e ingles, y su diseno prioriza la calibracion de probabilidades y la salida estructurada tipada, lo que lo hace adecuado para integrarse como componente de decision dentro de pipelines mas amplios (routing de herramientas, reranking, moderacion, evaluacion automatica). Incorpora atencion bidireccional, una eleccion arquitectonica coherente con tareas de clasificacion y comprension, donde el contexto completo esta disponible antes de emitir la decision.

Con 5.174.964.736 parametros reales en safetensors (superiores a los 4B nominales del nombre, probablemente por el componente de vision y cabezas adicionales) y licencia Apache 2.0, el modelo se posiciona como una alternativa open source para sustituir clasificadores especializados o llamadas a LLM generativos en tareas de decision acotadas, con menor coste y mayor consistencia de formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con atencion bidireccional (fine-tune de Qwen/Qwen3.5-4B) |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); no se detallan otras cuantizaciones oficiales |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante fine-tune supervisado para tareas de decision. La model card destaca el uso de atencion bidireccional, lo que implica que el modelo procesa el contexto completo sin enmascaramiento causal, un enfoque habitual en clasificadores y modelos de reranking donde la salida depende de toda la secuencia de entrada. El tag `qwen3_5` y la referencia al modelo base confirman la arquitectura subyacente de la familia Qwen3.5.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona explicitamente capacidades de calibracion y salida estructurada tipada, lo que sugiere un entrenamiento orientado a producir distribuciones de probabilidad bien calibradas y respuestas en formatos tipados (seleccion de opcion, si/no con probabilidad, puntuacion por rubrica). No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Seleccion de opcion entre un conjunto de candidatos dado un contexto.
- Respuesta si/no con probabilidad calibrada asociada.
- Puntuacion de respuestas segun una rubrica definida.
- Clasificacion de texto en multiples dominios (emociones, toxicidad, sentimiento, temas sensibles, PII, etc.).
- Reranking de pares contexto-respuesta o consulta-documento.
- Enrutamiento y seleccion de herramientas (tool selection) en pipelines de agentes.
- Procesamiento multimodal imagen-texto (tag `vision` y `image-text-to-typed-output`).
- Salida estructurada tipada orientada a integracion programatica.
- Capacidades multilingues limitadas a ruso e ingles.

## Casos de uso

- Enrutamiento de consultas en sistemas de atencion al cliente: dado un mensaje de usuario, el modelo selecciona la categoria o el flujo de atencion adecuado entre opciones predefinidas, aprovechando su capacidad de clasificacion calibrada para decidir con umbrales de confianza.
- Seleccion de herramientas en agentes: en un pipeline con multiples tools disponibles, el modelo recibe el contexto de la conversacion y las descripciones de las herramientas y devuelve cual invocar, sustituyendo llamadas a LLM generativos de mayor coste.
- Reranking en busqueda y recuperacion: dado un conjunto de documentos candidatos y una consulta, el modelo puntua la relevancia de cada par, mejorando el orden final antes de presentar resultados al usuario.
- Moderacion de contenido en ruso e ingles: clasificacion de toxicidad, discurso de odio, temas sensibles y contenido NSFW, con probabilidad asociada para ajustar umbrales de bloqueo o revision humana.
- Evaluacion automatica de respuestas generadas: puntuacion segun rubrica de respuestas de un LLM en entornos de evaluacion o control de calidad, con salida estructurada que facilita el agregado y la auditoria.
- Deteccion de PII y clasificacion de entidades sensibles: el modelo puede etiquetar tokens o fragmentos con categorias de informacion personal para pipelines de anonimizacion previos a almacenamiento o envio a terceros.
- Analisis de sentimiento y emociones en resenas: clasificacion de resenas de producto o servicio en ruso, con intensidad emocional y polaridad, para dashboards de voz del cliente.
- Filtrado y clasificacion de documentos medicos o legales: uso en tareas de dominio especifico (RuMedBench, LegalBench-RU) para triaje o categorizacion de documentos antes de su procesamiento posterior.

## Benchmarks y rendimiento

La model card define el "T Decision Index", con 52 bancos de prueba en ruso y 54 en ingles, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificacion, recuperacion y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, seguridad y politica). Sin embargo, en la informacion proporcionada no se incluyen los valores numericos de dichos indices ni resultados comparativos con otros modelos.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 10-11 GB solo para pesos, mas overhead de activaciones y cache, por lo que se recomienda un minimo de 16 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para uso individual o desarrollo.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM en bf16; con cuantizacion a 8 bits o 4 bits (si se generan pesos GGUF/AWQ) cabria en GPUs de 8-12 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: la model card menciona sglang y vLLM como frameworks soportados; tambien seria desplegable via TGI o llama.cpp si se generan pesos compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-4B | 5.174.964.736 | no disponible | ru, en | Apache 2.0 | Decision, clasificacion, reranking, vision |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | multilingue | no disponible en esta ficha | Generativo generalista |
| Clasificadores especializados (p. ej. ruBERT-based) | 100-300M tipicamente | 512 tokens tipicamente | ru | variable | Clasificacion de una sola tarea |

La comparativa con alternativas directas de la misma categoria (modelos de decision multi-tarea) no esta disponible en la informacion proporcionada. Frente al modelo base Qwen3.5-4B, T-Decision-1-4B sacrifica generacion abierta a cambio de salida estructurada y calibracion; frente a clasificadores especializados, ofrece cobertura multi-tarea con un unico modelo y soporte multimodal.

## Limitaciones y advertencias

- Solo soporta ruso e ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- La model card advierte explicitamente que los usuarios son responsables del entrenamiento adicional y la supervision necesarios para cumplir estandares eticos y de seguridad; el despliegue en soluciones industriales o comerciales recae en quien lo integra.
- Riesgo de alucinacion en tareas fuera de su dominio de decision, especialmente si se usa como modelo generativo en lugar de clasificador.
- No se documentan sesgos conocidos, pero al entrenarse sobre datasets publicos rusos e ingleses puede heredar sesgos de esas fuentes.
- La longitud de contexto no esta especificada, lo que limita la planificacion de casos con documentos largos.
- No se detallan cuantizaciones oficiales; el uso en hardware limitado requiere generar pesos cuantizados por cuenta propia, con posible perdida de calibracion.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento normativo y etico recae en el desplegador.
- El numero de parametros reales (5.17B) difiere del nominal del nombre (4B), lo que puede afectar a estimaciones de VRAM y throughput si se asumen los 4B.

## Enlaces

- Hugging Face: https://huggingface.co/t-tech/T-Decision-1-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

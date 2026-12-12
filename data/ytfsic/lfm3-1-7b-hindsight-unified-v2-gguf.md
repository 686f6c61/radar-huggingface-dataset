# ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF

## Resumen

LFM3-1.7B-Hindsight-Unified-v2-GGUF es la cuantizacion en formato GGUF del modelo ytfsic/LFM3-1.7B-Hindsight-Unified-v2, un ajuste fino de un modelo Liquid AI de 1.700 millones de parametros orientado especificamente a la memoria de agentes de IA locales. El modelo esta disenado para integrarse con el framework Hindsight y cubrir cuatro funciones de memoria: Retain (extraccion de hechos y entidades), Consolidation (fusion de memorias), Mental Models (actualizacion de modelos mentales) y Reflect (respuestas basadas en memorias). Su proposito es sustituir al modelo de frontera en las tareas de sintesis de memoria sin tocar los modelos de embedding, recuperacion, reranking o decision ya existentes.

El modelo es bilingue ingles-portugues, admite salida estructurada en JSON con esquemas y soporta tool calling. Se distribuye bajo licencia LFM1.0 (licencia "other" en Hugging Face) y esta disponible en cuantizaciones Q8_0 (1,846 GB) y Q6_K (1,428 GB), ademas de variantes MLX, BF16 safetensors y ONNX BF16 en repositorios separados. El checkpoint base declara 1.728.801.600 parametros reales en safetensors.

La relevancia actual radica en que permite ejecutar localmente un subsistema de memoria de agentes con un modelo pequeno, reduciendo la dependencia de APIs de frontera y el coste por token. Segun la model card, en 200 comparaciones de sintesis frente a un modelo de frontera, la cuantizacion Q8_0 obtuvo 105 victorias, 51 empates y 44 derrotas, con mejor rendimiento en la redaccion de consultas de busqueda y en la llamada a recall, y peor en el acortamiento de respuestas y la fusion de memorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Liquid AI LFM3; detalles de arquitectura no especificados en la informacion) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; el ejemplo de despliegue usa `-c 4096` como prueba de humo |
| Tipos de cuantizacion | Q8_0 (1,846 GB), Q6_K (1,428 GB); tambien MLX 8-bit, MLX 6-bit mixto, BF16 safetensors y ONNX BF16 en repositorios separados |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | LFM1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (repositorio principal); safetensors BF16 y ONNX BF16 en repositorios alternativos |

## Arquitectura y entrenamiento

No se detalla en la informacion proporcionada la arquitectura interna del modelo base ni la composicion exacta del dataset de ajuste fino. El modelo deriva de un checkpoint Liquid AI (familia LFM3) de 1.700 millones de parametros, sobre el que se ha aplicado un ajuste especifico para tareas de memoria de agentes dentro del framework Hindsight. El autor lo describe como un modelo "unificado" que cubre Retain, Consolidation, Mental Models y Reflect en un unico checkpoint.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta el uso de salida estructurada con esquemas JSON y la integracion con tool calling, lo que sugiere un entrenamiento orientado a generar respuestas validas contra esquemas y a invocar funciones de recuperacion de memoria. El despliegue de referencia emplea llama.cpp build b12774 con LLGuidance habilitado para restringir la generacion a esquemas JSON, y un formato de razonamiento "deepseek" con etiquetas think desactivables mediante `enable_thinking:false`.

## Capacidades

- Extraccion de hechos y entidades (Retain) a partir de conversaciones, con salida JSON estructurada.
- Consolidacion de memorias: fusion y deduplicacion de recuerdos almacenados.
- Actualizacion de modelos mentales (Mental Models) del agente.
- Reflect: respuesta a preguntas a partir de la memoria acumulada, incluyendo la generacion de consultas de busqueda y la llamada a recall.
- Tool calling y function calling para integrarse en el pipeline de memoria.
- Salida estructurada validada contra JSON Schema mediante LLGuidance.
- Capacidades bilingues en ingles y portugues.
- Modo de razonamiento configurable (etiquetas think), desactivable por peticion.
- Atribucion de hablante y manejo de correcciones en la extraccion de hechos (con limitaciones segun la cuantizacion).

## Casos de uso

- Memoria a largo plazo de agentes conversacionales: el modelo extrae hechos y entidades de cada turno (Retain) y los almacena en la base de memoria del agente, de modo que conversaciones futuras recuperan contexto sin reenviar todo el historial.
- Consolidacion periodica de memoria: ejecutado en lote, fusiona memorias duplicadas o contradictorias y actualiza los modelos mentales del agente, reduciendo el ruido en la recuperacion.
- Generacion de consultas de busqueda para recall: el modelo redacta las consultas que el sistema de recuperacion usara para localizar memorias relevantes; segun la model card es su tarea mas fuerte frente al modelo de frontera.
- Asistentes personales locales y privados: al ejecutarse en llama.cpp, Ollama o LM Studio, permite mantener la memoria del usuario en local sin enviar datos a APIs externas.
- Extraccion de informacion estructurada en pipelines de datos: convierte texto libre en JSON validado (hechos, entidades, relaciones) para ingesta en bases de datos o grafos de conocimiento.
- Agentes multilingues en ingles y portugues: cubre flujos de atencion o documentacion en ambos idiomas manteniendo un unico modelo de memoria.
- Prototipado de sistemas de memoria de agentes: su tamano permite iterar en portatiles y estaciones de trabajo consumer antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| 200 comparaciones de sintesis Hindsight frente a modelo de frontera (Q8_0) | 105 victorias, 51 empates, 44 derrotas |
| Pantalla corta de 120 casos (Q8_0) | 110 de 120 |
| Pantalla corta de 120 casos (Q4_K_M) | 111 de 120 (pero fallo un caso de atribucion de hablante que Q8_0 si supero) |
| 24 pruebas estrictas de Retain (Q8_0) | 20 superadas |
| 24 pruebas estrictas de Retain (Q6_K) | 19 superadas |
| 24 pruebas estrictas de Retain (Q5_K_M) | 18 superadas |
| 24 pruebas estrictas de Retain (Q4_K_M) | 19 superadas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere aproximadamente 1,9 GB de pesos; Q6_K aproximadamente 1,5 GB. Con cache KV y overhead del runtime, el consumo total en GPU se situa en torno a 2,5-4 GB segun contexto y batch.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM puede alojar Q8_0; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradas. El ejemplo de referencia usa CPU (`-ngl 0`).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1660 6 GB en adelante), y tambien en CPU.
- Opciones de despliegue: llama.cpp (build con soporte LFM3 y LLGuidance, referencia b12774), Ollama, LM Studio, MLX en Apple Silicon, ONNX Runtime en CPU y Transformers con safetensors BF16.
- Latencia y throughput: no disponibles de forma numerica; el modelo es de 1,7B parametros, por lo que la inferencia en CPU es viable y en GPU consumer es de baja latencia, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-1.7B-Hindsight-Unified-v2-GGUF | 1,7B | no disponible | en, pt | LFM1.0 | GGUF, safetensors, ONNX |
| Modelo de frontera usado como referencia en la model card | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de memoria de agentes de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar contra el modelo de frontera no identificado usado en las 200 comparaciones de sintesis. No se dispone de datos de otros modelos comparables de la misma categoria para completar la tabla.

## Limitaciones y advertencias

- El modelo solo soporta ingles y portugues; no se ha validado su comportamiento en castellano ni en otros idiomas.
- La cuantizacion agresiva degrada habilidades especificas: Q4_K_M fallo un caso de atribucion de hablante que Q8_0 supero, pese a obtener una puntuacion global similar en la pantalla corta. El autor recomienda partir de Q8_0.
- En Retain, el autor advierte de revisar los hechos propuestos antes de guardarlos en una base de memoria real; el ejemplo de la model card impone "exactamente un hecho" solo con fines de prueba y no debe copiarse a un banco en produccion.
- Riesgo de alucinacion en la extraccion y consolidacion de hechos: al generar JSON estructuralmente valido, un hecho incorrecto puede pasar desapercibido si solo se valida el esquema.
- El modelo es mas debil en el acortamiento de respuestas y en la fusion de memorias que en la generacion de consultas y la llamada a recall, segun las comparaciones del autor.
- Requiere una build de llama.cpp con soporte LFM3 y LLGuidance para el modo de salida estructurada de referencia; otras builds pueden no reproducir el comportamiento documentado.
- Licencia LFM1.0: es necesario revisar los terminos del archivo LICENSE del repositorio antes de un uso comercial, ya que se etiqueta como "other".
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion externa es practicamente nula.
- El contexto de despliegue documentado en el ejemplo es de 4096 tokens y solo para prueba de humo; no se especifica la longitud de contexto real soportada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF
- Checkpoint base (BF16 safetensors): https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2
- Variante MLX 8-bit: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit
- Variante MLX 6-bit mixta: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed
- Variante ONNX BF16: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16
- Coleccion Hindsight Unified v2: https://huggingface.co/collections/ytfsic/hindsight-unified-v2-6b1da37e09012bdd9f220a5c
- Framework Hindsight: https://github.com/hindsightai/hindsight
- Guia de despliegue (DEPLOYMENT.md): https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF/blob/main/DEPLOYMENT.md
- Foro de discusion: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2/discussions
- Paper referenciado arxiv:2612.00514: https://arxiv.org/abs/2612.00514
- Paper referenciado arxiv:2512.12818: https://arxiv.org/abs/2512.12818

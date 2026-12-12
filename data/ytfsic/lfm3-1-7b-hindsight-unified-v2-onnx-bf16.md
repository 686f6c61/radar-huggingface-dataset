# ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16

## Resumen

LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16 es una exportación a formato ONNX con pesos en BF16 del modelo LFM3-1.7B-Hindsight-Unified-v2, un ajuste fino del modelo base LiquidAI LFM3 de 1.700 millones de parámetros orientado específicamente a la memoria de agentes de IA locales. Lo publica el usuario ytfsic sobre la pila Hindsight, un sistema de memoria a largo plazo para agentes que necesita extraer hechos y entidades (Retain), consolidar recuerdos, actualizar modelos mentales y responder consultas a partir de la memoria almacenada (Reflect). El modelo está pensado para ejecutarse en local, de modo que el desarrollador conserva sus modelos de embeddings, recuperación, reranking y decisión existentes.

La relevancia de esta variante concreta es que ofrece el modelo en un grafo ONNX con decodificador con estado incluido, ejecutable en CPU mediante ONNX Runtime, lo que facilita el despliegue en entornos sin GPU. El modelo es bilingüe inglés-portugués, con salida estructurada en JSON y soporte de tool calling, y se distribuye bajo licencia LFM1.0 (no estándar, con posibles restricciones de uso comercial). El repositorio ocupa 3,5 GB e incluye el grafo, el fichero de pesos externo, el tokenizer, la plantilla y un runner en Python.

El ajuste fino se apoya en el modelo base LFM3 de 1,7B parámetros, del que no se detallan en la información disponible ni la arquitectura exacta ni la longitud de contexto. La model card indica que las evaluaciones publicadas se realizaron sobre la cuantización GGUF Q8_0, no sobre esta exportación ONNX-BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM3 de LiquidAI); exportación ONNX con decodificador con estado |
| Parámetros totales | 1.700 millones (1,7B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (esta exportación); en el ecosistema del modelo: Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF), MLX 8-bit y MLX 6-bit mixto |
| Idiomas soportados | inglés (en) y portugués (pt) |
| Licencia | LFM1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | ONNX (model.onnx + model.data externo), BF16; también Safetensors BF16, GGUF y MLX en otros repositorios |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del LFM3 de 1,7B parámetros de LiquidAI, reentrenado por ytfsic para las tareas de memoria del sistema Hindsight. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se emplearon técnicas de RLHF o DPO. La arquitectura subyacente es un transformer, y la exportación que nos ocupa empaqueta el modelo en un grafo ONNX con un decodificador con estado que mantiene el estado entre tokens, pensado para ejecutarse en CPU con ONNX Runtime.

La innovación principal no está en la arquitectura del modelo base, sino en la especialización funcional: el ajuste fino enseña al modelo a producir salidas JSON estructuradas para cuatro operaciones de memoria (Retain, Consolidation, Mental Models y Reflect) y a operar en dos modos, uno por defecto para extracción y otro con modo de razonamiento (etiquetas think) para respuestas finales de Reflect, edición de modelos mentales y cambios de consolidación. El autor advierte que las cuantizaciones agresivas pueden hacer perder habilidades específicas aunque el JSON siga siendo válido.

## Capacidades

- Extracción de hechos (Retain): genera JSON con los hechos extraídos de una fuente, con revisión recomendada antes de guardarlos.
- Extracción de entidades e información estructurada a partir de texto conversacional.
- Consolidación de memoria: detección de duplicados y fusión de recuerdos.
- Actualización de modelos mentales (Mental Models).
- Responder consultas a partir de la memoria almacenada (Reflect), con indicador `answer_found` y respuesta en Markdown.
- Generación de consultas de búsqueda y llamada a la operación de recuperación (recall), donde el autor reporta su mejor rendimiento.
- Tool calling y salida estructurada en JSON.
- Modo de razonamiento (etiquetas think) activable para respuestas finales y consolidación.
- Capacidades multilingües limitadas a inglés y portugués.
- Conversación multi-turno (pipeline text-generation, tag conversational).

## Casos de uso

- Memoria a largo plazo para agentes locales: el modelo actúa como extractor de hechos (Retain) en un pipeline Hindsight, guardando recuerdos estructurados en JSON que el agente recupera después; su tamaño de 1,7B permite ejecutarlo en la misma máquina que el resto del stack.
- Consolidación de recuerdos en un asistente personal: se usa para detectar duplicados y fusionar observaciones acumuladas, reduciendo el ruido de la memoria del agente sin necesidad de un modelo mayor.
- Actualización de modelos mentales de un agente: cuando cambia un dato del usuario o del proyecto, el modelo edita el modelo mental con el modo de razonamiento activado, manteniendo coherencia entre sesiones.
- Respuestas basadas en memoria (Reflect): un asistente responde preguntas del tipo "¿cuándo es la revisión de Cedar?" exclusivamente a partir de los recuerdos almacenados, devolviendo un JSON con `answer_found` que el orquestador puede usar para decidir si consultar otra fuente.
- Despliegue en CPU sin GPU: gracias al grafo ONNX con decodificador con estado y a ONNX Runtime, el modelo puede ejecutarse en servidores sin acelerador, útil para entornos de desarrollo, CI o edge con recursos limitados.
- Extracción de entidades en aplicaciones de documentación o CRM en inglés y portugués: el modelo convierte conversaciones o notas en hechos estructurados que alimentan una base de datos de memoria, con la ventaja de ser bilingüe en esos dos idiomas.
- Generación de consultas de búsqueda para un router de recuperación: el autor reporta que es la tarea donde mejor rinde, por lo que encaja en la fase de formulación de queries de un sistema RAG con memoria.

## Benchmarks y rendimiento

La model card reporta una evaluación sobre la cuantización GGUF Q8_0 (no sobre esta exportación ONNX-BF16) en 200 comparaciones de síntesis Hindsight frente a un modelo frontera:

| Métrica | Resultado (Q8_0) |
|---|---|
| Victorias | 105 |
| Empates | 51 |
| Derrotas | 44 |

Pruebas estrictas de Retain por cuantización (24 tests):

| Cuantización | Aprobados |
|---|---|
| Q8_0 | 20 |
| Q6_K | 19 |
| Q5_K_M | 18 |
| Q4_K_M | 19 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni resultados específicos para la exportación ONNX-BF16.

## Requisitos de hardware

- VRAM estimada: al tratarse de una exportación BF16 de 1,7B parámetros, los pesos ocupan aproximadamente 3,458 GB; en GPU se necesitaría un margen adicional para el contexto y el estado del decodificador.
- Esta variante ONNX-BF16 está pensada para ejecución en CPU con ONNX Runtime 1.32.0, numpy 2.4.6 y transformers 5.26.0; el autor advierte que la primera prueba en CPU puede tardar varios minutos.
- GPU recomendadas: no disponible en la información proporcionada; para GPU el autor recomienda la variante GGUF Q8_0 (1,846 GB) o Q6_K (1,428 GB) mediante llama.cpp.
- Cabe en GPU de consumo: no confirmado para esta variante; las variantes GGUF Q8_0 y Q6_K, de menos de 2 GB, son las indicadas para CPU/GPU de consumo, Docker, LM Studio y Ollama.
- Opciones de despliegue: ONNX Runtime en CPU con el runner incluido; llama.cpp, LM Studio, Ollama y Docker con GGUF; MLX en Apple Silicon; Transformers con Safetensors BF16. Las integraciones con navegador, DirectML y ONNX Runtime GenAI están sin verificar según el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formatos |
|---|---|---|---|---|---|
| LFM3-1.7B-Hindsight-Unified-v2 (esta ficha, ONNX-BF16) | 1,7B | no disponible | Memoria de agentes (Retain, Reflect, consolidación), bilingüe en/pt | LFM1.0 | ONNX, Safetensors, GGUF, MLX |
| LFM3-1.7B base (LiquidAI) | 1,7B | no disponible | Modelo generalista | no disponible en la información | no disponible en la información |
| Modelo frontera usado como referencia en la evaluación | no disponible | no disponible | Referencia de comparación en 200 pruebas de síntesis Hindsight | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes sobre modelos alternativos comparables (parámetros, contexto, rendimiento o licencia) para establecer una comparativa más detallada.

## Limitaciones y advertencias

- La evaluación reportada corresponde a la cuantización GGUF Q8_0; no hay resultados publicados para esta exportación ONNX-BF16.
- Las cuantizaciones agresivas pueden degradar habilidades específicas aunque el JSON siga siendo válido; el autor recomienda revisar la atribución de hablante, las correcciones y los casos que no deben producir hechos antes de usar cuantizaciones menores.
- El modelo puede proponer hechos incorrectos en Retain; la model card recomienda revisar los hechos propuestos antes de guardarlos.
- Puntos débiles reconocidos: acortar respuestas y fusionar memorias resultaron más difíciles que escribir consultas de búsqueda y llamar a recall.
- Idiomas limitados a inglés y portugués; no se declara soporte de castellano.
- Licencia LFM1.0 (no estándar): es necesario revisar el fichero LICENSE para confirmar las condiciones de uso comercial.
- Longitud de contexto no documentada en la información disponible.
- Las integraciones con navegador, DirectML y ONNX Runtime GenAI no están verificadas.
- Riesgo de alucinación inherente a un modelo de 1,7B; el diseño mitiga parte del riesgo con salidas JSON y el indicador `answer_found`, pero no lo elimina.
- El modelo está especializado en tareas de memoria; no debe esperarse de él un rendimiento generalista equiparable a modelos mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16
- Checkpoint de origen (Safetensors BF16): https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2
- Variante GGUF: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF
- Variante MLX 8-bit: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit
- Variante MLX 6-bit mixta: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed
- Colección Hindsight Unified v2: https://huggingface.co/collections/ytfsic/hindsight-unified-v2-6b1da37e09012bdd9f220a5c
- Repositorio Hindsight: https://github.com/hindsightai/hindsight
- Guía de despliegue (DEPLOYMENT.md): https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16/blob/main/DEPLOYMENT.md
- Ejemplos de peticiones y respuestas (examples.json): https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16/blob/main/examples.json
- Foro de discusión: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2/discussions
- Papers referenciados en los tags: arxiv:2612.00514 y arxiv:2512.12818 (no verificados en la información disponible)

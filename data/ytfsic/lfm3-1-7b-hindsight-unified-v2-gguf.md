# ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF

## Resumen

LFM3-1.7B-Hindsight-Unified-v2-GGUF es la distribucion cuantizada en formato GGUF del modelo ytfsic/LFM3-1.7B-Hindsight-Unified-v2, un ajuste fino de un modelo de la familia LFM3 (Liquid AI) de 1.728.801.600 parametros orientado a memoria de agentes de IA. El modelo se especializa en las operaciones que Hindsight necesita para gestionar una memoria a largo plazo: extraccion de hechos y entidades (Retain), consolidacion de memorias, actualizacion de modelos mentales y respuesta a preguntas sobre memorias almacenadas (Reflect).

Con 1,7B de parametros activos y un pipeline de text-generation, el modelo esta pensado para ejecutarse en local, en CPU o GPU de consumo, y se ofrece en cuantizaciones Q8_0 y Q6_K con ficheros de 1.846 GB y 1.428 GB respectivamente. El autor lo presenta como una pieza de memoria para agentes que convive con los modelos de embedding, recuperacion, reranking y decision que el usuario ya tenga desplegados.

La relevancia actual radica en que permite mantener una memoria persistente de agente sin depender de APIs externas ni de modelos de frontera, con salida estructurada en JSON y soporte bilingue ingles-portugues. El autor reporta que, en 200 comparaciones de sintesis frente a un modelo de frontera, la cuantizacion Q8_0 obtuvo 105 victorias, 51 empates y 44 derrotas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "liquid" en el repositorio; familia LFM3 de Liquid AI) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de prueba usa 4096 tokens) |
| Tipos de cuantizacion | GGUF Q8_0 y Q6_K; el autor menciona pruebas con Q5_K_M y Q4_K_M |
| Idiomas soportados | en, pt |
| Licencia | lfm1.0 (campo license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp); existen variantes MLX 8-bit y 6-bit mixto, BF16 Safetensors y ONNX BF16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los metadatos incluyen la etiqueta "liquid", lo que apunta a la familia LFM3 de Liquid AI, y el modelo se distribuye como checkpoint ajustado (fine-tune) del que no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta si el modelo base es un transformer denso o una arquitectura hibrida.

El ajuste se orienta a tareas de memoria de agente y el autor recomienda usar JSON Schema constraints en llama.cpp para forzar salida estructurada. La build de referencia citada es b12774, commit `171527522`, con LLGuidance habilitado. El repositorio incluye scripts de comprobacion (`check_modes.py`, `hindsight_local.py`) que verifican las respuestas JSON y el campo de razonamiento separado, con soporte para el parametro `enable_thinking` y formato de razonamiento `deepseek`.

## Capacidades

- Extraccion de hechos y entidades (operacion Retain) con salida JSON estructurada.
- Consolidacion de memorias y actualizacion de modelos mentales.
- Recuperacion y respuesta a preguntas sobre memorias almacenadas (operacion Reflect).
- Generacion de consultas de busqueda para llamadas de recall.
- Soporte de tool calling y function calling, con salida JSON compatible con esquemas.
- Razonamiento multi-paso en el contexto de operaciones de memoria de agente.
- Capacidad bilingue: ingles y portugues.
- Modo de razonamiento controlable mediante `enable_thinking` y campo de razonamiento separado.
- Compatibilidad con llama.cpp, Ollama y LM Studio.

## Casos de uso

- Memoria persistente de agentes locales: el modelo se integra en un banco de memoria Hindsight para extraer hechos de conversaciones y consolidarlos, sin depender de APIs externas y con latencia baja al ejecutarse en CPU o GPU de consumo.
- Extraccion de entidades en pipelines de informacion: dado un texto en ingles o portugues, el modelo devuelve JSON con entidades y hechos, util para alimentar bases de datos o grafos de conocimiento.
- Consolidacion periodica de memoria: el modelo puede fusionar memorias duplicadas o contradictorias en tareas programadas, reduciendo el ruido del banco de memoria.
- Generacion de consultas de recuperacion: el modelo produce queries de busqueda para llamar a un motor de recall, tarea en la que el autor reporta su mejor rendimiento.
- Asistentes con memoria a largo plazo en portugués: al soportar pt de forma nativa, es adecuado para aplicaciones de atencion al cliente o asistentes personales en ese idioma.
- Agentes de investigacion multi-turno: combinado con modelos de embedding y reranking existentes, el modelo actualiza modelos mentales a partir de nueva informacion y responde preguntas con base en memorias previas.
- Despliegue en entornos sin GPU: las cuantizaciones Q8_0 y Q6_K pasaron las comprobaciones de llama.cpp en CPU, lo que permite ejecutar el modelo en portatiles o servidores sin acelerador.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| 200 comparaciones de sintesis frente a modelo de frontera (Q8_0) | 105 victorias, 51 empates, 44 derrotas |
| Pantalla corta de 120 casos (Q4_K_M) | 111 aciertos frente a 110 de Q8_0 |
| 24 tests estrictos de Retain (Q8_0) | 20 aprobados |
| 24 tests estrictos de Retain (Q6_K) | 19 aprobados |
| 24 tests estrictos de Retain (Q5_K_M) | 18 aprobados |
| 24 tests estrictos de Retain (Q4_K_M) | 19 aprobados |

El autor indica que Q8_0 fue mas fuerte escribiendo consultas de busqueda y llamando a recall, y mas debil acortando respuestas y fusionando memorias. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,85 GB para Q8_0 y 1,43 GB para Q6_K, mas el overhead del runtime.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que ambas cuantizaciones pasaron las comprobaciones de llama.cpp en CPU.
- Cabe en GPU de consumo: si, dado el tamano de los ficheros (1,4-1,9 GB), cualquier GPU con al menos 2-3 GB de VRAM libre puede alojar el modelo.
- Opciones de despliegue: llama.cpp (build b12774 con LLGuidance), Ollama, LM Studio, Docker y, para otras variantes, MLX en Apple Silicon, Transformers con BF16 Safetensors y ONNX Runtime en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Hindsight-Unified-v2-GGUF | 1,73B | no disponible | lfm1.0 | GGUF | Especializado en memoria de agente, bilingue en/pt |
| LFM3-1.7B-Hindsight-Unified-v2 (BF16) | 1,73B | no disponible | lfm1.0 | Safetensors | Checkpoint fuente del GGUF |
| LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit | 1,73B | no disponible | lfm1.0 | MLX | Variante para Apple Silicon |
| LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16 | 1,73B | no disponible | lfm1.0 | ONNX | Variante para ONNX Runtime en CPU |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones agresivas pueden hacer que el modelo pierda una habilidad concreta aunque el JSON parezca correcto; el autor recomienda verificar atribucion de hablante, correcciones e inputs que no deberian producir hechos antes de usar quants menores.
- En Retain, el autor recomienda revisar los hechos propuestos antes de guardarlos, ya que la extraccion puede producir errores.
- El ejemplo de prueba impone exactamente un hecho porque su entrada contiene exactamente uno; el autor advierte de no copiar esa restriccion a un banco real, ya que las entradas reales pueden producir cero o muchos hechos.
- El modelo esta orientado a tareas de memoria y extraccion; no se documentan capacidades generales de razonamiento, codigo o matematicas.
- Solo se soportan ingles y portugues.
- La licencia lfm1.0 es de tipo "other" y no se detallan en la informacion disponible las restricciones para uso comercial.
- El autor recomienda usar Hindsight con sus propios prompts y esquemas para tareas reales, en lugar de los ejemplos de prueba.
- Debe verificarse el soporte de ambos modos en la version instalada de llama.cpp antes de conectar un banco de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF
- Checkpoint fuente: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2
- Coleccion Hindsight Unified v2: https://huggingface.co/collections/ytfsic/hindsight-unified-v2-6b1da37e09012bdd9f220a5c
- Variante MLX 8-bit: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit
- Variante MLX 6-bit mixto: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed
- Variante ONNX BF16: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16
- Proyecto Hindsight: https://github.com/hindsightai/hindsight
- Discusiones del modelo: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2/discussions
- Guia de despliegue (DEPLOYMENT.md): https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF/blob/main/DEPLOYMENT.md
- Referencias arXiv citadas en los tags: arxiv:2612.00514 y arxiv:2512.12818

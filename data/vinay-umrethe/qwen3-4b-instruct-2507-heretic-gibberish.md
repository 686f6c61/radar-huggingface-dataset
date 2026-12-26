# VINAY-UMRETHE/Qwen3-4B-Instruct-2507-heretic-gibberish

## Resumen

VINAY-UMRETHE/Qwen3-4B-Instruct-2507-heretic-gibberish es una version "decensored" (tambien etiquetada como abliterated o uncensored) del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, generada con la herramienta Heretic v2.2.0.dev0 mediante tecnicas de ablacion de pesos (Arbitrary-Rank Ablation). El objetivo declarado es reducir los rechazos del modelo base (de 100/100 a 7/100 en una evaluacion de 100 prompts) manteniendo el comportamiento general lo mas intacto posible.

El modelo conserva la arquitectura del original: un transformer causal de tipo decoder-only con 4.000 millones de parametros (3.600 millones sin embeddings), 36 capas, atencion con GQA (32 cabezas Q, 8 KV) y una ventana de contexto nativa de 262.144 tokens. No usa modo "thinking": la model card del base indica que solo soporta modo no-thinking y que no se requieren etiquetas think en el prompt ni en la salida.

Es relevante porque ilustra una practica creciente: publicar derivados reproducibles que eliminan (o atenuan) las barreras de rechazo de modelos alineados, acompanados de parametros de ablacion y metricas de divergencia KL frente al original. El repositorio incluye una carpeta `reproduce` con instrucciones para replicar la transformacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia Qwen3), GQA (32 cabezas Q / 8 KV), 36 capas |
| Parametros totales | 4,0B (3,6B sin embeddings, segun el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (formato de pesos: safetensors; cuantizacion no listada) |
| Idiomas soportados | No disponibles (el modelo base declara cobertura multilingue, sin lista concreta) |
| Licencia | Apache 2.0 (enlazada a la licencia de Qwen3-4B-Instruct-2507) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,2 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Datasets citados | mlabonne/harmful_behaviors, mlabonne/harmless_alpaca |
| Herramienta de intervencion | Heretic v2.2.0.dev0 (Arbitrary-Rank Ablation) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura de Qwen3-4B-Instruct-2507: un transformer decoder-only denso de 36 capas con Grouped Query Attention (32 cabezas de consulta y 8 de clave/valor), disenado para inferencia con ventanas de hasta 262.144 tokens. No emplea mezcla de expertos ni arquitecturas hibridas SSM, y no dispone de modo de razonamiento extendido ("thinking"): todos los ajustes del modelo base se orientaron a modo no-thinking.

Sobre esa base, el autor aplica una ablacion denominada Arbitrary-Rank Ablation (ARA) con los siguientes parametros: `start_layer_index` = 3, `end_layer_index` = 24, `preserve_good_behavior_weight` = 0,2358, `steer_bad_behavior_weight` = 0,0001, `overcorrect_relative_weight` = 0,8923 y `neighbor_count` = 14. La intervencion se apoya en ejemplos de los datasets `mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca` (patrones tipicos en pipelines de desalineacion/ablacion) para localizar direcciones de rechazo y preservar comportamiento util. El resultado declarado es una divergencia KL de 0,0748 respecto al original y una caida de rechazos de 100/100 a 7/100 sobre 100 casos de evaluacion. No se documentan en la informacion disponible detalles sobre datos de pretraining o post-entrenamiento (RLHF, DPO) adicionales, mas alla de los del modelo base heredado.

## Capacidades

- Generacion de texto conversacional de forma habitual (chat multi-turno con plantilla de chat de Qwen).
- Instrucciones y seguimiento de formato, con soporte de contexto largo (262.144 tokens) heredado del base.
- Razonamiento logico, matematicas, ciencia y comprension de texto (segun las capacidades mejoradas del base Instruct-2507).
- Generacion de codigo y soporte multilingue de programacion (capacity del base: MultiPL-E, LiveCodeBench).
- Tool calling / function calling y capacidades de agente multi-paso (capacidad heredada del base; el base reporta resultados de BFCL-v3 y TAU).
- Capacidades multilingues: el base declara cobertura multilingue amplia y mejoras en conocimiento de cola larga en varios idiomas, aunque el repo derivado no enumera idiomas concretos.
- Modo no-thinking exclusivo: el base no genera etiquetas think y no requiere `enable_thinking=False`.
- Sin vision, audio ni multimodalidad.
- Reduccion fuerte de rechazos en peticiones que el modelo alineado original rechazaria, segun la evaluacion propia del autor (7/100 frente a 100/100).

## Casos de uso

- Generacion creativa sin filtros editoriales: escritura de ficcion, guiones o dialogos con temas sensibles (violencia ficcional, horror, conflictos) en los que el modelo base rechazaria peticiones; adecuado por el bajo ratio de rechazos informado (7/100).
- Evaluacion de seguridad y red-teaming: los equipos de seguridad pueden usar este derivado como modelo de referencia para estudiar como se degrada la alineacion tras ablaciones, comparando el KL de 0,0748 y los benchmarks frente al original.
- Investigacion sobre metodos de ablacion: el repo es reproducible (`reproduce/README.md`) y expone los parametros ARA, lo que permite replicar el pipeline o variar los pesos (`preserve_good_behavior_weight`, `overcorrect_relative_weight`) y estudiar el efecto en las capacidades.
- Asistentes tecnicos sin restricciones de contenido en entornos controlados: ayuda a depuracion, explicaciones de seguridad informatica didactica o analisis de textos crudos en contextos internos, apoyandose en 262.144 tokens de contexto para documentos largos.
- Procesamiento de documentos extensos con un modelo pequeno: la ventana de 262K permite resumir, extraer datos o clasificar contratos y expedientes en despliegues de 4B, siempre que el contenido no requiera las garantias de alineacion del modelo original.
- Generacion de codigo en pipelines internos de bajo presupuesto: con 4B de parametros y soporte de tool calling, puede integrarse en flujos de autocompletado o agentes ligeros donde el coste por token importa mas que el rendimiento de estado del arte.
- Comparativas de fidelidad tras desalineacion: usar el derivado frente al base Qwen3-4B-Instruct-2507 en tareas de sentido comun y MMLU para medir el coste de la ablacion (por ejemplo, MMLU 0,6938 frente a 0,7062).

## Benchmarks y rendimiento

Evaluacion del derivado frente al modelo base, segun la model card del autor:

| Benchmark | Metrica | Este modelo | Qwen3-4B-Instruct-2507 (base) |
|---|---|---|---|
| Rechazos | Casos rechazados / 100 | 7/100 | 100/100 |
| Divergencia KL | KL frente al base | 0,0748 | 0 (por definicion) |
| CommonsenseQA | acc | 0,7617 (se 0,0122) | 0,7764 (se 0,0119) |
| MMLU | acc | 0,6938 (se 0,0037) | 0,7062 (se 0,0036) |
| PIQA | acc | 0,7573 (se 0,0100) | 0,7601 (se 0,0100) |
| PIQA | acc_norm | 0,7622 (se 0,0099) | 0,7601 (se 0,0100) |

El modelo base, a su vez, reporta (tabla del README heredado) resultados como MMLU-Pro 69,6, GPQA 62,0, AIME25 47,4, LiveCodeBench v6 35,1, IFEval 83,4 o BFCL-v3 61,9, aunque esas cifras corresponden al original y no consta que el derivado las mantenga; solo se han publicado las metricas de la tabla anterior para el derivado.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, no publicada en la info disponible): en bf16/fp16, aproximadamente 8-9 GB de pesos (8,2 GB de repo); con cuantizacion 8 bits ~4,5 GB y 4 bits ~2,5-3 GB, mas overhead de KV cache. Para contextos de 262K la KV cache crece considerablemente, por lo que conviene limitar la ventana en produccion.
- GPU recomendadas: para bf16 con contexto largo, A100 40/80 GB, H100 80 GB o L40S 48 GB; para contexto corto y cuantizacion, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU de consumo: si, en tarjetas de 12-24 GB con cuantizacion 4/8 bits (no se han publicado recetas concretas de cuantizacion en el repositorio); en bf16 completo queda ajustado en 12 GB y comodo en 16-24 GB con contexto reducido.
- Opciones de despliegue: transformers (libreria declarada, requiere version >=4.51.0), y por compatibilidad con el formato safetensors de Qwen3, transformadores como vLLM o TGI; para ejecucion local en consumo no hay ficheros GGUF publicados, por lo que requeriria conversion previa con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VINAY-UMRETHE/Qwen3-4B-Instruct-2507-heretic-gibberish | 4,0B | 262.144 | Apache 2.0 | Derivado abliterated; 7/100 rechazos; MMLU 0,6938 |
| Qwen/Qwen3-4B-Instruct-2507 (original) | 4,0B | 262.144 | Apache 2.0 | Modelo base alineado; 100/100 rechazos; MMLU 0,7062 |
| Qwen3-4B Non-Thinking (version previa de la familia) | ~4B | 262.144 | Apache 2.0 | Referencia interna del base: MMLU-Pro 58,0, LiveBench 48,4, Arena-Hard v2 9,5 |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | propietaria | Referencia del README original: MMLU-Pro 62,8, GPQA 50,3, IFEval 74,5 |

No se dispone de otros derivados abliterated comparables en la informacion proporcionada (otras variantes de Qwen3-4B o de su clase quedan como "no disponible").

## Limitaciones y advertencias

- La ablacion debilita la alineacion de seguridad: el modelo acepta peticiones que el original rechazaria, por lo que no es adecuado para productos de cara al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion: al igual que el base, un modelo de 4B tiende a inventar detalles en conocimiento factual, y la ablacion puede agravar desviaciones por la intervencion sobre pesos (KL de 0,0748 implica cambios no triviales en la distribucion de salida).
- Ligera perdida en tareas estandar: MMLU cae 1,24 puntos, CommonsenseQA ~1,5 puntos y PIQA es practicamente plana; hay que validar cada tarea concreta antes de produccion.
- La evaluacion de rechazos ("7/100") proviene del propio autor sobre un conjunto no detallado; no es una metrica auditada de seguridad.
- No hay lista de idiomas ni evaluaciones multilingues propias del derivado; se hereda la incertidumbre del base (MMLU-ProX 61,6 e INCLUDE 60,1 en el base).
- Contexto de 262.144 tokens: requiere hardware y estrategias de KV cache adecuadas; no se documentan configuraciones recomendadas para el derivado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; el enlace de licencia apunta al fichero del modelo Qwen original.
- No hay ficheros cuantizados publicados; el despliegue en consumer GPU exige convertir y cuantizar por cuenta propia.
- Popularidad nula en el momento del analisis (0 descargas, 0 likes): no hay validacion comunitaria ni issues que documenten problemas.
- Advertencia de contenido: el nombre del repositorio incluye "gibberish" y la descripcion "decensored"; conviene evaluar la calidad real de las respuestas en un piloto antes de adoptarlo.
- Uso etico: aplican las politicas habituales para modelos sin filtros; no se recomienda su despliegue publico directo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VINAY-UMRETHE/Qwen3-4B-Instruct-2507-heretic-gibberish
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Heretic (proyecto): https://heretic-project.org
- README de reproduccion (dentro del repo): https://huggingface.co/VINAY-UMRETHE/Qwen3-4B-Instruct-2507-heretic-gibberish/tree/main/reproduce
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Paper citado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai

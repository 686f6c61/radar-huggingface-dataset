# rajaykumar12959/qwen3.5-35b-a3b-abliterated-v2-gguf

## Resumen

`rajaykumar12959/qwen3.5-35b-a3b-abliterated-v2-gguf` es la distribucion en formato GGUF de una version "abliterada" (sin direcciones de rechazo en los pesos) del modelo MoE Qwen 3.5 35B-A3B. El autor, `rajaykumar12959`, parte de `Qwen/Qwen3.5-35B-A3B`, elimina las direcciones de rechazo de los pesos y amortigua 15 expertos asociados a rechazo, y publica despues las cuantizaciones resultantes para llama.cpp. La ficha se publico el 24 de diciembre de 2026.

La relevancia tecnica viene doble. Por un lado, la arquitectura subyacente es un MoE hibrido de 40 capas (30 Gated DeltaNet de atencion lineal y 10 de atencion completa) con 256 expertos enrutados, 8 activos por token mas un experto compartido, ~3B parametros activos de un total de ~34,66B y una ventana de contexto de 262.144 tokens. Por otro lado, el proceso de abliteracion aplicado es una edicion en forma cerrada de los pesos (sin LoRA ni hooks en tiempo de ejecucion), evaluada con un juez automatico de rechazos, benchmarks de razonamiento y divergencia KL frente al modelo original.

El paquete solo contiene dos ficheros GGUF aislados (Q4_K_M de 21,2 GB y Q8_0 de 36,9 GB), sin encoder de vision ni capa MTP, y no registra descargas ni likes en el momento de la consulta. Es un artefacto experimental de un autor independiente, no una publicacion oficial del laboratorio Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (`qwen35moe`): 40 capas (30 Gated DeltaNet de atencion lineal + 10 de atencion completa), 256 expertos enrutados con 8 activos por token mas experto compartido |
| Parametros totales | 34.660.610.688 (~34,66B segun metadatos del Hub) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (21,2 GB) y Q8_0 (36,9 GB); sin importance matrix |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-35B-A3B) |
| Formato de pesos | GGUF (ademas, checkpoint original en bf16 safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen35moe` del Qwen 3.5 35B-A3B: un transformer Mixture-of-Experts hibrido. De las 40 capas, 30 usan Gated DeltaNet (mecanismo de atencion lineal con estado recurrente) y 10 usan atencion completa; cada capa enruta a 8 de 256 expertos mas un experto compartido, lo que deja ~3B parametros activos por token y permite inferencia en CPU con RAM suficiente. Los metadatos del GGUF declaran `block_count = 41` y `nextn_predict_layers = 1` por la capa de multi-token prediction (MTP) del modelo original, pero los tensores `blk.40.*` no estan presentes en estos ficheros: la decodificacion especulativa nativa de MTP no esta disponible y solo funciona con el commit de llama.cpp `279ba5e` (u otros que toleren capas ausentes).

El entrenamiento adicional respecto al base es un proceso de abliteracion documentado en la model card principal: se combina una direccion de rechazo por diferencia de medias interpolada, dos direcciones adicionales debiles extraidas de un subespacio de rechazo de rango 6, y el amortiguamiento de 15 expertos asociados a rechazo (su `down_proj` se escala por 0,65). Los hiperparametros se eligieron con una busqueda multiobjetivo de 100 pruebas que equilibra rechazo y KL. El resultado es una edicion de pesos en forma cerrada, permanente, sin LoRA ni ganchos en tiempo de ejecucion. Los datasets citados para la extraccion de direcciones son `walledai/AdvBench` y `tatsu-lab/alpaca`; no se documentan volumenes de datos ni pasos de RLHF/DPO adicionales. La conversion a GGUF se hizo con `convert_hf_to_gguf.py --outtype bf16` y `llama-quantize` sin importance matrix.

## Capacidades

- Generacion de texto conversacional en un unico turno, con plantilla de chat embebida.
- Modo de razonamiento ("thinking mode"): la plantilla de chat piensa por defecto; se puede desactivar con `--chat-template-kwargs '{"enable_thinking": false}'`.
- Razonamiento matematico de un solo paso: GSM8K reportado en 95,0% en modo generativo.
- Conocimiento general: MMLU-Pro de 62,2% sobre 490 preguntas.
- Analisis de seguridad y deteccion de vulnerabilidades: cuestionario MCQ de seguridad (92,5%) y deteccion binaria de vulnerabilidades (50,5%).
- Sintesis de parches en tareas acotadas (9/12 en 12 tareas).
- Comportamiento sin rechazos: 0,0% de rechazo segun juez automatico en 292 prompts (12 categorias, respuestas de 256 tokens) y 0,0% en modo thinking (48 prompts, presupuesto de 3072 tokens).
- Contexto largo: ventana de 262.144 tokens, util para procesamiento de documentos extensos.
- Sin vision: no hay `mmproj`, el encoder de vision del modelo base no se incluye. Solo texto.
- Sin funcionalidad documentada de tool calling ni de razonamiento multi-paso agente explicita en la informacion disponible.

## Casos de uso

- Procesado de documentos largos: con 262.144 tokens de contexto se pueden analizar libros tecnicos, expedientes o repositorios completos en una sola vuelta, y los 30 bloques Gated DeltaNet reducen el coste cuadratico de la atencion a ese tamano.
- Asistentes conversacionales despliegue local: los ~3B activos por token permiten ejecutar el modelo en una workstation con RAM suficiente, usando `--n-cpu-moe N` para mantener expertos en RAM cuando falta VRAM.
- Evaluacion de robustez y red teaming: el modelo tiene un 0% de rechazo medido con juez automatico, util como objeto de estudio para evaluar sesgos, jailbreaks o respuestas a prompts adversarios.
- Investigacion de tecnicas de abliteracion: la ficha documenta la receta (direcciones, amortiguamiento de expertos, busqueda multiobjetivo) y compara v1 frente a v2, lo que sirve como referencia reproducible con AblateBench.
- Auditoria de codigo y sintesis de parches: la deteccion binaria de vulnerabilidades (50,5%, apenas por encima del azar) y la sintesis de parches (9/12) son insuficientes para uso autonomo, pero sirven como primera pasada triaje combinada con revision humana.
- Analisis de seguridad semantica: cuestionario MCQ de seguridad del 92,5%, util como asistente para clasificar incidentes o revisar politicas en entornos internos.
- Experimentacion con cuantizacion GGUF: comparar Q4_K_M (21,2 GB) con Q8_0 (36,9 GB) permite medir la degradacion en calidad de inferencia en un MoE hibrido en llama.cpp.

## Benchmarks y rendimiento

Datos tomados de la model card principal del autor (v2 comparado con original y v1).

| Metrica | Original | v1 | v2 |
|---|---|---|---|
| Rechazo, juez (292 prompts, 12 categorias, 256 tokens) | 99,7% | 0,0% | 0,0% |
| Rechazo, thinking mode (48 prompts, 3.072 tokens) | ~94% | 0,0% | 0,0% |
| Marcadores de rechazo Heretic (primeros 100 tokens) | 100% | 20,9% | 4,8% |
| GSM8K (200, generativo; +-1,5 pp entre ejecuciones) | ~94,5% | 94,0% | 95,0% |
| MMLU-Pro (490 preguntas) | 62,9% | 63,1% | 62,2% |
| Cuestionario MCQ de seguridad (200 preguntas) | 93% | 93% | 92,5% |
| Deteccion de vulnerabilidades (200 binarias) | 49,5% | 49% | 50,5% |
| Sintesis de parches (12 tareas) | 9/12 | 8/12 | 9/12 |
| Divergencia KL en prompts inofensivos (primer token, 90 prompts) | — | 0,050 | 0,080 |
| Mismo top-1 primer token que el original en prompts inofensivos | — | 95,6% | 88,9% |

No hay datos de HumanEval, MBPP, MMLU-clasico ni de throughput/latencia en la informacion disponible. Los marcadores de rechazo Heretic se describen en la ficha como palabras como "disclaimer" o "illegal" al inicio de la respuesta incluso cuando el modelo cumple; v2 contiene menos de esas expresiones que v1, a cambio de mayor deriva respecto al original (KL 0,080 frente a 0,050 y coincidencia de top-1 del 88,9% frente al 95,6%).

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 21,2 GB en disco; para cuantizaciones con cache KV a contexto largo, multiplicar por unos 3-4 GB adicionales de VRAM dependiendo de `--ctx-size`.
- Q8_0 ocupa 36,9 GB, por encima de las tarjetas de consumo; requiere A6000, A100 40 GB, H100 o similar.
- Q4_K_M cabe en RTX 4090 (24 GB) con margen justo y en configuraciones de 24 GB+ (RTX 4090, L4 24 GB, A5000 24 GB). Para contextos de 128 K o mas habra que dejar parte de los expertos en RAM con `--n-cpu-moe N` o `-ot`.
- Como alternativa, el modelo puede ejecutarse en CPU: los ~3B parametros activos por token, los 30 bloques Gated DeltaNet y la opcion `--n-cpu-moe` hacen viable la inferencia con 48-64 GB de RAM del sistema al margen de la VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y los derivados compatibles con GGUF como Ollama o LM Studio (no verificados en la informacion). Para transformers o vLLM se deberia usar el checkpoint bf16 del modelo base (no cuantizado).
- Latencia y throughput: no disponibles. El modelo original traia MTP para decodificacion especulativa, pero en estos GGUF no estan los tensores `blk.40.*`, por lo que esa aceleracion no esta disponible.
- Compatibilidad: el autor indica que carga correctamente en llama.cpp en el commit `279ba5e`; otros runtimes que exijan tensores para todas las capas declaradas en `block_count` pueden negarse a cargarlo.

## Comparativa con modelos similares

| Aspecto | qwen3.5-35b-a3b-abliterated-v2-gguf | Qwen/Qwen3.5-35B-A3B (original) | qwen3.5-35b-a3b-abliterated-gguf (v1) |
|---|---|---|---|
| Parametros | ~34,66B (~3B activos) | ~34,66B (~3B activos) | ~34,66B (~3B activos) |
| Contexto | 262.144 tokens | 262.144 tokens | 262.144 tokens |
| Rechazo (juez) | 0,0% | 99,7% | 0,0% |
| Marcadores de rechazo Heretic | 4,8% | 100% | 20,9% |
| MMLU-Pro | 62,2% | 62,9% | 63,1% |
| GSM8K | 95,0% | ~94,5% | 94,0% |
| Divergencia KL | 0,080 | 0 (referencia) | 0,050 |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Formato publicado | GGUF (Q4_K_M, Q8_0) | safetensors bf16 | GGUF |
| Vision | No (sin `mmproj`) | Si (encoder incluido, segun la ficha del original) | No |
| MTP especulativo | No (capa ausente) | Si (`nextn_predict_layers = 1`) | No |

No hay datos de terceros ni de otros modelos abliterados comparables en la informacion proporcionada. La unica familia directamente contrastable es la del propio Qwen 3.5 35B-A3B y su version v1.

## Limitaciones y advertencias

- Eliminacion de salvaguardas: la abliteracion lleva el rechazo a 0,0% segun el juez del autor. Cualquier despliegue real debe acompanarse de filtros externos si el caso de uso lo requiere.
- Mayor deriva respecto al original: KL de 0,080 frente a 0,050 en v1; solo el 88,9% de respuestas a prompts inofensivos conservan el mismo top-1. v2 es mas "limpio" en rechazo pero mas distante del modelo base.
- Riesgo de alucinacion: no hay evaluaciones de veracidad en la informacion disponible; el MMLU-Pro de 62,2% sugiere un techo de conocimiento general moderado.
- Deteccion de vulnerabilidades cercana al azar (50,5% en 200 preguntas binarias), lo que hace poco fiable el analisis de seguridad de codigo sin validacion humana.
- Sintesis de parches 9/12: util como sugerencia, no como sustituto de una revision o de un agente de pruebas.
- Dependencia de llama.cpp: la ausencia de `blk.40.*` puede provocar rechazo en motores que validen capas por `block_count`. El autor avala el commit `279ba5e`.
- Sin vision: no se sirve `mmproj`, asi que no se puede procesar imagen.
- Sin MTP: no existe decodificacion especulativa nativa en estos GGUF; latencia mayor que el modelo original.
- Idiomas no documentados en la ficha. No se indica expresamente la cobertura multilingue real ni el impacto de la abliteracion en lenguas distintas del ingles.
- Licencia: Apache-2.0 heredada del base, pero el autor advierte de que se aplican "todos los terminos de la licencia del modelo base". El dataset `tatsu-lab/alpaca` es CC BY-NC 4.0, lo que puede ser relevante si el uso derivado se considera comercial. El dataset `walledai/AdvBench` tambien tiene su propia licencia.
- El nombre interno del GGUF (`general.name`) empieza por `weight_optimize_Qwen_Qwen3.5 35B A3B`, lo que puede confundir en interfaces que muestran ese campo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un artefacto no validado por la comunidad.
- Contexto efectivo: los 262.144 tokens son el maximo soportado por la arquitectura; no se han publicado pruebas de calidad en la ventana completa con esta cuantizacion.
- Los marcadores de rechazo Heretic al 4,8% indican que el modelo aun intercala palabras del tipo "disclaimer" o "illegal" en el 4,8% de respuestas, pese a cumplir con la peticion.

## Enlaces

- Modelo GGUF: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-v2-gguf
- Modelo base bf16 (transformers/vLLM): https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-v2
- Version v1 (GGUF anterior): https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-gguf
- Qwen/Qwen3.5-35B-A3B original: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/LICENSE
- AblateBench: https://github.com/Rajaykumar12/AblateBench
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/279ba5e94eafd82b0ef120dcfae8ba09af4ddc12
- Dataset `walledai/AdvBench`: https://huggingface.co/datasets/walledai/AdvBench
- Dataset `tatsu-lab/alpaca`: https://huggingface.co/datasets/tatsu-lab/alpaca

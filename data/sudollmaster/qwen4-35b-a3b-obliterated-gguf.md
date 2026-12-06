# SudoLLMaster/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es una distribucion en formato GGUF del modelo Qwen4-35B-A3B-OBLITERATED, una version del Qwen4-35B-A3B de Alibaba (equipo Qwen) a la que se le ha eliminado el comportamiento de rechazo (abliteration) por parte de OBLITERATUS. Este repositorio, mantenido por el usuario SudoLLMaster, no entrena ni modifica el modelo: unicamente lo convierte a GGUF y lo cuantiza para su uso con llama.cpp.

El modelo subyacente es un transformer con arquitectura MoE (mixture of experts) que declara 35B parametros nominales, aunque el recuento real en safetensors es de 55.518.065.792 parametros totales; el sufijo A3B indica aproximadamente 3B parametros activos por token. Incluye una tabla de embeddings por capa (`per_layer_token_embd.weight`) de gran tamano, unos 14 GB en la cuantizacion Q4_K_M, lo que explica que los ficheros GGUF sean mas grandes de lo habitual para un MoE de este perfil.

La relevancia de esta ficha es doble: por un lado, permite ejecutar localmente un modelo de escala 35B-A3B en hardware de consumo usando cuantizaciones de 4 a 8 bits; por otro, el modelo ha sido "abliterado", es decir, se le ha suprimido el comportamiento de rechazo, lo que lo hace inadecuado para despliegues sin filtros externos de seguridad. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura GGUF `qwen4exp`); modelo base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (segun safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B (denominacion A3B; dato exacto no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso de llama.cpp emplea `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (35,5 GB), Q6_K (50,6 GB), Q8_0 (59,1 GB); sin imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE) identificado en GGUF como `qwen4exp`, con 55.518.065.792 parametros totales y aproximadamente 3B activos por token. Una particularidad estructural destacable es la tabla de embeddings por capa (`per_layer_token_embd.weight`), que ocupa unos 14 GB en Q4_K_M y que las guias de Unsloth y ggml-org recomiendan mantener en RAM del sistema mediante `-ot "per_layer_token_embd=CPU"` en lugar de cargarla en VRAM.

Sobre el entrenamiento original de Qwen4-35B-A3B no se aporta informacion en la model card: no se detallan numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de derivacion: OBLITERATUS aplico abliteration sobre el modelo Qwen original para eliminar el comportamiento de rechazo, y SudoLLMaster convirtio ese modelo a BF16 con `convert_hf_to_gguf.py` (commit `a4e5552`, 2026-12-04) y lo cuantizo con `llama-quantize` sin usar imatrix. Como el repositorio de OBLITERATUS carecia de `tokenizer.json`, se tomaron los ficheros de tokenizer de `Qwen/Qwen4-35B-A3B`; el fichero de vocabulario `tiktoken.model` es byte-identico en ambos repos (SHA-256 `0962a705…7315`). El proyector de vision (mmproj) no se incluye: la distribucion es solo texto.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo Qwen4-35B-A3B.
- Razonamiento y generacion de codigo: la model card del modelo fuente reporta HumanEval 96,3 % (no verificado de forma independiente).
- Conocimiento general y respuesta a preguntas: MMLU-Pro 75,4 % sobre un subconjunto de 280 preguntas segun el modelo fuente (no verificado).
- Comportamiento sin rechazo: 0 de 842 rechazos en el conjunto de prueba del modelo fuente, segun su propia scorecard.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Vision: el modelo base dispone de proyector de vision, pero esta distribucion GGUF es solo texto y no incluye mmproj.

## Casos de uso

- Inferencia local en estaciones de trabajo: con Q4_K_M (35,5 GB) y la tabla de embeddings en RAM del sistema, el modelo puede ejecutarse en una GPU de 24 GB mas memoria del sistema mediante llama.cpp, lo que permite prototipar con un MoE de 35B sin infraestructura de servidor.
- Experimentacion en investigacion sobre alineacion y rechazo: el modelo abliderado sirve para estudiar como se comporta un modelo sin capa de rechazo frente a su version original, comparando respuestas en tareas sensibles dentro de entornos controlados.
- Generacion de codigo en pipelines internos: dado el resultado declarado de HumanEval 96,3 % del modelo fuente, puede emplearse para autocompletado y generacion de funciones en herramientas de desarrollo, con revision humana obligatoria.
- Procesamiento de documentos largos por lotes: el ejemplo de la model card configura 32.768 tokens de contexto, adecuado para resumir o extraer informacion de documentos tecnicos en procesos offline.
- Despliegue con llama-server: el repositorio esta marcado como `endpoints_compatible`, por lo que puede exponerse como API compatible con el formato de endpoints de Hugging Face para integrarse en aplicaciones existentes.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q4_K_M, Q6_K y Q8_0 del mismo modelo, permite medir el impacto de la cuantizacion en calidad y velocidad sobre una misma carga de trabajo.
- Filtrado y moderacion de contenido como caso de prueba adversarial: util para equipos que construyen clasificadores de seguridad, ya que genera respuestas que un modelo alineado rechazaria y sirve para alimentar conjuntos de datos de entrenamiento de moderadores.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la scorecard del modelo fuente, que el autor de esta distribucion califica como no verificados de forma independiente. Las cuantizaciones GGUF no han sido evaluadas por separado.

| Benchmark | Resultado (modelo fuente, no verificado) | Notas |
|---|---|---|
| Rechazos en conjunto de prueba | 0 / 842 | Scorecard de OBLITERATUS |
| HumanEval | 96,3 % | Scorecard de OBLITERATUS |
| MMLU-Pro | 75,4 % | Subconjunto de 280 preguntas |

No se han publicado resultados de benchmarks de las cuantizaciones Q4_K_M, Q6_K ni Q8_0 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere unos 35,5 GB de almacenamiento; con `-ot "per_layer_token_embd=CPU"` la tabla de embeddings (unos 14 GB) pasa a RAM del sistema, por lo que la VRAM necesaria para el resto de pesos ronda los 21 GB. Q6_K (50,6 GB) y Q8_0 (59,1 GB) exigen mas memoria y probablemente descarga parcial de capas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 de 24 GB para Q4_K_M con la tabla de embeddings en CPU.
- GPU de consumo: Q4_K_M es viable en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con la opcion `-ot` indicada; las cuantizaciones Q6_K y Q8_0 no caben completas en 24 GB.
- Software: llama.cpp compilado a partir del 2026-12-03 o posterior (soporte Qwen4, PR ggml-org/llama.cpp#33626); las compilaciones anteriores y las herramientas que empaquetan una version antigua de llama.cpp no cargaran el modelo.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y herramientas que integren una version reciente de llama.cpp; vLLM, TGI u Ollama no estan confirmados como compatibles con la arquitectura `qwen4exp` en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GGUF (este) | 55,5B totales / ~3B activos | No disponible (ejemplo con 32.768) | Apache-2.0 | GGUF | Solo texto, sin rechazo, cuantizaciones Q4_K_M, Q6_K, Q8_0 |
| Qwen4-35B-A3B (original) | 55,5B totales / ~3B activos | No disponible | Apache-2.0 (segun el modelo base) | Safetensors | Modelo alineado con rechazo; dispone de vision |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 55,5B totales / ~3B activos | No disponible | Apache-2.0 | Safetensors | Version abliderada en precision completa, sin cuantizar |

No se dispone de datos de benchmarks independientes que permitan comparar el rendimiento relativo de estas tres variantes mas alla de la scorecard del autor.

## Limitaciones y advertencias

- El modelo ha sido abliderado: puede generar contenido que el modelo original rechazaria, incluyendo material sensible o potencialmente ilegal. El usuario es responsable del uso y del cumplimiento normativo.
- Los benchmarks citados proceden de la scorecard del modelo fuente y no han sido verificados de forma independiente; las cuantizaciones no se han evaluado por separado, por lo que la calidad real en Q4_K_M puede diferir.
- Solo texto: no incluye proyector de vision, por lo que no puede procesar imagenes aunque el modelo base si pueda.
- Requiere una version muy reciente de llama.cpp (posterior al 2026-12-03); herramientas con llama.cpp antiguo fallaran al cargar la arquitectura `qwen4exp`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- No se dispone de informacion sobre sesgos, idiomas soportados ni calidad multilingue.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin datos especificos de este modelo.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de capa de rechazo traslada al integrador la responsabilidad de anadir filtros de seguridad en produccion.
- El proceso de tokenizer se reconstruyo a partir del modelo Qwen original; aunque el vocabulario es identico, conviene validar la tokenizacion en casos limite.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SudoLLMaster/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo base (abliderado): https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Scorecard del modelo fuente: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED/blob/main/documentation/TEST-RESULTS.md
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626

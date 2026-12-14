# nokeepai/Qwen4-35B-A3B-Unbound-FP8

## Resumen

Qwen4-35B-A3B-Unbound-FP8 es una cuantizacion en bloque FP8 del modelo Qwen4-35B-A3B-Unbound v1.4, un ajuste fino "abliterated" (sin censura) del Qwen4-35B-A3B original. Lo desarrolla nokeep labs (usuario nokeepai en Hugging Face) y se distribuye bajo licencia Apache 2.0. El objetivo del ajuste es eliminar los rechazos del modelo base, corregir respuestas en idioma incorrecto y estabilizar el uso de herramientas, manteniendo la capacidad de razonamiento del modelo original.

El modelo es de arquitectura MoE (mixture of experts) con 35B parametros totales y 3B activos por token, segun la nomenclatura A3B del nombre. Los metadatos del Hub indican 56.823.261.843 parametros almacenados en pesos, lo que sugiere que el checkpoint incluye pesos adicionales (posiblemente vision o embeddings) mas alla de los 35B nominales. Soporta entrada de imagen y texto (pipeline image-text-to-text) y esta pensado para despliegue en vLLM y SGLang con GPU que soporten FP8.

Esta build FP8 ocupa 60,17 GB en disco repartidos en 33 shards, frente a los 145,2 GB del repositorio completo. Es relevante para quien quiera ejecutar el modelo sin censura en produccion con menor huella de memoria que BF16, siempre que disponga de hardware compatible con FP8 (B200, H100, L40S, entre otros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con soporte image-text-to-text |
| Parametros totales | 35B nominales (56.823.261.843 parametros en metadatos del Hub) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens configurados en el ejemplo de vLLM (max-model-len) |
| Tipos de cuantizacion | FP8 en bloque de 128 (block-128), formato Qwen; tambien disponibles BF16, GGUF, NVFP4, MLX-4bit/6bit/8bit |
| Idiomas soportados | No disponible (tag multilingual, sin listado explicito) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 60,17 GB en FP8) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B parametros totales y 3B activos por token. El ajuste Unbound v1.4 parte del Qwen4-35B-A3B y aplica una tecnica de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) junto con correcciones de comportamiento: menos respuestas en idioma incorrecto, llamadas a herramientas mas estables y margen para responder despues del bloque de razonamiento. La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset de ajuste.

La cuantizacion FP8 sigue el layout block-128 de Qwen, con verificacion del indice frente a las claves de referencia. En los pesos de expertos muestreados, la similitud coseno minima tras desquantizar fue de 0,999649. La version 1.4 cambia 7 de los 33 ficheros de pesos respecto a 1.3. No se especifica si hubo RLHF o DPO en el ajuste; la model card solo menciona mejoras medidas en Tool-Eval-Bench y MMLU sobre el checkpoint BF16 de referencia.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (reasoning_effort: low en el ejemplo), con etiquetas think gestionadas por el reasoning-parser qwen4.
- Generacion de codigo y soporte de tool calling / function calling, con parser qwen3_coder en vLLM y --enable-auto-tool-choice.
- Entrada multimodal imagen-texto (pipeline image-text-to-text), aunque la model card indica que no se hicieron benchmarks de vision en esta build.
- Capacidades multilingues (tag multilingual), sin listado de idiomas verificado.
- Escritura creativa y roleplay, orientacion principal del ajuste sin censura.
- Razonamiento multi-paso y uso en agentes, con soporte de prefix caching en vLLM.
- Ausencia de rechazos por contenido (uncensored/abliterated), lo que incluye responder a solicitudes daninas segun el propio aviso de seguridad del autor.

## Casos de uso

- Roleplay y narrativa interactiva: el ajuste elimina los rechazos y corrige respuestas en idioma incorrecto, lo que permite conversaciones multi-turno coherentes con 65.536 tokens de contexto y personajes sostenidos.
- Agentes con tool calling en produccion: el modelo obtiene 197/218 puntos en Tool-Eval-Bench 3.2.0 (modo hard) y se integra en vLLM con parser qwen3_coder, adecuado para pipelines que encadenan llamadas a APIs.
- Generacion de codigo asistida: con 3B parametros activos por token, el coste de inferencia es bajo para un modelo de 35B, lo que lo hace viable en entornos de autocompletado y refactorizacion con contexto largo.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados, aunque el autor no publica benchmarks de vision.
- Atencion al cliente sin filtros editoriales: util en dominios donde la moderacion excesiva del modelo base interfiere (legal, salud, seguridad), siempre con moderacion externa propia.
- Investigacion sobre alineacion y abliteration: sirve como caso de estudio de como el ajuste sin censura afecta a MMLU (de 233 a 244 aciertos sobre 300 en BF16) y a la estabilidad de herramientas.
- Despliegue en infraestructura FP8: con 60,17 GB de pesos, encaja en una sola GPU de 80 GB (H100, B200) dejando margen para contexto y peticiones concurrentes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Tool-Eval-Bench 3.2.0 (FP8) | 197/218 puntos (score redondeado 90) | 109 escenarios, hard mode, seed 42, 4 escenarios concurrentes, una sola ejecucion |
| Tool-Eval-Bench (BF16, v1.4) | 91,7% | Media de tres ejecuciones emparejadas; sube desde 87,0% en v1.3 |
| MMLU (BF16, v1.4) | 244/300 aciertos | Sube desde 233/300 en v1.3 |

No se han publicado resultados de benchmarks de vision ni de decodificacion especulativa en esta build. Los datos de BF16 proceden de tres semillas; los de FP8, de una unica ejecucion.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan 60,17 GB; con contexto de 65.536 tokens y buffers hay que reservar memoria adicional. El autor uso --gpu-memory-utilization 0.90 sobre una B200.
- GPU recomendadas: B200 (usada en las pruebas), H100 80 GB, L40S y otras GPU con soporte FP8 nativo.
- No cabe en GPU de consumo de 24 GB en FP8; para esas tarjetas hay builds GGUF, NVFP4 y MLX de 4, 6 y 8 bits en el mismo repositorio del autor.
- Despliegue: vLLM (comando documentado con --trust-remote-code, --enable-prefix-caching, --max-num-seqs 16) y SGLang (tag). El tokenizer es personalizado y requiere revisar el codigo antes de usar trust-remote-code.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-FP8 | 35B (3B activos) | 65.536 | Apache 2.0 | Ajuste sin censura, FP8, tool calling verificado |
| Qwen4-35B-A3B (original) | 35B (3B activos) | No disponible | No disponible | Modelo base con rechazos y filtros de seguridad |
| Qwen4-35B-A3B-Unbound BF16 | 35B (3B activos) | No disponible | Apache 2.0 | Misma familia sin cuantizar; 91,7% en Tool-Eval-Bench |
| Otras builds Unbound (GGUF, NVFP4, MLX) | 35B (3B activos) | No disponible | Apache 2.0 | Mismo ajuste en otros formatos para hardware distinto |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para una comparacion cuantitativa mas amplia.

## Limitaciones y advertencias

- El modelo es abliterated y responde a solicitudes daninas; el autor exige moderacion independiente y aprobacion explicita para efectos secundarios fuera del modelo.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de veracidad en la informacion disponible.
- Los resultados de FP8 proceden de una sola ejecucion de Tool-Eval-Bench, con menor solidez estadistica que los de BF16 (tres semillas).
- No se han evaluado vision ni decodificacion especulativa en esta build.
- El tokenizer es personalizado y requiere --trust-remote-code; hay que auditar el codigo antes de desplegar.
- La lista de idiomas soportados no esta publicada; el tag multilingual no garantiza cobertura uniforme.
- La licencia Apache 2.0 incluye un termino de atribucion para uso alojado (hosted-use) recogido en el fichero NOTICE, que conviene revisar antes de ofrecer el modelo como servicio.
- El contexto maximo practico depende de la VRAM disponible; el ejemplo de vLLM limita a 65.536 tokens y 16 secuencias concurrentes.

## Enlaces

- Repositorio Hugging Face (FP8): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Build GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Build NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Build MLX-4bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Build MLX-6bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Build MLX-8bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Build Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Build Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- LoRA: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Informe de benchmarks: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/BENCHMARKS.md
- Changelog: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/CHANGELOG.md
- Guia de actualizacion: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/UPGRADE.md
- Pagina del proyecto: https://nokeep.ai/labs/models/qwen4-unbound/
- Modelo Qwen4-35B-A3B-FP8 de referencia (layout): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

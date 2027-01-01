# SLM-Records/MinimaLabs__min-spark

## Resumen

min-spark es un modelo de lenguaje de 5,76 millones de parámetros desarrollado por MinimaLabs y distribuido en el Hub bajo el identificador SLM-Records/MinimaLabs__min-spark. Se trata de un decodificador transformer con embeddings atados (tied-embedding) y arquitectura en bucle (looped), en la que un núcleo compacto de tres bloques compartidos se reutiliza durante varias pasadas para aumentar el cómputo efectivo sin incrementar el número de parámetros. Fue entrenado con 10.010 millones de tokens procedentes de FineWeb-Edu y FineMath.

Su rasgo diferencial son los "niveles de esfuerzo" nativos: en tiempo de generación se selecciona el número de pasadas por el núcleo compartido (2 para `low`, 3 para `medium`, 4 para `high`), lo que permite ajustar el coste computacional por petición sin cambiar el checkpoint. Es relevante ahora porque traslada a la clase de modelos sub-10M una idea asociada habitualmente a modelos de razonamiento de gran escala, y porque demuestra que la profundidad efectiva puede separarse del recuento de parámetros.

Con una ventana de contexto de 512 tokens, un vocabulario BPE byte-level de 4.096 tokens y licencia Apache 2.0, está orientado a evaluación experimental de arquitecturas compactas y a despliegue en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con embeddings atados y bucle (looped decoder): 1 bloque prelude, 3 bloques de cuerpo compartidos, 1 bloque coda y RMSNorm final; RoPE y GQA |
| Parametros totales | 5.758.572 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan recetas de cuantizacion) |
| Idiomas soportados | No disponible (entrenado sobre FineWeb-Edu y FineMath, mayoritariamente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

Datos adicionales de arquitectura: ancho de embedding de 288, 6 cabezas de consulta y 2 KV (GQA), tamano oculto de la FFN de 768, rango LoRA de 16, vocabulario de 4.096 tokens con BPE byte-level, y recuento de pasadas por nivel de esfuerzo (`low` = 2, `medium` = 3, `high` = 4).

## Arquitectura y entrenamiento

El modelo emplea un decodificador en bucle: un bloque prelude, tres bloques de cuerpo que se comparten entre pasadas y un bloque coda, cerrados con RMSNorm final. Los embeddings de entrada y salida estan atados, lo que reduce el recuento de parametros. La atencion usa RoPE y GQA con 6 cabezas de consulta y 2 de clave-valor, y los bloques incorporan adaptadores de rango LoRA 16. El numero de pasadas por el cuerpo compartido se elige en inferencia mediante el argumento `effort`, de modo que `low`, `medium` y `high` corresponden a 2, 3 y 4 pasadas respectivamente sobre el mismo checkpoint.

El entrenamiento consumio 10.010 millones de tokens con datos de HuggingFaceFW/fineweb-edu y HuggingFaceTB/finemath. La model card no detalla la composicion exacta del dataset, las etapas de ajuste (no se mencionan RLHF ni DPO) ni la configuracion de optimizacion. Como innovacion tecnica destacable, la reutilizacion de bloques permite que un modelo de 5,76M de parametros desarrolle computo equivalente a una red mas profunda a coste de parametros constante.

## Capacidades

- Generacion de texto autoregresiva con ventana de 512 tokens.
- Control de esfuerzo computacional en inferencia: `low`, `medium` y `high` seleccionan el numero de pasadas por el nucleo compartido.
- Mejora observable en tareas gramaticales al pasar de `low` a `medium` (BLiMP: 67,11% -> 69,19%).
- Evaluacion con `lm-eval` 0.4.12 en tareas de sentido comun y comprension (ARC-Easy, ARC-Challenge, HellaSwag, PIQA).
- Compatibilidad con la API `pipeline` de transformers y con un script de generacion propio sin dependencia de transformers (`generate.py`).
- Generacion de una secuencia a la vez; se admiten lotes con padding a la derecha para evaluacion.
- No dispone de soporte de KV cache: las generaciones largas recalculan el prompt en cada paso.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento con etiquetas think.

## Casos de uso

- Evaluacion de arquitecturas en bucle: investigar como escala la calidad con el numero de pasadas usando los niveles `low`, `medium` y `high` sobre el mismo checkpoint, sin reentrenar.
- Prototipado de pipelines de generacion de texto: validar integracion con transformers (`AutoModelForCausalLM`, `pipeline`) en entornos de desarrollo con presupuesto minimo de GPU.
- Educacion e investigacion sobre modelos de lenguaje: estudio de tokenizadores BPE byte-level pequenos (4.096 tokens) y su efecto en tareas gramaticales medidas con BLiMP.
- Pruebas de inferencia en CPU o GPU integrada: con 5,76M de parametros y pesos safetensors, el modelo cabe en memoria de sistemas muy modestos para experimentos de generacion corta.
- Benchmarking reproducible de modelos sub-10M: emplear las puntuaciones publicadas con `lm-eval` 0.4.12 como referencia para comparar nuevos checkpoints de la misma clase.
- Generacion con presupuesto de computo variable: en escenarios de alto throughput (por ejemplo, completado masivo de plantillas cortas) usar `effort="low"` con 2 pasadas, y reservar `high` (4 pasadas) para la salida final.
- Auditar el impacto de la ausencia de KV cache: medir el coste de generaciones de hasta 512 tokens y disenar estrategias de batching con padding a la derecha.

## Benchmarks y rendimiento

Resultados de evaluacion zero-shot con `lm-eval` 0.4.12 publicados por el autor. BLiMP en exactitud; ARC-Easy, ARC-Challenge, HellaSwag y PIQA en exactitud normalizada por longitud; WikiText-2 en perplejidad de bytes (menor es mejor).

| Esfuerzo | BLiMP | ARC-Easy | ARC-Challenge | HellaSwag | PIQA | WikiText-2 byte-ppl |
|---|---|---|---|---|---|---|
| min-spark-low | 67,11% | 35,10% | 23,21% | 27,91% | 54,13% | 2,8783 |
| min-spark-medium | 69,19% | 37,08% | 22,78% | 27,92% | 54,30% | 2,7747 |
| min-spark-high | 69,18% | 37,08% | 22,87% | 27,91% | 54,35% | 2,7747 |

Comparativa publicada por el autor frente a modelos de la misma clase:

| Modelo | Parametros | BLiMP | ARC-Easy | ARC-Challenge | HellaSwag | PIQA |
|---|---|---|---|---|---|---|
| min-spark | 5,76M | 69,19% | 37,08% | 23,21% | 27,92% | 54,35% |
| GPT-S2-5M | 5M | No disponible | 33,92% | 22,87% | 27,87% | 57,56% |
| SLM-10M | 10M | No disponible | 35,52% | 23,46% | 27,40% | 57,07% |
| michel-nano-v2 | 8M | 72,52% | 35,90% | 21,84% | 27,40% | 56,75% |

El autor compara tambien con KeyLM (75,25M de parametros, 18B tokens de entrenamiento), que reporta 29,9% en la media de ARC, 29,7% en HellaSwag y 60,0% en PIQA.

## Requisitos de hardware

- VRAM estimada: los 5,76M de parametros en FP32 ocupan aproximadamente 23 MB, y en FP16/bf16 unos 11,5 MB; los pesos son safetensors en el repositorio.
- GPU recomendadas: el modelo cabe en cualquier GPU con 1 GB de VRAM o mas, incluidas GTX 1050, GTX 1650, RTX 3060 y superiores; el autor usa `.to("cuda")` en sus ejemplos.
- Cabe sin problema en GPU de consumo e incluso en CPU para generaciones cortas; no se publican mediciones en otros aceleradores.
- Opciones de despliegue: transformers con `trust_remote_code=True` (modelo y tokenizador), pipeline de transformers y el script `generate.py` incluido sin dependencia de transformers.
- Limitaciones de rendimiento: no hay KV cache, por lo que el prompt se recalcula en cada paso de generacion; se genera una secuencia cada vez y el contexto maximo es de 512 tokens.
- Latencia y throughput estimados: no disponibles; dependen directamente del nivel de esfuerzo (2, 3 o 4 pasadas por el nucleo).

## Comparativa con modelos similares

| Aspecto | min-spark | GPT-S2-5M | SLM-10M | michel-nano-v2 |
|---|---|---|---|---|
| Parametros | 5,76M | 5M | 10M | 8M |
| Contexto | 512 tokens | No disponible | No disponible | No disponible |
| BLiMP | 69,19% | No disponible | No disponible | 72,52% |
| ARC-Easy | 37,08% | 33,92% | 35,52% | 35,90% |
| ARC-Challenge | 23,21% | 22,87% | 23,46% | 21,84% |
| HellaSwag | 27,92% | 27,87% | 27,40% | 27,40% |
| PIQA | 54,35% | 57,56% | 57,07% | 56,75% |
| Licencia | Apache 2.0 | No disponible | No disponible | No disponible |
| Disponibilidad | Hugging Face (SLM-Records/MinimaLabs__min-spark) | [Hugging Face](https://huggingface.co/AxiomicLabs/GPT-S2-5M) | [Hugging Face](https://huggingface.co/LiodonAI/SLM-10M) | [Hugging Face](https://huggingface.co/finnianx/michel-nano-v2) |

min-spark destaca en ARC-Easy (37,08%) y HellaSwag (27,92%) dentro de este grupo, mientras que michel-nano-v2 obtiene el mejor BLiMP (72,52%) y PIQA favorece a GPT-S2-5M (57,56%). El rasgo exclusivo de min-spark es el control de esfuerzo en inferencia.

## Limitaciones y advertencias

- Riesgo de alucinacion elevado por escala: con 5,76M de parametros y 37,08% en ARC-Easy y 27,92% en HellaSwag, las puntuaciones son propias de un modelo miniatura y no deben interpretarse como fiabilidad en conocimiento factual.
- Ventana de contexto muy limitada: 512 tokens; no es adecuado para documentos largos ni conversaciones extensas.
- Rendimiento degradado en generaciones largas: sin KV cache, cada token nuevo obliga a recalcular el prompt, con coste creciente hasta el limite de contexto.
- Generacion secuencial: solo una secuencia a la vez; el batching con padding a la derecha esta pensado para evaluacion, no para servir produccion.
- Idiomas: la model card no declara idiomas soportados; los datos de entrenamiento (FineWeb-Edu y FineMath) son mayoritariamente en ingles y el vocabulario de 4.096 tokens limita el multilingue.
- Carga de codigo remoto: requiere `trust_remote_code=True`, con la superficie de riesgo que implica ejecutar codigo del autor; las etiquetas del Hub indican arquitectura y tokenizador personalizados (`custom-architecture`, `custom-tokenizer`).
- Beneficio marginal del esfuerzo alto: los resultados de `medium` y `high` son practicamente identicos (BLiMP 69,19% vs 69,18%; ARC-Easy 37,08% en ambos), por lo que la cuarta pasada rara vez compensa.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo de investigacion de 5,76M de parametros no se recomienda para aplicaciones en produccion que requieran calidad de texto o razonamiento.
- Repositorio recien creado (0 descargas, 0 likes en los metadatos consultados): no hay evidencia de la comunidad sobre robustez ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/MinimaLabs__min-spark
- Repositorio referenciado en la model card: "MinimaLabs/min-spark" (carga mediante transformers; script `generate.py` incluido en el repositorio)
- GPT-S2-5M: https://huggingface.co/AxiomicLabs/GPT-S2-5M
- SLM-10M: https://huggingface.co/LiodonAI/SLM-10M
- michel-nano-v2: https://huggingface.co/finnianx/michel-nano-v2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Paper, blog o demo oficiales: no disponibles en la informacion consultada.

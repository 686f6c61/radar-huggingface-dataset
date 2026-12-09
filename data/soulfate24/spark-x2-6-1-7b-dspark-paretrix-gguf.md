# Soulfate24/Spark-X2.6-1.7B-DSpark-Paretrix-GGUF

## Resumen

Spark-X2.6-1.7B-DSpark-Paretrix-GGUF es un conjunto de cuantizaciones GGUF del modelo base XHToken/Spark-X2.6-1.7B, un transformer de 1.707 millones de parametros (1,7B) orientado a generacion de texto y flujos de agente. Lo publica el usuario Soulfate24 bajo licencia Apache 2.0, e incluye ademas dos borradores de decodificacion especulativa (drafts) del proyecto DSpark, pensados para acelerar la inferencia en llama.cpp.

La aportacion principal no es el modelo en si, sino la metodologia de cuantizacion Paretrix: en lugar de aplicar una unica familia de bits a toda la red (Q4_K_M, Q5_K_M, etc.), mide la respuesta de cada clase de tensor a cada tipo de cuantizacion contra los logits en BF16 y planifica cada nivel mediante una mochila exacta que maximiza la relacion calidad/tamano. El resultado son niveles con nombres propios (Fidelity-48pc, Quality-36pc, Nano-27pc, Pico-24pc, etc.) que, segun la model card, dominan en el frente de Pareto a las cuantizaciones estandar de llama.cpp.

El interes practico es doble: por un lado, ofrece pesos de 728 MiB a 1.569 MiB para un modelo de 1,7B con contexto declarado de 131.072 tokens; por otro, los drafts lite permiten multiplicar por 1,49-1,83 la velocidad de generacion en una RTX 4060 de 8 GB. Esta pensado para desarrolladores que quieran ejecutar un LLM pequeno con capacidades de agente en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Spark2.5, segun claves `dflash.backbone = spark2_5`); detalles internos no disponibles |
| Parametros totales | 1.707.657.216 (1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (mencionado en la model card a proposito del draft oficial) |
| Tipos de cuantizacion | Niveles Paretrix propios: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; ademas Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx de referencia; drafts en Paretrix-Balanced y BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 26,1 GB con multiples niveles); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base XHToken/Spark-X2.6-1.7B mas alla de su pertenencia a la familia Spark2.5 y de que es un transformer de 1,7B parametros. La model card de esta publicacion se centra en el proceso de cuantizacion, no en el entrenamiento del modelo original: no se especifican numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones como atencion lineal o decodificacion especulativa nativa en el modelo base.

Lo que si se describe con detalle es el pipeline Paretrix. Se parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure); para cada clase de tensor se prueba individualmente cada tipo de cuantizacion y se mide la divergencia frente a los logits en BF16; con esas celdas, una mochila exacta planifica cada nivel y un duelo en el regimen de veredicto (contexto 4.096 x 8) decide si el plan sustituye al campeon. La model card afirma 27 dominaciones estrictas en el frente de Pareto. Los drafts DSpark son modulos de decodificacion especulativa: el oficial tiene 5 capas con bloque 7; el lite se poda a 4 capas y FFN 1536, con una tabla de readout propia (`d2t`) sobre 32.768 tokens y entrenamiento en bloques no causales de 3 a 5 tokens.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Orientado a flujos de agente (etiqueta `agent` en el repo).
- Compatible con decodificacion especulativa mediante los drafts DSpark incluidos, con aceleracion de hasta x1,83 en KV q5_1.
- Inferencia via llama.cpp con soporte de Spark2.5 y DSpark (PR #31372 hasta su integracion upstream).
- Soporte de plantilla de chat (la model card indica que se aplica en todas las pruebas).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no disponible en la informacion.

## Casos de uso

- Asistente conversacional local en hardware de consumo: con el nivel Femto-21pc (728 MiB) o Pico-24pc (821 MiB) cabe holgadamente en GPUs de 8 GB y permite desplegar un chatbot en ingles o chino sin conexion, usando llama-server con la plantilla de chat.
- Agente de automatizacion de tareas con contexto largo: el modelo declara 131.072 tokens de contexto, adecuado para resumir repositorios, tramitar documentacion extensa o mantener estado de una sesion de agente multi-paso; conviene mantener la KV cache en f16 mientras quepa.
- Servicio de generacion de texto de bajo coste en produccion: el nivel Quality-36pc (1.193 MiB) ofrece, segun la model card, un KLD de 0,0475 frente a Q5_K_M-imx, lo que lo hace util para endpoints con requisitos de latencia y memoria ajustados.
- Aceleracion de inferencia en pipelines existentes: los drafts dspark-lite32K (143 MiB) permiten activar decodificacion especulativa en llama.cpp con `--spec-type draft-dspark`, multiplicando el throughput por 1,49-1,83 segun el tipo de KV cache.
- Prototipado e investigacion de cuantizacion: el repositorio sirve como caso de estudio reproducible de la suite Paretrix, con tablas de PPL, KLD y RMS delta-p por nivel, util para comparar metodologias de cuantizacion.
- Despliegue en entornos con restricciones de almacenamiento: el nivel Femto-21pc (728 MiB) o Nano-27pc (913 MiB) permiten empaquetar el modelo junto a otros componentes en imagenes de contenedor pequenas.
- Traduccion y generacion bilingue en/zh: al soportar ambos idiomas, puede emplearse en herramientas de soporte o documentacion para mercados angloparlantes y chinos.

## Benchmarks y rendimiento

La model card publica metricas de calidad de cuantizacion (PPL, delta PPL, KLD, RMS delta-p y top-p) medidas contra los logits en BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Nivel | MiB | PPL | Delta PPL | KLD | RMS delta-p | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1736 | 36,5458 | +0,3304 | 0,0063 | 1,87% | 95,8% |
| Fidelity-48pc | 1569 | 36,9229 | +0,7075 | 0,0112 | 2,31% | 94,4% |
| Precision-42pc | 1378 | 36,6112 | +0,3958 | 0,0240 | 3,43% | 91,9% |
| Q6_K-imx (stock) | 1341 | 36,0955 | -0,1199 | 0,0412 | 4,58% | 89,7% |
| Q5_K_M-imx (stock) | 1194 | 36,9116 | +0,6962 | 0,0783 | 5,87% | 86,1% |
| Quality-36pc | 1193 | 35,5382 | -0,6772 | 0,0475 | 4,91% | 88,3% |
| Compact-33pc | 1100 | 35,0852 | -1,1301 | 0,0802 | 6,14% | 85,3% |
| Mini-30pc | 1008 | 35,8471 | -0,3683 | 0,1080 | 7,19% | 82,8% |
| IQ4_XS-imx (stock) | 971 | 37,6804 | +1,4651 | 0,2738 | 11,20% | 74,8% |
| Nano-27pc | 913 | 35,9161 | -0,2993 | 0,1804 | 9,08% | 78,7% |
| IQ3_M-imx (stock) | 848 | 53,2317 | +17,0163 | 0,5221 | 16,45% | 65,7% |
| Pico-24pc | 821 | 35,9624 | -0,2530 | 0,3312 | 12,26% | 71,9% |
| Femto-21pc | 728 | 42,4421 | +6,2267 | 0,5523 | 15,88% | 65,3% |

Rendimiento de los drafts (RTX 4060 8 GB, llama.cpp build 13024, prefijo de 16.000 tokens, `--spec-draft-n-max 5`):

| Draft | Tamano | KV q8_0 | KV q5_1 |
|---|---:|---:|---:|
| dspark-Paretrix-Balanced (oficial) | 232 MiB | 129,4 t/s (x1,36) | 129,4 t/s (x1,62) |
| dspark-lite32K-Paretrix-Balanced | 143 MiB | 140,2 t/s (x1,49) | 144,8 t/s (x1,83) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 728 MiB (Femto-21pc) y 1.569 MiB (Fidelity-48pc) para los pesos; anadir la KV cache del contexto elegido (en f16 recomendado por el autor mientras quepa).
- El draft lite ocupa 143 MiB y el oficial 232 MiB adicionales; la KV del draft es de 512 tokens (unos pocos MiB).
- Cabe en GPUs de consumo: la model card cita pruebas en una RTX 4060 de 8 GB; tambien cabe en RTX 3060, RTX 4070, etc.
- GPUs de datacenter (A100, H100) no son necesarias para este tamano, aunque son compatibles.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de Spark2.5 y DSpark; el repo incluye pesos GGUF listos para usar. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Throughput medido con decodificacion especulativa: 140,2-144,8 t/s con el draft lite en RTX 4060 8 GB; el modelo solo alcanza 129,4 t/s segun la tabla comparativa.
- El autor recomienda mantener la KV cache del target en f16 y, si no cabe, usar `-ctk q8_0 -ctv q8_0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Spark-X2.6-1.7B-DSpark-Paretrix (este) | 1,7B | 131.072 | Apache 2.0 | GGUF | Niveles Paretrix con draft especulativo |
| Qwen2.5-1.5B | 1,5B | 32.768 | Apache 2.0 | safetensors, GGUF | Referencia de la misma categoria; sin draft especulativo |
| Llama 3.2-1B | 1,2B | 131.072 | Llama 3.2 Community | safetensors, GGUF | Contexto largo comparable; licencia mas restrictiva |
| Gemma 2-2B | 2,6B | 8.192 | Gemma Terms | safetensors, GGUF | Mayor tamano, contexto mas corto |

La comparacion se limita a parametros, contexto y licencia porque no hay benchmarks de tareas publicados para este modelo. Los datos de los modelos alternativos son de conocimiento general y no proceden de la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado de castellano.
- No se han publicado evaluaciones de sesgo, toxicidad o alucinacion; el riesgo de alucinacion es el habitual en modelos de 1,7B y debe mitigarse con verificacion externa.
- El modelo base es de terceros (XHToken); esta publicacion solo aporta cuantizaciones, por lo que la calidad final depende del modelo original.
- Los drafts DSpark requieren una build de llama.cpp con soporte de Spark2.5 y DSpark (PR #31372 hasta su integracion upstream); las builds anteriores ignoran la clave `dflash.backbone` y pueden fallar al cargar (`blk.0.attn_q_norm.weight` no encontrado en versiones previas a la resubida del 2026-12-01).
- Con KV cache cuantizada, cada bloque verificado reconvierte toda la cache, con un coste que crece con el contexto; el autor recomienda f16 mientras quepa.
- El nivel Femto-21pc muestra un deterioro notable (PPL 42,44 frente a 35-36 del resto; KLD 0,55), por lo que no es adecuado para tareas sensibles a la calidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base XHToken/Spark-X2.6-1.7B antes de desplegar en produccion.
- El repositorio ocupa 26,1 GB por incluir todos los niveles; conviene descargar solo el nivel necesario.
- No hay informacion sobre tool calling, modo thinking ni capacidades multimodales; no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Spark-X2.6-1.7B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Draft DSpark oficial: https://huggingface.co/XHToken/Spark-X2.6-1.7B-DSpark-GGUF
- Suite de cuantizacion Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de soporte Spark2.5 y DSpark en llama.cpp: PR #31372 (referenciada en la model card; no se dispone de URL directa en la informacion proporcionada)

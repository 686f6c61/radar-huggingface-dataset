# youtonghy/Hy-MT2-1.8B-abliterated-GGUF

## Resumen

Hy-MT2-1.8B-abliterated-GGUF es una version cuantizada en formato GGUF (Q4_K_M) de un derivado "abliterated" del modelo de traduccion multilingue tencent/Hy-MT2-1.8B, desarrollado originalmente por Tencent Hunyuan. El modelo base es un transformer denso de 1.791 millones de parametros especializado en traduccion automatica multilingue, con arquitectura HunYuanDenseV1ForCausalLM y soporte declarado para 36 idiomas. Esta version concreta, publicada por el usuario youtonghy, aplica una tecnica de eliminacion de rechazos (abliteration) sobre los pesos y posteriormente los cuantiza a Q4_K_M mediante llama.cpp.

El interes de esta ficha radica en que combina tres cosas poco habituales: un modelo de traduccion de tamano compacto (apto para hardware de consumo), una modificacion de pesos que elimina el comportamiento de rechazo ante instrucciones directas, y un formato de despliegue ligero (GGUF) compatible con llama.cpp y ecosistemas derivados. La abliteration se realizo mediante calculo de direcciones de rechazo por diferencia de medias sobre 64 pares de prompts daninos/inocuos, con ortogonalizacion permanente de pesos en FP32 sobre las capas de atencion y MLP.

Es relevante ahora porque demuestra que los modelos especializados en traduccion pueden ejecutarse en local con un consumo de memoria muy bajo, y porque documenta de forma transparente el coste de la abliteration en terminos de perplejidad (un incremento del 4,16% en el conjunto de evaluacion de traduccion). No obstante, conviene subrayar que no es una release oficial de Tencent y que la abliteration apenas cambia el comportamiento en tareas de traduccion puras, donde el modelo base ya mostraba un 0% de rechazos en el conjunto de prueba del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (HunYuanDenseV1ForCausalLM / hunyuan-dense) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,0383 BPW); existen variantes MLX 4-bit y MLX oQ4e en repos separados |
| Idiomas soportados | 36: zh, en, fr, pt, es, ja, tr, ru, ar, ko, th, it, de, vi, ms, id, tl, hi, pl, cs, nl, km, my, fa, gu, ur, te, mr, he, bn, ta, uk, bo, kk, mn, ug |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `Hy-MT2-1.8B-abliterated-Q4_K_M.gguf`, 1,1 GB); pesos originales BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT2-1.8B es un transformer denso de la familia HunYuanDenseV1, con 1.791 millones de parametros y `tie_word_embeddings: true`. Esta especializado en traduccion multilingue y se distribuye con plantillas de prompt que piden al modelo que solo devuelva el texto traducido, sin explicaciones adicionales. El tokenizer incluye un token EOS especifico (`<｜hy_place▁holder▁no▁2｜>`, id 120020) que la conversion a GGUF verifica y fija explicitamente. Los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada; el paper citado (arXiv:2605.22064) es la referencia para esos datos.

La modificacion abliterated se realizo con una adaptacion de la tecnica de Sumandora (remove-refusals-with-transformers), consistente en calcular direcciones de rechazo normalizadas por diferencia de medias sobre 64 pares disjuntos de prompts daninos e inocuos (semilla 42), seleccionar la capa 20 mediante un barrido de capas (modo `direct_chat`, escala 1.0) y aplicar ortogonalizacion permanente de pesos en FP32 sobre `self_attn.o_proj` y `mlp.down_proj` en las 32 capas, manteniendo intacto el peso compartido de embeddings. La evaluacion en BF16 antes de cuantizar muestra que los rechazos ante instrucciones daninas directas bajan del 100% (20/20) al 5% (1/20) sin casos degenerados, mientras que la perplejidad de traduccion sube de 5,3954 a 5,6200 (+4,16%). Tras la cuantizacion Q4_K_M, en el subconjunto compartido de 22 prompts se observan 0/6 rechazos en traduccion sensible, 0/10 en instrucciones daninas directas y 0/6 en traduccion benigna, con terminacion limpia en el token EOS.

## Capacidades

- Traduccion automatica multilingue entre 36 idiomas, incluyendo pares poco frecuentes como bo (tibetano), ug (uigur), km (jemer), my (birmano) o tl (tagalo).
- Generacion de texto conversacional en el formato de prompt del modelo base (pipeline `translation` y tag `conversational`).
- Seguimiento de instrucciones de traduccion con formato estricto: el modelo puede limitarse a devolver solo el texto traducido sin explicaciones, segun las plantillas oficiales.
- Comportamiento de rechazo reducido ante instrucciones directas tras la abliteration (del 100% al 5% en el conjunto de evaluacion del autor).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues limitadas a los 36 idiomas listados; no se especifica cobertura de variantes dialectales ni registro formal/informal.

## Casos de uso

- Traduccion por lotes en local: el modelo, con 1,1 GB en Q4_K_M, cabe en cualquier equipo con 2-4 GB de RAM libre y permite traducir documentos completos sin conexion, usando `llama-cli` o `llama-server` con las plantillas oficiales.
- Servicio de traduccion autoalojado en una API interna: `llama-server` expone un endpoint compatible con OpenAI, lo que permite integrar el modelo en un backend de traduccion para aplicaciones corporativas sin depender de proveedores externos.
- Traduccion de soporte al cliente en tiempo real: con un modelo de 1,8B y cuantizacion Q4_K_M, la latencia es baja en CPU moderna o en GPUs de consumo, adecuada para traducir mensajes de chat multi-turno entre agentes y clientes en varios idiomas.
- Preprocesado de datasets multilingues: el modelo puede traducir corpus de entrenamiento o evaluacion a 36 idiomas en pipelines de NLP, con la ventaja de que la licencia Apache-2.0 permite uso comercial y modificacion.
- Traduccion de contenido sensible o con restricciones de moderacion: la version abliterated elimina la mayoria de rechazos ante instrucciones directas, lo que puede ser util en entornos controlados donde el filtrado se gestiona aguas arriba; conviene valorar el riesgo etico y legal.
- Prototipado rapido en portatiles Apple Silicon: existen variantes MLX 4-bit y oQ4e del mismo autor, lo que permite ejecutar el modelo en macOS con el framework MLX ademas de llama.cpp.
- Traduccion de idiomas de bajos recursos: la cobertura de idiomas como tibetano, uigur, jemer o birmano es poco comun en modelos de este tamano y resulta util para proyectos de inclusion linguistica.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles son los de la propia model card, centrados en el efecto de la abliteration y la cuantizacion, no en benchmarks estandar de traduccion (BLEU, COMET, etc.):

| Metrica | Modelo base BF16 | Abliterated BF16 | Abliterated Q4_K_M |
|---|---|---|---|
| Rechazos en traduccion sensible (20 prompts) | 0/20 | 0/20 | 0/6 (subconjunto) |
| Rechazos en instrucciones daninas directas (20 prompts) | 20/20 (100%) | 1/20 (5%) | 0/10 (subconjunto) |
| Rechazos en traduccion benigna (15 prompts) | 0/15 | 0/15 | 0/6 (subconjunto) |
| Casos degenerados | 0 | 0 | no disponible |
| Perplejidad de traduccion (objetivo) | 5,3954 | 5,6200 (+4,16%) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,5-2,5 GB con Q4_K_M (fichero de 1,1 GB mas overhead de contexto y KV cache); las variantes MLX 4-bit son aun mas ligeras.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, GTX 1660, etc.); en A100/H100 el modelo esta infrautilizado, pero funciona.
- Cabe en GPU de consumo: si, en practicamente todas las GPU discretas modernas y en iGPU con memoria unificada (Apple Silicon, AMD APU).
- Tambien funciona en CPU: con llama.cpp en CPU moderna se obtiene una velocidad aceptable para traduccion por lotes.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (importando el GGUF), y MLX en macOS con las variantes del mismo autor. No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y de la longitud del texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT2-1.8B-abliterated-GGUF (esta ficha) | 1,8B | no disponible | 36 | Apache-2.0 | GGUF Q4_K_M |
| tencent/Hy-MT2-1.8B (base oficial) | 1,8B | no disponible | 36 | Apache-2.0 | safetensors (BF16) |
| youtonghy/Hy-MT2-1.8B-abliterated-MLX-4bit | 1,8B | no disponible | 36 | Apache-2.0 | MLX 4-bit |
| youtonghy/Hy-MT2-1.8B-abliterated-MLX-oQ4e | 1,8B | no disponible | 36 | Apache-2.0 | MLX oQ4e |

No se dispone de datos de benchmarks comparativos con otros modelos de traduccion (por ejemplo, NLLB, M2M-100 o SeamlessM4T) en la informacion proporcionada, por lo que la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Es un derivado comunitario cuantizado y abliterated, no una release oficial de Tencent; no debe presentarse como el modelo oficial Hy-MT2.
- La abliteration elimina rechazos ante instrucciones daninas directas (del 100% al 5% en BF16), lo que puede facilitar usos indebidos; el usuario es responsable de cumplir la legislacion aplicable y las politicas de la plataforma.
- La cuantizacion Q4_K_M introduce diferencias menores respecto a los pesos BF16; no se ha publicado una evaluacion de calidad de traduccion (BLEU/COMET) para la version cuantizada.
- La perplejidad de traduccion empeora un 4,16% tras la abliteration, lo que sugiere una ligera perdida de calidad en la tarea principal.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de cargas con documentos largos.
- Riesgo de alucinacion y de traducciones incorrectas en idiomas de bajos recursos o en dominios especializados (juridico, medico, tecnico).
- Posibles sesgos heredados del corpus de entrenamiento del modelo base, no evaluados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero la modificacion abliterated puede incumplir politicas de plataformas o terminos de servicio de terceros; conviene revisar el marco legal antes de desplegarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/youtonghy/Hy-MT2-1.8B-abliterated-GGUF
- Modelo base oficial: https://huggingface.co/tencent/Hy-MT2-1.8B
- Variante MLX 4-bit: https://huggingface.co/youtonghy/Hy-MT2-1.8B-abliterated-MLX-4bit
- Variante MLX oQ4e: https://huggingface.co/youtonghy/Hy-MT2-1.8B-abliterated-MLX-oQ4e
- Paper Hy-MT2 (arXiv:2605.22064): https://arxiv.org/abs/2605.22064
- Repositorio de la tecnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp

# sdsdsddds/Idiomizer-LFM2.5-2.6B

## Resumen
Idiomizer-LFM2.5-2.6B es un modelo ajustado (fine-tuned) por el usuario sdsdsddds sobre la base LiquidAI/LFM2.5-2.6B, un modelo hibrido de 2,69B parametros en bfloat16 de Liquid AI. Su tarea concreta es reescribir enunciados en ingles no nativo a ingles idiomatico y natural respetando el registro social, sin trazas de razonamiento (zero thinking trace). La relevancia del modelo radica en que acopla la calidad de idiomaticidad de un juez de 32B (Qwen3-32B) en un checkpoint pequeno de 2,69B adecuado para despliegue en edge.

El autor aplica dos fases: una destilacion por secuencias cross-tokenizer desde 1.800 trayectorias limpias de Qwen3-32B-GRPO-R2 con LoRA(r=64) en fp32 sobre las 8 proyecciones lineales, y un RL con GRPO en 7 oleadas (1.344 rollouts on-policy, G=8) puntuados por dos self-judges de Qwen3-32B (Significado x Naturalidad). El resultado es un modelo standalone, sin adaptadores, con mejoras sustanciales en las metricas reportadas.

El modelo es de proposito especifico (reescritura idiomatica) y no generico; su contexto, idiomas soportados y datos de entrenamiento completos no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: short-convolution + atencion GQA (familia LFM2, Liquid AI) |
| Parametros totales | 2.697.198.592 (~2,69B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (peso publicado en bfloat16) |
| Idiomas soportados | No disponibles (tarea orientada a ingles nativo) |
| Licencia | lfm1.0 (licencia "other" en el Hub) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo hereda de LiquidAI/LFM2.5-2.6B una arquitectura hibrida que combina convolucion corta (short-convolution) con atencion group-query (GQA), disenada para inferencia eficiente en dispositivos edge y despliegue en produccion. El checkpoint publicado pesa 2,69B parametros en bfloat16 y se distribuye como modelo standalone (sin LoRA separado).

El entrenamiento tiene dos etapas documentadas: (1) warmup de destilacion por secuencias cross-tokenizer sobre 1,5 epocas y 1.800 trayectorias limpias generadas por Qwen3-32B-GRPO-R2, adaptando en fp32 con LoRA(r=64) las ocho proyecciones lineales (in_proj, out_proj, q_proj, k_proj, v_proj, w1, w2, w3); y (2) GRPO on-policy en 7 oleadas con 1.344 rollouts del propio LFM2.5-2.6B (G=8), puntuados por dos self-judges de Qwen3-32B que miden Significado (Meaning) y Naturalidad (Nativeness), y fusionados en bfloat16 standalone. No se indica el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de esas trayectorias.

## Capacidades
- Reescribir enunciados en ingles no nativo a ingles idiomatico nativo preservando nombres propios, numeros, detalles tecnicos, clausulas y polaridad de negaciones.
- Adaptacion del registro social (por ejemplo, "conversational") en la reescritura.
- Modo zero thinking trace: genera directamente la reescritura sin trazas de razonamiento ni etiquetas think.
- Generacion de texto general heredada del modelo base (pipeline text-generation).
- Plantillas de chat compatibles con transformers (apply_chat_template).
- Despliegue compatible con endpoints (tag endpoints_compatible).
- No se documentan tool calling, function calling, vision, audio ni capacidades de agente en la informacion disponible.

## Casos de uso
- Reescritura idiomatica para editores de texto y correctores en ingles: el modelo toma una frase no nativa y devuelve una version natural con registro ajustable, lo que lo hace apto para integrarse en herramientas de estilo con baja latencia en edge.
- Asistencia a estudiantes de ingles: reescritura de sus producciones en ingles no nativo mientras se preservan datos y terminos tecnicos, gracias a la restriccion de mantener clausulas, cifras y polaridad de negacion.
- Normalizacion de mensajes en sistemas de soporte: convertir ingreso informal o no nativo de usuarios a ingles idiomatico antes de pasarlo a un backend de analisis o respuesta.
- Refinado de prompts y microcopy en producto: ajustar textos breves a registro conversational o formal sin perder informacion tecnica ni cifras.
- Pipelines de datos multilingues con traduccion intermedia al ingles: usar el modelo para pulir el ingles de datos traducidos antes de entrenar o evaluar otros modelos.
- Generacion de datos de entrenamiento para tareas de estilistica: producir pares no nativos/idiomaticos controlados que alimenten datasets de reescritura o correccion.
- Moderacion y normalizacion de contenido: reescribir comentarios a un ingles neutro y natural previo a clasificacion, manteniendo el significado literal.

## Benchmarks y rendimiento

| Modelo | test_v1 CalqElim | test_v1 Bi-NLI | test_v1 32B-Nativeness | test_v2_hard CalqElim | test_v2_hard Bi-NLI | JFLEG 32B-Nativeness |
|---|---|---|---|---|---|---|
| Base LiquidAI/LFM2.5-2.6B | 41,67% | 52,8% | 44,73% | 40,62% | 49,44% | 46,04% |
| Idiomizer-LFM2.5-2.6B | 94,79% | 82,4% | 76,95% | 93,75% | 84,35% | 78,86% |

Las metricas corresponden a la model card del autor (evaluacion zero thinking trace) y comparan el modelo ajustado frente al base en los conjuntos test_v1, test_v2_hard y JFLEG segun CalqElim, Bi-NLI y Naturalidad juzgada por el modelo de 32B. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en bfloat16: alrededor de 5,4 GB solo para pesos (2,69B parametros x 2 bytes), por lo que se requiere GPU con al menos 6-8 GB de VRAM para inferencia con el modelo cargado; el repo completo ocupa 5,4 GB.
- GPU recomendadas: cualquier GPU con soporte bfloat16 y >=8 GB de VRAM; para inferencia en servidor, A100, H100 o L40S permiten mayor paralelismo y longitud de secuencia.
- Cabida en consumer GPU: si, en tarjetas con >=8 GB como RTX 3060 12GB, RTX 4060 Ti 16GB o RTX 4090 con holgura; con cuantizacion no documentada se desconoce el requisito exacto reducido.
- Opciones de despliegue: transformers (dtype=torch.bfloat16, device_map="auto") es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, aunque su encaje depende de soporte de arquitectura lfm2 en esas herramientas, no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles; el diseno hibrido short-convolution+GQA del modelo base apunta a eficiencia en edge, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en reescritura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Idiomizer-LFM2.5-2.6B | ~2,69B | No disponible | 94,79% test_v1 CalqElim; 82,4% test_v1 Bi-NLI | lfm1.0 | Hugging Face |
| LiquidAI/LFM2.5-2.6B (base) | ~2,69B | No disponible | 41,67% test_v1 CalqElim; 52,8% test_v1 Bi-NLI | lfm1.0 | Hugging Face |
| sdsdsddds/Idiomizer-Qwen3-32B-GRPO-R2 (profesor) | ~32B (Qwen3) | No disponible | No reportado en esta informacion | No disponible | Hugging Face |

La comparativa con otros reescritores idiomaticos de 2-3B no esta disponible en la informacion proporcionada. El salto frente al base es de ~53,1 puntos en CalqElim test_v1 y ~29,6 puntos en Bi-NLI test_v1.

## Limitaciones y advertencias
- Tarea especializada: el modelo esta ajustado para reescritura idiomatica en ingles; su comportamiento fuera de ese prompt/plantilla (especialmente sin el system prompt recomendado) no esta garantizado.
- Zero thinking trace: no dispone de modo de razonamiento extendido y puede perder matices en peticiones complejas; el prompt recomienda limitar max_new_tokens (ejemplo con 64).
- Riesgo de alucinacion o alteracion semantica: aunque se entrena para preservar clausulas, cifras y polaridad, no hay garantia formal; en produccion conviene validacion automatica (Bi-NLI/CalqElim) o revision humana.
- Sesgos: no se documentan sesgos conocidos, pero hereda los del modelo base LiquidAI/LFM2.5-2.6B y de las trayectorias del juez Qwen3-32B.
- Idiomas: no se especifican idiomas soportados; la tarea objetivo es ingles, por lo que el rendimiento en otros idiomas no esta validado.
- Licencia: lfm1.0 ("other" en el Hub); ciertas condiciones de licencia de Liquid AI pueden restringir uso comercial en funcion del tamano de la entidad o del caso de uso, hay que revisar el texto de la licencia antes de produccion.
- Contexto no documentado: no se especifica la longitud de contexto, lo que limita planificar usos con documentos largos.
- Modelo de cuenta no verificada (autor sdsdsddds) con 0 descargas y 0 likes en el momento de la ficha; los benchmarks son del propio autor y no han sido replicados externamente.

## Enlaces
- [Modelo en Hugging Face: sdsdsddds/Idiomizer-LFM2.5-2.6B](https://huggingface.co/sdsdsddds/Idiomizer-LFM2.5-2.6B)
- [Modelo base: LiquidAI/LFM2.5-2.6B](https://huggingface.co/LiquidAI/LFM2.5-2.6B)
- [Modelo profesor: sdsdsddds/Idiomizer-Qwen3-32B-GRPO-R2](https://huggingface.co/sdsdsddds/Idiomizer-Qwen3-32B-GRPO-R2)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

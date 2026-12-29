# sdsdsddds/Idiomizer-Qwen3-14B

## Resumen

Idiomizer-Qwen3-14B es un adaptador LoRA publicado por el usuario sdsdsddds sobre el modelo base Qwen3-14B de Alibaba. Su proposito es reescribir enunciados en ingles no nativo hacia ingles idiomatico nativo, respetando el registro social (por ejemplo, cotidiano, academico o profesional) y conservando nombres propios, cifras, detalles tecnicos, clausulas y polaridad de negaciones.

El adaptador se entrena mediante una combinacion de destilacion on-policy con GKD desde un modelo profesor de 32B de la misma familia (Idiomizer-Qwen3-32B-GRPO-R2), seguida de una fase de refinamiento con GRPO y un juez duplicado de 32B. El resultado es un modelo "zero-thinking-trace": genera la reescritura directamente con `enable_thinking=False`, sin etiquetas think, lo que reduce latencia y tokens de salida frente a los modelos con modo de razonamiento activado.

Es relevante ahora porque demuestra un caso de destilacion intra-familia en Qwen3 con adaptadores de bajo rango: el adaptador ocupa aproximadamente 1 GB y, combinado con la version cuantizada en 4 bits del base (unsloth/Qwen3-14B-bnb-4bit), puede ejecutarse en GPU consumer como T4 de 15 GB o L4 de 24 GB. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (parametros base de Qwen3-14B; adaptador LoRA con r=64, alpha=128) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada de Qwen3-14B; la model card no la especifica) |
| Tipos de cuantizacion | Base disponible en 4 bits para bnb (unsloth/Qwen3-14B-bnb-4bit) y en bfloat16 (Qwen/Qwen3-14B); el adaptador LoRA se carga sobre el base y su cuantizacion depende del script del usuario |
| Idiomas soportados | No disponible (el entrenamiento se describe en torno a reescritura de ingles no nativo a ingles idiomatico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con estructura PEFT (adaptador LoRA) |

## Arquitectura y entrenamiento

La estrategia de entrenamiento documentada por el autor se divide en tres etapas secuenciales dentro de la familia Qwen3, usando el modelo Idiomizer-Qwen3-32B-GRPO-R2 como profesor:

1. Step 2 - Warmup por logits suaves Top-64: 1,5 epocas sobre 1.800 distribuciones de probabilidad exactas en 65 buckets (Top-64 U {y_t} + cola), con alpha=0.85 y forward_weight=0.50.
2. Step 3 - Destilacion on-policy GKD: dos olas con 576 rollouts generados en vivo por el modelo de 14B y puntuados token a token por el profesor de 32B, usando una DistiLLM Skewed Reverse KL mode-seeking (alpha=0.85, forward_weight=0.15).
3. Step 4 - Refinamiento GRPO con juez auto-dual: tres olas con 480 rollouts on-policy (G=8), optimizando una recompensa compuesta de Significado x Naturalidad definida como R = M^1.5 * (1 + 3N) + 1.5M - P_guard, con KL exacto post-GKD mediante dos adaptadores.

El adaptador LoRA usa r=64 y alpha=128, con 256,9 millones de parametros entrenables. La model card no detalla el dataset fuente de los pares (ingles no nativo -> ingles idiomatico), la composicion del corpus ni la duracion total de entrenamiento, ni confirma si se aplico RLHF adicional mas alla del GRPO descrito.

## Capacidades

- Reescritura idiomatica de ingles no nativo a ingles nativo, manteniendo el registro social solicitado (cotidiano, academico, profesional, etc.).
- Preservacion explicita de entidades nombradas, datos numericos, detalles tecnicos, clausulas y polaridad de negaciones.
- Generacion con "zero-thinking-trace": produce la reescritura sin razonamiento visible ni etiquetas think, configurable mediante `enable_thinking=False`.
- Respuesta en una sola salida, sin explicaciones intermedias, apta para pipelines automatizados.
- Soporte de inferencia en 4 bits o bfloat16, segun el modelo base sobre el que se cargue.
- No se documentan capacidades de vision, audio, tool calling, function calling ni agentes multi-paso especificas del adaptador.

## Casos de uso

- Revision editorial de textos academicos de autores no nativos: el modelo reescribe manteniendo terminos tecnicos y cifras, por lo que se integraria como paso previo a revision humana en flujos de editoriales o departamentos de investigacion.
- Localizacion de soporte al cliente: reescribir correos y respuestas de agentes no nativos hacia ingles idiomatico con registro profesional, sin alterar nombres ni numeros de ticket.
- Normalizacion de documentacion tecnica: en pipelines de CI de documentacion se puede ejecutar sobre textos redactados por equipos internacionales para homogeneizar el estilo antes de publicar.
- Preprocesado de datasets de entrenamiento: convertir instrucciones o prompts escritos en ingles no nativo a formulaciones idiomaticas para mejorar la calidad de datasets de SFT.
- Reescritura de articulos para medios sociales: adaptar publicaciones al registro cotidiano o informal preservando nombres propios y enlaces.
- Evaluacion de calidad linguistica en herramientas internas: como componente de un sistema de sugerencias de estilo en editores de texto o plataformas de escritura colaborativa, generando la version idiomatica junto al original.

## Benchmarks y rendimiento

Resultados publicados en la model card (inferencia sin traza de pensamiento):

| Modelo | test_v1 CalqElim | test_v1 Bi-NLI | test_v1 32B-Nativeness | test_v2_hard CalqElim | test_v2_hard Bi-NLI | JFLEG 32B-Nativeness |
|---|---|---|---|---|---|---|
| Base Qwen3-14B | 84,38% | 82,3% | 70,16% | 78,12% | 79,08% | 74,6% |
| Idiomizer-Qwen3-14B | 95,83% | 84,56% | 79,34% | 95,83% | 90,52% | 85,54% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son especificas del autor sobre eliminacion de calcas, inferencia de bi-NLI y naturalidad evaluada por un juez de 32B.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,1 GiB con base en 4 bits (unsloth/Qwen3-14B-bnb-4bit) y el adaptador LoRA. Con base en bfloat16 el autor indica una GPU de 32 GB o superior.
- GPU recomendadas: T4 de 15 GB o L4 de 24 GB para la version en 4 bits; A100, H100 o RTX 4090 para bfloat16.
- Cabe en GPU consumer: si, en GPUs con al menos 15 GB de VRAM usando cuantizacion 4 bits (T4, L4, RTX 4080/4090, RTX 3090).
- Opciones de despliegue: el autor documenta carga con Transformers + PEFT (`PeftModel.from_pretrained`). No se documentan recetas especificas para vLLM, llama.cpp, TGI o Ollama; al ser un adaptador PEFT con base Qwen3-14B, su despliegue en esos motores depende del soporte de LoRA de cada uno, extremo no confirmado en la model card.
- Latencia y throughput: no disponibles. El autor indica `max_new_tokens=64` en el ejemplo de uso, lo que sugiere salidas cortas.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Idiomizer-Qwen3-14B | Qwen3-14B (+ LoRA r=64) | No disponible | Apache 2.0 | Reescritura idiomatica en ingles, sin traza de pensamiento |
| Qwen3-14B (base) | 14B | No disponible | Apache 2.0 | Modelo generalista con modo de razonamiento configurable |
| Idiomizer-Qwen3-32B-GRPO-R2 | Qwen3-32B | No disponible | Apache 2.0 | Version profesor del mismo autor, mayor coste de inferencia |
| Modelos genericos de reescritura (p. ej. instruct de la familia Qwen3) | 7B-14B | No disponible | Apache 2.0 | Reescritura general sin evaluacion especifica de idiomaticidad |

La informacion disponible no permite comparar frente a modelos comerciales de reescritura ni frente a otros modelos abiertos especializados, por lo que esa comparativa figura como no disponible.

## Limitaciones y advertencias

- La model card y el repositorio son muy recientes (creados el 2026-12-29) y no tienen descargas ni likes registrados, por lo que no existe validacion independiente de los resultados reportados.
- Los benchmarks son metricas definidas por el propio autor (CalqElim, Bi-NLI, Naturalidad con juez 32B); no equivalen a evaluaciones estandar reconocidas.
- El modelo esta orientado a un dominio concreto (reescritura de ingles no nativo) y no se documenta su comportamiento en otras tareas ni en idiomas distintos del ingles.
- Riesgo de alucinacion inherente a modelos generativos de 14B; la fase de entrenamiento prioriza preservacion de entidades y polaridad, pero no garantiza ausencia de omisiones o cambios semanticos.
- No se documenta la composicion del dataset de entrenamiento ni el sesgo resultante en registros y estilos.
- Licencia Apache 2.0 en el adaptador; el uso comercial esta permitido, pero conviene verificar la licencia del modelo base elegido (Qwen3-14B o su version cuantizada) porque el resultado final es una combinacion de ambos.
- No se documenta soporte de tool calling, agentes ni formatos estructurados; no apto para ese tipo de pipelines sin validacion previa.
- El modo "zero-thinking-trace" se obtiene con `enable_thinking=False`; si no se configura correctamente, el modelo base puede emitir etiquetas think y romper la salida esperada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sdsdsddds/Idiomizer-Qwen3-14B
- Modelo profesor: https://huggingface.co/sdsdsddds/Idiomizer-Qwen3-32B-GRPO-R2
- Modelo base cuantizado 4 bits: https://huggingface.co/unsloth/Qwen3-14B-bnb-4bit
- Modelo base completo: https://huggingface.co/Qwen/Qwen3-14B

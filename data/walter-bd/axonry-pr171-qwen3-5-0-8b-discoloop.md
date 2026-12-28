# walter-bd/Axonry-pr171-qwen3.5-0.8b-DiscoLoop

## Resumen
Axonry-pr171-qwen3.5-0.8b-DiscoLoop es un modelo de generacion de texto derivado del base `Axonry/pr171-qwen3.5-0.8b` y distribuido por el usuario walter-bd. Aplica una modulacion llamada DiscoLoop, con entrenamiento sobre bucles discretos de varios pasos (`Arm3_Idempotent`, uns 1,2 millones de parametros entrenables adicionales en las capas de atencion completa) que se despliega en inferencia como una unica pasada de prefill (`k=1`).

El modelo tiene 753.597.248 parametros y esta orientado a generacion conversacional con modo de razonamiento (etiquetas think). Su interes practico es que permite probar una tecnica de adaptacion ligera sobre una base Qwen3.5 de 0,8B con licencia Apache-2.0, incluyendo un registro de evaluacion reproducible en MMLU-Pro.

Es un modelo experimental con traccion practicamente nula (0 descargas, 0 likes en el momento de la ficha) y sin informacion de idiomas declarada; debe tratarse como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (`qwen3_5_discoloop`), con adaptacion DiscoLoop mediante LoRA en capas de atencion completa |
| Parametros totales | 753.597.248 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF o similares) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `Axonry/pr171-qwen3.5-0.8b` en la revision `636ec8566ab6b02f11a1147f7cf2c3f09c5e5759` y aplica DiscoLoop: un entrenamiento con bucles discretos de varios pasos (`Arm3_Idempotent`) que anade aproximadamente 1,2 millones de parametros entrenables sobre las capas de atencion completa. En inferencia, el modo `k=1` reduce el mecanismo a una sola pasada de prefill.

La activacion de los adaptadores es condicional: el LoRA se habilita durante el prefill de `prefix + [R][W][ANS]` y se deshabilita durante la decodificacion de las etiquetas think y de la respuesta (opcion `--lora-prefill-only`). No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. El modelo requiere `trust_remote_code=True` y define un tipo de arquitectura propio (`qwen3_5_discoloop`), por lo que depende de codigo remoto del repositorio.

## Capacidades
- Generacion de texto conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Modo de razonamiento controlable con `enable_thinking=True` y etiquetas think.
- Razonamiento matematico elemental y resolucion de preguntas de opcion multiple, evaluado con la configuracion de muestreo de Qwen3.5 Thinking (`temperature=0.6`, `top_p=0.95`, `top_k=20`, `presence_penalty=1.5`).
- Capacidad multilingue: no disponible (no declarada en la model card).
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Investigacion sobre adaptaciones con loops discretos: el modelo sirve como punto de partida para reproducir y comparar el efecto de `Arm3_Idempotent` frente a la base `Axonry/pr171-qwen3.5-0.8b` con la misma configuracion de muestreo.
- Evaluacion reproducible de razonamiento: incluye el registro `.eval_results/mmlu_pro.yaml` y permite reevaluar el split completo de MMLU-Pro (12.032 preguntas) con la definicion oficial de tarea de Inspect AI.
- Experimentos de extraccion de razonamiento: la tasa de finalizacion de etiquetas think (61,0%) permite estudiar presupuestos de tokens y comportamiento de cadenas de razonamiento largas (2.788 tokens generados de media).
- Prototipado conversacional en local: con 753 millones de parametros es viable ejecutar demos de chat y pruebas de prompts en una unica GPU consumer usando transformers con `device_map="auto"`.
- Filtrado o preclasificacion de preguntas de opcion multiple en entornos de investigacion, aprovechando sus mejores categorias (biologia 60,53%, psicologia 45,36%) para tareas tasadas de baja criticidad.
- Generacion de bases para destilacion o fine-tuning: al ser Apache-2.0 y con pesos safetensors, puede usarse como inicializacion para ajustes supervisados en dominios concretos.

## Benchmarks y rendimiento
Evaluacion publicada por el autor sobre el split de test completo de `TIGER-Lab/MMLU-Pro` (12.032 preguntas, revision `b189ec765aa7ed75c8acfea42df31fdae71f97be`), con `enable_thinking=True`, `max_new_tokens=4096` y una unica pasada sin reintentos.

| Metrica | Valor |
|---|---:|
| MMLU-Pro (12.032 preguntas, `max_new_tokens=4096`) | 32,21% |
| Tasa de finalizacion de etiquetas think | 61,0% |
| Tokens generados de media | 2788,4 |

Desglose por categoria (14 categorias):

| Categoria | Precision |
|---|---:|
| biology | 60,53% |
| psychology | 45,36% |
| economics | 41,82% |
| math | 39,60% |
| computer science | 35,37% |
| business | 35,36% |
| physics | 31,87% |
| health | 31,05% |
| other | 29,55% |
| chemistry | 29,24% |
| philosophy | 25,65% |
| history | 24,41% |
| law | 15,17% |
| engineering | 11,15% |

No se han publicado resultados comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,5 GB en bfloat16 solo para pesos, mas la cache KV y el overhead de activaciones (el tamaño total del repositorio es de 1,5 GB); en cuantizacion de 8 bits o 4 bits el peso cae por debajo de 1 GB, aunque el autor no publica artefactos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en bfloat16 o fp16 (por ejemplo, RTX 3060, RTX 4060, T4); para lotes grandes o contextos largos, A10, L4 o A100.
- Cabe en GPU consumer: si, incluidas GPUs de gama media y algunos iGPU con suficiente memoria unificada.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado por el autor); no se documentan recetas para vLLM, llama.cpp, Ollama o TGI, y la arquitectura personalizada (`qwen3_5_discoloop`) complica el soporte en runtimes que no ejecuten codigo remoto.
- Latencia y throughput: no disponibles. Solo se conoce el coste de generacion en la evaluacion (2.788,4 tokens de media con `max_new_tokens=4096`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | MMLU-Pro | Disponibilidad |
|---|---|---|---|---|---|
| Axonry-pr171-qwen3.5-0.8b-DiscoLoop | 753.597.248 | no disponible | Apache-2.0 | 32,21% (unica pasada) | Hugging Face, 0 descargas |
| Axonry/pr171-qwen3.5-0.8b (base) | no disponible | no disponible | Apache-2.0 | no disponible en esta informacion | Hugging Face, revision 636ec856… |
| Qwen3.5 0.8B (familia original) | no disponible | no disponible | no disponible en esta informacion | no disponible en esta informacion | no disponible en esta informacion |

La comparacion cuantitativa con alternativas equivalentes en tamano o tarea no esta disponible en la informacion proporcionada, salvo la referencia a la base del propio autor.

## Limitaciones y advertencias
- Modelo experimental sin adopcion: 0 descargas y 0 likes en el momento de la ficha, sin validacion externa.
- Precision baja en categorias tecnicas: ingenieria 11,15%, derecho 15,17% e historia 24,41%, lo que desaconseja su uso en tareas de dominios especializados.
- Razónamiento incompleto: solo el 61,0% de las generaciones completan las etiquetas think con `max_new_tokens=4096`, por lo que el 39% restante consume presupuesto de tokens sin cerrar el razonamiento.
- Riesgo de alucinacion propio de un modelo de 0,8B, agravado por la longitud media de generacion (2.788 tokens).
- Idiomas soportados no declarados; no se garantiza comportamiento en castellano ni en otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar tareas de contexto largo.
- Requiere `trust_remote_code=True` y carga codigo remoto del repositorio, con el riesgo de seguridad y mantenimiento que implica.
- Dependencia de una revision concreta de la base (`636ec8566ab6b02f11a1147f7cf2c3f09c5e5759`); cambios en la base o en el codigo remoto pueden romper la reproducibilidad.
- Licencia Apache-2.0 permisiva para uso comercial, pero sin garantias del autor sobre el rendimiento en produccion.
- La evaluacion proviene de una unica ejecucion sin reintentos, lo que limita la estimacion de varianza de los resultados.

## Enlaces
- Hugging Face: https://huggingface.co/walter-bd/Axonry-pr171-qwen3.5-0.8b-DiscoLoop
- Modelo base: https://huggingface.co/Axonry/pr171-qwen3.5-0.8b
- Revision de la base: 636ec8566ab6b02f11a1147f7cf2c3f09c5e5759
- Registro de evaluacion: .eval_results/mmlu_pro.yaml (dentro del repositorio)
- Dataset de evaluacion: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro (revision b189ec765aa7ed75c8acfea42df31fdae71f97be)
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.

# Sunny8804/slm-125m-bio-rlaif

## Resumen

`slm-125m-bio-rlaif` es un modelo de lenguaje pequeno (SLM) de 125,8 millones de parametros, desarrollado por el usuario Sunny8804, especializado en respuesta a preguntas biomedicas fundamentadas en un contexto proporcionado (grounded context QA). Se trata de un checkpoint obtenido mediante RLAIF (Reinforcement Learning from AI Feedback) con PPO, inicializado a partir de `Sunny8804/slm-125m-bio-sft`, que a su vez deriva de un modelo base entrenado desde cero sobre 1,63B de tokens.

La relevancia de este modelo es fundamentalmente metodologica: forma parte de una familia de seis checkpoints (`base`, `sft`, `dpo`, `grpo`, `rlaif`, `raft`) que documenta de forma transparente un pipeline completo de alineamiento a escala muy reducida, con coste total de 23,33 USD en Modal. El modelo emplea un Reward Model Bradley-Terry entrenado sobre preferencias filtradas por sesgo de posicion y un bucle PPO regularizado con KL (`kl_coef=0.08`).

No obstante, el propio autor advierte de que se trata de una pieza de investigacion e ingenieria, no de un asistente medico: el modelo puede alucinar hechos, dosis o mecanismos y no debe usarse para decisiones clinicas. Su ventana de contexto y sus capacidades son limitadas por su tamano y su especializacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (text-generation, from-scratch) |
| Parametros totales | 125.848.320 (125,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo llama, entrenada desde cero (from-scratch) y no derivada de un modelo preentrenado externo. La familia completa parte de `slm-125m-bio-base`, preentrenado durante 2 epocas sobre 1,63B de tokens (3,26B vistos), con una perplejidad de validacion de 14,48. Sobre esa base se aplico un SFT orientado a QA fundamentado y multitarea, con un tope de rechazo del 9,99%, del que surge el checkpoint `sft` que sirve de inicializacion y modelo de referencia para esta variante.

El entrenamiento especifico de `slm-125m-bio-rlaif` combina varias piezas. Por un lado, un Reward Model con cabeza Bradley-Terry entrenado 2 epocas (`lr=2e-5`) sobre 191 pares de entrenamiento y 34 de validacion, con una exactitud pairwise de validacion del 100% (el autor aclara que el split de validacion es pequeno y contiene negativos sinteticos mas faciles de separar que pares on-policy sutiles). Por otro, un bucle PPO de 240 pasos con `ppo_lr=2e-6` y regularizacion KL con `kl_coef=0.08`, ejecutado en 1xH100, con una puntuacion final del Reward Model de 4,536 y una KL de -0,002. El coste de entrenamiento en GPU fue de 0,080 USD (0,10 USD facturados).

## Capacidades

- Generacion de texto en ingles orientada a respuesta a preguntas sobre un contexto biomedico proporcionado en el prompt.
- Respuesta fundamentada: el modelo esta entrenado para usar exclusivamente la informacion del contexto y rechazar cuando la respuesta no esta contenida en el.
- Capacidad de rechazo (refusal) calibrada: Recall de 0,900 y F1 de 0,889 en la evaluacion del autor sobre prompts respondibles e irrespondibles.
- Razonamiento limitado de un solo paso: genera respuestas cortas (media de 15,2 tokens de salida).
- No dispone de tool calling, function calling ni soporte de agentes documentado.
- No dispone de capacidades multimodales (vision, audio) ni de modo thinking documentado.
- Multilingue: solo ingles.

## Casos de uso

- Extraccion de respuestas numéricas desde literatura biomedica: dado un fragmento de articulo (por ejemplo, "Fifty fibroblast cultures derived from ten anatomic sites were cultured in 10% FBS"), el modelo responde a preguntas concretas sobre el mismo. Su entrenamiento en QA fundamentado y su política de rechazo lo hacen adecuado para tareas de extraccion verificable donde la respuesta debe estar respaldada por el texto.
- Evaluacion comparativa de tecnicas de alineamiento: el checkpoint sirve como pieza de referencia en experimentos que comparan SFT, DPO, GRPO, RLAIF y RAFT sobre el mismo modelo base y los mismos pools de datos, algo poco habitual en modelos abiertos de este tamano.
- Investigacion sobre coste de alineamiento a baja escala: con un coste de pipeline documentado de 23,33 USD, es un caso de estudio para replicar pipelines RLHF/RLAIF en entornos academicos con presupuesto minimo.
- Filtrado de conjuntos de datos biomedicos: puede emplearse para clasificar si una pregunta es respondible a partir de un contexto dado, aprovechando su recall de rechazo de 0,900.
- Prototipado de pipelines de QA con TGI: el modelo esta etiquetado como compatible con text-generation-inference y endpoints, lo que facilita desplegarlo en entornos de pruebas de infraestructura.
- Generacion de datos sinteticos de QA controlados: la combinacion de contexto y respuesta corta permite construir pares pregunta-respuesta para tareas de evaluacion, siempre con revision humana por el riesgo de alucinacion.
- Docencia y demostracion de RL con PPO: sirve para ilustrar el funcionamiento de un Reward Model Bradley-Terry y una politica PPO con penalizacion KL en un modelo de 125M ejecutable en hardware modesto.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion del autor sobre un pool retenido `D_eval` de 240 prompts, disjunto de los pools de entrenamiento y de PubMedQA/MedMCQA. El win rate se obtiene con un juez Gemini con intercambio de posicion y intervalos de confianza al 95%.

| Modelo | PPL val compartido | Numeric Grounding % (n) | Refusal F1 | Tokens salida medios | Win rate vs SFT (n=60) | Respondibles (n=30) | Irrespondibles (n=30) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `slm-125m-bio-base` | 23,813 | 72,29% (16) | 0,000 | 107,8 | 10,0% ± 5,1% (peor sign.) | 20,0% ± 8,9% | 0,0% ± 0,0% |
| `slm-125m-bio-sft` | 28,929 | 97,69% (36) | 0,915 | 15,0 | Baseline | Baseline | Baseline |
| `slm-125m-bio-dpo` | 28,930 | 97,69% (36) | 0,900 | 15,0 | 50,0% ± 2,3% (n.s.) | 50,0% ± 4,7% | 50,0% ± 0,0% |
| `slm-125m-bio-grpo` | 28,915 | 96,08% (34) | 0,911 | 15,4 | 50,8% ± 1,6% (n.s.) | 51,7% ± 3,3% | 50,0% ± 0,0% |
| `slm-125m-bio-rlaif` | 28,925 | 97,47% (33) | 0,889 | 15,2 | 52,5% ± 3,6% (n.s.) | 55,0% ± 7,2% | 50,0% ± 0,0% |
| `slm-125m-bio-raft` | 28,379 | 93,14% (34) | 0,881 | 15,1 | 51,7% ± 4,0% (n.s.) | 53,3% ± 8,1% | 50,0% ± 0,0% |

En la comparativa directa contra `sft`, `slm-125m-bio-rlaif` obtiene 4 victorias, 25 empates y 1 derrota (0 flips), con un win rate global de 52,5% ± 3,6% y de 55,0% ± 7,2% en prompts respondibles. Los intervalos de confianza solapan con el 50%, por lo que el autor califica el resultado como direccional, no estadisticamente significativo. Las metricas de precision y recall de rechazo desglosadas son 0,878 y 0,900 respectivamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano (125,8M de parametros), en bfloat16 el peso ocupa aproximadamente 0,25 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: practicamente cualquier GPU consumer (RTX 4090, RTX 3060 o inferiores), asi como A100 o H100 para despliegues agregados.
- Cabe en GPU consumer: si, gracias a los 0,3 GB de tamano de repositorio.
- Opciones de despliegue: transformers (uso mostrado en la model card), text-generation-inference y endpoints compatibles; no se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: en el benchmark de KV-cache del autor, sobre 1xH100 con batch=1, seq=128 y gen=64, los seis checkpoints estan limitados por Python/kernel-launch, con aproximadamente 190-209 tok/s y un `kv_speedup_x` de 0,98-1,00x. No hay cifras para GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Resultado clave segun autor |
|---|---:|---|---|---|---|
| `slm-125m-bio-rlaif` | 125,8M | no disponible | SLM biomedico, RLAIF+PPO | Apache 2.0 | Win rate 52,5% ± 3,6% vs SFT (n.s.) |
| `slm-125m-bio-sft` | 125,8M | no disponible | SLM biomedico, SFT | Apache 2.0 | Grounding 97,69%, refusal F1 0,915 |
| `slm-125m-bio-raft` | 125,8M | no disponible | SLM biomedico, RAFT | Apache 2.0 | Mejor PPL (28,379) y recall de rechazo 0,925 |
| `slm-125m-bio-grpo` | 125,8M | no disponible | SLM biomedico, GRPO | Apache 2.0 | Win rate 50,8% ± 1,6% vs SFT (n.s.) |
| `slm-125m-bio-dpo` | 125,8M | no disponible | SLM biomedico, DPO | Apache 2.0 | Win rate 50,0% ± 2,3% vs SFT (n.s.) |

No se dispone de comparativa frente a modelos externos de tamano o categoria similar en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es una vitrina de investigacion y no un asistente medico; puede alucinar hechos, dosis o mecanismos.
- No debe usarse para decisiones clinicas ni medicas bajo ninguna circunstancia.
- Sesgos: no se documentan sesgos especificos mas alla de los derivados de los datos biomedicos de entrenamiento no descritos en detalle.
- Impuesto de alineamiento: la perplejidad de validacion del preentrenamiento sube de 23,813 (base) a 28,379-28,930 tras adaptar el modelo a respuestas cortas de chat.
- La mejora de RLAIF sobre SFT no alcanza significancia estadistica (IC solapa el 50%) con n=60; los resultados son direccionales.
- El split de validacion del Reward Model tiene solo 34 pares y contiene negativos sinteticos faciles, de modo que la exactitud de 100% no es representativa de pares on-policy.
- Salidas muy cortas (media de 15,2 tokens), lo que limita el uso en tareas que requieran explicaciones largas.
- Solo ingles; cualquier otro idioma no esta soportado.
- La ventana de contexto no esta documentada, lo que impide garantizar margen para contextos biomedicos extensos.
- Licencia Apache 2.0: permite uso comercial, pero su fiabilidad en contextos sensibles no esta validada.
- Rendimiento de inferencia limitado por los lanzamientos de kernels en Python a batch=1 (190-209 tok/s en H100), no por cuellos de botella de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sunny8804/slm-125m-bio-rlaif
- Modelo base: https://huggingface.co/Sunny8804/slm-125m-bio-base
- Checkpoint SFT: https://huggingface.co/Sunny8804/slm-125m-bio-sft
- Checkpoint DPO: https://huggingface.co/Sunny8804/slm-125m-bio-dpo
- Checkpoint GRPO: https://huggingface.co/Sunny8804/slm-125m-bio-grpo
- Checkpoint RAFT: https://huggingface.co/Sunny8804/slm-125m-bio-raft

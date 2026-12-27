# SamuelChien821/tcb-qwen4-35b-a3b

## Resumen

TCB-Qwen4-35B-A3B es un adaptador LoRA de post-entrenamiento publicado por SamuelChien821 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35 000 millones de parametros totales y 3000 millones activos. El adaptador esta especializado en Taiwan Construction Bench (TCB), un banco de pruebas de ingenieria estatutaria de obra publica en Taiwan: verificacion de presupuestos (BOQ) y hojas de calculo, y auditoria de cumplimiento normativo sobre multiples documentos.

El modelo resuelve el problema de que los LLM genericos fallan al aplicar normativa tecnica cerrada (closed-book) y al verificar cálculos deterministas en documentacion de obra publica. Para ello se ha entrenado con un pipeline de tres etapas: LoRA sobre 36 capas con LoRA adicional en 256 expertos enrutados, drills de razonamiento estatutario autogenerados y refinamiento con RL outerloop (LUFFY-GSPO/CISPO) mas DPO-RPO contrastivo. El resultado reportado es una mejora de +34,0 puntos porcentuales en Pass@1 estricto frente al modelo base en el conjunto Public 50.

Es relevante ahora porque demuestra que un adaptador de ~1,27 GB puede llevar a un MoE abierto de 35B a un rendimiento cercano al de modelos frontera (46,0% frente a 50,6-56,5% de Gemini 4, Gemini Claude Opus 5.5 y GPT-6.3 Astra) en una tarea vertical regulada, con pesos materializables en BF16 y despliegue con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base Qwen/Qwen4-35B-A3B) con adaptador PEFT LoRA de 3 etapas |
| Parametros totales | 35B (modelo base); adaptador ~1,27 GB |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 131 072 tokens (segun el ejemplo de despliegue con `--max-model-len 131072`) |
| Tipos de cuantizacion | No disponible (el repositorio distribuye adaptadores; el merge produce BF16) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA por etapas; script de merge a BF16) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un MoE con 35B de parametros totales y 3B activos, fijado a la revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`. El adaptador se compone en tres etapas estrictas: Stage 1A con LoRA de 36 capas (r=64, alpha=128) mas LoRA en 256 expertos enrutados de las 24 capas superiores (r=4); Stage 1B con 1357 drills de razonamiento estatutario generados por el propio Qwen4 (r=64, alpha=128, 36 capas mas router MoE); y Stage 3, el checkpoint ganador `arm2-anchored-cispo-dpo`, inicializado desde Stage 2 y refinado con RL outerloop regularizado por ancla (LUFFY-GSPO / CISPO) mas DPO-RPO contrastivo de casi-aciertos. Se incluye tambien Stage 2 (`arm0-sft-v10-genuine-harbor`) solo para reproducibilidad de la ablacion, y Stage 3 sustituye a Stage 2, de modo que la composicion debe ser Base -> stage1a_256moe -> stage1b_genuine_drills -> stage3_arm2_anchored_cispo_dpo.

El entrenamiento se evalua en el entorno Harbor 1.0 `TCBDatedWorld v4` con recalculo de formulas en LibreOffice headless, citas bilingues literales y cero discrepancias de replay. El conjunto de evaluacion Public 50 (`XD-01-01..XD-50-01`) no tiene solapamiento de tareas ni de SHA-256 con el entrenamiento. La seleccion de checkpoint se hizo sobre un split privado DEV-20: Arm 0 50,0% (10/20) Pass@1, Arm 1 55,0% (11/20) y Arm 2 60,0% (12/20) con 92,2% MeanDet y 100,0% Grounding.

## Capacidades

- Generacion de texto tecnico en chino y ingles con terminologia de obra publica de Taiwan.
- Razonamiento estatutario cerrado (closed-book) sobre normativa de obras publicas.
- Verificacion de presupuestos (BOQ) y hojas de calculo con recalculo determinista de formulas.
- Auditoria de cumplimiento normativo sobre multiples documentos.
- Integracion con vLLM mediante `--enable-auto-tool-choice`, parser de tool calling `qwen4` y parser de razonamiento `qwen4`.
- Modo de razonamiento controlable con `reasoning_effort` (la evaluacion se hizo con `"low"` y `preserve_thinking: true`).
- Soporte de plantilla de chat con etiquetas think preservadas en el historial.

## Casos de uso

- Auditoria de cumplimiento de expedientes de obra publica: el modelo revisa un paquete documental contra la normativa estatutaria aplicable y emite citas literales bilingues, aprovechando los 131 072 tokens de contexto para mantener varios documentos simultaneamente.
- Verificacion de presupuestos (BOQ) y hojas de calculo: recalcula formulas de forma determinista en LibreOffice headless y contrasta los totales contra las partidas declaradas, tarea en la que el modelo base obtiene un 14,0% de Workpaper OK frente al 54,0% del adaptador.
- Control de calidad previo a licitacion: revisa pliegos y ofertas para detectar incumplimientos formales antes de la presentacion, con un 94,0% de Grounding reportado en Public 50.
- Asistencia a ingenieros municipales: responde consultas sobre normativa de obra publica en chino o ingles sin acceso a fuentes externas, usando el modo `reasoning_effort="low"` para latencia reducida.
- Generacion de memorias y actas tecnicas: redacta informes de verificacion a partir de los documentos de entrada, con soporte de tool calling para consultar calculos o tablas.
- Integracion en pipelines de revision documental: desplegado con vLLM y parser `qwen4`, puede exponerse como servicio interno que procesa lotes de expedientes y devuelve resultados estructurados.
- Evaluacion comparativa de modelos en dominio regulado: sirve como referencia open-weight en el leaderboard publico de TCB para medir la brecha frente a modelos frontera.

## Benchmarks y rendimiento

Evaluacion cerrada sobre Sealed Public 50 (`reasoning_effort="low"`, k=1, temp=0.0, grader_version=4.1.0, strict_v4=True):

| Modelo / checkpoint | Pass@1 | Substantive Pass | Mean Deterministic | Grounding | Workpaper OK |
|---|---:|---:|---:|---:|---:|
| TCB-Qwen4-35B-A3B v10 (`arm2-anchored-cispo-dpo`) | 46,0% (23/50) | 48,0% | 83,1% | 94,0% | 54,0% |
| TCB-Qwen4-35B-A3B v10 Arm 0 SFT (`arm0-sft-v10-genuine-harbor`) | 46,0% (23/50) | 48,0% | 85,8% | 94,0% | 52,0% |
| Qwen/Qwen4-35B-A3B Base (sin entrenar) | 12,0% (6/50) | 12,0% | 56,3% | 80,0% | 14,0% |

Mejora neta Base -> v10: +34,0 pp en Pass@1 estricto, +26,8 pp en MeanDet, +40,0 pp en Workpaper OK y +14,0 pp en Grounding.

Cohorte de referencia frontera en el mismo arnes Public 50 (a fecha 2026-12-25T17:17:00Z):

| Modelo frontera | Pass@1 (ejecuciones) | Mean Deterministic | Tareas unicas |
|---|---:|---:|---:|
| gemini-4-neon-xhigh (xhigh) | 56,5% (156/276) | 86,2% | 50/50 |
| claude-opus-5-5 (xhigh) | 56,2% (45/80) | 84,3% | 50/50 |
| gpt-6.3-astra (max) | 50,6% (40/79) | 83,6% | 50/50 |
| grok-4.7 (xhigh) | 30,0% (30/100) | 70,6% | 50/50 |

Split privado DEV-20 (seleccion de checkpoint): Arm 0 50,0% (10/20) y 88,0% MeanDet; Arm 1 55,0% (11/20) y 87,4% MeanDet; Arm 2 60,0% (12/20), 70,0% Substantive, 92,2% MeanDet y 100,0% Grounding.

## Requisitos de hardware

- El repositorio distribuye solo adaptadores (~1,3 GB), no pesos completos; el merge produce un modelo BF16 de 35B.
- VRAM estimada para inferencia BF16 del modelo fusionado: aproximadamente 70 GB de pesos, es decir, 80 GB o mas con cache KV para 131 072 tokens; no se han publicado mediciones de VRAM en la informacion disponible.
- GPU recomendadas para BF16: A100 80GB, H100 80GB, H200 o configuraciones multi-GPU; no disponible confirmacion de despliegue en consumer GPU para el modelo fusionado completo.
- El adaptador por si solo (~1,3 GB) si cabe en cualquier GPU consumer, pero requiere el modelo base Qwen4-35B-A3B para inferencia.
- Despliegue indicado por el autor: vLLM (`vllm serve`) con `--language-model-only`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4` y `--max-model-len 131072`.
- El merge bit-exacto a BF16 tarda aproximadamente 60 segundos en GPU segun la model card.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 TCB Public 50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TCB-Qwen4-35B-A3B v10 | 35B totales / 3B activos | 131 072 | 46,0% | Apache 2.0 | Open weights (adaptador + base Qwen4) |
| Qwen/Qwen4-35B-A3B Base | 35B totales / 3B activos | 131 072 | 12,0% | No disponible en la informacion | Open weights |
| gemini-4-neon-xhigh | No disponible | No disponible | 56,5% | Propietaria | API |
| claude-opus-5-5 | No disponible | No disponible | 56,2% | Propietaria | API |
| gpt-6.3-astra | No disponible | No disponible | 50,6% | Propietaria | API |
| grok-4.7 | No disponible | No disponible | 30,0% | Propietaria | API |

No se dispone de datos de contexto ni de parametros de los modelos frontera en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste esta especializado en normativa de obra publica de Taiwan; el rendimiento fuera de ese dominio no esta evaluado.
- Pass@1 del 46,0% implica que mas de la mitad de las tareas del conjunto Public 50 no se superan en modo estricto, por lo que no es apto para decisiones sin revision humana.
- Riesgo de alucinacion en citas normativas: aunque el Grounding reportado es del 94,0%, el 6% restante indica posibles referencias incorrectas o no verificadas.
- Idiomas limitados a zh y en; no hay evaluacion en castellano ni en otras lenguas.
- El repositorio contiene adaptadores, no pesos completos: es obligatorio descargar Qwen/Qwen4-35B-A3B en la revision fijada y ejecutar el merge; usar otra revision puede romper la composicion bit-exacta.
- La composicion de etapas es estricta (Base -> stage1a -> stage1b -> stage3) y Stage 3 sustituye a Stage 2; mezclar etapas de forma incorrecta invalida el resultado.
- Los benchmarks provienen del propio autor y del arnes Harbor 1.0 de su entorno; no hay evaluacion independiente.
- La licencia Apache 2.0 del adaptador no exime de revisar la licencia y condiciones del modelo base Qwen4-35B-A3B.
- El repositorio tiene 50 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.
- El despliegue requiere `--language-model-only` en vLLM; otras rutas de inferencia (llama.cpp, Ollama, TGI) no estan documentadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SamuelChien821/tcb-qwen4-35b-a3b
- Portal y leaderboard interactivo: https://blobfish.ai/tcb
- Informe tecnico (PDF): https://blobfish.ai/tcb/media/blobfish-tcb-paper.pdf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

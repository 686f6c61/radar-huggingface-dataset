# StarsMakeGalaxy/marseer-v6-9b-lora-grpo

## Resumen

MarSeer Writer v6 es un adaptador LoRA de tipo PEFT sobre el modelo base `unsloth/Qwen3.5-9B`, desarrollado por el usuario StarsMakeGalaxy. No es un modelo completo, sino un delta de pesos de 499,54 MB en BF16 que se aplica sobre el modelo base para especializarlo en la generacion de copy de email marketing para el ciclo de vida de comercio electronico. El adaptador incorpora un modo de planificacion estructurada mediante etiquetas think y produce una salida JSON estricta de 13 campos.

El interes tecnico del artefacto reside en su pipeline de entrenamiento en cuatro etapas: SFT inicial, GRPO con rubricas guiadas, RFT on-policy curado y un GRPO quirurgico final, seguido de una fusion exacta de los cuatro deltas LoRA en un unico adaptador. El autor reporta resultados sobre un conjunto de test de 151 casos retenidos, con metricas de validez JSON, adherencia al esquema Strict-13 y diversidad de salida.

Es relevante ahora porque ejemplifica una tendencia creciente: adaptadores pequenos y altamente especializados que se sirven junto al modelo base mediante vLLM o PEFT, reduciendo coste de despliegue frente a un fine-tuning completo. La licencia apache-2.0 y el formato PEFT estandar facilitan su integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA sobre 128 modulos lineales del modelo de lenguaje |
| Parametros totales | No disponible (adaptador de 499,54 MB en BF16; el modelo base Qwen3.5-9B tiene ~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B; no especificada en la model card) |
| Tipos de cuantizacion | El adaptador se distribuye en BF16; la cuantizacion depende del modelo base (no especificada) |
| Idiomas soportados | No disponible (la model card no los declara; el entrenamiento es en ingles por los ejemplos de copy) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA, r=144, lora_alpha=144) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen3.5-9B`, un transformer decoder-only de la familia Qwen3.5. El LoRA tiene rango `r=144` y `lora_alpha=144`, cubre 128 modulos lineales del modelo de lenguaje y se almacena en BF16. No modifica la arquitectura del modelo base; unicamente anade matrices de bajo rango en las proyecciones lineales seleccionadas.

El pipeline de entrenamiento consta de cuatro etapas secuenciales. Primero, un SFT en BF16 con 189 pasos de gradiente (3 epocas, batch efectivo 16, lr=1.2e-4, eval_loss=0.5566) sobre 1.000 ejemplos generados mediante Verbalized Sampling multietapa y refinamiento con criticos (claude-sonnet-5-5 y gemini-4-argon). Segundo, un GRPO guiado por rubricas de 80 pasos sobre 500 prompts no saturados, con penalizaciones anti-cliche de 3-gramas y juicio pairwise paralelo. Tercero, un RFT on-policy de dos procesos que muestrea 6.000 rollouts (K=6) sobre 1.000 especificaciones RL disjuntas, filtrando 816 ganadores limpios Strict-13 y entrenando 2 epocas con lr=3.0e-5. Cuarto, un GRPO quirurgico de 50 pasos (r=16, lr=8.0e-6, beta=0.05) que selecciona el checkpoint-25. Finalmente, los cuatro deltas se fusionan de forma exacta sobre el modelo base sin tocar (`combine_loras.py --mode exact`, energia retenida 1.0000, 0 NaN/Inf).

## Capacidades

- Generacion de copy de email marketing para el ciclo de vida de comercio electronico (bienvenida, carrito abandonado, reactivacion, post-compra, etc.).
- Planificacion estructurada mediante un bloque de cuatro secciones con etiquetas think: BRIEF, VOICE_PLAN, DRAFT y OPTIONS_CHECK.
- Salida en JSON estricto de 13 campos, disenada para consumo programatico.
- Control de cadencia de marca y deteccion de "AI-slop" estructural gracias al entrenamiento con detectores `check_v6_slop`.
- Gating de compatibilidad por etapa de edad (newborn 0-3M frente a toddler) en las semillas de entrenamiento.
- Penalizacion de cliches y aperturas repetidas mediante n-gramas rodantes durante el GRPO.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento general fuera del dominio del copywriting.

## Casos de uso

- Generacion automatizada de secuencias de email de bienvenida: el adaptador produce emails con estructura JSON de 13 campos que un orquestador puede insertar directamente en una plataforma de email marketing (Klaviyo, Braze) sin post-procesado.
- Recuperacion de carrito abandonado: el modelo genera variantes de copy con control de tono y cadencia, y el campo de opciones del JSON permite seleccionar la mejor variante por A/B testing.
- Reactivacion de clientes inactivos: el gating por etapa de edad y la planificacion VOICE_PLAN permiten adaptar el mensaje al segmento sin reentrenar.
- Generacion de asuntos y preview text: el esquema estricto garantiza campos separados para subject y preheader, evitando truncamientos en produccion.
- Control de calidad de copy existente: el bloque OPTIONS_CHECK y los detectores de slop permiten usar el modelo como critico para auditar textos generados por otros sistemas.
- Personalizacion a escala en pipelines batch: al ser un adaptador PEFT servible con vLLM (`--enable-lora --max-lora-rank 144`), se puede multiplexar sobre una sola instancia del modelo base para distintos tenants o marcas.
- Generacion de variantes multi-idioma: no recomendado como caso principal, ya que la model card no declara idiomas soportados y el entrenamiento parece centrado en ingles.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 151 casos retenidos (43 de 4D y 108 de test_id). Las metricas Strict-13, Primary-5 y Pick-1 miden adherencia al esquema; ZT, Banned y FACT_NUMBER cuentan violaciones; Slop mide deteccion de texto generico; Diversity mide diversidad de salida en 4D.

| Configuracion | JSON valido | Strict-13 global (4D / ID) | Primary-5 | Pick-1 enviable | ZT | Banned | FACT_NUMBER | Slop (4D) | Diversidad 4D |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| v6.2 SFT (pp=0.15) | 100,0% | 36,42% (37,21% / 36,11%) | 63,58% | 86,09% | 14 | 2 | 0 | 4 (0) | 0,744 |
| v6 GRPO R1 (pp=0.15) | 100,0% | 41,72% (39,53% / 42,59%) | 67,55% | 87,42% | 5 | 1 | 2 | 6 (2) | 0,749 |
| v6 RFT ep2 (pp=0.30) | 100,0% | 57,62% (65,12% / 54,63%) | 76,16% | 91,39% | 0 | 0 | 1 | 3 (1) | 0,738 |
| v6 GRPO R2 ckpt-25 (pp=0.15) | 100,0% | 58,94% (60,47% / 58,33%) | 70,86% | 84,77% | 7 | 0 | 0 | 0 (0) | 0,718 |
| v6 GRPO R2 ckpt-25 (pp=0.30) | 100,0% | 51,66% (67,44% / 45,37%) | 74,83% | 88,08% | 4 | 0 | 1 | 4 (0) | 0,728 |
| v6 Final Best-of-3 (N=3, pp=0.15) | 100,0% | 85,43% (86,05% / 85,19%) | 94,70% | 100,0% (151/151) | 0 | 0 | 1 | 1 (0) | 0,727 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 499,54 MB en BF16; el modelo base Qwen3.5-9B requiere aproximadamente 18 GB en BF16, 10-12 GB en cuantizacion 8-bit y 6-7 GB en 4-bit (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: A100 40/80 GB o H100 para servicio multi-tenant con vLLM; RTX 4090 (24 GB) suficiente para BF16 en una sola GPU; RTX 3090 o 4080 para cuantizacion 8-bit.
- Cabe en GPU consumer: si, en RTX 4090 en BF16 y en GPUs de 8-12 GB con cuantizacion 4-bit del modelo base.
- Opciones de despliegue: PEFT + transformers (carga directa del adaptador), vLLM con `--enable-lora --max-lora-rank 144`, o fusion con `merge_and_unload()` para servir un modelo BF16 unico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| MarSeer Writer v6 (este) | Adaptador sobre 9B | No disponible | Copy de email e-commerce | apache-2.0 | PEFT LoRA safetensors |
| Qwen3.5-9B base | ~9B | No disponible | Proposito general | No disponible | safetensors |
| Adaptadores LoRA genericos de copywriting | Variable | Heredado del base | Copy generico | Variable | PEFT |

No se dispone de datos publicos de benchmarks comparativos con alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy estrecho: el adaptador esta entrenado exclusivamente para copy de email de e-commerce; su uso fuera de ese dominio degradara la calidad y probablemente rompera el esquema JSON de 13 campos.
- Idiomas no declarados: la model card no especifica idiomas soportados y los ejemplos de entrenamiento parecen en ingles; no se recomienda su uso en castellano sin validacion previa.
- Riesgo de alucinacion en datos factuales: aunque la metrica FACT_NUMBER es baja (0-1 en las mejores configuraciones), el modelo puede inventar cifras, fechas o nombres de producto si el prompt no los restringe.
- Dependencia del modelo base: requiere descargar `unsloth/Qwen3.5-9B`; la licencia final efectiva es la del modelo base, no solo la del adaptador.
- Metricas autoevaluadas: los benchmarks son internos del autor, sobre un test de 151 casos, sin validacion externa ni comparacion con modelos de referencia.
- Sin soporte documentado de tool calling, agentes ni vision: no apto para pipelines que requieran function calling.
- El pipeline de entrenamiento usa modelos criticos propietarios (claude-sonnet-5-5, gemini-4-argon) para generar datos y juzgar; la reproducibilidad completa no es posible sin acceso a esos sistemas.
- El modo Best-of-3 (N=3) que alcanza el 85,43% de Strict-13 multiplica por tres el coste de inferencia; en produccion con una sola muestra el rendimiento cae al 58,94%.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StarsMakeGalaxy/marseer-v6-9b-lora-grpo
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentacion vLLM sobre LoRA: https://docs.vllm.ai/en/latest/features/lora.html
- Unsloth: https://github.com/unslothai/unsloth

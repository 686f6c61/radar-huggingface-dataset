# RoosterCogburn77/nodehome-inkling2-mini-policy-adjudicate

## Resumen

`nodehome-inkling2-mini-policy-adjudicate` es un adaptador LoRA de rango 16 (alpha 32, dropout 0.0) construido sobre el modelo base `thinkingmachines/Inkling-2-Mini` en su revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. Lo desarrolla el equipo liderado por @Rooster-Cogburn77 en el marco de la White Circle Halo Competition, Track 13 (`ft-inkling`, post-training). El adaptador se entrena con Halo 1.3.0 SFT sobre `policy-adjudicate-v1`, una tarea determinista de adjudicacion de politicas con un verificador exacto anclado por sha256.

El problema que aborda es concreto: dado un JSON con una politica y unos hechos, el modelo debe devolver `{"decision", "facts", "missing", "rule"}` acompanado de un bloque `<answer>`. El adaptador incorpora la traza de comprobacion de reglas en los objetivos de entrenamiento, de modo que el modelo razona antes de responder en lugar de colapsar a una respuesta de una sola linea. Los pesos del adaptador ocupan 15.471.984 bytes (7.716.864 parametros entrenables) y se distribuyen en `adapter_model.safetensors`.

La relevancia es acotada y honesta: el adaptador mejora al modelo base en el conjunto `eval_seen` de 63/76 a 71/76 (de 0.8289 a 0.9342, +10,53 pp, p = 0.0215), pero queda por debajo del umbral de +15 pp fijado en la pre-registracion. No es un modelo generalista ni un checkpoint completo: es un adaptador especializado, con un alcance declarado explicitamente limitado a este esquema de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (torre de texto de `Inkling-2-Mini`), atencion con sesgo de posicion relativa |
| Parametros totales | 7.716.864 parametros entrenables en el adaptador (el modelo base no se declara en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el base; el entrenamiento empaqueta a 4.096 tokens y la evaluacion usa un tope de 2.048 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y evalua en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 15.471.984 bytes, sha256 `e6676aa77ff20079bc157a96442c1f210da3d4a47ef6954a5f84a97b94152d45`) |

Detalles adicionales del adaptador: rango 16, alpha 32, dropout 0.0, aplicado sobre `.*language_model\.layers\.\d+\.self_attn\.(q_proj|k_proj|v_proj|relative_position_bias|o_proj)\.linear` de la torre de texto. Base cargada en bf16 mediante la imagen Halo `public.ecr.aws/whitecircle/halo:hopper-1.3.0`.

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion de la torre de texto del modelo base. No se modifica la arquitectura subyacente: se inyectan matrices de bajo rango en `q_proj`, `k_proj`, `v_proj`, `relative_position_bias` y `o_proj` de cada capa. El modelo base es un transformer multimodal (la model card menciona una "torre de texto", lo que implica al menos otra modalidad), pero la informacion proporcionada no detalla el numero de capas, dimension oculta ni el total de parametros del base.

El entrenamiento se ejecuto en un unico job de HF Jobs sobre 1x H200 (ID `6b1b26251d2c2e31c0b2e394`, COMPLETED, 1.336 s, coste 1,86 USD) con el dataset `sft_train_r2.jsonl` de 600 filas. Cada turno del asistente incluye `reasoning_content` y `reasoning_effort: low`. Configuracion `ft_inkling/configs/sft_lora_r2_thinking.yaml`: empaquetado a 4.096 tokens, batch 1 con acumulacion de gradiente 4, LR coseno 1e-4 con 5 pasos de calentamiento, 3 epocas = 69 pasos empaquetados, perdida final de entrenamiento 0.003125. Se procesaron 344.541 tokens de salida sin enmascarar, lo que equivale a 201,5 tokens objetivo por fila: el canal de razonamiento se entrena, no se enmascara. La eleccion "Winner E" (`eos_token: "<|end_message|>"`) hace que el codigo de span cierre y entrene el segmento de razonamiento; la "Candidate C" (`reasoning_effort_field: reasoning_effort`) renderiza el nivel de entrenamiento en el 0.2 de la evaluacion.

## Capacidades

- Adjudicacion de politicas sobre un esquema JSON concreto: recibe una politica y unos hechos y devuelve `{"decision", "facts", "missing", "rule"}` mas un bloque `<answer>`.
- Razonamiento explicito antes de responder: el adaptador genera una traza de comprobacion de reglas (mediana de 474 caracteres de pensamiento, por encima del umbral de 100) en lugar de una respuesta directa.
- Cumplimiento de un formato de salida estructurado y verificable de forma determinista (verificador exacto anclado por sha256).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Uso agentico o razonamiento multi-paso de horizonte largo: declarado fuera de alcance por el autor.
- Vision u otras modalidades: la model card menciona una torre de texto en el base, pero no se documentan capacidades de vision en el adaptador.

## Casos de uso

- Adjudicacion automatizada de reclamaciones internas: el modelo lee una politica corporativa en JSON y los hechos de un caso y emite una decision estructurada con la regla aplicada, lo que permite auditar cada resolucion contra el verificador exacto.
- Triaje de solicitudes con reglas deterministas: en flujos donde la decision depende de condiciones explicitas (elegibilidad, plazos, umbrales), el adaptador devuelve `decision`, `facts` y `missing` de forma consistente, facilitando la derivacion a revision humana cuando faltan datos.
- Generacion de trazas auditables: al entrenar el canal de razonamiento, el modelo produce una explicacion de la comprobacion de reglas que puede registrarse junto a la decision para cumplimiento normativo interno.
- Validacion de motores de reglas: el adaptador puede usarse como oraculo de contraste frente a un motor de reglas clasico sobre el mismo esquema, detectando discrepancias en los casos limite.
- Prototipado de asistentes de back-office: para equipos que ya operan sobre `Inkling-2-Mini`, el adaptador anade la tarea de adjudicacion sin cambiar de base ni de infraestructura de inferencia.
- Evaluacion de pipelines de post-entrenamiento: sirve como referencia reproducible (semilla, configuracion, verificador y particiones publicadas) para comparar tecnicas de SFT con LoRA en tareas deterministas.

## Benchmarks y rendimiento

Evaluacion codiciosa (greedy), esfuerzo bajo, tope de 2.048 tokens, batch 8, verificador exacto. El brazo base son los veredictos medidos del mismo modelo base sobre los mismos items.

| Particion | Base | Adaptador | Delta | IC 95% pareado | McNemar exacto |
|---|---|---|---|---|---|
| eval_seen (76) | 63/76 = 0.8289 | 71/76 = 0.9342 | +0.1053 | [+0.0263, +0.1842] | solo entrenado 9 / solo base 1, p = 0.021484 |
| counterfactual (20) | 12/20 = 0.6000 | 17/20 = 0.8500 | +0.2500 | [+0.1000, +0.4500] | solo entrenado 5 / solo base 0, p = 0.062500 |
| canary (60) | 60/60 = 1.0000 | 60/60 = 1.0000 | 0.0000 | — | — |

Puerta de razonamiento: `thinking_chars_median` de 474 (umbral >= 100). Cero respuestas truncadas en las tres particiones; el adaptador responde dentro del tope (maximo de 238, 285 y 137 tokens nuevos por particion). Lectura honesta del autor: el efecto minimo pre-registrado era +15 pp (75/76) y el efecto medido es +10,53 pp, significativo (p = 0.0215) pero por debajo de ese umbral; se reporta como medido, no como alcanzado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador en si ocupa unos 15,5 MB en safetensors; el grueso del consumo corresponde al modelo base `Inkling-2-Mini`, cuyo tamano no se detalla en la informacion proporcionada.
- GPU utilizadas en entrenamiento y evaluacion: 1x NVIDIA H200 (imagen Halo `hopper-1.3.0`).
- GPU recomendadas: no disponible para el base; el adaptador es compatible con cualquier GPU que soporte el base en bf16.
- Cabe en GPU de consumo: no disponible (depende del tamano del base, no declarado).
- Opciones de despliegue: no disponible. El adaptador se sirve a traves de la imagen Halo 1.3.0; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se conoce el coste del entrenamiento (1.336 s, 1,86 USD en 1x H200) pero no metricas de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de adjudicacion de politicas sobre `Inkling-2-Mini` ni checkpoints equivalentes). La unica comparacion documentada es contra el propio modelo base, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- El efecto medido (+10,53 pp en `eval_seen`) queda por debajo del umbral pre-registrado de +15 pp; la mejora es significativa pero no cumple el criterio fijado de antemano.
- En la particion `counterfactual` (20 items) la mejora es de +25 pp pero con p = 0.0625, es decir, no alcanza significacion estadistica al 5%.
- La ganancia se mide en una unica pasada codiciosa con esfuerzo bajo sobre un H200; no se ejecutaron repeticiones con semillas muestreadas, por lo que la robustez frente a variacion de muestreo no esta caracterizada.
- Uso declarado fuera de alcance: asesoramiento legal, medico o financiero; cualquier politica ajena al esquema de la tarea; uso agentico o de horizonte largo.
- La eleccion de `eos_token: "<|end_message|>"` implica que las filas terminan en el cierre de segmento y el token `<|content_model_end_sampling|>` no recibe perdida; no se observo desbocamiento en esta evaluacion (0 respuestas capadas), pero una tarea de horizonte mas largo podria manifestarlo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Verificar antes de cualquier despliegue en produccion.
- Idiomas soportados no disponibles: no hay garantia de comportamiento fuera del idioma o idiomas de entrenamiento.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al tratarse de una tarea con verificador exacto, la salida puede ser incorrecta de forma silenciosa si el esquema de entrada difiere del de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso independiente ni validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoosterCogburn77/nodehome-inkling2-mini-policy-adjudicate
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini (revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`)
- Imagen de entrenamiento y evaluacion: `public.ecr.aws/whitecircle/halo:hopper-1.3.0`
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.

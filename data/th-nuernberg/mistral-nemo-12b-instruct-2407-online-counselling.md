# th-nuernberg/mistral-nemo-12b-instruct-2407-online-counselling

## Resumen

El modelo `th-nuernberg/mistral-nemo-12b-instruct-2407-online-counselling` es un adaptador LoRA (PEFT) construido sobre el checkpoint instruction-tuned `mistralai/Mistral-Nemo-Instruct-2407`, un transformer denso de 12 mil millones de parametros desarrollado originalmente por Mistral AI y NVIDIA. Lo publica el grupo de investigacion de la Technische Hochschule Nurnberg Georg Simon Ohm como artefacto de investigacion asociado al paper *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact).

El adaptador no busca construir un asistente terapeutico, sino medir en que puntos las respuestas generadas por modelos de lenguaje se alejan de las de consejeros profesionales. Para ello se entrena con una receta de "fine-tuning que preserva la conversacion": los turnos del cliente permanecen visibles en el contexto, pero solo los turnos del consejero contribuyen a la funcion de perdida. Asi el modelo aprende el registro del lado consejero, no el guion completo del transcript.

Es relevante ahora porque ejemplifica una linea de trabajo creciente: adaptadores especializados en dominios sensibles (salud mental) que se liberan explicitamente como artefactos de medicion, con licencia restrictiva y advertencias de uso. El modelo base aporta una ventana de contexto de 128 000 tokens y soporte para aleman e ingles, lo que encaja con el corpus bilingue de entrenamiento (17 806 filas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (adaptador LoRA sobre `MistralForCausalLM`) |
| Parametros totales | 12 000 millones (modelo base Mistral-Nemo-12B); adaptador LoRA de 456 MB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens en el modelo base; entrenamiento del adaptador a 2 048 tokens |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion durante el entrenamiento; el adaptador puede combinarse con cuantizaciones del base (GGUF, AWQ, GPTQ) no verificadas en la model card |
| Idiomas soportados | aleman (de) e ingles (en) |
| Licencia | research-only-no-clinical-use (adaptador); modelo base Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral-Nemo-12B-Instruct-2407, un transformer decoder-only denso con atencion por ventanas deslizantes y contexto extendido. El LoRA tiene rango r = 64, alpha = 128, dropout 0.05 y se inserta en los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, cubre atencion y MLP. El backbone se entrena en 4-bit NF4 con doble cuantizacion (QLoRA), con paged AdamW de 32 bits en bfloat16, gradient checkpointing, learning rate 3e-5 con schedule coseno y 3 % de warmup, tres epocas, batch efectivo de 8 (1 por dispositivo x 8 pasos de acumulacion), secuencia maxima de 2 048 tokens, sin packing y semilla 42. No se realizo busqueda de hiperparametros.

El corpus de entrenamiento combina cuatro fuentes en las que cada respuesta del consejero fue escrita por un profesional: GEMCo (consejo online por correo electronico, aleman), HOPE (sesiones transcritas, ingles), AnnoMI (demostraciones de entrevista motivacional, ingles) y CounselChat (plataforma de preguntas y respuestas de consejo online). Cada conversacion se incluye en su idioma original y traducida al otro, dando 17 806 filas bilingues. El split es 70/10/20 por identificador hasheado, y las traducciones heredan el split de su fuente. La innovacion tecnica central es el enmascaramiento de perdida sobre turnos del consejero, que evita que el modelo aprenda a imitar al cliente. El conjunto de referencia real-DE (correo de consejo aleman real) se mantuvo fuera del entrenamiento como referencia de test.

## Capacidades

- Generacion de texto conversacional en formato de correo de consejo, con turnos etiquetados `User:` y `Counsellor:`.
- Aprendizaje del registro del consejero: el adaptador genera el siguiente turno del consejero condicionado a los turnos previos del cliente y del propio consejero.
- Bilinguismo aleman-ingles, tanto en generacion como en comprension del contexto.
- Manejo de conversaciones multi-turno dentro de la ventana de 2 048 tokens usada en entrenamiento (el base soporta hasta 128 000, pero el adaptador no fue entrenado mas alla de 2 048).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la model card.
- Capacidad de servir como sonda de medicion: comparar sus respuestas con las de consejeros profesionales para analizar desviaciones de registro.

## Casos de uso

- Investigacion sobre registro clinico: usar el adaptador para generar turnos de consejero sobre conversaciones de test y compararlos con las respuestas profesionales de real-DE, midiendo desviaciones de estilo, estructura y contenido. Es el uso previsto por el paper.
- Analisis de sesgo de registro en modelos de lenguaje: comparar las respuestas del adaptador con las del base sin fine-tuning y con las del base instruction-tuned para aislar el efecto del entrenamiento supervisado sobre el estilo consejero.
- Estudio de tecnicas de enmascaramiento de perdida: el adaptador sirve como caso de referencia para evaluar si el entrenamiento solo sobre turnos del consejero mejora la fidelidad al rol frente al entrenamiento sobre el transcript completo.
- Evaluacion de corpus de salud mental: usar el adaptador como generador controlado para probar metricas automaticas de calidad de consejo (coherencia, empatia, adherencia a guias) antes de aplicarlas a sistemas reales.
- Docencia e investigacion en etica de IA: emplear el adaptador como ejemplo documentado de artefacto de investigacion con licencia restrictiva y advertencias explicitas de no uso clinico.
- Comparacion entre familias de modelos: el paper libera diez adaptadores (cinco familias en version base e instruct, ambas fine-tuneadas), por lo que este adaptador puede usarse en estudios comparativos de transferencia entre tamanos y familias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (MMLU, HumanEval, GSM8K ni evaluaciones especificas de consejo) y remite al paper para la medicion de desviaciones de registro.

## Requisitos de hardware

- VRAM estimada para inferencia del base en bfloat16: aproximadamente 24 GB (12 000 millones de parametros x 2 bytes), mas overhead de activaciones y KV cache; el adaptador anade 456 MB.
- VRAM estimada en cuantizacion 4-bit: aproximadamente 7-8 GB para los pesos, mas KV cache; el adaptador puede cargarse sobre el base cuantizado, aunque la model card no verifica esta combinacion.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bfloat16 sin cuantizar; RTX 4090 (24 GB) suficiente para bfloat16 justo y holgado en 4-bit.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bfloat16 y en GPUs de 8-12 GB si se cuantiza el base a 4-bit.
- Opciones de despliegue: transformers + PEFT (receta oficial de la model card), vLLM y TGI fusionando el adaptador en el base, llama.cpp/Ollama si se convierte el base a GGUF y se fusiona el LoRA; no se documentan latencias ni throughput medidos.
- Nota: el formato de prompt de entrenamiento es texto plano con lineas `User:`/`Counsellor:`, no la plantilla de chat del base; el `chat_template.jinja` incluido en el repo es el del base y no se uso en entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| th-nuernberg/mistral-nemo-12b-instruct-2407-online-counselling | 12 000 M (adaptador LoRA) | 2 048 en entrenamiento; 128 000 en base | research-only-no-clinical-use | Adaptador de investigacion sobre consejo |
| mistralai/Mistral-Nemo-Instruct-2407 | 12 000 M | 128 000 | Apache 2.0 | Modelo base instruction-tuned generalista |
| mistralai/Mistral-Nemo-Base-2407 | 12 000 M | 128 000 | Apache 2.0 | Modelo base preentrenado, sin instruction tuning |

No se dispone en la informacion proporcionada de otros adaptadores de consejo comparables con metricas publicadas. La comparativa relevante es contra el propio base, que comparte arquitectura y contexto pero carece del enmascaramiento de perdida y de la licencia restrictiva.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la licencia `research-only-no-clinical-use` prohibe cualquier uso clinico, incluyendo consejo, psicoterapia e intervencion en crisis.
- Prohibido cualquier uso frente a personas que buscan ayuda, supervisado o no, y cualquier despliegue no supervisado.
- Prohibida la identificacion de personas o la reconstruccion de registros desidentificados.
- El adaptador no hace ninguna afirmacion sobre calidad de consejo, seguridad, manejo de crisis o exactitud factual.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de factualidad.
- Ventana efectiva limitada a 2 048 tokens por el entrenamiento, muy inferior a los 128 000 del base.
- Solo aleman e ingles; no se documenta cobertura de otras lenguas.
- Sesgos potenciales derivados de los corpus de origen (GEMCo, HOPE, AnnoMI, CounselChat), no auditados en la model card.
- El formato de prompt requerido es texto plano especifico, no la plantilla de chat del base; usar la plantilla incorrecta degrada la calidad.
- No se distribuye datos de entrenamiento con el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/th-nuernberg/mistral-nemo-12b-instruct-2407-online-counselling
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Codigo del proyecto: https://github.com/th-nuernberg/advice-before-understanding
- Licencia del adaptador: archivo `LICENSE` en el repositorio de Hugging Face
- Licencia del base (Apache 2.0): https://www.apache.org/licenses/LICENSE-2.0

# th-nuernberg/gemma-3-12b-pt-online-counselling

## Resumen

El modelo `th-nuernberg/gemma-3-12b-pt-online-counselling` es un adaptador LoRA desarrollado por la Technische Hochschule Nürnberg Georg Simon Ohm sobre el checkpoint preentrenado `google/gemma-3-12b-pt`. Se ha ajustado mediante supervisión (SFT) sobre conversaciones de orientación psicológica profesionales en alemán e inglés, con la particularidad de que la función de pérdida se calcula únicamente sobre los turnos del orientador, manteniendo los turnos del cliente visibles en el contexto. Forma parte de la línea de modelos del artículo *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact).

El propósito del modelo es exclusivamente investigador: medir en qué puntos las respuestas generadas por modelos de lenguaje se desvían de las de orientadores profesionales. No está diseñado para uso clínico ni para interactuar con personas que buscan ayuda. El adaptador tiene 548 MB, rango LoRA de 64, alpha de 128 y se aplica sobre los módulos de atención y MLP del modelo base, incluyendo proyecciones del codificador visual SigLIP (aunque con matrices B a cero, por lo que el encoder permanece sin cambios).

La relevancia actual radica en su enfoque metodológico: entrena solo el lado del orientador para capturar el registro conversacional profesional, y se libera junto a otras nueve variantes (base e instruction-tuned de cinco familias) para permitir comparaciones controladas. Está pensado para investigadores que estudien el comportamiento de modelos en contextos de salud mental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Gemma 3 12B (Gemma3ForConditionalGeneration) |
| Parametros totales | No disponible (adaptador de 548 MB; el modelo base tiene 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens durante el entrenamiento; contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantizacion (QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Research-only, no clinical use, junto con los Terminos de Uso de Gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-12b-pt`, un transformer multimodal de 12.000 millones de parametros con torre de vision SigLIP. Los modulos objetivo del LoRA son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, con r=64, alpha=128 y dropout 0,05. PEFT aplico estos modulos tanto en el modelo de lenguaje como en la torre de vision; sin embargo, las matrices B del encoder visual estan a cero porque no se proceso ninguna imagen durante el entrenamiento, de modo que el adaptador no altera el encoder visual. El adaptador esta pensado para entrada de texto.

El entrenamiento consistio en SFT con la perdida calculada solo sobre los turnos del orientador. Se uso QLoRA con backbone en 4-bit NF4 y doble cuantizacion, learning rate 5e-5 con schedule coseno y 3 % de warmup, 3 epocas, tamano de batch efectivo 8 (1 por dispositivo x 8 pasos de acumulacion), longitud maxima de secuencia 2.048 tokens, optimizador paged AdamW de 32 bits en bfloat16, gradient checkpointing, sin packing y semilla 42. No se realizo busqueda de hiperparametros. Los datos combinan cuatro corpus (GEMCo, HOPE, AnnoMI y CounselChat) en su idioma original y traducidos al otro idioma, generando 17.806 filas bilingues de entrenamiento, divididas 70/10/20 por identificador hasheado. El conjunto de referencia real-DE (correo de orientacion aleman real) se reservo exclusivamente para test y no se uso en entrenamiento.

## Capacidades

- Generacion de texto en aleman e ingles con registro de orientador profesional en conversaciones de ayuda.
- Conversacion multi-turno en formato de lineas `User:` y `Counsellor:` con prompt de texto plano (no usa la plantilla de chat del modelo base).
- Capacidad de mantener contexto de cliente visible mientras genera el siguiente turno del orientador.
- Entrada exclusivamente de texto: aunque el adaptador incluye pesos LoRA en la torre de vision, estos son nulos y no se entreno con imagenes.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso en la informacion proporcionada.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Investigacion sobre registro conversacional en orientacion: el modelo permite comparar los turnos generados por el modelo con los de orientadores profesionales reales, midiendo desviaciones en estilo, estructura y contenido.
- Analisis de desviaciones en salud mental: util como artefacto controlado para estudiar donde los modelos de lenguaje se alejan de la practica profesional, tal como plantea el articulo asociado.
- Evaluacion comparativa de familias de modelos: al liberarse junto a otras nueve variantes (base e instruction-tuned de cinco familias), permite experimentos controlados sobre el efecto del ajuste en el lado del orientador.
- Generacion de respuestas de referencia para anotacion: investigadores pueden usar el modelo para producir turnos de orientador sinteticos y compararlos con corpus reales como real-DE.
- Estudio de sesgos y seguridad en modelos aplicados a salud mental: el modelo sirve como caso de prueba para analizar riesgos de respuestas inadecuadas en contextos de ayuda.
- Docencia e investigacion academica en procesamiento de lenguaje natural aplicado a salud: permite reproducir el pipeline de entrenamiento (QLoRA, perdida solo en turnos del orientador) sobre el checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 12B parametros; en bfloat16 requiere aproximadamente 24 GB de VRAM, y en cuantizacion 4-bit alrededor de 7-8 GB (estimacion segun tamano, no confirmada en la informacion proporcionada).
- GPU recomendadas: A100, H100 o GPUs con al menos 24 GB para bfloat16; RTX 4090 (24 GB) puede alojar el modelo en bfloat16.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bfloat16, y en GPUs de 8-12 GB si se cuantiza el base a 4-bit.
- Opciones de despliegue: transformers + PEFT (segun el ejemplo de la model card); vLLM, llama.cpp, Ollama y TGI no se documentan en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| th-nuernberg/gemma-3-12b-pt-online-counselling | 12B (base) + LoRA 548 MB | 2.048 tokens en entrenamiento | Research-only, no clinical use | Hugging Face |
| google/gemma-3-12b-pt | 12B | No disponible en la informacion proporcionada | Terminos de Gemma | Hugging Face |
| Otras variantes del mismo articulo (instruction-tuned y base de cinco familias) | Variable | No disponible | Research-only | Hugging Face (diez adaptadores liberados) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: no debe usarse con personas que buscan ayuda ni en contextos clinicos.
- Licencia restrictiva: research-only, no clinical use, ademas de los Terminos de Uso de Gemma; el uso comercial no esta permitido.
- Riesgo de alucinacion: no se documenta evaluacion especifica, pero al ser un modelo generativo de texto puede producir respuestas inexactas o inapropiadas.
- Limitaciones de contexto: entrenado con secuencias maximas de 2.048 tokens; conversaciones mas largas pueden degradar la calidad.
- Solo aleman e ingles; no se documenta soporte de otros idiomas.
- El adaptador incluye pesos LoRA en la torre de vision pero con matrices B a cero; no procesa imagenes y esta pensado para texto.
- No se documentan sesgos conocidos en la informacion proporcionada.
- No se distribuye datos de entrenamiento con el adaptador.
- El acceso al modelo base requiere aceptar la licencia de Gemma en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/th-nuernberg/gemma-3-12b-pt-online-counselling
- Modelo base: https://huggingface.co/google/gemma-3-12b-pt
- Codigo: https://github.com/th-nuernberg/advice-before-understanding
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Articulo: *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact); enlace no disponible en la informacion proporcionada.

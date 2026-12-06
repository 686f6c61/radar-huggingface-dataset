# RodrigoFlorencio/Router-Especialidade-Saude-PTBR

## Resumen

Router-Especialidade-Saude-PTBR es un adaptador LoRA de tipo router o modelo de decisión, desarrollado por Rodrigo Florencio, que clasifica preguntas de pacientes brasileños sobre salud y las enruta hacia una o varias de 37 especialidades médicas. Se construye sobre el modelo base Qwen/Qwen3-4B-Base mediante PEFT y se entrena con supervisión débil real: las etiquetas corresponden a la especialidad que efectivamente respondió cada una de las 33.171 preguntas del corpus duvidas-saude-ptbr, con una media de 3,7 etiquetas por pregunta.

El modelo resuelve un problema concreto de triaje y enrutamiento en portugués de Brasil: dado el texto libre de una duda de salud, estima la probabilidad de que corresponda a cada especialidad y aplica un umbral calibrado por especialidad para producir una predicción multi-etiqueta. No es un modelo diagnóstico ni un asistente clínico, sino un componente de decisión que decide a quién se deriva la consulta.

Es relevante para equipos que construyen sistemas de atención sanitaria digital, portales de dudas o pipelines de derivación: ofrece una alternativa ligera (adaptador LoRA sobre un modelo de 4B parámetros) con métricas publicadas de top-3 (73,5%) y top-5 (83,4%), y con licencia Apache 2.0 que facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA de PEFT |
| Parámetros totales | 4B en el modelo base; el adaptador LoRA se publica como pesos adicionales (tamaño del repo: 4,0 GB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó secuencias de 512 tokens) |
| Tipos de cuantización | no disponible (el adaptador se entrena y publica en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | portugués (pt), según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, alpha=32) aplicado sobre las proyecciones q/k/v/o/gate/up/down del transformer Qwen3-4B-Base, entrenado en bf16 con atención SDPA. El entrenamiento se realizó con TRL 1.17.1 durante 2 épocas (934 pasos, batch efectivo 64, secuencia de 512 tokens), con learning rate 2e-4, scheduler cosine y warmup de 40 pasos, en una única GPU a10g-large durante aproximadamente 2 horas. La supervisión es débil pero real: las etiquetas provienen de la especialidad que respondió cada consulta del corpus duvidas-saude-ptbr, con 3,7 rótulos de media por pregunta y un 40,5% de preguntas tocadas por más de una especialidad.

La innovación principal no está en la arquitectura sino en el método de decisión: en lugar de generar texto, el modelo puntúa cada especialidad mediante la log-probabilidad media de la respuesta condicionada, usando el prefijo del template de entrenamiento, y aplica un umbral calibrado por especialidad sobre el split de validación. Este enfoque convierte un modelo generativo en un clasificador multi-etiqueta controlable, con umbrales ajustables por especialidad según el compromiso precisión/recall deseado.

## Capacidades

- Clasificación multi-etiqueta de preguntas de salud en portugués sobre 37 especialidades médicas.
- Enrutamiento o triaje: predice a qué especialidad(es) debería dirigirse una consulta de paciente.
- Puntuación por especialidad mediante log-probabilidad media de la respuesta condicionada.
- Umbrales calibrados por especialidad, lo que permite ajustar el comportamiento por clase.
- Salida con ranking de especialidades (top-k), útil para sugerir varias opciones al usuario.
- No soporta tool calling, function calling ni razonamiento multi-paso como tales; es un modelo de decisión.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al portugués según la model card.

## Casos de uso

- Triaje en portales de salud: el modelo recibe el texto libre de la duda del paciente y devuelve las k especialidades más probables, permitiendo dirigir la consulta al departamento adecuado sin intervención manual.
- Enrutamiento en sistemas de mensajería o atención al cliente sanitario: integrado como paso previo a un agente conversacional, decide qué cola de especialistas debe atender cada conversación.
- Priorización de bandejas de entrada clínicas: con umbrales ajustados por especialidad, el sistema puede derivar automáticamente las consultas de alta confianza y dejar las ambiguas para revisión humana.
- Sugerencia de especialidad al usuario: mostrar al paciente un top-3 de especialidades (73,5% de acierto en top-3) como orientación antes de pedir cita.
- Analítica de demanda sanitaria: procesar lotes de preguntas para estimar la distribución de especialidades demandadas y planificar capacidad.
- Filtrado y preetiquetado de datasets: usar el router para etiquetar automáticamente nuevas consultas y reducir el esfuerzo de anotación manual, dado su recall del 68,9%.
- Enrutamiento dentro de pipelines RAG: seleccionar el índice o base de conocimiento de una especialidad concreta antes de recuperar documentos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test (n=1.715):

| Métrica | Valor |
|---|---|
| F1 micro | 0,465 |
| Precisión | 0,351 |
| Recall | 0,689 |
| Top-3 hit | 73,5% |
| Top-5 hit | 83,4% |
| Baseline más-frecuente (top-1) | 13,3% |
| Router (top-1) | 43,6% |

Rendimiento destacado por especialidad: Oftalmologista 0,92; Cardiologista 0,86; Reumatologista 0,84; Dentista 0,84; Endocrinologista 0,81; Infectologista 0,81. Las especialidades con peor rendimiento son las de tipo catch-all (clínico general, médico de familia), donde la supervisión es inherentemente ruidosa.

## Requisitos de hardware

- El adaptador LoRA requiere cargar el modelo base Qwen3-4B-Base completo: en bf16 ocupa aproximadamente 8 GB de VRAM solo para los pesos.
- GPU recomendadas: A10G, L4, A100 40GB, H100; con 16 GB de VRAM es suficiente para inferencia en bf16.
- Cabe en GPU de consumo: RTX 4090 (24 GB) y RTX 3090 (24 GB) sin problema; en GPUs de 12-16 GB puede requerir cuantización del modelo base, no documentada en la model card.
- Despliegue: transformers + peft (el stack documentado); vLLM, TGI o llama.cpp no están documentados para este adaptador, aunque el modelo base Qwen3-4B es compatible con ellos.
- Latencia y throughput: no disponibles; el entrenamiento completo en una A10G duró aproximadamente 2 horas para 934 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Router-Especialidade-Saude-PTBR | 4B (base) + LoRA | no disponible | Router multi-etiqueta de 37 especialidades en pt | Apache 2.0 |
| Qwen3-4B-Base | 4B | no disponible | Modelo generativo base | Apache 2.0 |
| Clasificador BERTimbau fine-tuned | ~0,1-0,3B | 512 | Clasificación de texto en portugués | según checkpoint |
| LLM generalista con prompt (p. ej. Qwen3-4B-Instruct) | 4B | no disponible | Clasificación vía prompting | Apache 2.0 |

No se dispone de resultados de benchmarks de los modelos alternativos en esta tarea concreta, por lo que la comparación cuantitativa directa no está disponible.

## Limitaciones y advertencias

- El modelo decide encaminamiento, no diagnóstico: no es una herramienta clínica y no debe usarse para decisiones médicas.
- La supervisión es débil y ruidosa: las etiquetas reflejan quién respondió, no una verdad clínica; las especialidades catch-all concentran el peor rendimiento.
- Precisión baja (0,351) con recall alto (0,689): el sistema tiende a sugerir varias especialidades y puede generar falsos positivos si no se ajustan los umbrales.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones incorrectas en preguntas ambiguas o fuera de dominio.
- Idioma limitado al portugués; no se documenta soporte para otras lenguas.
- Longitud de contexto de entrenamiento de 512 tokens: preguntas largas pueden truncarse y degradar la predicción.
- No se documentan variantes cuantizadas ni formatos GGUF, lo que limita el despliegue en entornos ligeros.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda atribuir al autor según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RodrigoFlorencio/Router-Especialidade-Saude-PTBR
- Dataset de entrenamiento: https://huggingface.co/datasets/RodrigoFlorencio/duvidas-saude-ptbr
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- LinkedIn del autor: https://www.linkedin.com/in/rodrigoflorencio/
- GenSearch Me: https://www.gensearch.me/

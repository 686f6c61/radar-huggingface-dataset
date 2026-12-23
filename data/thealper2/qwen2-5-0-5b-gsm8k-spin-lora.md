# thealper2/qwen2.5-0.5b-gsm8k-spin-lora

## Resumen

`thealper2/qwen2.5-0.5b-gsm8k-spin-lora` es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-0.5B-Instruct` mediante tres rondas de SPIN (Self-Play Fine-Tuning) con pérdida DPO, orientado a mejorar la resolución de problemas matemáticos de primaria del conjunto GSM8K. Lo publica el usuario `thealper2` como adaptador PEFT compatible con la librería `transformers`.

El resultado es un caso documentado de resultado negativo: la precisión exacta sobre 500 preguntas del split de test de GSM8K cae del 47,0 % del modelo base al 28,0 % tras la tercera ronda, con un descenso monotónico en cada ronda (41,6 %, 34,0 %, 28,0 %). El autor lo etiqueta explícitamente como `negative-result` y recomienda usar el modelo base si el objetivo es resolver problemas matemáticos.

Su relevancia es metodológica: sirve como punto de comparación para estudiar cómo el autoaprendizaje tipo SPIN puede degradar a modelos pequeños cuando las referencias son mucho más cortas que las respuestas del modelo y la preferencia se aplica sin filtrar respuestas correctas. El adaptador tiene un tamaño de repositorio de 0,0 GB (solo pesos LoRA) y no añade parámetros al modelo base de 0,5 mil millones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer decoder-only (Qwen2.5) |
| Parámetros totales | No disponible (adaptador LoRA sobre Qwen2.5-0.5B-Instruct, 0,5 B en el base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantización | No disponible (pesos LoRA en safetensors; cuantización aplicable al modelo base) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0,5 B parámetros. El entrenamiento se organiza en tres rondas de SPIN, cada una con tres pasos: el modelo actual genera una respuesta para cada una de 256 preguntas nuevas de entrenamiento de GSM8K; esa respuesta se convierte en el lado *rejected* de un par de preferencia y la solución de referencia de GSM8K en el lado *chosen*; y el adaptador se entrena con pérdida DPO usando como modelo de referencia congelado la política del inicio de la ronda. El mismo adaptador LoRA continúa de ronda en ronda, sin reutilizar pares de rondas anteriores (a diferencia del SPIN original). No se empleó modelo de recompensa ni LLM externo; se usó el entrenador SPIN nativo de AlignTune con backend TRL.

Los datos de entrenamiento son 256 preguntas por ronda del conjunto `openai/gsm8k`. La evaluación se realizó sobre 500 preguntas muestreadas con semilla del split de test oficial, con el mismo prompt y decodificación greedy (hasta 512 tokens nuevos), sin usar ninguna pregunta de test en entrenamiento. El autor documenta las causas probables del fallo: SPIN trata siempre la referencia como mejor que la respuesta del modelo aunque esta sea correcta (en la ronda 1, el 56 % de las respuestas rechazadas tenían la respuesta final correcta); las referencias de GSM8K son mucho más cortas que las respuestas del modelo (unos 280 frente a 980 caracteres en la ronda 1), de modo que el objetivo de entrenamiento se satisface acortando el estilo en lugar de razonar mejor; y cada ronda entrena solo con sus propios pares, sin contrarrestar la deriva acumulada.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-0.5B-Instruct.
- Resolución de problemas matemáticos de primaria (GSM8K), aunque con rendimiento inferior al modelo base.
- Razonamiento paso a paso, con tendencia a respuestas más cortas y menos pasos intermedios que el base.
- Soporte de plantilla de chat (`apply_chat_template`) con roles usuario/asistente.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Estudio de fallos en autoaprendizaje: usar el adaptador como ejemplo reproducible de cómo SPIN con referencias cortas degrada a un modelo pequeño, comparando las cuatro checkpoints (base y tres rondas) con el mismo prompt y decodificación greedy.
- Punto de comparación metodológico: servir de línea base negativa frente a otras configuraciones de SPIN o DPO sobre GSM8K, por ejemplo variantes que filtren respuestas correctas del lado rechazado o que reutilicen pares entre rondas.
- Análisis de bucles de repetición: el adaptador genera bucles de repetición en 106 de 500 respuestas (frente a 16 del base), lo que permite estudiar detección y mitigación de degeneración en modelos pequeños.
- Investigación sobre longitud de respuesta y precisión: comparar la caída de mediana de longitud (de 294 a 168 tokens) con la caída de precisión para estudiar la relación entre estilo de razonamiento y exactitud.
- Evaluación de infraestructura PEFT: probar flujos de carga de adaptadores LoRA con `PeftModel.from_pretrained` sobre Qwen2.5-0.5B-Instruct en pipelines de evaluación reproducibles.
- Docencia sobre alineamiento: ilustrar en un curso o taller por qué la preferencia automática sin verificación de corrección puede perjudicar el rendimiento matemático.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 500 preguntas con semilla del split de test de GSM8K, mismo prompt y decodificación greedy (hasta 512 tokens nuevos):

| Checkpoint | Precisión exacta | IC 95 % | Precisión laxa | Respuesta final explícita | Corte a 512 tokens | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| Modelo base | 47,0 % | 42,7–51,4 % | 50,4 % | 59,2 % | 5,2 % | 306 |
| SPIN ronda 1 | 41,6 % | 37,4–46,0 % | 47,4 % | 12,2 % | 4,0 % | 270 |
| SPIN ronda 2 | 34,0 % | 30,0–38,3 % | 38,6 % | 28,4 % | 8,2 % | 213 |
| SPIN ronda 3 (este adaptador) | 28,0 % | 24,2–32,1 % | 32,2 % | 53,0 % | 20,4 % | 229 |

Frente al modelo base, el adaptador acierta 34 preguntas que el base falla y falla 129 que el base acierta (test exacto de McNemar, p ≈ 3 × 10⁻¹⁴). La mediana de longitud de respuesta cae de 294 a 168 tokens y el número medio de signos igual por respuesta pasa de 5,8 a 4,2. Las respuestas con bucles de repetición (secuencia de ocho palabras repetida al menos cinco veces) suben de 16 a 106 sobre 500; de las 102 respuestas cortadas por el límite de tokens, 95 contienen un bucle. Entre las respuestas que terminan con normalidad, la precisión también cae del 49,2 % al 34,4 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es de tamaño despreciable (repositorio de 0,0 GB); el requisito lo marca el modelo base Qwen2.5-0.5B-Instruct, aproximadamente 1 GB en bfloat16 y menos de 0,5 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en CPU.
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: `transformers` con `peft` (flujo documentado por el autor), vLLM y llama.cpp/Ollama requieren fusionar el adaptador con el base o soportar adaptadores LoRA; TGI no está documentado para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (500 preguntas, greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (base) | 0,5 B | No disponible | 47,0 % | Apache 2.0 | Hugging Face |
| Este adaptador (SPIN ronda 3) | 0,5 B + LoRA | No disponible | 28,0 % | Apache 2.0 | Hugging Face |
| SPIN ronda 1 (checkpoint intermedio) | 0,5 B + LoRA | No disponible | 41,6 % | Apache 2.0 | No publicado como modelo separado |
| SPIN ronda 2 (checkpoint intermedio) | 0,5 B + LoRA | No disponible | 34,0 % | Apache 2.0 | No publicado como modelo separado |

No se dispone de datos de otros adaptadores SPIN o DPO comparables sobre GSM8K en la información proporcionada.

## Limitaciones y advertencias

- El adaptador es peor que su modelo base: 28,0 % frente a 47,0 % de precisión exacta en GSM8K, con caída en cada ronda.
- No es apto para tutoría, ayuda con deberes ni ningún uso donde una respuesta incorrecta tenga consecuencias.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: elevado en el dominio matemático, con 129 respuestas incorrectas que el base acertaba y un 20,4 % de respuestas cortadas por el límite de 512 tokens.
- Degeneración: bucles de repetición en 106 de 500 respuestas y reducción de la mediana de longitud de 294 a 168 tokens.
- Idioma: solo inglés.
- Licencia Apache 2.0, permisiva para uso comercial, aunque el uso comercial de un adaptador degradado no está recomendado.
- Caveat de producción: el adaptador no debe desplegarse para tareas matemáticas; su valor es exclusivamente como resultado negativo documentado.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/thealper2/qwen2.5-0.5b-gsm8k-spin-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Paper SPIN (arXiv:2401.01335): https://arxiv.org/abs/2401.01335
- Paper DPO (arXiv:2305.18290): https://arxiv.org/abs/2305.18290
- Paper GSM8K (arXiv:2110.14168): https://arxiv.org/abs/2110.14168
- Paper Qwen2.5 (arXiv:2412.15115): https://arxiv.org/abs/2412.15115

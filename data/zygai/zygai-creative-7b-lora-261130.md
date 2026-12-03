# ZygAI/ZygAI-Creative-7B-lora-261130

## Resumen

ZygAI-Creative-7B-lora-261130 es un adaptador LoRA experimental desarrollado por ZygAI (en colaboración con Manikineko.nl y ZygHosting) sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Su propósito declarado es el ajuste fino para escritura de relatos cortos (story-writing), partiendo del corpus `euclaise/writingprompts`, derivado del subreddit r/WritingPrompts. El adaptador se publica bajo licencia Apache-2.0 y está etiquetado explícitamente como experimental.

La relevancia de esta ficha es doble. Por un lado, documenta un caso poco habitual en Hugging Face: un autor que publica un adaptador reconociendo que rinde peor que el modelo base y que lo distribuye por transparencia y para experimentación, no como mejora. Por otro, sirve como referencia metodológica sobre QLoRA aplicado a datos amateur y sobre cómo una pérdida de validación estable no garantiza calidad generativa.

El adaptador ocupa 0,2 GB (solo pesos LoRA en safetensors) y requiere cargar el modelo base Qwen2.5-7B-Instruct, de 7.600 millones de parámetros y 32.768 tokens de contexto nativo, para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | Adaptador: no disponible (repo de 0,2 GB); base: 7.600 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Entrenado en QLoRA 4-bit NF4; el adaptador puede combinarse con el base en fp16, bf16 o cuantizaciones GGUF/AWQ del base |
| Idiomas soportados | Ingles (declarado); el modelo base Qwen2.5 soporta multilingue, pero el autor advierte que el lituano produce palabras inventadas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 con dropout 0,05 sobre todas las proyecciones de atención y MLP del transformer Qwen2.5-7B-Instruct. El entrenamiento se realizó con QLoRA en 4 bits NF4 sobre una GPU de Google Colab, con una sola época, learning rate 1e-4, schedule coseno y batch efectivo de 16. La pérdida se calculó únicamente sobre el relato generado, no sobre el prompt.

Los datos proceden de hasta 3.000 pares prompt/relato de `euclaise/writingprompts` tras un proceso de limpieza: se deshizo la tokenización estilo PTB, se descartaron relatos con lenguaje soez y se conservaron solo los de al menos 1.200 caracteres, con ejemplos truncados a 1.024 tokens. La pérdida registrada cada 50 pasos se mantuvo prácticamente plana (2,731 en el paso 50; 2,728 en el 149) y la validación apenas bajó (2,772 a 2,762), sin señales de sobreajuste. El total fueron 149 pasos de optimizador en unos 76 minutos. Se trata de la segunda ejecución (v2): la primera, sobre datos sin limpiar, reproducía artefactos de tokenización y fue descartada.

## Capacidades

- Generación de texto narrativo: relatos cortos en inglés a partir de un prompt, con un system prompt largo de historia.
- Conversación multi-turno: hereda la plantilla de chat de Qwen2.5-7B-Instruct.
- Razonamiento y conocimiento general: proceden del modelo base, no del adaptador.
- Tool calling y function calling: disponibles a través del modelo base Qwen2.5, no entrenados en el adaptador.
- Capacidades de agente y razonamiento multi-paso: heredadas del base, sin ajuste específico.
- Multilingüismo: limitado en la práctica; el autor reporta respuestas en inglés no relacionadas ante prompts en lituano.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre QLoRA y datos amateur: el adaptador y su curva de pérdida plana sirven como caso de estudio de por qué una validación estable no implica mejor calidad generativa.
- Reproducción de experimentos de ajuste fino: permite replicar el pipeline (limpieza de PTB, filtrado por longitud, pérdida solo en la respuesta) sobre Qwen2.5-7B-Instruct.
- Comparación base vs adaptador: útil para montar evaluaciones A/B de prompting frente a fine-tuning en tareas creativas.
- Generación de borradores de relatos para edición humana: aceptable como punto de partida en inglés si se toleran clichés y finales abruptos, siempre con revisión.
- Docencia y divulgación: ejemplo didáctico de model card honesta y de limitaciones documentadas con métricas informales de repetición de 3-gramas.
- Pruebas de infraestructura PEFT: el reducido tamaño del repo (0,2 GB) facilita validar pipelines de carga de adaptadores con `peft` y `transformers` en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta una comparación informal propia:

| Prueba | Adaptador | Base Qwen2.5-7B-Instruct |
|---|---|---|
| Repeticion de 3-gramas (4 prompts) | 2,6 % a 12,9 % | 0,3 % a 0,8 % |
| Victoria en comparacion lado a lado | 0 de 4 prompts | 4 de 4 prompts |
| Perdida de entrenamiento media | 2,725 | No aplica |
| Perdida de validacion final | 2,762 | No aplica |

La muestra es pequeña (cuatro prompts, una ejecución por prompt, métrica informal), tal como reconoce el autor.

## Requisitos de hardware

- VRAM para el adaptador solo: 0,2 GB en disco; requiere el base cargado.
- Base en 4 bits NF4 (configuración del ejemplo del autor): aproximadamente 5-6 GB de VRAM.
- Base en fp16: aproximadamente 15-16 GB de VRAM, cabe en RTX 4090 (24 GB) y A100/H100.
- Base en bf16 con contexto largo: 20-24 GB o más según longitud de secuencia; recomendable A100 40 GB o H100.
- Cabe en GPU de consumo: sí, con cuantización 4 bits en tarjetas de 8 GB o más (RTX 3060 Ti, 4060 Ti, 4070, 4090).
- Despliegue: `transformers` + `peft` (ruta oficial documentada), vLLM y TGI mediante fusión previa del adaptador con el base, llama.cpp/Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZygAI-Creative-7B-lora-261130 | 7,6 B (base) + LoRA r16 | 32.768 | Adaptador creativo experimental | Apache-2.0 | Hugging Face, 51 descargas |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Instruct generalista | Apache-2.0 | Hugging Face, ampliamente adoptado |
| ZygAI-Creative-7B-ov-int4 | 7,6 B | 32.768 | Prompt-only + OpenVINO int4, recomendado por el propio autor | Apache-2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 | Instruct generalista | Apache-2.0 | Hugging Face |

El propio autor sitúa el modelo base y su variante OpenVINO por delante de este adaptador para la tarea de escritura de relatos.

## Limitaciones y advertencias

- El autor declara que el modelo base gana en las cuatro pruebas comparativas realizadas; el adaptador no debe presentarse como mejora.
- Repetición elevada: entre el 2,6 % y el 12,9 % de 3-gramas repetidos frente al 0,3-0,8 % del base.
- Deriva de estilo: ignora la instrucción de título y cae en narración en primera persona estilo Reddit.
- Fallos cualitativos documentados: incoherencias argumentales (un padre vivo en su propio funeral), relatos de 88 palabras sin escena, premisas sin resolver.
- Datos de entrenamiento amateur: prosa plana, tramas sin rumbo, clichés y finales abruptos.
- Solo inglés en la práctica; el lituano produce palabras inventadas según el autor.
- Riesgo de alucinación: puede inventar hechos; no apto para uso factual.
- Licencia Apache-2.0 heredada del base, sujeta además a los términos de la fuente de datos (`euclaise/writingprompts`).
- Sin métricas formales de evaluación ni benchmarks estandar; el tamaño de muestra de la comparación es de cuatro prompts.
- El system prompt exacto usado en el entrenamiento no quedó registrado; el archivo `training_system_prompt.txt` corresponde al cuaderno, no necesariamente a esta ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZygAI/ZygAI-Creative-7B-lora-261130
- Variante recomendada por el autor (OpenVINO int4): https://huggingface.co/ZygAI/ZygAI-Creative-7B-ov-int4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/euclaise/writingprompts
- Google Colab: https://colab.research.google.com/
- Claude Code (Anthropic): https://claude.com/claude-code

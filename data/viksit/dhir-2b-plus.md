# viksit/Dhir-2B-Plus

## Resumen

Dhīr-2B-Plus (v1) es un ajuste fino post-entrenamiento del modelo base `zenteiq-ai/Dhir-2B` de ZenteiQ AiTech Innovations, publicado por el usuario viksit bajo licencia Apache 2.0. Se trata de un modelo de generación de texto de 2.030 millones de parámetros con una ventana de contexto de 16.384 tokens y un tokenizador Indic de 131.000 entradas de vocabulario, entrenado con aprendizaje por refuerzo verificable (RLVR con GRPO) sobre matemáticas, código Python, comprensión lectora en lenguas indias y seguimiento estricto de instrucciones en escritura nativa.

El modelo resuelve un problema concreto: los modelos pequeños de 2B suelen degradar el cumplimiento de instrucciones cuando se les exige responder en hindi, bengalí, telugu, tamil o maratí con reglas de formato estrictas. Dhīr-2B-Plus mejora de forma medible al modelo base en GSM8K (+8,1 puntos), HumanEval (+7,9), XQuAD-HI (+44,7 EM en prompt emparejado) y en evaluaciones de instrucciones estrictas en cuatro lenguas, superando a `Qwen3.5-2B` en esas mismas pruebas.

Es relevante ahora porque demuestra que el ajuste fino con RLVR en hardware local (Apple Silicon con MLX) puede cerrar buena parte de la brecha entre modelos pequeños y modelos mucho mayores en tareas de idiomas con pocos recursos, manteniendo un huella de memoria de 3,8 GB en FP16 o 2,0 GB en MLX 8-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`DhirForCausalLM`, código personalizado) |
| Parametros totales | 2.030.167.040 (2,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | FP16 (transformers, 3,8 GB); MLX 8-bit (2,0 GB); MLX 4-bit (~1,1 GB, desaconsejado) |
| Idiomas soportados | en, hi, bn, te, ta, mr (incluye hindi romanizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16); MLX 8-bit disponible en repo separado |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 2,03B parámetros que hereda la arquitectura y el tokenizador del modelo base `zenteiq-ai/Dhir-2B`, con un vocabulario de 131.000 tokens diseñado para lenguas indias y una ventana de contexto de 16.384 tokens. La implementación requiere `trust_remote_code=True` porque utiliza módulos propios (`configuration_dhir.py` y `modeling_dhir.py`).

El post-entrenamiento se realizó localmente en Apple Silicon mediante MLX con aprendizaje por refuerzo verificable (RLVR) usando GRPO, aplicado sobre cuatro dominios: matemáticas, programación en Python, comprensión lectora en lenguas indias y seguimiento estricto de instrucciones en escritura nativa. La model card reporta explícitamente controles anti-sobreajuste ("zero-forgetting canaries"), entre ellos una evaluación sellada de 50 ítems sobre cinco industrias no vistas con reglas puras en hindi, donde el modelo obtiene 52,0% de aprobación estricta frente al 4,0% del modelo base. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento matemático en inglés y en lenguas indias (GSM8K, MATH-500, MGSM-250).
- Generación de código Python (HumanEval y HumanEval+).
- Comprensión lectora y respuesta a preguntas en hindi, bengalí, telugu, tamil y maratí.
- Seguimiento estricto de instrucciones con reglas de formato en escritura nativa (IndicIFEval).
- Soporte de tool calling / function calling, con paridad de rendimiento respecto al modelo base en un canario de 40 ítems en inglés, hindi e hinglish (97,5%).
- Manejo de hindi romanizado (hinglish) con resultados medibles en instrucciones e matemáticas.
- Capacidades multilingües en seis idiomas declarados en los metadatos.
- No dispone de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Atención al cliente en lenguas indias: el modelo gestiona conversaciones multi-turno en hindi, bengalí o telugu con 16.384 tokens de contexto, lo que permite mantener el historial completo de una incidencia sin truncar.
- Generación de código en pipelines de desarrollo: con 57,3% en HumanEval pass@1 y soporte de tool calling, puede integrarse como asistente de autocompletado o de generación de funciones Python en herramientas internas.
- Automatización de respuestas con formato estricto: su rendimiento en IndicIFEval (44,0% en hindi, 49,6% en bengalí en modo estricto) lo hace adecuado para generar respuestas con reglas de formato verificables, como plantillas de correo o formularios estructurados.
- Tutoría matemática en hindi y hinglish: los resultados en MGSM-250 (58,4% en hindi, 50,4% en hinglish) permiten usarlo en aplicaciones educativas que expliquen problemas paso a paso en la lengua del estudiante.
- Clasificación y extracción de información en documentos en hindi: la mejora de +44,7 puntos EM en XQuAD-HI con prompt emparejado indica que puede responder preguntas sobre pasajes en hindi con precisión razonable.
- Despliegue en portátiles Apple Silicon: la variante MLX 8-bit ocupa 2,0 GB y mantiene paridad casi total con FP16 (48,0% frente a 52,0% en la evaluación sellada de 50 ítems), lo que permite ejecutar el modelo en un Mac sin GPU dedicada.
- Agentes con llamadas a herramientas en entornos bilingües: el 97,5% en el canario de tool calling en inglés, hindi e hinglish lo hace viable para asistentes que consulten APIs en contextos mixtos de idioma.

## Benchmarks y rendimiento

Resultados verificados frente al modelo base `zenteiq-ai/Dhir-2B`:

| Benchmark | Protocolo | Dhir-2B base | Dhir-2B-Plus (FP16) | Delta |
|---|---|---:|---:|---:|
| GSM8K | 1.319 ítems, lm-eval 5-shot | 60,7% | 68,8% | +8,1 |
| HumanEval | 164 ítems, pass@1 | 49,4% | 57,3% | +7,9 |
| HumanEval+ | 164 ítems, pass@1 | 46,3% | 53,7% | +7,3 |
| MATH-500 | 100 ítems, zero-shot | 42,0% | 45,0% | +3,0 |
| XQuAD-HI | 1.190 ítems, prompt emparejado | 9,8% EM | 54,5% EM (72,4% F1) | +44,7 EM |
| XQuAD-HI | 1.190 ítems, lm-eval 5-shot | 42,9% EM | 51,3% EM | +8,4 EM |
| Belebele EN / HI | 900 + 900, lm-eval 5-shot | 69,4% / 55,9% | 70,2% / 56,7% | +0,8 / +0,8 |
| Tool calling | 40 ítems EN/HI/Hinglish | 97,5% | 97,5% | 0,0 |

MGSM-250 (250 ítems por idioma): inglés 72,0% (+3,2), hindi 58,4% (+6,0), hinglish 50,4% (+16,8), bengalí 54,8% estricto (+20,4 en formato estricto), telugu 51,2% estricto (+36,8 en formato estricto).

IndicIFEval oficial de AI4Bharat (1.698 prompts), precisión estricta (entre paréntesis, leniente):

| Modelo | hi | bn | te | hi_roman |
|---|---:|---:|---:|---:|
| Dhir-2B-Plus (FP16) | 44,0% (52,3%) | 49,6% (58,9%) | 40,8% (52,5%) | 29,5% (52,3%) |
| Qwen3.5-2B (BF16, sin think) | 23,9% | 31,3% | 18,9% | 12,3% |

Evaluación sellada de 50 ítems sobre cinco industrias no vistas con reglas puras en hindi (aprobación estricta): Dhir-2B-Plus FP16 52,0%; MLX 8-bit 48,0%; Sarvam-M 24B 4-bit 38,0%; Krutrim-2 12B 4-bit 32,0%; Qwen3.5-9B 4-bit 24,0%; Qwen3.5-2B BF16 18,0%; Dhir-2B base 4,0%.

## Requisitos de hardware

- FP16: 3,8 GB de pesos en disco; en VRAM se necesita aproximadamente 4,5-5 GB considerando caché KV para 16.384 tokens.
- MLX 8-bit: 2,0 GB de memoria, con paridad casi total respecto a FP16.
- MLX 4-bit: ~1,1 GB, pero la model card desaconseja su uso por una caída de ~20 puntos en instrucciones estrictas en lenguas indias.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16; RTX 3060/4060, RTX 4090, A100 o H100 lo ejecutan sin problemas. En Apple Silicon funciona vía MLX o MPS.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB o más en FP16 y en equipos Apple Silicon con 8 GB unificados o más usando MLX 8-bit.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (FP16), `mlx_lm` en Apple Silicon (8-bit). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IndicIFEval hi (estricto) | Evaluación sellada 5 industrias | Licencia |
|---|---|---:|---:|---:|---|
| Dhir-2B-Plus | 2,03B | 16.384 | 44,0% | 52,0% | Apache 2.0 |
| Dhir-2B (base) | 2,03B | 16.384 | no disponible | 4,0% | Apache 2.0 |
| Qwen3.5-2B | ~2B | no disponible | 23,9% | 18,0% | no disponible |
| Sarvam-M | 24B (4-bit) | no disponible | no disponible | 38,0% | no disponible |
| Krutrim-2 | 12B (4-bit) | no disponible | no disponible | 32,0% | no disponible |

Dhir-2B-Plus supera a Qwen3.5-2B en XQuAD-HI con prompt emparejado (54,5% EM frente a 27,1% EM) y en IndicIFEval en los cuatro idiomas evaluados. Frente a modelos de mayor tamaño como Sarvam-M (24B) y Krutrim-2 (12B), mantiene ventaja en la evaluación sellada de reglas en hindi pese a tener una décima parte de parámetros.

## Limitaciones y advertencias

- La cuantización uniforme a 4-bit provoca una caída de aproximadamente 20 puntos en instrucciones estrictas en lenguas indias, tanto en este modelo como en Qwen3.5-2B. Se recomienda usar 8-bit MLX o FP16.
- La model card menciona limitaciones con hinglish "desordenado" en una sola pasada; el texto disponible está truncado, por lo que no se detalla el alcance exacto de esta limitación.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio; conviene auditar `configuration_dhir.py` y `modeling_dhir.py` antes de desplegarlo en producción.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- El contexto está limitado a 16.384 tokens; no se ha verificado el comportamiento más allá de esa ventana.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base pertenece a ZenteiQ AiTech Innovations y conviene conservar la atribución.
- Las métricas de MGSM-250 en bengalí y telugu muestran mejoras en formato estricto pero precisión bruta plana o ligeramente inferior en telugu (56,4% a 51,2% en último número), lo que indica que parte de la mejora es de cumplimiento de formato y no de razonamiento matemático puro.
- No hay información sobre latencia, throughput ni comportamiento en despliegues de alta concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viksit/Dhir-2B-Plus
- Variante MLX 8-bit: https://huggingface.co/viksit/Dhir-2B-Plus-MLX-8bit
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-2B
- ZenteiQ: https://www.zenteiq.ai
- Auditoría de errata del dataset Belebele Hindi: https://github.com/viksit/belebele-hi-errata

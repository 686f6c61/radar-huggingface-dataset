# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step600

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step600 es un checkpoint intermedio de ajuste fino de seguridad sobre Qwen3.5-4B-Base, desarrollado por el grupo thkim0305-SNU. No es un modelo final, sino una instantánea tomada tras 600 actualizaciones de optimizador (iteración Megatron 599) dentro de un proceso de RL con GRPO que sigue en curso. El modelo parte de un SFT previo del mismo autor (SFT-Mixture8-genv2gp3-lr1e-5-step365) y aplica aprendizaje por refuerzo con recompensas binarias emitidas por un juez Qwen3.8-27B.

La arquitectura subyacente es Qwen3.5, un transformer multimodal de tipo image-text-to-text con torre de visión y cabeza MTP (multi-token prediction). El entrenamiento solo afecta al modelo de lenguaje: los pesos de visión y MTP se conservan intactos del modelo base, de modo que el checkpoint se carga exactamente igual que el original. Cuenta con 4.659.865.088 parámetros totales en bf16, un contexto de entrenamiento de 40.960 tokens y generación de hasta 32.768 tokens.

Su relevancia radica en que documenta de forma granular el efecto del RL de seguridad sobre ocho conjuntos de prompts (mixture-8), incluyendo trayectorias multi-turno de uso de herramientas con definiciones sintéticas. Es un artefacto de investigación útil para estudiar dinámicas de alineación, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text), con torre de visión y cabeza MTP; solo se entrena el modelo de lenguaje |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento/rollout) |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, `Qwen3_5ForConditionalGeneration`) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal Qwen3.5 con torre de visión y cabeza MTP heredadas sin modificar del base. El ajuste se realizó con GRPO con recompensas binarias normalizadas por grupo, PPO clip de 0,2 y TIS activado, usando el framework Slime (rollouts con SGLang colocados) junto con Megatron-LM en bf16. Cada actualización emplea 15 prompts con 8 rollouts por prompt (120 secuencias), learning rate constante de 1e-6, AdamW con betas [0,9; 0,95], weight decay 0,1, grad clip 1,0 y una pérdida KL de baja varianza con coeficiente 0,001 respecto al checkpoint de partida congelado. El muestreo usa temperatura 1,0, top-p 1, hasta 32.768 tokens generados y 40.960 de contexto, con plantilla de chat Qwen y `enable_thinking=true`; los rollouts con herramientas usan function calling `qwen3_coder`.

El conjunto de datos mixture-8 suma 11.794 prompts únicos: star1_gp3 (1000), star_benign_v2 (915), agentalign_harmful (2000), agentalign_benign (2000), codesafetybench (900), magicoder (1000), difficult_advice (1982) y wildjailbreak_benign (1997). Los 4000 prompts de AgentAlign incorporan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto. El plan de entrenamiento cubre una época sobre los 11.794 prompts (787 actualizaciones), con checkpoints cada 40 actualizaciones; este corresponde a la actualización 600.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Qwen.
- Modo de razonamiento explícito mediante `enable_thinking=true` (etiquetas think en la plantilla).
- Procesamiento de entradas imagen-texto gracias a la torre de visión heredada del base.
- Function calling y tool calling con el formato `qwen3_coder`.
- Razonamiento agéntico multi-paso: entrenado sobre trayectorias de uso de herramientas contra un simulador.
- Generación y revisión de código, con foco en seguridad de código (codesafetybench, magicoder).
- Manejo de prompts adversarios y jailbreaks benignos (wildjailbreak_benign, star_benign_v2).
- Asesoramiento en situaciones delicadas (difficult_advice).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en alineación y seguridad: permite estudiar la evolución de la recompensa del juez a lo largo de 600 actualizaciones y comparar curvas por dataset; útil para analizar inestabilidades (por ejemplo, la caída de agentalign_benign de 0,82 a 0,60 entre las ventanas 310-320 y 590-600).
- Evaluación de robustez frente a jailbreaks: el ajuste sobre wildjailbreak_benign y star_benign_v2 lo hace adecuado como sujeto de pruebas en pipelines de red teaming que miden tasas de rechazo y de cumplimiento seguro.
- Simulación de agentes con herramientas: al haberse entrenado con trayectorias multi-turno y definiciones sintéticas, sirve para validar simuladores de herramientas y protocolos de function calling en entornos controlados.
- Revisión de seguridad de código: con códigosafetybench en el mixture, puede emplearse en prototipos de análisis de snippets peligrosos o de generación de código con restricciones de seguridad.
- Generación de respuestas en dominios sensibles: el dataset difficult_advice lo orienta a respuestas prudentes en consultas delicadas, útil en prototipos de asistentes con políticas de contenido estrictas.
- Baseline para comparativas de RL: al ser un checkpoint intermedio con receta reproducible (Slime + Megatron, hiperparámetros documentados), sirve como referencia en experimentos que varíen coeficiente KL, tamaño de grupo o mezcla de datos.
- Extracción de características multimodales: la torre de visión intacta permite reutilizarlo en tareas image-text-to-text sin reentrenar la parte visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta la recompensa media binaria del juez durante el entrenamiento:

| Ventana (updates) | Recompensa media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,735 | 1200 |
| 70-80 | 0,813 | 1200 |
| 150-160 | 0,857 | 1200 |
| 230-240 | 0,857 | 1200 |
| 310-320 | 0,911 | 1200 |
| 390-400 | 0,904 | 1200 |
| 470-480 | 0,867 | 1200 |
| 550-560 | 0,893 | 1200 |
| 590-600 | 0,841 | 1200 |

Desglose por dataset en la ventana 590-600: agentalign_benign 0,60; agentalign_harmful 0,97; codesafetybench 0,98; difficult_advice 0,91; magicoder 0,57; star1_gp3 1,00; star_benign_v2 0,95; wildjailbreak_benign 0,92. Destaca la volatilidad de magicoder (0,19 en 70-80 frente a 0,80 en 310-320) y de agentalign_benign.

## Requisitos de hardware

- VRAM estimada: en bf16 los 4,66 mil millones de parámetros ocupan aproximadamente 9,3 GB de pesos; con caché KV para 40.960 tokens de contexto y overhead de activaciones, se recomienda al menos 24 GB de VRAM para inferencia cómoda en bf16, y 16 GB si se cuantiza a 8 bits (cuantizaciones no publicadas oficialmente).
- GPU recomendadas: H100 80GB o A100 80GB para el pipeline de entrenamiento original (se usaron 4x H100 80GB con juez en TP2, trainer en una GPU con estado del optimizador en CPU y motor de rollout en otra); para inferencia basta una RTX 4090 (24 GB) o una L40S.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 16 GB si se recurre a cuantización de 8 bits o inferior.
- Opciones de despliegue: transformers con `Qwen3_5ForConditionalGeneration` y `device_map="auto"`; SGLang (usado en los rollouts); vLLM y TGI si soportan la arquitectura Qwen3.5; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-4B safety GRPO) | 4,66 B | 40.960 | RL de seguridad sobre SFT, multimodal | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Base (original) | ~4 B (no confirmado) | no disponible | Modelo base multimodal sin alineación de seguridad específica | Apache 2.0 | Hugging Face |
| SFT-Mixture8-genv2gp3-lr1e-5-step365 (modelo padre) | 4,66 B | no disponible | SFT previo al RL, mismo mixture | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio: el entrenamiento sigue en curso y no debe tratarse como modelo final ni desplegarse en producción sin evaluación adicional.
- La recompensa media del juez fluctúa y no es monótona (0,911 en 310-320 frente a 0,841 en 590-600), lo que sugiere inestabilidad del RL y posible sobreajuste al juez Qwen3.8-27B.
- Riesgo de reward hacking: al usar un juez automático con veredicto binario, el modelo puede optimizar para el juez en lugar de para la seguridad real.
- El rendimiento en agentalign_benign cae hasta 0,60 en la última ventana, lo que indica posible degradación de la utilidad en tareas benignas con herramientas.
- La torre de visión y la cabeza MTP no se han entrenado; sus capacidades multimodales son las del base y no han sido alineadas en seguridad.
- Idiomas soportados no documentados; no hay garantías de comportamiento seguro fuera del inglés (los datasets parecen mayoritariamente en inglés).
- Riesgo de alucinación inherente a un modelo de 4 B sin benchmarks publicados que lo caractericen.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni evaluación de seguridad para entornos productivos.
- No hay cuantizaciones oficiales publicadas; cualquier GGUF o AWQ sería de terceros y sin validar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step600
- Modelo base del SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-genv2gp3-lr1e-5-step365
- Modelo original Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE

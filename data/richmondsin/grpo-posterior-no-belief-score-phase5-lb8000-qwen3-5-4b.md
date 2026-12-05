# richmondsin/grpo-posterior-no-belief-score-phase5-lb8000-qwen3.5-4b

## Resumen

`richmondsin/grpo-posterior-no-belief-score-phase5-lb8000-qwen3.5-4b` es un modelo multimodal de tipo image-text-to-text derivado de Qwen/Qwen3.5-4B mediante la fusión de un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization). Lo publica Richmond Sin Jing Xuan (usuario `richmondsin`) como parte del trabajo de investigación RLVB (Reinforcement Learning with Verifiable Beliefs), recogido en el artículo arXiv:2611.32884, que estudia cómo el aprendizaje por refuerzo con creencias verificables enseña a los agentes a actuar según lo que creen en lugar de responder en contra de sus propias creencias.

El modelo no introduce una arquitectura nueva: es el checkpoint base Qwen3.5-4B con 200 módulos LoRA (r=16, alpha=32, escala 2.0) fusionados en fp32 y almacenados en bf16. El resto de tensores son idénticos byte a byte al modelo base, y los ficheros de configuración, tokenizador, plantilla de chat y procesador también se heredan sin cambios. El resultado es un checkpoint de 4.659.865.088 parámetros (9,3 GB en safetensors) listo para cargarse con transformers.

Su relevancia es fundamentalmente experimental: sirve como artefacto reproducible de una ablación concreta dentro del proyecto RLVB (fase 5, sin recompensa de creencia, presupuesto de longitud 8000). No es un modelo de propósito general pensado para producción, sino una variante de investigación para estudiar el efecto del RL sobre el comportamiento de agentes multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) heredada de Qwen3.5-4B; LoRA fusionado |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |
| Tamano del repo | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | LoRA fusionado (r=16, alpha=32, escala 2.0), 200 modulos |
| Metodo de entrenamiento | GRPO (RLVB), fase 5, sin recompensa de creencia |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3.5-4B, un transformer multimodal capaz de procesar entradas de imagen y texto y generar texto. Este checkpoint no modifica la topología: aplica sobre los pesos del base la regla de fusión `W <- W + (lora_alpha / r) * B @ A` (escala 2.0) en fp32 y almacena el resultado en bf16 para los 200 módulos LoRA entrenados. El informe de fusión (MERGE-REPORT.json) verifica que 3 módulos aleatorios quedan dentro del redondeo bf16 respecto a W + s·B@A, que 538 tensores permanecen idénticos byte a byte y que el total de bytes de tensores coincide con el base (9.319.737.856).

El entrenamiento del adaptador se realizó con GRPO dentro del marco RLVB, en la fase 5 con `phase_set 240`, `set_keep 160`, `length_budget 8000`, `length_reward 1`, `beta_decay 0.9856` y 50 actualizaciones. Esta variante concreta es una ablación etiquetada como "no belief score": se mantiene la línea de creencia pero se elimina la recompensa asociada a la puntuación de creencia (`line_score none`). El adaptador original tiene sha256 `c5cbc049fa31e3e68936fff14026660c40c038186b8c1e955ec839a9dc38b04b`. No se detallan en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): el modelo acepta entradas multimodales y produce respuestas textuales.
- Comportamiento de agente orientado a actuar según creencias verificables, objetivo del entrenamiento RLVB; esta variante concreta sirve como ablación sin recompensa de creencia.
- Soporte de tool calling / function calling: no confirmado en la información disponible (depende del modelo base, no se documenta aquí).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no confirmado en esta ficha.
- Visión: sí, por el pipeline image-text-to-text declarado.

## Casos de uso

- Investigación en aprendizaje por refuerzo: reproducir la ablación "no belief score" del proyecto RLVB y comparar el comportamiento del agente frente a variantes con recompensa de creencia.
- Evaluación de agentes que actúan según sus creencias: usar el checkpoint para medir si el agente responde de forma coherente con la línea de creencia registrada en tareas de razonamiento multi-paso.
- Análisis de fusión de LoRA: servir de referencia reproducible para validar pipelines de merge (regla W + s·B@A, verificación byte a byte) en modelos multimodales de 4B.
- Prototipado de asistentes multimodales: al heredar las capacidades de Qwen3.5-4B, permite experimentar con entrada de imagen y texto en entornos de investigación con transformers.
- Estudios de estabilidad numérica: comparar las salidas del checkpoint fusionado en bf16 frente a base + adaptador en tiempo de ejecución, dado que el autor advierte de posibles diferencias por redondeo.
- Docencia y divulgación: ejemplo práctico de cómo un ajuste GRPO con LoRA se materializa en un checkpoint autónomo cargable con transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 16-24 GB para contexto moderado.
- En cuantización de 8 bits: en torno a 5 GB de pesos; en 4 bits, en torno a 2,5-3 GB, aunque el autor no publica variantes cuantizadas y habría que generarlas.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 y en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI previsiblemente compatibles al ser arquitectura Qwen3.5; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-posterior-no-belief-score-phase5-lb8000-qwen3.5-4b | 4,66 B | no disponible | imagen + texto | no disponible | Hugging Face (109 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | imagen + texto | la del modelo base | Hugging Face |
| Otros checkpoints RLVB del mismo autor | ~4 B | no disponible | imagen + texto | no disponible | Hugging Face (variantes de fase/ablación) |

La comparación con alternativas de terceros no está disponible en la información proporcionada; la referencia natural es el propio modelo base Qwen3.5-4B, del que este checkpoint solo difiere en los 200 módulos LoRA fusionados.

## Limitaciones y advertencias

- Es un artefacto de investigación: no se documentan evaluaciones de calidad, seguridad ni sesgos.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que remitirse a la licencia del modelo base Qwen3.5-4B antes de cualquier despliegue en producción.
- Idiomas soportados no declarados: el comportamiento multilingüe no está garantizado más allá de lo que herede del base.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado métricas de fidelidad.
- Diferencias numéricas: el autor advierte de que la fusión en bf16 puede producir salidas ligeramente distintas a las de base + adaptador en tiempo de ejecución.
- Contexto máximo no especificado en la información disponible; conviene consultar la configuración del modelo base.
- Sin variantes cuantizadas oficiales: cualquier despliegue en GGUF/AWQ/GPTQ requiere conversión propia y validación.
- Naturaleza de ablación: al eliminar la recompensa de creencia, su comportamiento puede diferir del objetivo completo del proyecto RLVB; no debe tomarse como la versión "final" del método.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/grpo-posterior-no-belief-score-phase5-lb8000-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Página del proyecto RLVB: https://declare-lab.github.io/RLVB/

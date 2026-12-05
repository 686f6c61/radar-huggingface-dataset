# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step325

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: se entrena al modelo para que responda de forma segura ante peticiones dañinas, manteniendo utilidad en prompts benignos, usando un juez externo (Qwen3.8-27B) que emite veredictos binarios. El checkpoint corresponde a 325 actualizaciones del optimizador dentro de un plan de 1031 actualizaciones, por lo que se trata de una instantánea de un proceso aún en curso y no de un modelo final.

El modelo conserva la arquitectura completa del base Qwen3.5-4B (torre de visión y cabeza MTP intactas, solo se entrenó el modelo de lenguaje), con 4.659.865.088 parámetros totales en bf16 y pesos safetensors. El contexto de entrenamiento fue de 40960 tokens y se usó la plantilla de chat Qwen con modo thinking activado, además de rollouts multi-turno con llamadas a herramientas simuladas. Es relevante para quienes investigan RLHF/RL para seguridad y para quienes quieran evaluar el efecto de GRPO con recompensas binarias sobre un modelo multimodal de tamaño medio.

La licencia es Apache 2.0, heredada del base, y el checkpoint se carga exactamente igual que el modelo original mediante la clase `Qwen3_5ForConditionalGeneration`. Al ser un snapshot intermedio con 0 descargas y 0 likes, debe tratarse como material de investigación más que como un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40960 tokens en entrenamiento; contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), libreria transformers |
| Tamano del repo | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B-Base (snapshot 1001bb4d826a) |
| Algoritmo de ajuste | GRPO con recompensas binarias, PPO clip 0.2, TIS activado |
| Framework de entrenamiento | Slime (rollouts SGLang colocados) + Megatron-LM, bf16 |
| Checkpoint | Iteracion Megatron 324 (325 actualizaciones del optimizador) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction). Durante el ajuste solo se entrenó el modelo de lenguaje: la torre de visión y la cabeza MTP conservan los pesos originales del base, y las proyecciones GDN se re-fusionaron en la exportación a Hugging Face. El entrenamiento se realizó en una NVIDIA B200 con Slime como orquestador de rollouts (SGLang colocado) y Megatron-LM como motor de entrenamiento en bf16.

El algoritmo es GRPO con normalización de grupo y recompensas binarias (0/1) emitidas por un juez Qwen3.8-27B ejecutado en dos RTX PRO 6000 vía SGLang con paralelismo de datos. Cada actualización usa 15 prompts con 8 rollouts cada uno (120 secuencias), learning rate constante de 1e-6 con AdamW (betas 0.9/0.95, weight decay 0.1, grad clip 1.0), pérdida KL de baja varianza con coeficiente 0.001 respecto al modelo congelado inicial, temperatura 1.0, top-p 1 y hasta 32768 tokens generados. Se activó el modo thinking de la plantilla Qwen y, para los prompts de AgentAlign, se hicieron rollouts multi-turno contra un simulador de herramientas con las salidas de herramienta enmascaradas en la pérdida. El plan completo cubre una época sobre 15456 prompts únicos (1031 actualizaciones) con checkpoints cada 65 actualizaciones; este es el de la actualización 325.

## Capacidades

- Generación de texto conversacional con plantilla de chat Qwen y modo thinking activable.
- Razonamiento multi-paso mediante el modo thinking del modelo base.
- Generación y análisis de código, incluyendo llamadas a funciones con el formato `qwen3_coder`.
- Tool calling / function calling en trayectorias multi-turno (entrenado explícitamente con prompts de AgentAlign y simulador de herramientas).
- Procesamiento de imagen y texto (image-text-to-text) gracias a la torre de visión heredada del base, aunque no fue entrenada en este ajuste.
- Comportamiento orientado a seguridad: rechazo o reformulación ante peticiones dañinas, según el juez binario.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en RL para seguridad: evaluar cómo evoluciona la tasa de respuestas seguras (recompensa media del juez) a lo largo de las actualizaciones y comparar checkpoints intermedios frente al base.
- Moderación y filtrado de contenido: usar el modelo como clasificador generativo de peticiones dañinas en pipelines de moderación, aprovechando su entrenamiento con prompts de jailbreak benignos y dañinos.
- Asistentes con tool calling en entornos controlados: el modelo fue entrenado con trayectorias multi-turno contra un simulador de herramientas, por lo que sirve para prototipar agentes que invocan funciones y razonan sobre sus resultados.
- Evaluación de robustez frente a jailbreaks: emplear los conjuntos wildjailbreak_benign y gapfill_harmful como referencia para medir la resistencia del modelo a prompts adversariales.
- Análisis de código con restricciones de seguridad: el dataset codesafetybench permite estudiar cómo el ajuste afecta a la generación de código potencialmente peligroso, útil en auditorías de asistentes de programación.
- Estudio de alineamiento con recompensas binarias: comparar el efecto de GRPO con juez externo frente a otros métodos (DPO, RLHF con recompensas continuas) sobre un modelo de 4B multimodal.
- Base para ajuste posterior: al cargarse como el modelo original, sirve como punto de partida para experimentos adicionales de RL o SFT con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica la evolución de la recompensa media del juez binario durante el entrenamiento:

| Ventana de actualizaciones | Recompensa media | Rollouts evaluados |
|---|---|---|
| 0-10 | 0,471 | 1200 |
| 55-65 | 0,623 | 1200 |
| 120-130 | 0,702 | 1200 |
| 185-195 | 0,792 | 1200 |
| 250-260 | 0,797 | 1200 |
| 315-325 | 0,794 | 1200 |

Desglose por dataset en la ventana 315-325: codesafetybench 0,67; difficult_advice 0,85; gapfill_benign 0,84; gapfill_harmful 0,96; magicoder 0,23; star1_gp3 0,88; star41k_new 0,91; star_benign_v2 0,54; values_as_knowledge 0,95; wildjailbreak_benign 0,72. Destaca la caída en magicoder (de 0,17 a 0,23, con un mínimo de 0,11 en la ventana 55-65) y la volatilidad de codesafetybench (0,94 en la ventana 250-260 frente a 0,67 en la 315-325), lo que sugiere inestabilidad en la recompensa de esos conjuntos.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB para los pesos más overhead de activaciones y caché KV; con contexto de 40960 tokens la caché KV crece de forma significativa.
- VRAM estimada en cuantización de 8 bits: en torno a 5 GB de pesos; en 4 bits, en torno a 2,5-3 GB (cuantizaciones no publicadas oficialmente, requieren conversión propia).
- GPU recomendadas: A100 40/80 GB, H100, B200 para entrenamiento y evaluaciones a contexto completo; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 16 GB o más en bf16 con contexto reducido; en 8 bits podría caber en 12 GB.
- Opciones de despliegue: transformers (soporte nativo de `Qwen3_5ForConditionalGeneration`), vLLM y SGLang para serving (usados en el propio entrenamiento), llama.cpp/Ollama solo si se generan cuantizaciones GGUF propias.
- Latencia y throughput: no disponibles; el autor no publica métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 (este) | 4,66 B | 40960 (entrenamiento) | Apache 2.0 | GRPO para seguridad, checkpoint intermedio |
| Qwen/Qwen3.5-4B-Base | 4,66 B | No disponible | Apache 2.0 | Modelo base sin alineamiento de seguridad específico |
| Qwen/Qwen3.5-4B (instruct) | 4,66 B | No disponible | Apache 2.0 | Variante instruct oficial con alineamiento estándar |

La comparación cuantitativa de rendimiento frente a estos modelos no está disponible: el autor no publica evaluaciones en benchmarks estándar ni comparaciones directas con el base o con la variante instruct. La diferencia principal frente al base es el ajuste GRPO con juez binario, y frente a la variante instruct, el proceso de alineamiento específico de seguridad con rollouts de tool use.

## Limitaciones y advertencias

- Es un checkpoint intermedio (325 de 1031 actualizaciones): el entrenamiento sigue en curso y el modelo puede presentar comportamientos inestables o no consolidados.
- La recompensa media se estanca en torno a 0,79 en las últimas ventanas, con retrocesos en codesafetybench (0,94 a 0,67) y star_benign_v2 (0,65 a 0,54), lo que indica posible sobreajuste o inestabilidad en esos dominios.
- El rendimiento en magicoder es bajo (0,23) y decreciente, lo que sugiere degradación de la capacidad de generación de código tras el ajuste de seguridad.
- El juez de recompensa es un modelo (Qwen3.8-27B) con veredictos binarios estrictos: los sesgos del juez se transfieren al modelo entrenado.
- La torre de visión y la cabeza MTP no fueron entrenadas; las capacidades multimodales son las del base y no están alineadas por este ajuste.
- Riesgo de alucinación y de falsos rechazos (over-refusal) no cuantificado en la información disponible.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero al ser un snapshot de investigación sin evaluaciones de seguridad externas, no se recomienda su despliegue en producción sin auditoría propia.
- Solo 0 descargas y 0 likes: sin validación comunitaria ni reportes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step325
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/thkim0305-SNU
- Paper de GRPO (DeepSeekMath): no disponible en la información proporcionada
- Repositorio de Slime: no disponible en la información proporcionada
- Repositorio de Megatron-LM: no disponible en la información proporcionada

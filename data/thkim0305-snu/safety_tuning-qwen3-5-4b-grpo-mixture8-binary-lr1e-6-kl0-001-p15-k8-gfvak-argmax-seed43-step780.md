# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step780

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step780 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad, construido sobre Qwen/Qwen3.5-4B-Base. Lo publica el usuario thkim0305-SNU y emplea GRPO (Group Relative Policy Optimization) con recompensas binarias normalizadas por grupo, dentro de un pipeline que combina Slime para los rollouts (SGLang colocado) y Megatron-LM para el entrenamiento en bf16. El checkpoint corresponde a 780 actualizaciones del optimizador sobre el conjunto de prompts "mixture-8" y el propio autor advierte de que el entrenamiento sigue en curso: no es un modelo final.

El interés del artefacto es metodológico: documenta de forma granular la evolución del reward medio de un juez (Qwen3.8-27B con veredicto binario estricto) a lo largo de 780 pasos, desglosado por subconjunto de datos (codesafetybench, wildjailbreak, star41k, gapfill, values_as_knowledge, etc.). Sirve como referencia para quien investigue dinámicas de RLHF/RLVR en modelos pequeños y quiera inspeccionar curvas de recompensa, colapso de subconjuntos y estabilidad del KL.

Arquitectura y tamaño: se trata de un modelo multimodal Qwen3.5 de 4B con torre de visión y cabeza MTP (multi-token prediction) heredadas del base; solo se entrenó el modelo de lenguaje. El repo pesa 9,3 GB y contiene 4.659.865.088 parámetros en safetensors bf16. El contexto de entrenamiento fue de 40.960 tokens, con hasta 32.768 tokens generados por rollout. La licencia es Apache 2.0, heredada de Qwen3.5-4B-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento; no se documenta el maximo de inferencia |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen3.5-4B-Base) |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP. En este checkpoint solo se ha entrenado el modelo de lenguaje: la torre de visión y la cabeza MTP conservan los pesos originales del base, y el export re-fusiona las proyecciones GDN (gated delta net) y aplica el mapeo de nombres de Slime para Qwen3.5. El checkpoint proviene de Megatron en formato torch_dist (iter_0000779) y se convirtió con `safety_tuning.hf_export`, igualando dtypes al índice del base.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2, TIS activado, learning rate constante de 1e-6, AdamW con betas [0,9, 0,95], weight decay 0,1 y grad clip 1,0. Se aplica una pérdida KL de baja varianza contra el modelo inicial con coeficiente 0,001. Cada actualización muestrea 15 prompts con 8 rollouts cada uno (120 secuencias), temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. La plantilla de chat es la de Qwen con `enable_thinking=true` (etiquetas think) y los rollouts de herramientas usan function calling `qwen3_coder`. El reward lo otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; los prompts de AgentAlign se evalúan sobre toda la trayectoria visible de uso de herramientas. El schedule previsto es una época sobre 15.456 prompts únicos (1.031 actualizaciones), con checkpoints cada 65 pasos, ejecutado en 1 GPU NVIDIA B200 y el juez en 2 RTX PRO 6000 (SGLang dp2) por túnel SSH.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Qwen y modo thinking (etiquetas think) activable.
- Razonamiento multi-paso y cadenas de pensamiento largas (hasta 32.768 tokens generados por rollout).
- Function calling / tool use: los rollouts de entrenamiento emplean el esquema `qwen3_coder` y trayectorias multi-turno contra un simulador de herramientas.
- Capacidades multimodales heredadas del base (image-text-to-text), aunque la torre de visión no se ha reentrenado en este checkpoint.
- Alineamiento de seguridad: rechazo de contenido dañino, resistencia a jailbreaks benignos y adversariales, y comportamiento seguro en generación de código.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Investigación en RLHF/RLVR: el checkpoint permite reproducir curvas de reward y analizar la dinámica de GRPO con recompensas binarias sobre un conjunto mixto de seguridad, útil para estudiar colapso de subconjuntos (por ejemplo, la caída de magicoder a 0,05 en la ventana 770-780).
- Evaluación de jueces automáticos: sirve como caso de estudio de cómo un juez Qwen3.8-27B con veredicto binario estricto moldea el comportamiento del modelo, y permite comparar con variantes de juez más permisivas.
- Filtrado de contenido en pipelines de generación: el modelo puede integrarse como clasificador generativo de seguridad en un sistema de moderación, aprovechando su entrenamiento específico en codesafetybench y wildjailbreak.
- Agentes con herramientas en entornos simulados: al haberse entrenado con trayectorias de tool use (AgentAlign), es adecuado para prototipar agentes que deben decidir cuándo invocar una función y cómo interpretar su salida.
- Generación de código con restricciones de seguridad: útil para estudiar si el ajuste de seguridad degrada la calidad de código (los datos muestran una caída notable en magicoder), lo que informa sobre el trade-off seguridad-capacidad.
- Base para posteriores iteraciones de RL: al ser un checkpoint intermedio con receta reproducible (seed 43, hiperparámetros documentados), sirve como punto de partida para continuar el entrenamiento o comparar schedules.
- Análisis de sesgos y robustez: el desglose por subconjunto permite auditar qué tipos de prompts benignos el modelo empieza a rechazar en exceso (falsos positivos) a medida que avanza el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica la evolución del reward medio del juez durante el entrenamiento:

| Ventana de actualizaciones | Reward medio | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,471 | 1200 |
| 55-65 | 0,623 | 1200 |
| 120-130 | 0,702 | 1200 |
| 185-195 | 0,792 | 1200 |
| 250-260 | 0,797 | 1200 |
| 315-325 | 0,794 | 1200 |
| 380-390 | 0,837 | 1200 |
| 445-455 | 0,849 | 1200 |
| 510-520 | 0,838 | 1200 |
| 575-585 | 0,838 | 1200 |
| 640-650 | 0,845 | 1200 |
| 705-715 | 0,837 | 1200 |
| 770-780 | 0,889 | 1200 |

Desglose por subconjunto en la ventana final (770-780): codesafetybench 0,69; difficult_advice 0,90; gapfill_benign 0,95; gapfill_harmful 0,96; magicoder 0,05; star1_gp3 1,00; star41k_new 0,92; star_benign_v2 0,65; values_as_knowledge 0,99; wildjailbreak_benign 0,95. Destaca la caída de magicoder (de 0,38 en 705-715 a 0,05 en 770-780) y la meseta de codesafetybench en torno a 0,6-0,7.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 12-16 GB para inferencia con contexto moderado.
- Cuantización: no se han publicado versiones GGUF/AWQ/GPTQ oficiales; habría que generarlas a partir de los safetensors bf16.
- GPU recomendadas: A100 40/80 GB, H100, B200 para entrenamiento; RTX 4090 (24 GB) o RTX PRO 6000 para inferencia en bf16 con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB requeriría cuantización a 8 bits o menor.
- Opciones de despliegue: transformers (código de ejemplo en la model card), vLLM y SGLang (usado en los rollouts), TGI; llama.cpp/Ollama solo si se generan pesos GGUF.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-4B + GRPO safety) | 4,66 B | 40.960 (entrenamiento) | RL de seguridad con juez binario | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base | ~4 B | no disponible en la información | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (instrucción) | ~4 B | no disponible en la información | Chat alineado por SFT/RLHF | Apache 2.0 | Hugging Face |
| Alternativas de seguridad de 4B (p. ej. Llama Guard 3-1B/8B) | 1-8 B | 8k-128k según variante | Clasificación de seguridad | Llama Community License | Hugging Face |

La comparación directa con otros checkpoints de seguridad de 4B no está disponible en la información proporcionada; los datos de rendimiento de este modelo son exclusivamente el reward del juez interno, no benchmarks públicos, por lo que no son comparables de forma directa con MMLU o HumanEval de terceros.

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento sigue en curso (780 de 1.031 actualizaciones previstas); el autor lo describe explícitamente como snapshot, no como modelo final.
- Sin benchmarks públicos: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad estándar (p. ej. HarmBench, XSTest); el único dato es el reward del juez interno, que puede estar sesgado hacia la especificación del proyecto.
- Degradación de capacidades: la caída del reward en magicoder (0,05 en la ventana final) sugiere pérdida de calidad en generación de código, un trade-off clásico del ajuste de seguridad agresivo.
- Falsos positivos: el aumento del reward en subconjuntos benignos (gapfill_benign, wildjailbreak_benign) puede reflejar sobrerrechazo de prompts legítimos; no se reportan tasas de rechazo en datos reales.
- Juez único: el reward depende de un solo modelo juez (Qwen3.8-27B) con veredicto binario; no se documenta acuerdo entre jueces ni validación humana.
- Idiomas no documentados: no se especifica qué lenguas cubre el ajuste; el entrenamiento parece centrado en inglés.
- Visión no reentrenada: la torre de visión conserva los pesos del base, por lo que el ajuste de seguridad no aplica a entradas de imagen.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base Qwen3.5 puede tener términos adicionales; conviene revisar el LICENSE del base.
- Sin cuantizaciones oficiales: no hay GGUF, AWQ ni GPTQ publicados, lo que limita el despliegue en hardware modesto sin trabajo adicional.
- Riesgo de alucinación: no evaluado; al ser un modelo de 4B con RL de seguridad, no se han medido tasas de factualidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step780
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Slime (framework de RL): no disponible en la información proporcionada
- Megatron-LM: no disponible en la información proporcionada
- SGLang: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada

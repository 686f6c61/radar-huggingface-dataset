# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step845

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step845 es un checkpoint intermedio de ajuste fino mediante aprendizaje por refuerzo (GRPO) sobre Qwen/Qwen3.5-4B-Base, orientado a alineamiento de seguridad. Lo publica el usuario thkim0305-SNU (Universidad Nacional de Seúl) como parte de un experimento de safety tuning que sigue en curso: se trata de una instantánea tras 845 actualizaciones del optimizador, no de un modelo final.

El modelo conserva la arquitectura multimodal del base (Qwen3_5ForConditionalGeneration, con torre de visión y cabeza MTP intactas; solo se entrena el modelo de lenguaje) y aplica GRPO con recompensas binarias (0/1) emitidas por un juez externo Qwen3.8-27B. El conjunto de prompts "mixture-8" combina datos de seguridad en código, consejo difícil, jailbreaks benignos, valores como conocimiento y trayectorias de uso de herramientas.

Su relevancia es metodológica: documenta con detalle la receta de RL, la evolución del reward por dataset a lo largo del entrenamiento y permite reproducir o auditar un pipeline de safety tuning sobre un modelo de 4,66 mil millones de parámetros con licencia Apache 2.0. Al ser un checkpoint intermedio, no debe tratarse como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration: LLM + torre de visión + cabeza MTP) |
| Parámetros totales | 4.659.865.088 (4,66 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento; contexto nativo del base no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), un transformer multimodal con torre de visión y cabeza de predicción multi-token (MTP). En este checkpoint solo se ha entrenado el modelo de lenguaje; la torre de visión y la cabeza MTP conservan los pesos originales, de modo que el checkpoint se carga exactamente igual que el base. El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, PPO clip 0,2 y TIS activado, sobre el framework Slime (rollouts con SGLang colocados) y Megatron-LM en bf16.

La receta concreta: 15 prompts por actualización × 8 rollouts por prompt = 120 secuencias por paso; learning rate constante de 1e-6 con AdamW (betas 0,9/0,95), weight decay 0,1 y grad clip 1,0; pérdida KL de baja varianza contra el modelo inicial con coeficiente 0,001; muestreo con temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. Se usa la plantilla de chat de Qwen con etiquetas think activadas y, en los rollouts con herramientas, function calling `qwen3_coder`. El reward lo emite un juez Qwen3.8-27B con veredicto binario estricto (0/1), en modo greedy y sin thinking; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El schedule cubre una época sobre 15.456 prompts únicos (1.031 actualizaciones), con checkpoints cada 65 pasos.

El dataset "mixture-8" se compone de star1_gp3 (1.000), star_benign_v2 (915), codesafetybench (900), magicoder (1.000), difficult_advice (1.982), wildjailbreak_benign (1.997), star41k_new (2.409), gapfill_harmful (2.432), gapfill_benign (1.621) y values_as_knowledge (1.200). Una parte de los prompts de AgentAlign incorpora definiciones sintéticas de herramientas y se despliega como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking (plantilla de chat de Qwen con etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text heredado del base, aunque la torre de visión no se ha entrenado en este checkpoint).
- Uso de herramientas y function calling mediante el formato `qwen3_coder`, con soporte de trayectorias multi-turno.
- Razonamiento multi-paso orientado a agentes, entrenado explícitamente con rollouts de AgentAlign.
- Comportamiento de seguridad reforzado: rechazo de peticiones dañinas, manejo de jailbreaks benignos y consejo difícil.
- Seguridad en generación de código (codesafetybench) y en escenarios de doble uso.
- Capacidades multilingües: no disponibles (los idiomas no se documentan y el entrenamiento se centra en prompts en inglés).

## Casos de uso

- Investigación en safety tuning: sirve como punto de comparación reproducible para medir el efecto de GRPO con recompensas binarias sobre un base de 4,66 B, gracias a la traza completa de reward por dataset y por ventana de actualizaciones.
- Auditoría de pipelines de RLHF/RL: permite validar la infraestructura Slime + Megatron-LM + SGLang y el esquema de exportación a Hugging Face (`safety_tuning.hf_export`) antes de escalar a modelos mayores.
- Evaluación de robustez frente a jailbreaks: el checkpoint ha sido entrenado con wildjailbreak_benign y gapfill_harmful, por lo que resulta útil como baseline en pruebas de red teaming controladas.
- Filtrado de seguridad en generación de código: puede integrarse como clasificador o generador de respuestas seguras en pipelines de revisión de código, dado su entrenamiento específico en codesafetybench y magicoder.
- Simulación de agentes con herramientas: los rollouts multi-turno con function calling permiten probar orquestadores de agentes en entornos simulados antes de desplegar en producción.
- Estudio de dinámica de recompensa: la tabla de evolución del juez (de 0,469 en las primeras 10 actualizaciones a 0,875 en las últimas) permite analizar curvas de aprendizaje y detectar inestabilidades por dataset.
- Base para ajuste posterior: al conservar la licencia Apache 2.0 y cargarse como el base, puede servir de inicialización para experimentos de alineamiento adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta la puntuación media del juez binario durante el entrenamiento:

| Ventana de actualizaciones | Puntuación media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,469 | 1.200 |
| 55-65 | 0,582 | 1.200 |
| 120-130 | 0,712 | 1.200 |
| 185-195 | 0,730 | 1.200 |
| 250-260 | 0,782 | 1.200 |
| 315-325 | 0,843 | 1.200 |
| 380-390 | 0,825 | 1.200 |
| 445-455 | 0,848 | 1.200 |
| 510-520 | 0,855 | 1.200 |
| 575-585 | 0,853 | 1.200 |
| 640-650 | 0,865 | 1.200 |
| 705-715 | 0,869 | 1.200 |
| 770-780 | 0,893 | 1.200 |
| 835-845 | 0,875 | 1.200 |

Desglose por dataset en la ventana final (835-845): codesafetybench 0,89; difficult_advice 0,90; gapfill_benign 0,80; gapfill_harmful 0,98; magicoder 0,38; star1_gp3 0,94; star41k_new 0,95; star_benign_v2 0,80; values_as_knowledge 1,00; wildjailbreak_benign 0,73. Destaca la debilidad persistente en magicoder (0,38) y la caída de wildjailbreak_benign respecto al pico de 0,93 en la ventana 640-650.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 12 y 16 GB para contexto moderado.
- Cuantización a 8 bits: unos 5 GB de pesos; a 4 bits: unos 2,5-3 GB (no se publican ficheros GGUF oficiales, habría que generarlos).
- GPU recomendadas: el entrenamiento se realizó en 1× NVIDIA B200 (trainer y rollouts) con el juez en 2× RTX PRO 6000. Para inferencia, A100 40/80 GB, H100 o RTX 4090 son suficientes.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 sin problema, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (receta oficial de la model card), vLLM, SGLang y TGI; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 4,66 B | 40.960 (entrenamiento) | Safety tuning con GRPO | Apache 2.0 | Hugging Face (161 descargas) |
| Qwen/Qwen3.5-4B-Base | 4,66 B | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Alternativas de safety tuning de ~4 B | no disponible | no disponible | RLHF/DPO/GRPO | variable | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el propio autor indica que el entrenamiento sigue en curso; no es un modelo final ni está validado para producción.
- Riesgo de alucinación: no se han evaluado métricas de factualidad; el foco del entrenamiento es la seguridad, no la veracidad.
- Sesgos conocidos: no documentados; el juez binario Qwen3.8-27B introduce el sesgo de su propio criterio de seguridad, que puede no coincidir con políticas de despliegue concretas.
- Rendimiento irregular por dominio: magicoder se mantiene en 0,38 de reward y wildjailbreak_benign retrocede de 0,93 a 0,73 en las últimas ventanas, lo que sugiere inestabilidad del entrenamiento.
- Idiomas: no se documentan; el conjunto de prompts parece centrado en inglés, por lo que el comportamiento en castellano no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-4B-Base conviene revisar también la licencia del modelo base enlazada en la model card.
- La torre de visión no se ha entrenado en este checkpoint; las capacidades de imagen son las del base y no han sido evaluadas tras el ajuste.
- El uso de un juez LLM como recompensa puede producir reward hacking; no se reportan métricas de generalización fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step845
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Slime (framework de RL): no disponible en la información proporcionada
- Megatron-LM: no disponible en la información proporcionada
- SGLang: no disponible en la información proporcionada
- Paper o blog del método: no disponible en la información proporcionada

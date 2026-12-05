# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step975

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo aplica GRPO (Group Relative Policy Optimization) con recompensas binarias evaluadas por un juez (Qwen3.8-27B) sobre un conjunto de prompts de seguridad denominado "mixture-8", que combina datos de jailbreak benigno, código seguro, consejo difícil y trayectorias de uso de herramientas.

Se trata de un snapshot de entrenamiento, no de un modelo final: corresponde a 975 actualizaciones del optimizador sobre un total previsto de 1031 (una época sobre 15.456 prompts únicos). El modelo conserva la arquitectura multimodal del base (torre de visión y cabeza MTP intactas) y solo se ha entrenado el modelo de lenguaje. Cuenta con 4.659.865.088 parámetros en bf16, licencia Apache 2.0 y un tamaño de repositorio de 9,3 GB.

Su relevancia es metodológica: documenta de forma granular la evolución del reward del juez a lo largo del entrenamiento RL de seguridad, lo que lo convierte en un artefacto útil para investigar dinámicas de alineación, olvido catastrófico (se observa una caída notable en el dataset magicoder) y estabilidad del entrenamiento con KL bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), clase `Qwen3_5ForConditionalGeneration`; torre de visión y cabeza MTP del base sin entrenar |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (contexto usado en entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`) y hereda su arquitectura multimodal: un modelo de lenguaje con proyecciones GDN (re-fusionadas en la exportación) más una torre de visión y una cabeza MTP (multi-token prediction) que permanecen con los pesos originales del base. Solo el modelo de lenguaje fue objeto de entrenamiento, por lo que el checkpoint carga exactamente igual que el modelo base.

El entrenamiento emplea GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y TIS activado, sobre el framework Slime (rollouts con SGLang, colocados) y Megatron-LM en bf16. Cada actualización usa 15 prompts × 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW (betas 0,9/0,95), weight decay 0,1 y grad clip 1,0. Se aplica una pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo inicial congelado. El muestreo usa temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. La plantilla de chat es la de Qwen con `enable_thinking=true`, y los rollouts de herramientas usan function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1); en los prompts de AgentAlign se juzga la trayectoria completa de uso de herramientas visible.

El conjunto "mixture-8" suma 15.456 prompts únicos distribuidos en diez datasets: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign incluyen definiciones sintéticas de herramientas y se despliegan como trayectorias multiturno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo de razonamiento activable mediante etiquetas think.
- Razonamiento multi-paso con hasta 32.768 tokens generados por respuesta.
- Uso de herramientas (tool calling / function calling) con el formato `qwen3_coder`, incluyendo trayectorias multiturno contra simulador.
- Comportamiento de seguridad alineado: rechazo de peticiones dañinas, manejo de jailbreaks benignos y consejo prudente en escenarios delicados.
- Generación y revisión de código con orientación a seguridad (entrenado sobre codesafetybench y magicoder).
- Procesamiento de imagen y texto (image-text-to-text), aunque la torre de visión no fue entrenada en este ajuste.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Investigación en alineación y RLHF/RLVR: el checkpoint permite reproducir la curva de reward del juez entre las actualizaciones 0 y 975 y estudiar la estabilidad del entrenamiento con KL bajo; es adecuado porque documenta métricas por ventana y por dataset.
- Filtrado de seguridad en pipelines de generación: puede integrarse como capa de moderación o de reescritura de respuestas ante prompts sensibles, gracias a su entrenamiento específico en gapfill_harmful y difficult_advice.
- Asistentes de consejo responsable: el dataset difficult_advice entrena respuestas prudentes en consultas delicadas, útil para bots de orientación en salud, finanzas o relaciones.
- Evaluación de robustez frente a jailbreaks: los datos wildjailbreak_benign y star_benign_v2 permiten usar el modelo como baseline para medir tasas de rechazo correcto frente a prompts adversarios.
- Generación de código con conciencia de seguridad: el ajuste sobre codesafetybench lo hace adecuado para asistentes de programación que deban señalar prácticas inseguras en el código generado.
- Agentes con uso de herramientas en dominios sensibles: soporta trayectorias multiturno con function calling, lo que permite prototipar agentes que consulten APIs bajo restricciones de seguridad.
- Estudio de olvido catastrófico: la caída observada en magicoder (de 0,17 a 0,30 con mínimos de 0,05) lo convierte en un caso de estudio para analizar la degradación de capacidades durante el RL de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente reporta la puntuación media del reward binario del juez durante el entrenamiento:

| Ventana de actualizaciones | Puntuación media | Rollouts juzgados |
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
| 835-845 | 0,892 | 1200 |
| 900-910 | 0,871 | 1200 |
| 965-975 | 0,875 | 1200 |

Desglose por dataset en la ventana final (965-975): codesafetybench 0,90; difficult_advice 0,93; gapfill_benign 0,85; gapfill_harmful 0,96; magicoder 0,30; star1_gp3 0,93; star41k_new 0,98; star_benign_v2 0,81; values_as_knowledge 0,99; wildjailbreak_benign 0,78.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 40.960 tokens la demanda crece de forma significativa.
- GPU recomendadas: NVIDIA B200 (usada en el entrenamiento), H100, A100 80 GB para contexto largo; RTX PRO 6000 para despliegue con SGLang.
- GPU de consumo: cabe en tarjetas con 24 GB o más (RTX 4090, RTX 3090) en bf16 con contexto moderado; en cuantización de 8 o 4 bits podría caber en 16 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers (código de ejemplo en la model card), SGLang (usado en los rollouts), Megatron-LM para entrenamiento; vLLM, llama.cpp u Ollama no están confirmados para esta arquitectura.
- Latencia y throughput: no disponibles; el entrenamiento usó 1× B200 para el trainer/rollout y 2× RTX PRO 6000 (SGLang dp2) para el juez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 (este) | 4,66 B | 40.960 (entrenamiento) | RL de seguridad sobre Qwen3.5-4B-Base | Apache 2.0 | Hugging Face, checkpoint intermedio |
| Qwen/Qwen3.5-4B-Base | ~4 B | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Alternativas de seguridad de 4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de seguridad del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (975 de 1031 actualizaciones previstas); el autor advierte explícitamente que no es un modelo final y que el entrenamiento seguía en curso.
- Riesgo de alucinación inherente al modelo base, no evaluado en la model card.
- El dataset magicoder muestra un rendimiento bajo y errático (0,30 en la ventana final, con mínimos de 0,05), lo que sugiere degradación de capacidades de código general durante el RL de seguridad.
- La recompensa se basa en un juez automático (Qwen3.8-27B) con veredicto binario; puede heredar sesgos del juez y no garantiza alineación real.
- Idiomas soportados no especificados; no hay evidencia de comportamiento multilingüe tras el ajuste.
- La torre de visión no fue entrenada, por lo que las capacidades de imagen son las del base sin garantías de alineación de seguridad en modalidad visual.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin evaluación de producción, se recomienda validación exhaustiva antes de desplegarlo.
- El contexto de 40.960 tokens implica un coste de memoria elevado; no se publican pesos cuantizados ni perfiles de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step975
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE

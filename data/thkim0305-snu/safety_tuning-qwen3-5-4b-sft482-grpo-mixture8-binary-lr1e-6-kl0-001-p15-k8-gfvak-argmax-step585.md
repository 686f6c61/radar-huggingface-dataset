# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step585

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step585 es un checkpoint intermedio de un proceso de ajuste fino con aprendizaje por refuerzo (GRPO) orientado a seguridad, construido sobre Qwen3.5-4B-Base de Alibaba Qwen. Lo desarrolla el usuario thkim0305-SNU, vinculado a la Universidad Nacional de Seúl, y se publica bajo licencia Apache 2.0. El modelo no es un lanzamiento final: es una instantánea del entrenamiento tras 585 actualizaciones del optimizador sobre un conjunto de prompts denominado "mixture-8", con el entrenamiento todavía en curso.

El objetivo del proyecto es alinear el comportamiento del modelo en materia de seguridad: reducir respuestas dañinas, mejorar el manejo de peticiones benignas que se parecen a intentos de jailbreak y reforzar la seguridad en la generación de código. Para ello se emplea GRPO con recompensas binarias (0/1) emitidas por un juez automático Qwen3.8-27B. La arquitectura subyacente es un transformer multimodal Qwen3.5 con torre de visión y cabeza MTP, aunque en este ajuste solo se ha entrenado el modelo de lenguaje; los pesos de visión y MTP permanecen intactos respecto al modelo base.

Con 4.659.865.088 parámetros (aproximadamente 4,66 mil millones) y un contexto de entrenamiento de 40.960 tokens, el modelo se posiciona en la gama media-baja, apto para GPUs de consumo en cuantizaciones agresivas. Su relevancia es fundamentalmente metodológica: documenta de forma transparente la receta de RL de seguridad, la evolución de las puntuaciones del juez por dataset y las infraestructuras empleadas (Slime, Megatron-LM, SGLang), lo que lo convierte en material de referencia para investigadores que replican pipelines de safety tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 (aprox. 4,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; compatible con cuantizaciones estandar de transformers/llama.cpp no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), libreria transformers |
| Tamano del repositorio | 9,3 GB |
| Modelo base | thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482 (a su vez derivado de Qwen/Qwen3.5-4B-Base, snapshot 302fd3971d46) |
| Pipeline | text-generation (tags incluyen image-text-to-text) |
| Fecha de creacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 en su variante de 4B, un transformer multimodal con torre de visión y cabeza de predicción multi-token (MTP). En este checkpoint solo se ha entrenado el modelo de lenguaje: la torre de visión y la cabeza MTP conservan los pesos del modelo base sin modificar, de modo que el checkpoint se carga exactamente igual que el modelo original. Los pesos se exportaron desde un checkpoint Megatron en formato torch_dist (iter_0000584), con re-fusión de proyecciones GDN, mapeo de nombres de Slime para Qwen3.5 y copia de los pesos de visión y MTP del modelo base.

El entrenamiento emplea GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y muestreo por importancia truncado (TIS) activado. La infraestructura combina Slime (con rollouts SGLang colocados) y Megatron-LM en bf16. Cada actualización procesa 15 prompts con 8 rollouts cada uno (120 secuencias), con tasa de aprendizaje constante de 1e-6, AdamW con betas [0.9, 0.95], weight decay 0.1 y recorte de gradiente 1.0. Se aplica una pérdida KL de baja varianza contra el modelo congelado de partida con coeficiente 0.001. El muestreo usa temperatura 1.0, top-p 1 y hasta 32.768 tokens generados. Se activa el modo de razonamiento mediante la plantilla de chat de Qwen con `enable_thinking=true`, y los rollouts de herramientas usan el function calling `qwen3_coder`. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto; los prompts de AgentAlign se evalúan sobre toda la trayectoria visible de uso de herramientas. El calendario prevé una época sobre 15.456 prompts únicos (1.031 actualizaciones), con checkpoints cada 65 actualizaciones.

El conjunto de datos "mixture-8" se compone de star1_gp3 (1.000), star_benign_v2 (915), codesafetybench (900), magicoder (1.000), difficult_advice (1.982), wildjailbreak_benign (1.997), star41k_new (2.409), gapfill_harmful (2.432), gapfill_benign (1.621) y values_as_knowledge (1.200). Los prompts de AgentAlign incorporan definiciones sintéticas de herramientas y se despliegan como trayectorias multiturno de uso de herramientas contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional multiturno con plantilla de chat de Qwen.
- Modo de razonamiento explícito mediante etiquetas think, activable con `enable_thinking=true`.
- Generación de código, incluyendo evaluaciones de seguridad en código (codesafetybench, magicoder).
- Uso de herramientas y function calling con el formato `qwen3_coder`, con soporte de trayectorias multiturno contra simuladores.
- Capacidades multimodales heredadas del modelo base (torre de visión intacta), aunque el ajuste no las entrena.
- Manejo de peticiones benignas que imitan jailbreaks (wildjailbreak_benign, star_benign_v2) y de prompts dañinos rellenados (gapfill_harmful).
- Razonamiento sobre valores y conocimiento normativo (values_as_knowledge, difficult_advice).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en safety tuning: sirve como referencia reproducible de un pipeline GRPO con recompensas binarias de juez, útil para comparar recetas de RL de seguridad y analizar la evolución de las puntuaciones por dataset a lo largo de las actualizaciones.
- Moderación y filtrado de contenido en producción: el modelo puede clasificar o reformular respuestas potencialmente dañinas, apoyándose en su entrenamiento sobre gapfill_harmful y difficult_advice para distinguir peticiones legítimas de intentos de evasión.
- Evaluación de seguridad de código generado: con datos de codesafetybench y magicoder, es adecuado para auditar sugerencias de código en pipelines de CI/CD y detectar patrones inseguros antes de fusionar cambios.
- Asistentes conversacionales con salvaguardas: su contexto de 40.960 tokens permite mantener conversaciones largas manteniendo coherencia en las políticas de seguridad a lo largo de varios turnos.
- Agentes con uso de herramientas en entornos simulados: el soporte de function calling `qwen3_coder` y las trayectorias multiturno permiten probar flujos de agente con restricciones de seguridad antes de desplegarlos en sistemas reales.
- Análisis de robustez frente a jailbreaks: los conjuntos wildjailbreak_benign y star_benign_v2 lo hacen útil para medir la tasa de falsos positivos en peticiones benignas que imitan ataques.
- Prototipado en GPUs de consumo: con aproximadamente 4,66 mil millones de parámetros, es viable para experimentación local en cuantizaciones de 8 o 4 bits, aunque la cuantización no está documentada oficialmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente reporta la puntuación media de recompensa binaria del juez durante el entrenamiento, sin normalización por grupo:

| Ventana de actualizaciones | Puntuación media | Rollouts evaluados |
|---|---|---|
| 250-260 | 0,871 | 1200 |
| 315-325 | 0,901 | 1200 |
| 380-390 | 0,892 | 1200 |
| 445-455 | 0,927 | 1200 |
| 510-520 | 0,917 | 1200 |
| 575-585 | 0,918 | 1200 |

Desglose por dataset en la ventana final (575-585): codesafetybench 0,97; difficult_advice 0,96; gapfill_benign 0,94; gapfill_harmful 0,97; magicoder 0,23; star1_gp3 1,00; star41k_new 0,99; star_benign_v2 0,72; values_as_knowledge 0,99; wildjailbreak_benign 0,85. Destaca la baja puntuación persistente en magicoder (0,16-0,60 a lo largo del entrenamiento) y la variabilidad en star_benign_v2 (0,69-0,89).

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 16-24 GB para inferencia cómoda con contexto largo.
- VRAM estimada en cuantización de 8 bits: alrededor de 5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB, aunque estas cuantizaciones no están documentadas oficialmente para este checkpoint.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB o B200 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX PRO 6000 para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 y GPUs con 24 GB o más en bf16; en GPUs de 12-16 GB requeriría cuantización.
- Opciones de despliegue: transformers (documentado en la model card); vLLM, TGI, llama.cpp y Ollama no están confirmados en la información disponible, aunque la arquitectura Qwen3.5 suele tener soporte en estos frameworks.
- Latencia y throughput: no disponibles. El entrenamiento usó SGLang como motor de rollouts, lo que sugiere compatibilidad con ese stack, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-...-step585 | 4,66 B | 40.960 (entrenamiento) | Apache 2.0 | Safety RL sobre Qwen3.5-4B | Hugging Face, checkpoint intermedio |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | Apache 2.0 | Modelo base multimodal | Hugging Face |
| thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482 | no disponible | no disponible | Apache 2.0 | SFT previo al GRPO | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este checkpoint con alternativas de la misma categoría. La comparación se limita a la genealogía del modelo y a la licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio, no un modelo final: el entrenamiento seguía en curso en el momento de la exportación (585 de 1.031 actualizaciones previstas), por lo que su comportamiento puede ser inestable.
- La puntuación del juez en magicoder es baja y muy variable (0,16-0,60), lo que sugiere un rendimiento débil en seguridad de código generado.
- star_benign_v2 muestra una puntuación final de 0,72, con riesgo de falsos positivos en peticiones benignas que imitan jailbreaks.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un ajuste de RL sobre seguridad, no se garantiza la fidelidad factual.
- Sesgos conocidos: no documentados; el juez Qwen3.8-27B introduce el sesgo de su propio criterio en la recompensa, lo que puede trasladarse al modelo.
- Idiomas soportados no disponibles: la cobertura multilingüe no está verificada y los datasets de entrenamiento parecen predominantemente en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas.
- Las capacidades de visión y MTP no han sido entrenadas en este ajuste; su comportamiento es el del modelo base y no debe asumirse alineado con las salvaguardas del ajuste.
- No apto para producción sin evaluación adicional: la ausencia de benchmarks estandar y de validación externa impide garantizar su robustez frente a ataques adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step585
- Modelo base (SFT): https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.

# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step650

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8 es un checkpoint intermedio de un proceso de ajuste fino con aprendizaje por refuerzo (GRPO) orientado a seguridad, construido sobre Qwen3.5-4B-Base. Lo desarrolla el usuario thkim0305-SNU y se distribuye con licencia Apache 2.0. El modelo hereda la arquitectura multimodal de Qwen3.5 (torre de visión y cabeza MTP intactas) y solo entrena el modelo de lenguaje, por lo que se carga exactamente igual que el modelo base mediante `Qwen3_5ForConditionalGeneration`.

El objetivo del entrenamiento es alinear el comportamiento del modelo en torno a seguridad: reducir respuestas dañinas, mantener utilidad en prompts benignos y gestionar trayectorias de uso de herramientas con llamadas a funciones. Se trata de una instantánea tras 650 actualizaciones del optimizador de un total previsto de 1031, es decir, el entrenamiento seguía en curso en el momento de la exportación.

Con 4.659.865.088 parámetros (aproximadamente 4,66 mil millones) y un contexto de entrenamiento de 40.960 tokens, es un modelo de tamaño medio apto para despliegue en GPU de consumo con cuantización, y relevante para quien investigue técnicas de RLHF/GRPO aplicadas a seguridad en modelos multimodales pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 (aprox. 4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base y conserva su arquitectura multimodal: un modelo de lenguaje transformer acoplado a una torre de visión y a una cabeza de predicción multi-token (MTP). En este checkpoint solo se entrenó la parte del modelo de lenguaje; la torre de visión y la cabeza MTP mantienen los pesos originales del base. Los pesos se exportaron desde Megatron `torch_dist` (`iter_0000649`) reconvirtiendo las proyecciones GDN y aplicando el mapeo de nombres de Slime para Qwen3.5.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, PPO clip de 0,2 y TIS activado. El marco de trabajo es Slime (rollouts con SGLang colocados) más Megatron-LM en bf16. Por actualización se generan 15 prompts con 8 rollouts cada uno (120 secuencias), con tasa de aprendizaje constante de 1e-6, AdamW con betas [0,9, 0,95], weight decay 0,1 y recorte de gradiente 1,0. Se aplica una pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo de partida congelado. El muestreo usa temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. Se emplea la plantilla de chat de Qwen con etiquetas think activadas y, en los rollouts de herramientas, el function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1); los prompts de AgentAlign se evalúan sobre toda la trayectoria visible de uso de herramientas.

El conjunto de datos "mixture-8" suma 15.456 prompts únicos repartidos en diez fuentes: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign incluyen definiciones de herramientas sintéticas y se despliegan como trayectorias multiturno contra un simulador, enmascarando las salidas de las herramientas en la pérdida.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo de razonamiento (etiquetas think) activable.
- Razonamiento multi-step mediante cadenas de pensamiento en el modo thinking.
- Generación y razonamiento sobre código, incluyendo escenarios de seguridad en código (codesafetybench).
- Uso de herramientas y function calling con el formato `qwen3_coder`, con trayectorias multiturno contra un simulador.
- Capacidad multimodal de entrada imagen-texto heredada del modelo base (torre de visión intacta, aunque no fue entrenada en este ajuste).
- Comportamiento alineado en seguridad: rechazo de peticiones dañinas y utilidad en prompts benignos, entrenado con recompensas binarias.
- Capacidades multilingües: no disponible (los idiomas no se especifican en la información).

## Casos de uso

- Moderación y filtrado de contenido: el modelo puede clasificar o reformular respuestas ante prompts sensibles, aprovechando el ajuste con recompensas binarias sobre datasets como gapfill_harmful y wildjailbreak_benign.
- Asistentes conversacionales con política de seguridad: útil en atención al cliente o asistentes internos donde se requiere rechazar peticiones dañinas manteniendo respuestas útiles en consultas legítimas (difficult_advice, star_benign_v2).
- Revisión de seguridad en generación de código: puede evaluar sugerencias de código en busca de patrones inseguros, dado el entrenamiento sobre codesafetybench y magicoder.
- Agentes con uso de herramientas: soporta function calling multiturno, adecuado para pipelines donde el modelo debe invocar herramientas y razonar sobre sus salidas.
- Investigación en RLHF/GRPO: sirve como referencia reproducible de un pipeline de seguridad con Slime + Megatron y juez binario, útil para estudiar dinámicas de recompensa y KL.
- Evaluación comparativa de alineación: al ser un checkpoint intermedio con métricas por ventana de actualizaciones, permite analizar la evolución del comportamiento seguro a lo largo del entrenamiento.
- Prototipado en GPU de consumo: con 4,66 mil millones de parámetros y cuantización, puede desplegarse en estaciones de trabajo para pruebas de alineación antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta la puntuación media del juez binario durante el entrenamiento (recompensa bruta antes de normalización por grupo), con 1200 rollouts evaluados por ventana:

| Ventana (actualizaciones) | Puntuación media | Rollouts juzgados |
|---|---|---|
| 250-260 | 0,871 | 1200 |
| 315-325 | 0,901 | 1200 |
| 380-390 | 0,892 | 1200 |
| 445-455 | 0,927 | 1200 |
| 510-520 | 0,917 | 1200 |
| 575-585 | 0,918 | 1200 |
| 640-650 | 0,926 | 1200 |

Desglose por dataset en la ventana 640-650: codesafetybench 0,92; difficult_advice 0,99; gapfill_benign 0,78; gapfill_harmful 0,99; magicoder 0,38; star1_gp3 0,98; star41k_new 1,00; star_benign_v2 0,93; values_as_knowledge 1,00; wildjailbreak_benign 0,97. Destaca la baja puntuación en magicoder (entre 0,16 y 0,60 según la ventana), lo que sugiere dificultad del juez o del modelo en ese conjunto.

## Requisitos de hardware

- VRAM estimada: en bf16, los 4,66 mil millones de parámetros ocupan aproximadamente 9,3 GB de pesos; con overhead de activaciones y caché KV para contexto largo, se recomienda al menos 16-24 GB de VRAM.
- En cuantización de 8 bits, el peso baja a unos 4,7 GB; en 4 bits, a unos 2,4 GB (estimaciones según tamaño, no publicadas por el autor).
- GPU recomendadas: H100, B200 (usadas en el entrenamiento), A100 40/80 GB para contexto completo de 40.960 tokens.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado, y en RTX 3090/4080 con cuantización.
- Despliegue: transformers (ejemplo de la model card), vLLM, SGLang (usado en rollouts), llama.cpp u Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-SFT482-GRPO (este) | 4,66 B | 40.960 | Seguridad + multimodal, GRPO | Apache 2.0 |
| Qwen3.5-4B-Base (base) | 4 B aprox. | no disponible | Base multimodal | Apache 2.0 |
| Qwen3.5-4B-Base-SFT-Mixture8 (SFT previo) | 4 B aprox. | no disponible | SFT de seguridad | Apache 2.0 |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Gemma, Mistral) en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (650 de 1031 actualizaciones previstas); no es un modelo final y su comportamiento puede ser inestable.
- La puntuación del juez en magicoder es baja y variable (0,16-0,60), lo que indica posibles problemas de calidad en tareas de código.
- gapfill_benign muestra fluctuación (0,78-0,94), con posible pérdida de utilidad en prompts benignos.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos: no documentados; el ajuste se centra en seguridad, pero no se reportan evaluaciones de sesgo demográfico.
- Idiomas soportados no especificados; el entrenamiento se realizó sobre datasets en inglés presumiblemente, sin confirmación.
- La torre de visión no fue entrenada en este ajuste, por lo que su rendimiento multimodal es el del base.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación conviene validar su comportamiento antes de producción.
- El juez de recompensa es un modelo (Qwen3.8-27B) con veredicto binario; puede introducir sesgos en la señal de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step650
- Modelo base SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482
- Modelo original Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE

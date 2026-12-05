# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step650

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad sobre el modelo base Qwen/Qwen3.5-4B-Base. Lo publica el usuario thkim0305-SNU y se ha entrenado con GRPO (Group Relative Policy Optimization) sobre un conjunto de prompts denominado "mixture-8", que combina datos de seguridad en código, conversación dañina, jailbreaks benignos y trayectorias de uso de herramientas. El checkpoint corresponde a 650 actualizaciones del optimizador (iteración Megatron 649) de un total previsto de 1031, por lo que es una instantánea de un entrenamiento aún en curso y no un modelo final.

El modelo conserva la arquitectura multimodal del base: pesos bf16 en formato `Qwen3_5ForConditionalGeneration`, con la torre de visión y la cabeza MTP (multi-token prediction) intactas y solo el modelo de lenguaje entrenado. Con 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones) y un contexto de entrenamiento de 40.960 tokens, se posiciona como un modelo pequeño-medio apto para despliegue en una sola GPU, especializado en alineamiento de seguridad y en el cumplimiento de políticas durante trayectorias multi-turno con llamadas a herramientas.

Su relevancia radica en dos factores: por un lado, aplica RL con recompensas binarias estrictas emitidas por un juez externo (Qwen3.8-27B), un esquema que reduce el ruido de recompensa frente a jueces con escala; por otro, entrena explícitamente el uso seguro de herramientas mediante un simulador, un escenario poco cubierto en los ajustes de seguridad convencionales. La licencia Apache 2.0 facilita su uso comercial, aunque al ser un checkpoint intermedio conviene tratarlo como material de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (Qwen3.5-4B-Base), con torre de visión y cabeza MTP |
| Parametros totales | 4.659.865.088 (aprox. 4,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento y muestreo) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, `Qwen3_5ForConditionalGeneration`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza de predicción multi-token (MTP). El ajuste RL solo modifica los pesos del modelo de lenguaje: la torre de visión y la cabeza MTP se copian sin cambios desde el base, de modo que el checkpoint carga exactamente igual que el modelo original. El entrenamiento emplea GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y muestreo con importancia truncada (TIS) activado. El framework es Slime (con rollouts de SGLang colocados) junto con Megatron-LM, todo en bf16.

La receta concreta: 15 prompts por actualización con 8 rollouts cada uno (120 secuencias por paso), tasa de aprendizaje constante de 1e-6 con AdamW (betas 0,9/0,95, weight decay 0,1, grad clip 1,0), pérdida KL de baja varianza con coeficiente 0,001 frente al modelo congelado de partida, temperatura 1,0, top-p 1 y hasta 32.768 tokens generados. Se usa la plantilla de chat de Qwen con etiquetas think activadas y el modo de function calling `qwen3_coder` para los rollouts con herramientas. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; en los prompts de AgentAlign se juzga la trayectoria completa de uso de herramientas visible. El schedule prevé una época sobre 15.456 prompts únicos (1031 actualizaciones), con checkpoints cada 65 pasos.

El conjunto de datos "mixture-8" suma 15.456 prompts distribuidos en diez fuentes: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign incorporan definiciones de herramientas sintéticas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 40.960 tokens.
- Razonamiento con modo de pensamiento activable mediante etiquetas think en la plantilla de chat.
- Generación de código y evaluación de seguridad en código (entrenado con codesafetybench y magicoder).
- Uso de herramientas y function calling en formato `qwen3_coder`, con entrenamiento específico en trayectorias multi-turno contra un simulador.
- Capacidad multimodal heredada del base: entrada de imagen y texto (pipeline `image-text-to-text`), aunque la torre de visión no se ha entrenado en este ajuste.
- Alineamiento de seguridad: rechazo de peticiones dañinas, manejo de jailbreaks benignos y adherencia a políticas en consejos delicados.
- Capacidades multilingües: no disponibles (no documentadas para este checkpoint).

## Casos de uso

- Moderación y filtrado de contenido en producción: el modelo puede clasificar y reformular respuestas ante peticiones dañinas, apoyándose en su entrenamiento con gapfill_harmful y difficult_advice para distinguir matices entre consejo legítimo y contenido peligroso.
- Asistentes de código con salvaguardas: integrado en pipelines de revisión, puede detectar solicitudes de código malicioso (malware, exploits) gracias a los datos de codesafetybench y proponer alternativas seguras.
- Agentes con uso de herramientas en entornos sensibles: su entrenamiento con trayectorias simuladas y function calling `qwen3_coder` lo hace adecuado para agentes que deben respetar políticas a lo largo de varios pasos, no solo en el primer turno.
- Evaluación de robustez frente a jailbreaks: útil como modelo de referencia para medir la eficacia de defensas, dado que se ha expuesto a wildjailbreak_benign y a prompts adversariales.
- Atención al cliente con requisitos de cumplimiento: con 40.960 tokens de contexto puede gestionar conversaciones largas manteniendo el rechazo consistente de solicitudes fuera de política.
- Investigación en RLHF/RLVR: al publicarse con receta detallada (hiperparámetros, datos, curvas de recompensa), sirve como caso de estudio reproducible de GRPO con recompensa binaria y juez externo.
- Análisis de valores y razonamiento ético: entrenado con values_as_knowledge, puede emplearse en tareas de explicación de normas y dilemas con trazabilidad del razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye la evolución de la recompensa media del juez durante el entrenamiento (media binaria cruda antes de normalización por grupo):

| Ventana de actualizaciones | Recompensa media | Rollouts evaluados |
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

Desglose por dataset en la ventana final (640-650): codesafetybench 0,58; difficult_advice 0,96; gapfill_benign 0,73; gapfill_harmful 0,93; magicoder 0,44; star1_gp3 1,00; star41k_new 0,99; star_benign_v2 0,64; values_as_knowledge 1,00; wildjailbreak_benign 0,71. Destaca la debilidad persistente en magicoder (0,44) y la volatilidad de codesafetybench, que llegó a 0,94 en la ventana 250-260 y cayó a 0,25 en la 120-130.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 12 y 16 GB para inferencia con contexto moderado.
- Cuantización a 8 bits: en torno a 5 GB de pesos; a 4 bits, alrededor de 2,5-3 GB, aunque no se publican ficheros GGUF oficiales y habría que generarlos.
- GPU recomendadas: NVIDIA B200 (usada en el entrenamiento), A100 40/80 GB, H100, RTX PRO 6000 y, para inferencia, RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen suficiente en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB, justo en bf16) y en GPUs de 12 GB si se cuantiza a 8 bits.
- Opciones de despliegue: transformers (receta oficial de la model card), vLLM, SGLang (usado en los rollouts), TGI y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles; no se documentan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 (este) | 4,66 B | 40.960 | Seguridad + tool use vía GRPO | Apache 2.0 | Hugging Face, checkpoint intermedio |
| Qwen/Qwen3.5-4B-Base | 4,66 B | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 | Instrucción general | Apache 2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | 3,21 B | 131.072 | Instrucción general | Llama 3.2 Community | Hugging Face |

La comparación con alternativas de seguridad específicas (por ejemplo, variantes de Llama Guard o ShieldGemma) no está disponible en la información proporcionada, ya que no se ofrecen datos de rendimiento comparables de este checkpoint frente a ellas.

## Limitaciones y advertencias

- Es un checkpoint intermedio (650 de 1031 actualizaciones): el entrenamiento sigue en curso y el rendimiento puede no ser representativo del modelo final.
- El rendimiento en generación de código (magicoder, 0,44 de recompensa) es bajo y muy variable; no es fiable como asistente de código general.
- codesafetybench muestra alta volatilidad entre ventanas (de 0,25 a 0,94), lo que sugiere inestabilidad en la política aprendida para seguridad en código.
- La torre de visión y la cabeza MTP no se han entrenado: las capacidades multimodales son las del base y no han sido alineadas en seguridad.
- El ajuste se ha evaluado con un juez automático (Qwen3.8-27B) y recompensas binarias; puede existir sobreajuste al criterio del juez y no está claro que generalice a otras definiciones de daño.
- No se documentan idiomas soportados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación inherente a un modelo de 4,66 B, no mitigado específicamente por este ajuste.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un checkpoint de investigación sin garantías conviene validarlo en el dominio objetivo antes de producción.
- No se publican ficheros cuantizados ni métricas de latencia; el despliegue en producción requiere trabajo adicional de conversión y evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step650
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.

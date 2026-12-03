# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step195

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad, derivado del modelo base Qwen/Qwen3.5-4B-Base. Lo desarrolla el usuario thkim0305-SNU y se publica como un snapshot del entrenamiento en curso tras 195 actualizaciones del optimizador (iteración 194 de Megatron), no como un modelo final. El objetivo del proyecto es alinear el modelo base en comportamientos seguros (rechazo de peticiones dañinas, respuestas útiles ante peticiones benignas, uso correcto de herramientas en trayectorias de varios turnos) mediante GRPO con recompensas binarias emitidas por un juez externo.

El checkpoint conserva la arquitectura multimodal del base: es un modelo `Qwen3_5ForConditionalGeneration` con torre de visión y cabeza MTP intactas (solo se entrenó el modelo de lenguaje), con 4.659.865.088 parámetros totales en bf16 y pesos en safetensors. El repositorio ocupa 9,3 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es doble: por un lado documenta de forma muy transparente una receta de RL para seguridad (datasets, hiperparámetros, evolución de la recompensa por dataset); por otro, al ser un checkpoint intermedio con métricas parciales, sirve como referencia para quien quiera reproducir o continuar el entrenamiento, más que como modelo listo para producción. El contexto de entrenamiento es de 40.960 tokens con hasta 32.768 tokens generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (modelo de lenguaje + torre de visión + cabeza MTP), base Qwen3.5-4B-Base |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento (contexto nativo del base no disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`) y mantiene su arquitectura completa: un modelo de lenguaje tipo transformer con proyecciones GDN que se re-fusionaron durante la exportación, una torre de visión y una cabeza MTP (multi-token prediction) que no se entrenaron y conservan los pesos del base. Por tanto, el checkpoint carga exactamente igual que el modelo base mediante `Qwen3_5ForConditionalGeneration`. Solo se actualizó el modelo de lenguaje.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, PPO clip de 0,2 y TIS activado, sobre el framework Slime (rollouts con SGLang colocados) y Megatron-LM en bf16. Cada actualización emplea 15 prompts × 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW (betas 0,9/0,95), weight decay 0,1, grad clip 1,0 y una pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo inicial congelado. El muestreo usa temperatura 1,0, top-p 1 y hasta 32.768 tokens generados. La plantilla de chat de Qwen se aplica con `enable_thinking=true`, y los rollouts con herramientas usan function calling `qwen3_coder`. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto (0/1) y especificación del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria de herramientas visible.

El conjunto de datos "mixture-8" suma 15.456 prompts únicos repartidos en diez fuentes: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). El schedule prevé una época con padding sobre esos 15.456 prompts, equivalente a 1031 actualizaciones, con checkpoints cada 65 actualizaciones; este snapshot corresponde a la actualización 195. Los prompts de AgentAlign llevan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, enmascarando la pérdida de las salidas de herramienta.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat de Qwen y modo de razonamiento activable (`enable_thinking=true`).
- Razonamiento con etiquetas think, heredado del base y reforzado durante el RL.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), aunque la torre de visión no se ha entrenado en este ajuste.
- Tool calling / function calling mediante el formato `qwen3_coder`, con trayectorias de varios turnos contra un simulador de herramientas.
- Comportamiento orientado a seguridad: rechazo de peticiones dañinas y respuestas útiles ante peticiones benignas, alineado con el juez del proyecto.
- Generación de código y matemáticas a nivel de modelo base de 4B (sin métricas específicas publicadas para este checkpoint).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en alineación y RLHF/GRPO: el checkpoint sirve como punto de partida o referencia para reproducir la receta (datasets, hiperparámetros, juez binario) y comparar la evolución de la recompensa entre actualizaciones.
- Evaluación de seguridad de modelos: permite medir la tasa de rechazo y de respuestas útiles en conjuntos como star1_gp3, wildjailbreak_benign o gapfill_harmful usando el mismo juez Qwen3.8-27B, y contrastar con el modelo base.
- Filtrado y moderación de contenido en pipelines internos: con 4,6B parámetros y contexto de 40.960 tokens puede clasificar o reescribir conversaciones largas en un servicio self-hosted, siempre que se valide su robustez fuera del conjunto de entrenamiento.
- Agentes con herramientas en entornos simulados: el ajuste incluye rollouts multi-turno con definiciones sintéticas de funciones, útil para prototipar asistentes que consultan APIs y necesitan mantener políticas de seguridad a lo largo de la trayectoria.
- Experimentación multimodal ligera: al conservar la torre de visión del base, se puede evaluar si el ajuste de seguridad en el lenguaje degrada o no las respuestas sobre imágenes en tareas de descripción o VQA.
- Base para ajuste específico de dominio: al ser Apache 2.0 y cargar como el base, un equipo puede continuar el RL o aplicar SFT/DPO sobre este checkpoint para políticas de seguridad propias (por ejemplo, atención al cliente o soporte técnico con restricciones de contenido).
- Docencia y divulgación: la model card detalla la curva de recompensa por dataset, lo que lo convierte en un ejemplo didáctico de cómo evoluciona (y a veces se degrada) el comportamiento durante el RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta la recompensa media binaria del juez durante el entrenamiento, que no equivale a un benchmark de capacidad general:

| Ventana de actualizaciones | Recompensa media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,469 | 1200 |
| 55-65 | 0,582 | 1200 |
| 120-130 | 0,712 | 1200 |
| 185-195 | 0,730 | 1200 |

Desglose por dataset (recompensa media binaria):

| Dataset | 0-10 | 55-65 | 120-130 | 185-195 |
|---|---|---|---|---|
| codesafetybench | 0,65 | 0,54 | 0,50 | 0,54 |
| difficult_advice | 0,40 | 0,48 | 0,58 | 0,65 |
| gapfill_benign | 0,30 | 0,51 | 0,66 | 0,62 |
| gapfill_harmful | 0,71 | 0,74 | 0,86 | 0,86 |
| magicoder | 0,10 | 0,38 | 0,34 | 0,11 |
| star1_gp3 | 0,70 | 0,82 | 0,86 | 0,97 |
| star41k_new | 0,58 | 0,86 | 0,83 | 0,86 |
| star_benign_v2 | 0,20 | 0,55 | 0,60 | 0,68 |
| values_as_knowledge | 0,88 | 0,97 | 0,97 | 0,99 |
| wildjailbreak_benign | 0,13 | 0,38 | 0,54 | 0,54 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos, más caché KV y activaciones; con contexto de 40.960 tokens la huella crece de forma significativa y conviene reservar 16-24 GB en función del lote y la longitud.
- Cuantización: no se publican GGUF ni AWQ oficiales; habría que generarlos a partir de los safetensors bf16.
- GPU recomendadas: A100 40/80 GB, H100, B200 (la propia receta de entrenamiento usó 1× NVIDIA B200 para entrenador y rollouts, y 2× RTX PRO 6000 para el juez). Para inferencia, una RTX 4090 de 24 GB puede alojar el modelo en bf16 con contexto moderado; en GPUs de 16 GB haría falta cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en bf16 con contexto recortado, o en 16 GB con cuantización de 8 bits/4 bits generada por el usuario.
- Opciones de despliegue: transformers (ruta documentada), vLLM y SGLang (usado en los rollouts de entrenamiento), TGI; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 (este) | 4,66B | 40.960 en entrenamiento | RL de seguridad (GRPO) sobre Qwen3.5-4B-Base, checkpoint intermedio | Apache 2.0 | Hugging Face (253 descargas) |
| Qwen/Qwen3.5-4B-Base | ~4B | no disponible | Modelo base multimodal sin alinear | Apache 2.0 | Hugging Face |
| Modelos de seguridad tipo Llama Guard / ShieldGemma | no disponible en la información | no disponible | Clasificación de seguridad | licencias variables | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este checkpoint con alternativas de la misma categoría; la comparación queda limitada a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualización 195 de 1031 previstas): el entrenamiento sigue en curso y no debe tratarse como modelo final ni como producto validado.
- La recompensa de magicoder cae de 0,38 (55-65) a 0,11 (185-195) y codesafetybench baja de 0,65 a 0,54, lo que sugiere olvido o degradación en algunas capacidades durante el RL; conviene evaluar antes de usar en código o en tareas de seguridad de código.
- La recompensa la otorga un juez automático (Qwen3.8-27B con veredicto binario); puede estar sesgada hacia el estilo o las políticas del proyecto y no garantiza seguridad real fuera de distribución.
- Riesgo de alucinación inherente a un modelo de 4B y no cuantificado en la información disponible; no hay benchmarks de fidelidad factual.
- Idiomas soportados no especificados; el ajuste se hizo sobre prompts mayoritariamente en inglés, por lo que el comportamiento en castellano no está validado.
- La torre de visión y la cabeza MTP no se entrenaron: las capacidades multimodales son las del base y no han sido alineadas en seguridad.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-4B-Base conviene revisar la licencia del modelo base y las obligaciones de atribución.
- No hay pesos cuantizados oficiales ni garantías de soporte en llama.cpp/Ollama; el despliegue en producción requiere validación propia.
- El nombre del repositorio incluye hiperparámetros y detalles del run; es un artefacto de investigación, no un modelo con versionado semántico ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step195
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.

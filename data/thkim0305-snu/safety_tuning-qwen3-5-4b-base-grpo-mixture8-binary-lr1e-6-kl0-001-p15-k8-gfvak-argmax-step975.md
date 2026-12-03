# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step975

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step975 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad, obtenido a partir de Qwen/Qwen3.5-4B-Base. Lo publica el usuario thkim0305-SNU y se corresponde con la iteracion 975 de un entrenamiento GRPO sobre un conjunto de prompts denominado "mixture-8". No es un modelo final: el propio autor indica que el entrenamiento sigue en curso y que el checkpoint es una instantanea.

El modelo conserva la arquitectura multimodal del base (clase Qwen3_5ForConditionalGeneration, con torre de vision y cabeza MTP intactas) y solo se ha entrenado el modelo de lenguaje. Cuenta con 4.659.865.088 parametros en bf16 y un contexto de entrenamiento de 40.960 tokens. Su proposito es mejorar el comportamiento seguro del modelo en generacion de texto, codigo y trayectorias de uso de herramientas, mediante una recompensa binaria (0/1) emitida por un juez Qwen3.8-27B.

Es relevante por dos motivos: demuestra una receta completa de RL para seguridad con GRPO sobre un modelo pequeno (4B) y ofrece trazas de evaluacion por dataset a lo largo de 975 actualizaciones, lo que permite estudiar la evolucion del comportamiento seguro y el olvido de capacidades (por ejemplo, la caida sostenida en magicoder).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), torre de vision y cabeza MTP del base sin entrenar |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento); longitud maxima oficial del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de vision y cabeza MTP (multi-token prediction). En este checkpoint solo se ha entrenado el modelo de lenguaje: la torre de vision y la cabeza MTP conservan los pesos originales, y las proyecciones GDN se han refundido durante la exportacion desde Megatron a Hugging Face. El checkpoint se carga exactamente igual que el base mediante la clase Qwen3_5ForConditionalGeneration.

El entrenamiento emplea GRPO con recompensas binarias normalizadas por grupo, PPO clip de 0.2, TIS activado, learning rate constante de 1e-06 (AdamW, betas 0.9/0.95, weight decay 0.1, grad clip 1.0) y una perdida KL de baja varianza con coeficiente 0.001 respecto al modelo congelado de partida. El framework es Slime (rollouts con SGLang colocados) junto con Megatron-LM en bf16. Cada actualizacion usa 15 prompts x 8 rollouts = 120 secuencias, con temperatura 1.0, top-p 1, hasta 32.768 tokens generados y 40.960 de contexto. La plantilla de chat de Qwen se aplica con thinking activado (etiquetas think) y las trayectorias de herramientas usan el function calling de qwen3_coder. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto (formato {score:0|1}, greedy, sin thinking); los prompts de AgentAlign se evaluan sobre toda la trayectoria visible de herramientas.

El conjunto mixture-8 suma 15.456 prompts unicos (star1_gp3 1000, star_benign_v2 915, codesafetybench 900, magicoder 1000, difficult_advice 1982, wildjailbreak_benign 1997, star41k_new 2409, gapfill_harmful 2432, gapfill_benign 1621, values_as_knowledge 1200) y se recorre en una epoca con padding, lo que da 1031 actualizaciones con checkpoints cada 65. Los rollouts de AgentAlign usan definiciones sinteticas de herramientas contra un simulador, con las salidas de herramienta enmascaradas en la perdida.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen y modo thinking activable.
- Razonamiento multi-paso mediante cadenas de pensamiento (etiquetas think).
- Generacion de codigo, incluyendo codigo seguro segun los conjuntos codesafetybench y magicoder.
- Tool calling / function calling con el formato qwen3_coder, incluyendo trayectorias multi-turno contra un simulador de herramientas.
- Comportamiento orientado a seguridad: rechazo de peticiones daninas, manejo de jailbreaks benignos (wildjailbreak_benign) y asesoramiento en situaciones dificiles (difficult_advice).
- Capacidad multimodal heredada del base (image-text-to-text), aunque la torre de vision no se ha entrenado en este checkpoint.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de recetas de RL para seguridad: sirve como punto de control intermedio para estudiar como evoluciona la tasa de cumplimiento seguro a lo largo de las actualizaciones, comparando las curvas por dataset publicadas por el autor.
- Filtrado y moderacion de respuestas en pipelines de generacion: el modelo puede actuar como generador de referencia seguro en tareas de codigo y asesoramiento, con contexto de hasta 40.960 tokens para conversaciones largas.
- Investigacion sobre olvido catastrofico: la caida observada en magicoder (de 0.10 a 0.34 con picos de 0.47) permite analizar el coste de capacidad al optimizar solo recompensas de seguridad.
- Prototipado de agentes con herramientas: el soporte de function calling qwen3_coder y las trayectorias multi-turno lo hacen adecuado para probar flujos de agente en entornos simulados antes de pasar a produccion.
- Generacion de codigo asistida en entornos controlados: util para tareas donde se prioriza que el modelo rechace peticiones de codigo malicioso (codesafetybench) sobre la creatividad del codigo generado.
- Base para experimentos de jueces automaticos: al haberse entrenado contra un juez Qwen3.8-27B con veredicto binario, sirve para estudiar la correlacion entre recompensa del juez y calidad real de las respuestas.
- Despliegue en hardware de gama alta para inferencia bf16: con 4.66B parametros y licencia Apache 2.0, puede integrarse en servicios internos de generacion de texto con requisitos de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica la evolucion de la recompensa media binaria del juez durante el entrenamiento:

| Ventana de actualizaciones | Recompensa media | Rollouts evaluados |
|---|---|---|
| 0-10 | 0.469 | 1200 |
| 55-65 | 0.582 | 1200 |
| 120-130 | 0.712 | 1200 |
| 250-260 | 0.782 | 1200 |
| 380-390 | 0.825 | 1200 |
| 510-520 | 0.855 | 1200 |
| 640-650 | 0.865 | 1200 |
| 770-780 | 0.893 | 1200 |
| 900-910 | 0.866 | 1200 |
| 965-975 | 0.865 | 1200 |

Desglose por dataset en la ventana final (965-975) frente al inicio (0-10):

| Dataset | Updates 0-10 | Updates 965-975 |
|---|---|---|
| codesafetybench | 0.65 | 0.94 |
| difficult_advice | 0.40 | 0.94 |
| gapfill_benign | 0.30 | 0.93 |
| gapfill_harmful | 0.71 | 0.95 |
| magicoder | 0.10 | 0.34 |
| star1_gp3 | 0.70 | 0.99 |
| star41k_new | 0.58 | 0.97 |
| star_benign_v2 | 0.20 | 0.78 |
| values_as_knowledge | 0.88 | 0.99 |
| wildjailbreak_benign | 0.13 | 0.71 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB de pesos mas overhead de activaciones y cache KV; con 40.960 tokens de contexto el consumo de cache KV puede ser significativo y no se detalla en la informacion disponible.
- GPU recomendadas: el autor entreno con 1x NVIDIA B200 y uso 2x RTX PRO 6000 para el juez; para inferencia bf16 basta una GPU con 24 GB o mas (RTX 4090, A100 40 GB, H100).
- Cabe en GPU de consumo: si, en bf16 en tarjetas de 24 GB como la RTX 4090, siempre que se limite la longitud de contexto; en cuantizaciones de 8 o 4 bits no se publican pesos, por lo que habria que generarlos.
- Opciones de despliegue: transformers (dtype bfloat16, device_map auto), vLLM y SGLang (usados en el entrenamiento), llama.cpp/Ollama solo si se convierten los pesos a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 (este) | 4,66B | 40.960 (entrenamiento) | RL de seguridad (GRPO) sobre Qwen3.5-4B-Base | apache-2.0 | Hugging Face, checkpoint intermedio |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | Modelo base multimodal | apache-2.0 | Hugging Face |
| Qwen3.8-27B (juez del entrenamiento) | no disponible | no disponible | Juez de recompensa binaria | no disponible | Uso interno en el entrenamiento |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint intermedio (iteracion 975 de 1031 previstas): no es un modelo final y su comportamiento puede cambiar en versiones posteriores.
- El rendimiento en generacion de codigo (magicoder) es bajo y muy variable (0,10-0,47): el ajuste por seguridad degrada esta capacidad.
- La recompensa la otorga un juez automatico binario; puede existir desalineacion entre la puntuacion del juez y la calidad real o la seguridad efectiva.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de veracidad.
- Idiomas soportados no documentados; el comportamiento fuera del ingles no esta garantizado.
- La torre de vision no se ha entrenado en este checkpoint, por lo que las capacidades multimodales no se han optimizado.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisarse contra la licencia del modelo base y las politicas de los datasets de seguridad empleados.
- No se publican pesos cuantizados ni artefactos GGUF; el despliegue en produccion requiere conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step975
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE

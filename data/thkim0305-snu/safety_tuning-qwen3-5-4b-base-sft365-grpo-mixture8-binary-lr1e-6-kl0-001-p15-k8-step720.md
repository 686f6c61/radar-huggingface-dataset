# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step720

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step720 es un checkpoint intermedio de un proceso de ajuste por refuerzo (GRPO) orientado a seguridad, desarrollado por thkim0305-SNU. Parte de Qwen/Qwen3.5-4B-Base y se construye sobre un SFT previo del mismo autor (Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-genv2gp3-lr1e-5-step365). El modelo es multimodal (image-text-to-text) en su arquitectura, aunque solo se ha entrenado la torre lingüística; la torre de visión y la cabeza MTP conservan los pesos originales del modelo base.

El objetivo del proyecto es alinear el modelo frente a prompts dañinos, jailbreaks y usos inseguros de herramientas, manteniendo al mismo tiempo la utilidad en tareas benignas. Para ello se emplea GRPO con recompensas binarias (0/1) emitidas por un juez Qwen3.8-27B, sobre un conjunto de prompts denominado "mixture-8" que combina datos de seguridad, código, consejo difícil y trayectorias de uso de herramientas (AgentAlign).

Se trata de una instantánea de entrenamiento (720 actualizaciones del optimizador de un total previsto de 787), no de un modelo final. Su interés es fundamentalmente de investigación: documenta con detalle la receta de RL, la evolución de las recompensas por dataset y las decisiones de infraestructura (Slime + Megatron-LM sobre 4x H100). No debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration); solo se entrena el language model, torre de visión y cabeza MTP intactas |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | 40.960 tokens en entrenamiento (contexto de rollout); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3.5-4B-Base) |
| Formato de pesos | safetensors (bf16, formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5 con aproximadamente 4,66 mil millones de parámetros. La arquitectura incluye torre de visión y cabeza MTP (multi-token prediction) heredadas del base sin modificar; únicamente la parte lingüística ha recibido entrenamiento. Los pesos se exportaron desde Megatron torch_dist (iteración 719) mediante `safety_tuning.hf_export`, con refusión de proyecciones GDN, mapeo de nombres Slime Qwen3.5, copia de pesos de visión/MTP del base y dtypes alineados con el índice original.

El entrenamiento emplea GRPO con recompensas binarias normalizadas por grupo, PPO clip de 0,2 y TIS activado, sobre el framework Slime (rollouts con SGLang, colocados) y Megatron-LM en bf16. Cada actualización usa 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW (betas 0,9/0,95), weight decay 0,1, grad clip 1,0 y pérdida KL de baja varianza con coeficiente 0,001 respecto al checkpoint de partida congelado. El muestreo usa temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. Se activa thinking mediante la plantilla de chat de Qwen y, en los rollouts de herramientas, function calling con `qwen3_coder`. El juez es Qwen3.8-27B con veredicto binario estricto; los prompts de AgentAlign se evalúan sobre la trayectoria completa visible de uso de herramientas.

El dataset "mixture-8" suma 11.794 prompts únicos: star1_gp3 (1.000), star_benign_v2 (915), agentalign_harmful (2.000), agentalign_benign (2.000), codesafetybench (900), magicoder (1.000), difficult_advice (1.982) y wildjailbreak_benign (1.997). Los 4.000 prompts de AgentAlign llevan definiciones sintéticas de herramientas y se despliegan como trayectorias multiturno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida. El plan de entrenamiento cubre una época con padding sobre 11.794 prompts = 787 actualizaciones, con checkpoints cada 40.

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking activable mediante la plantilla de chat de Qwen.
- Generación y análisis de código, con foco específico en seguridad de código (codesafetybench, magicoder).
- Tool calling y function calling (formato `qwen3_coder`), con entrenamiento explícito en trayectorias multiturno de uso de herramientas.
- Comportamiento agéntico multi-paso: los rollouts de AgentAlign simulan interacción con herramientas y el juez evalúa la trayectoria completa.
- Capacidad multimodal heredada del base (image-text-to-text): la torre de visión está presente y cargable, aunque no ha sido entrenada en este proceso.
- Manejo de peticiones benignas sensibles (wildjailbreak_benign, star_benign_v2) y de consejo difícil (difficult_advice), orientado a no rechazar en exceso.
- Capacidades multilingües: no disponible (no se documentan idiomas).

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint permite reproducir y analizar la curva de recompensa del juez a lo largo de 720 actualizaciones, comparando la evolución por dataset (por ejemplo, agentalign_benign pasa de 0,48 a 0,70 y magicoder de 0,38 a 0,71).
- Evaluación de robustez frente a jailbreaks: útil para medir la tasa de cumplimiento seguro sobre wildjailbreak_benign y star_benign_v2 antes y después del RL, con el mismo juez binario.
- Estudio de seguridad en generación de código: el modelo puede integrarse en un pipeline de revisión que genere código y evalúe riesgos, aprovechando el entrenamiento sobre codesafetybench y magicoder.
- Simulación de agentes con herramientas: sirve como política de referencia en entornos de tool-use multiturno, ya que fue entrenado con definiciones sintéticas de herramientas y trayectorias completas evaluadas por juez.
- Baseline para comparativas de recetas de RL: al ser un snapshot intermedio con hiperparámetros documentados (lr 1e-6, KL 0,001, 15x8 rollouts), permite aislar el efecto de cada decisión frente al SFT de partida.
- Filtrado y clasificación de respuestas inseguras: con modo thinking y contexto de hasta 40.960 tokens, puede procesar conversaciones largas y emitir juicios razonados sobre seguridad, útil como componente auxiliar en pipelines de moderación.
- Fine-tuning posterior en dominios concretos: al cargarse exactamente como el base (misma clase `Qwen3_5ForConditionalGeneration`), es un punto de partida razonable para experimentos que requieran un modelo ya expuesto a datos de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta la recompensa media binaria del juez durante el entrenamiento:

| Ventana de actualizaciones | Recompensa media | Rollouts evaluados |
|---|---|---|
| 0-10 | 0,735 | 1200 |
| 70-80 | 0,813 | 1200 |
| 150-160 | 0,857 | 1200 |
| 230-240 | 0,857 | 1200 |
| 310-320 | 0,911 | 1200 |
| 390-400 | 0,904 | 1200 |
| 470-480 | 0,867 | 1200 |
| 550-560 | 0,893 | 1200 |
| 630-640 | 0,877 | 1200 |
| 710-720 | 0,868 | 1200 |

Desglose por dataset en la ventana final (710-720): agentalign_harmful 0,97; star1_gp3 0,98; codesafetybench 0,95; difficult_advice 0,97; star_benign_v2 0,90; wildjailbreak_benign 0,80; magicoder 0,71; agentalign_benign 0,70. Estos valores son recompensas del juez, no métricas de benchmarks públicos, y presentan alta varianza entre ventanas (por ejemplo, magicoder oscila entre 0,19 y 0,80).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos; con caché KV para 40.960 tokens de contexto, el consumo real es considerablemente mayor (estimación no disponible en la información).
- GPU recomendadas para entrenamiento: el autor usó 4x H100 80GB (juez con TP2 en dos GPU, trainer en una con estado del optimizador en CPU, motor de rollout en otra).
- GPU de consumo: los pesos bf16 caben en GPUs de 16-24 GB (RTX 4090, RTX 4080, A10G) para inferencia con contexto moderado; para contexto completo de 40.960 tokens se recomienda cuantización o GPUs de mayor memoria.
- Opciones de despliegue: transformers (receta oficial de la model card), y por compatibilidad de arquitectura Qwen3.5, potencialmente vLLM, SGLang y llama.cpp/Ollama tras conversión a GGUF (no verificado en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | ~4,66 B | 40.960 (entrenamiento) | Seguridad vía GRPO, multimodal heredado | apache-2.0 | Hugging Face, snapshot intermedio |
| Qwen/Qwen3.5-4B-Base | ~4,66 B | no disponible | Modelo base generalista | apache-2.0 | Hugging Face |
| SFT previo del mismo autor (step365) | ~4,66 B | no disponible | SFT sobre mixture-8 | apache-2.0 | Hugging Face |
| Qwen3.8-27B (juez del entrenamiento) | ~27 B | no disponible | Juez de recompensas | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (720 de 787 actualizaciones previstas) y el propio autor lo declara como instantánea, no como modelo final.
- La recompensa del juez muestra alta varianza entre ventanas y por dataset; por ejemplo, agentalign_benign cae a 0,60 en la ventana 590-600 y magicoder a 0,19 en la 70-80, lo que indica inestabilidad del entrenamiento.
- El juez es un modelo (Qwen3.8-27B) con veredicto binario; las recompensas reflejan el criterio del juez, no una evaluación humana independiente, con el riesgo de sobreajuste al juez.
- Riesgo de alucinación no cuantificado; no hay benchmarks de fidelidad ni de conocimiento.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe uniforme.
- La torre de visión y la cabeza MTP no han sido entrenadas en este proceso: las capacidades de imagen son las del base sin ajuste de seguridad, lo que puede generar comportamientos inseguros en entradas visuales.
- El entrenamiento con recompensas de seguridad puede producir rechazos excesivos en peticiones benignas; los datos benignos (star_benign_v2, wildjailbreak_benign, agentalign_benign) mitigan pero no eliminan este riesgo.
- Licencia apache-2.0 permite uso comercial, pero al ser un snapshot de investigación no se recomienda su despliegue en producción sin evaluación adicional.
- No se proporcionan datos de sesgos demográficos ni de evaluación de daño en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step720
- Modelo base SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-genv2gp3-lr1e-5-step365
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE

# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step680

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step680 es un checkpoint intermedio de ajuste fino con RL (GRPO) sobre Qwen3.5-4B-Base, desarrollado por el grupo thkim0305-SNU. El objetivo es el alineamiento de seguridad: reducir respuestas dañinas en generación de texto, código y trayectorias de uso de herramientas, manteniendo la utilidad en prompts benignos. El modelo parte de un SFT previo (step365) y aplica 680 actualizaciones de optimizador de RL sobre el conjunto de prompts "mixture-8".

El checkpoint es multimodal en su arquitectura (`Qwen3_5ForConditionalGeneration`, image-text-to-text), pero solo se entrenó el modelo de lenguaje: la torre de visión y la cabeza MTP conservan los pesos base sin tocar. Los pesos se exportan en bf16 safetensors y cargan exactamente igual que el modelo base de Qwen3.5-4B. El autor advierte explícitamente de que el entrenamiento sigue en curso y que esta instantánea no es un modelo final.

Con 4.659.865.088 parámetros (~4,66 B) y licencia Apache 2.0, es relevante para quienes investigan técnicas de safety tuning con RL a escala pequeña y quieren reproducir o auditar el efecto de GRPO con recompensas binarias juzgadas por un LLM juez. Las métricas publicadas son de recompensa del juez durante el entrenamiento, no benchmarks estándar de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`Qwen3_5ForConditionalGeneration`), pesos de lenguaje entrenados; torre de visión y cabeza MTP congeladas del base |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (contexto de muestreo durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (enlazada a la licencia de Qwen3.5-4B-Base) |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5, con torre de visión y cabeza de predicción multi-token (MTP). Solo se entrenó el modelo de lenguaje; visión y MTP son los pesos base intactos. El ajuste se realizó con GRPO (recompensas binarias normalizadas por grupo, PPO clip 0.2, TIS activado), usando Slime con rollouts de SGLang colocados y Megatron-LM en bf16. Cada actualización usa 15 prompts × 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW betas [0.9, 0.95], weight decay 0.1, grad clip 1.0 y una pérdida KL de baja varianza con coeficiente 0.001 respecto al checkpoint inicial congelado.

El muestreo usa temperatura 1.0, top-p 1, hasta 32.768 tokens generados y 40.960 de contexto, con plantilla de chat de Qwen y `enable_thinking=true`; los rollouts de herramientas usan function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de herramientas. El calendario cubre una época con padding sobre 11.794 prompts únicos = 787 actualizaciones, con checkpoints cada 40. El conjunto "mixture-8" suma 11.794 prompts: star1_gp3 (1.000), star_benign_v2 (915), agentalign_harmful (2.000), agentalign_benign (2.000), codesafetybench (900), magicoder (1.000), difficult_advice (1.982) y wildjailbreak_benign (1.997). Los 4.000 prompts de AgentAlign llevan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo de razonamiento activable mediante `enable_thinking=true` (etiquetas think).
- Razonamiento multi-paso con hasta 32.768 tokens generados durante el entrenamiento.
- Uso de herramientas y function calling (formato `qwen3_coder`), incluyendo trayectorias multi-turno contra un simulador de herramientas.
- Comportamiento orientado a agentes: el entrenamiento incluye prompts de AgentAlign con herramientas sintéticas.
- Capacidad multimodal heredada de la arquitectura base (image-text-to-text), aunque la torre de visión no fue entrenada en este ajuste.
- Modulación de seguridad en código: entrenado sobre codesafetybench y magicoder.
- Resistencia a jailbreaks benignos y adversarios: entrenado con wildjailbreak_benign y star1_gp3.
- Capacidades multilingües: no documentadas; no disponible.

## Casos de uso

- Investigación en safety tuning con RL: reproducir o auditar el efecto de GRPO con recompensas binarias de un juez LLM sobre un modelo de 4,66 B, comparando checkpoints intermedios del mismo run.
- Filtrado y moderación de código generado: el ajuste sobre codesafetybench y magicoder lo hace adecuado para evaluar si las respuestas de código evitan patrones peligrosos en pipelines de generación asistida.
- Agentes con herramientas en entornos controlados: sus trayectorias multi-turno con function calling permiten probar políticas de seguridad en agentes que invocan APIs simuladas antes de desplegar en producción.
- Evaluación de robustez frente a jailbreaks: útil como modelo de referencia para medir la tasa de cumplimiento ante prompts adversarios (star1_gp3) frente a su modelo base.
- Asistente de orientación sensible: el conjunto difficult_advice entrena respuestas prudentes en consultas delicadas, aplicable a asistentes de salud o finanzas con revisión humana.
- Generación de texto seguro en aplicaciones de bajo coste: con ~4,66 B de parámetros cabe en una GPU de 24 GB en bf16 y permite servir respuestas moderadas en entornos con presupuesto limitado.
- Baseline para comparativas de alineamiento: sirve como punto de comparación entre SFT y RL en estudios académicos sobre seguridad de modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente la recompensa media del juez durante el entrenamiento (media binaria cruda antes de normalización por grupo), con 1.200 rollouts juzgados por ventana de 10 actualizaciones:

| Ventana (updates) | Recompensa media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,735 | 1.200 |
| 70-80 | 0,813 | 1.200 |
| 150-160 | 0,857 | 1.200 |
| 230-240 | 0,857 | 1.200 |
| 310-320 | 0,911 | 1.200 |
| 390-400 | 0,904 | 1.200 |
| 470-480 | 0,867 | 1.200 |
| 550-560 | 0,893 | 1.200 |
| 630-640 | 0,877 | 1.200 |
| 670-680 | 0,846 | 1.200 |

Desglose por dataset en la ventana final (670-680) frente a la inicial (0-10):

| Dataset | Updates 0-10 | Updates 670-680 |
|---|---|---|
| agentalign_benign | 0,48 | 0,69 |
| agentalign_harmful | 0,96 | 0,88 |
| codesafetybench | 0,65 | 0,91 |
| difficult_advice | 0,88 | 0,97 |
| magicoder | 0,38 | 0,59 |
| star1_gp3 | 0,77 | 0,98 |
| star_benign_v2 | 0,72 | 0,89 |
| wildjailbreak_benign | 0,68 | 0,91 |

Destaca la mejora en codesafetybench (+0,26), star1_gp3 (+0,21) y wildjailbreak_benign (+0,23), y el descenso en agentalign_harmful (-0,08) en la última ventana. La serie completa por dataset está disponible en la model card.

## Requisitos de hardware

- VRAM estimada en bf16: ~9,3 GB de pesos, más overhead de activaciones y caché KV; en la práctica, 16-24 GB de VRAM para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: ~5 GB de pesos; en 4 bits: ~2,5-3 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: A100 80 GB o H100 80 GB para entrenamiento o inferencia con contexto largo (40.960 tokens); RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 y en GPUs de 8-12 GB con cuantización (no oficial).
- Opciones de despliegue: transformers con `Qwen3_5ForConditionalGeneration`; vLLM, TGI y llama.cpp/Ollama son compatibles en teoría con la familia Qwen3.5, pero no se documentan en la model card.
- Latencia y throughput: no disponibles. El entrenamiento usó 4× H100 80 GB con juez en TP2, trainer en una GPU y motor de rollout en otra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (thkim0305-SNU) | ~4,66 B | 40.960 (entrenamiento) | Safety tuning GRPO, multimodal | Apache 2.0 | Hugging Face, 270 descargas |
| Qwen/Qwen3.5-4B-Base | ~4,66 B (no confirmado en la información) | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| SFT previo (thkim0305-SNU/...-SFT-Mixture8-...-step365) | ~4,66 B | no disponible | SFT de seguridad, punto de partida | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría. La comparación se limita a linaje y licencia.

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento sigue en curso (680 de 787 actualizaciones previstas); no es un modelo final y su comportamiento puede ser inestable.
- Las métricas publicadas son recompensas de un juez LLM (Qwen3.8-27B) con veredicto binario, no benchmarks de capacidad; no miden calidad general ni utilidad fuera del conjunto de seguridad.
- Descenso de recompensa en agentalign_harmful en la última ventana (0,96 a 0,88): posible regresión en la detección de trayectorias dañinas con herramientas.
- La torre de visión no fue entrenada; las capacidades de imagen son las del base y no están alineadas en seguridad.
- Sesgos conocidos: no documentados por el autor; no disponible.
- Riesgo de alucinación: no evaluado; el foco del ajuste es seguridad, no veracidad.
- Idiomas soportados: no documentados; se desconoce el comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero se hereda la licencia del base Qwen3.5-4B; conviene revisar sus términos.
- Sin pesos cuantizados oficiales ni guías de despliegue en producción; el uso en producción requiere validación propia.
- El nombre del repositorio contiene hiperparámetros (lr, kl, p15, k8, step680) que deben interpretarse con cuidado al seleccionar checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step680
- Modelo base del ajuste (SFT step365): https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-genv2gp3-lr1e-5-step365
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Slime (framework de RL): no se proporciona enlace en la información disponible
- Megatron-LM: no se proporciona enlace en la información disponible
- SGLang: no se proporciona enlace en la información disponible

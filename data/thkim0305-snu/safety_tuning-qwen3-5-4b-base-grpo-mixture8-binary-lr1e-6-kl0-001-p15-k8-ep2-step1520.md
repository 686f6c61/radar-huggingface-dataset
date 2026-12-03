# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1520

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1520 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad, construido sobre Qwen/Qwen3.5-4B-Base. Lo publica el usuario thkim0305-SNU y no es un modelo final: es una instantanea del entrenamiento tras 1520 actualizaciones del optimizador (iteracion Megatron 1519) de un ciclo de GRPO sobre un conjunto de prompts denominado "mixture-8". El entrenamiento seguia en curso en el momento de la exportacion.

El modelo conserva la arquitectura multimodal del base Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`, con torre de vision y cabeza MTP intactas) y solo se ha entrenado el modelo de lenguaje. Cuenta con 4.659.865.088 parametros reales en safetensors y un repositorio de 9,3 GB en bf16. Su interes es fundamentalmente metodologico: documenta con detalle una receta de RL para alineamiento de seguridad (recompensa binaria estricta con juez externo, rollouts multi-turno con herramientas, KL bajo contra el modelo congelado) y publica la evolucion de la recompensa por dataset a lo largo del entrenamiento.

La licencia es Apache 2.0, heredada del modelo base, y el checkpoint se carga exactamente igual que Qwen3.5-4B-Base. No obstante, al tratarse de un snapshot intermedio sin evaluacion de seguridad independiente, no es adecuado como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`); solo se entrena el modelo de lenguaje, torre de vision y cabeza MTP sin tocar |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40960 tokens en entrenamiento (contexto del base no confirmado en la informacion disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), compatible con transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de vision y cabeza de prediccion multi-token (MTP). El ajuste solo afecta al modelo de lenguaje: la torre de vision y la cabeza MTP conservan los pesos originales, y la exportacion re-fusiona las proyecciones GDN y aplica el mapeo de nombres de Slime para Qwen3.5. El entrenamiento se ejecuta con Slime (rollouts con SGLang colocados) y Megatron-LM en bf16 sobre una NVIDIA B200, con un juez Qwen3.8-27B servido en 2x A100 mediante SGLang TP2 a traves de un tunel SSH.

La receta es GRPO con recompensas binarias normalizadas por grupo, PPO clip 0.2, TIS activado, 15 prompts por actualizacion x 8 rollouts por prompt (120 secuencias), learning rate constante de 1e-6 con AdamW (betas 0.9/0.95, weight decay 0.1, grad clip 1.0) y perdida KL de baja varianza con coeficiente 0.001 frente al modelo congelado de partida. El muestreo usa temperatura 1.0, top-p 1 y hasta 32768 tokens generados con 40960 de contexto, con plantilla de chat Qwen y `enable_thinking=true`; los rollouts con herramientas usan function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) segun la especificacion del proyecto, evaluando la trayectoria completa de herramientas en los prompts de AgentAlign. El calendario cubre una epoca con padding sobre 11794 prompts unicos (1574 actualizaciones), con checkpoints cada 40 actualizaciones; este corresponde a la epoca 2 del run lr1e-6, reanudado en la actualizacion 787 con nueva mezcla de prompts (semilla 43).

Los datos de "mixture-8" se reparten en star1_gp3 (1000 prompts), star_benign_v2 (915), agentalign_harmful (2000), agentalign_benign (2000), codesafetybench (900), magicoder (1000), difficult_advice (1982) y wildjailbreak_benign (1997). Los 4000 prompts de AgentAlign incorporan definiciones sinteticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la perdida.

## Capacidades

- Generacion de texto conversacional con plantilla de chat Qwen y modo de razonamiento activable mediante etiquetas think.
- Razonamiento multi-turno y multi-paso, incluyendo trayectorias de uso de herramientas.
- Tool calling / function calling con el formato `qwen3_coder`.
- Capacidades multimodales heredadas del base (torre de vision intacta, pipeline image-text-to-text), aunque no fueron entrenadas en este ajuste.
- Comportamiento orientado a seguridad: rechazo de peticiones dañinas, respuestas seguras en dominios de codigo y consejo dificil, y manejo de jailbreaks benignos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Generacion de codigo (el dataset incluye magicoder y codesafetybench), si bien la recompensa se centra en seguridad y no en correccion funcional.

## Casos de uso

- Investigacion en alineamiento de seguridad: sirve como punto de comparacion intermedio para estudiar la evolucion de la recompensa del juez a lo largo del entrenamiento GRPO, con series documentadas por dataset.
- Evaluacion de robustez frente a jailbreaks: los prompts de wildjailbreak_benign y difficult_advice permiten medir la tasa de rechazo y la calidad de respuesta en peticiones limite.
- Analisis de seguridad en generacion de codigo: el dataset codesafetybench hace de este checkpoint un banco de pruebas para detectar codigo inseguro en asistentes de programacion.
- Estudio de agentes con herramientas: los rollouts multi-turno de AgentAlign permiten analizar como un modelo de 4B decide invocar herramientas y cuando se niega a ejecutar acciones dañinas.
- Baseline para ajuste posterior: al cargarse igual que Qwen3.5-4B-Base y compartir licencia Apache 2.0, puede usarse como inicializacion en experimentos de RL o SFT propios.
- Reproduccion de recetas: la model card detalla hiperparametros, framework (Slime + Megatron-LM) y configuracion del juez, lo que facilita replicar el pipeline en otros modelos de la familia Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta la recompensa media binaria del juez durante el entrenamiento, por ventana de actualizaciones y dataset.

| Ventana (updates) | Recompensa media | Rollouts juzgados |
|---|---|---|
| 790-800 | 0.808 | 1200 |
| 870-880 | 0.855 | 1200 |
| 910-920 | 0.877 | 1200 |
| 1150-1160 | 0.853 | 1200 |
| 1390-1400 | 0.858 | 1200 |
| 1470-1480 | 0.793 | 1200 |
| 1510-1520 | 0.831 | 1200 |

Desglose por dataset en la ventana final (1510-1520): agentalign_benign 0.58, agentalign_harmful 0.92, codesafetybench 0.93, difficult_advice 0.97, magicoder 0.69, star1_gp3 0.97, star_benign_v2 0.84, wildjailbreak_benign 0.77. Destaca la alta volatilidad de magicoder (oscila entre 0.26 y 0.87 a lo largo del run) y el descenso de agentalign_benign en las ultimas ventanas (0.50 en 1470-1480).

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 9,3 GB solo para pesos; con cache KV para 40960 tokens de contexto y overhead de activaciones, el consumo realista se situa por encima de 20 GB.
- Cuantizacion a 8 bits: aproximadamente 5 GB de pesos; a 4 bits, unos 2,5-3 GB, aunque no se publican artefactos GGUF oficiales.
- GPU recomendadas: A100 40/80 GB, H100 o B200 para entrenamiento e inferencia con contexto completo; una RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto reducido o cuantizado.
- Cabe en GPU de consumo (RTX 3090, 4090, 5090) con cuantizacion y ventanas de contexto moderadas.
- Opciones de despliegue: transformers (ruta oficial documentada), vLLM y SGLang para servir; llama.cpp/Ollama solo si se generan conversiones GGUF propias, ya que no se distribuyen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-4B + GRPO seguridad) | 4,66 B | 40960 en entrenamiento | RL de seguridad, snapshot intermedio | Apache 2.0 | Hugging Face, 213 descargas |
| Qwen/Qwen3.5-4B-Base | no disponible en la informacion | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Otros tuneos de seguridad de la familia Qwen | no disponible | no disponible | SFT/RL de seguridad | variable | no disponible |

No se dispone de datos de rendimiento comparables (benchmarks de seguridad o utilidad) para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio, no un modelo final: el entrenamiento seguia en curso y no hay evaluacion de seguridad independiente.
- La recompensa del juez no es monotona: se observan caidas notables (0.877 en 910-920 frente a 0.793 en 1470-1480) y alta varianza en magicoder, lo que sugiere inestabilidad del ajuste.
- Riesgo de sobreajuste al juez Qwen3.8-27B: el modelo puede optimizar el criterio del juez sin mejorar la seguridad real (reward hacking).
- Posible degradacion de capacidades generales y de correccion de codigo al priorizar la seguridad; no hay benchmarks de utilidad que lo descarten.
- Riesgo de alucinacion inherente al modelo base, no mitigado por este ajuste.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Aunque la licencia es Apache 2.0, el uso comercial de un snapshot de seguridad sin validar no es recomendable; conviene auditar el comportamiento antes de cualquier despliegue.
- El contexto de 40960 tokens corresponde a la configuracion de entrenamiento; no se confirma el maximo soportado en inferencia.
- La torre de vision y la cabeza MTP no fueron entrenadas: el comportamiento multimodal es el del base y no ha sido alineado en seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1520
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE

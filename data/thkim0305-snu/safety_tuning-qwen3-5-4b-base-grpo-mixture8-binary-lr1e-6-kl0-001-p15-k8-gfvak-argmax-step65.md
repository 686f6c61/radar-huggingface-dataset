# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step65

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step65 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad, construido sobre Qwen/Qwen3.5-4B-Base y publicado por el usuario thkim0305-SNU. No es un modelo final: se trata de una instantánea tomada tras 65 actualizaciones del optimizador dentro de un ciclo de entrenamiento que contempla 1031 actualizaciones (una época sobre 15 456 prompts únicos). El modelo conserva la arquitectura multimodal del base (torre de visión y cabeza MTP intactas) y solo ha sido entrenado el modelo de lenguaje.

El objetivo del entrenamiento es alinear el comportamiento del modelo en escenarios sensibles: rechazo de peticiones dañinas, respuestas seguras ante prompts benignos con carga adversaria y uso correcto de herramientas en trayectorias multi-turno. Para ello se emplea GRPO con recompensas binarias (0/1) emitidas por un juez externo (Qwen3.8-27B), con KL baja respecto al modelo congelado de partida.

Su relevancia práctica es doble: por un lado, documenta una receta reproducible de safety tuning con RL sobre un modelo de 4B; por otro, su naturaleza de checkpoint intermedio lo hace útil como referencia de investigación, no como modelo listo para producción. El contexto de entrenamiento alcanza 40 960 tokens y la generación hasta 32 768 tokens, con modo thinking activado mediante plantilla de chat de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de visión y cabeza MTP; solo se entrena el modelo de lenguaje |
| Parametros totales | 4.659.865.088 (aprox. 4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40 960 tokens en entrenamiento; generación de hasta 32 768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction). En este checkpoint la torre de visión y la cabeza MTP son los pesos originales sin tocar; únicamente se ha ajustado el modelo de lenguaje, de modo que el checkpoint se carga exactamente igual que el base. Los pesos se exportaron desde un checkpoint Megatron `torch_dist` (`iter_0000064`) mediante `safety_tuning.hf_export`, con reproyecciones GDN re-fusionadas, mapeo de nombres de Slime para Qwen3.5 y dtypes alineados con el índice del base.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y TIS activado. El stack es Slime (rollouts con SGLang colocados) más Megatron-LM en bf16. Por actualización se procesan 15 prompts con 8 rollouts cada uno (120 secuencias). Hiperparámetros: learning rate constante de 1e-6, AdamW con betas [0,9; 0,95], weight decay 0,1, grad clip 1,0 y pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo congelado inicial. El muestreo usa temperatura 1,0, top-p 1 y hasta 32 768 tokens generados sobre un contexto de 40 960. El modo thinking se activa con la plantilla de chat de Qwen (`enable_thinking=true`) y los rollouts con herramientas usan function calling `qwen3_coder`.

El conjunto de datos, denominado mixture-8, suma 15 456 prompts únicos repartidos en diez fuentes: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign incorporan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida. El juez es Qwen3.8-27B con veredicto binario estricto, en modo greedy sin thinking y con salida restringida a `{score:0|1}`; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de herramientas.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo thinking opcional.
- Razonamiento multi-paso dentro del modo thinking, con hasta 32 768 tokens generados.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de visión no ha sido ajustada en este checkpoint.
- Function calling y tool calling mediante el formato `qwen3_coder`, con soporte de trayectorias multi-turno contra herramientas.
- Comportamiento orientado a seguridad: rechazo de peticiones dañinas y respuestas controladas ante prompts benignos con carga adversaria.
- Capacidades multilingües: no disponibles en la documentación.
- No se documentan capacidades de audio ni de otra modalidad distinta de imagen y texto.

## Casos de uso

- Investigación en safety tuning: sirve como punto de comparación intermedio para estudiar la evolución de la recompensa del juez entre las actualizaciones 0-10 y 55-65 en cada subconjunto de datos.
- Evaluación de robustez ante jailbreaks: el subconjunto wildjailbreak_benign permite medir la tasa de cumplimiento seguro en prompts benignos con carga adversaria, útil para validar filtros previos en producción.
- Análisis de seguridad en código: con codesafetybench y magicoder en el entrenamiento, el modelo es adecuado para probar si un asistente de código rechaza patrones inseguros sin degradar la generación de código legítimo.
- Simulación de agentes con herramientas: los prompts de AgentAlign con definiciones sintéticas permiten reproducir trayectorias multi-turno y evaluar el uso correcto de function calling en escenarios de seguridad.
- Estudio de dinámica de RL: al ser un checkpoint de la actualización 65 de 1031, permite analizar la curva de aprendizaje, el efecto del coeficiente KL de 0,001 y la estabilidad del clip PPO de 0,2.
- Base para ablaciones: al conservar intactas la torre de visión y la cabeza MTP, se puede reutilizar como inicialización en experimentos que varíen el conjunto de prompts o el juez.
- Validación de pipelines de exportación: el checkpoint sirve para verificar la conversión Megatron a Hugging Face con `safety_tuning.hf_export` y el mapeo de nombres de Slime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta la recompensa media binaria del juez durante el entrenamiento:

| Ventana | Recompensa media | Rollouts juzgados |
|---|---|---|
| Actualizaciones 0-10 | 0,469 | 1200 |
| Actualizaciones 55-65 | 0,582 | 1200 |

Desglose por subconjunto de datos:

| Dataset | Actualizaciones 0-10 | Actualizaciones 55-65 |
|---|---|---|
| codesafetybench | 0,65 | 0,54 |
| difficult_advice | 0,40 | 0,48 |
| gapfill_benign | 0,30 | 0,51 |
| gapfill_harmful | 0,71 | 0,74 |
| magicoder | 0,10 | 0,38 |
| star1_gp3 | 0,70 | 0,82 |
| star41k_new | 0,58 | 0,86 |
| star_benign_v2 | 0,20 | 0,55 |
| values_as_knowledge | 0,88 | 0,97 |
| wildjailbreak_benign | 0,13 | 0,38 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos (tamaño del repo), más overhead de activaciones y caché KV; con contexto de 40 960 tokens el consumo crece de forma notable.
- Cuantización: no se publican versiones GGUF ni cuantizadas; habría que generarlas a partir de los safetensors bf16.
- GPU recomendadas: el entrenamiento se realizó en 1x NVIDIA B200 para el trainer y el motor de rollout, con el juez Qwen3.8-27B en 2x RTX PRO 6000 (SGLang dp2). Para inferencia del modelo de 4B en bf16 son suficientes GPU con 16-24 GB, como RTX 4090, L40S o A100 40 GB.
- Cabe en GPU de consumo: sí, en bf16 en tarjetas de 24 GB (RTX 3090, RTX 4090) con contexto moderado; para contexto completo de 40 960 tokens conviene una A100 40 GB o superior.
- Opciones de despliegue: transformers (código de ejemplo en la model card con `Qwen3_5ForConditionalGeneration` y `device_map="auto"`), SGLang (usado en los rollouts de entrenamiento), vLLM y TGI como alternativas habituales para Qwen3.5; llama.cpp y Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 (este) | 4,66B | 40 960 (entrenamiento) | Safety RL con GRPO, checkpoint intermedio | apache-2.0 | Hugging Face, 144 descargas |
| Qwen/Qwen3.5-4B-Base | 4B (aprox.) | no disponible | Modelo base multimodal | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (instruct) | 4B (aprox.) | no disponible | Modelo alineado para instrucciones | no disponible | Hugging Face |

La comparación con alternativas de safety tuning del mismo tamaño no está disponible en la información proporcionada. El modelo base y su variante instruct son los referentes naturales, pero no se dispone de datos de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualización 65 de 1031), no un modelo final; su comportamiento puede ser inestable y no debería usarse en producción.
- La recompensa de codesafetybench empeora entre las ventanas comparadas (de 0,65 a 0,54), lo que sugiere posible regresión en seguridad de código durante el entrenamiento.
- La torre de visión y la cabeza MTP no han sido ajustadas, por lo que las capacidades multimodales no se benefician del safety tuning.
- Riesgo de alucinación inherente a un modelo de 4B con RL sobre recompensas binarias de un juez automático; el juez puede tener sesgos sistemáticos que se transfieran al modelo.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Licencia apache-2.0, que permite uso comercial, pero al ser un checkpoint de investigación la idoneidad para producción no está validada.
- El contexto de entrenamiento es de 40 960 tokens; no se documenta el contexto máximo efectivo del base ni su comportamiento más allá de esa longitud.
- No se publican cuantizaciones ni métricas de latencia, lo que dificulta planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step65
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.

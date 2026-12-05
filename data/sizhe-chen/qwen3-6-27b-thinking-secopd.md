# Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD

## Resumen

Qwen3.6-27B-Thinking-SecOPD es un ajuste fino defensivo del modelo multimodal Qwen/Qwen3.6-27B, desarrollado por Yibo Peng, Long Lian, David Wagner y Sizhe Chen (University of California, Berkeley). El modelo aplica SecOPD (Secure On-Policy Distillation), una receta de destilación on-policy que proporciona retroalimentación a nivel de token durante el ajuste defensivo, combinada con entrenamiento adversarial offline sobre inyecciones de prompt optimizadas. El objetivo es mitigar ataques de inyección de prompt en agentes basados en LLM sin degradar la utilidad benigna.

El problema que aborda es concreto: los LLM integrados en agentes leen datos no confiables (correos, documentos, páginas web) y pueden ser manipulados mediante instrucciones inyectadas. Los defensores previos, como Meta-SecAlign, entrenados con pérdida DPO, seguían mostrando tasas de éxito de ataque (ASR) cercanas al 100% frente a inyecciones adaptativas. Este checkpoint reporta un ASR del 9,0% frente a PISmith y del 8,8% en AgentDojo ASR@800 bajo el ataque AttackerMovesSecond, frente al 78,8% de Meta-SecAlign.

El modelo tiene 27.781.427.952 parámetros en BF16, conserva el codificador visual de Qwen3.6 y está pensado para inferencia en modo razonamiento (thinking habilitado). Se distribuye con licencia Apache 2.0 y pesos safetensors compatibles con transformers. Es relevante ahora porque la inyección de prompt está catalogada como la principal amenaza para agentes de IA, y este checkpoint ofrece una defensa entrenada contra ataques adaptativos fuertes con una pérdida de utilidad que los autores califican de no apreciable en nueve benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.6, tag `qwen3_5`), con codificador visual |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el repo ocupa 55,6 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, adaptador LoRA rank-128 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-27B, un transformer multimodal con torre de visión, y conserva tanto el codificador visual como la capacidad de razonamiento en modo thinking. Sobre esa base se fusiona un adaptador LoRA de rango 128 entrenado con la receta SecOPD. La innovación central es la señal de entrenamiento: en lugar de pérdidas a nivel de secuencia (DPO o GRPO), SecOPD puntúa cada token del rollout generado ante una entrada inyectada usando el modelo de inicialización evaluado sobre la entrada limpia correspondiente. Esto permite al modelo identificar qué tokens concretos son inseguros, en lugar de tratar toda la salida por igual.

El entrenamiento combina destilación on-policy con entrenamiento adversarial offline sobre inyecciones optimizadas. El conjunto de datos es Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset, que contiene inyecciones optimizadas generadas durante el entrenamiento adversarial de Llama-3.1-8B-Instruct (best@240). Esta es la variante de datos optimizados de SecOPD; la receta original del paper emplea inyecciones simuladas sin optimizar. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases adicionales de RLHF o DPO sobre el checkpoint final. El checkpoint está diseñado para inferencia con `enable_thinking=True`; para el modo sin razonamiento existe la variante Qwen3.6-27B-Instruct-SecPO.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con etiquetas think para separar el razonamiento de la respuesta final.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del codificador visual de Qwen3.6-27B.
- Razonamiento multi-paso y flujos agénticos, con resistencia a instrucciones inyectadas en datos externos.
- Tool calling y function calling en entornos agénticos; los autores evalúan explícitamente esta capacidad en AgentDojo.
- Capacidades matemáticas y de ciencia, evaluadas en los nueve benchmarks de utilidad benigna citados.
- Seguimiento de instrucciones (instruction following) preservado tras el ajuste defensivo.
- Capacidades multilingües: la model card declara únicamente inglés.
- Capacidad de seguridad especial: defensa frente a inyecciones de prompt adaptativas, incluyendo ataques PISmith y AttackerMovesSecond.

## Casos de uso

- Agentes que leen correo electrónico: el modelo puede procesar mensajes externos y resistir instrucciones maliciosas embebidas en el cuerpo del correo, con un ASR del 8,8% en AgentDojo bajo AttackerMovesSecond, lo que lo hace adecuado como capa de decisión en asistentes de bandeja de entrada.
- Automatización de navegación web y extracción de datos: al tratar contenido de páginas no confiables, la defensa reduce el riesgo de que un texto inyectado redirija las acciones del agente hacia tareas del atacante.
- Procesamiento de documentos con visión: gracias a la torre visual, puede analizar capturas, PDF escaneados o imágenes con texto y mantener la robustez frente a inyecciones incrustadas en el contenido visual.
- Pipelines de RAG sobre fuentes heterogéneas: integrado como generador final, filtra instrucciones inyectadas en los fragmentos recuperados antes de ejecutar acciones o generar respuestas.
- Asistentes de soporte con acceso a herramientas: el tool calling evaluado en AgentDojo permite desplegarlo en flujos donde el modelo invoca APIs internas tras leer tickets o conversaciones de usuario potencialmente contaminados.
- Evaluación de seguridad y red teaming: sirve como referencia defendida para comparar recetas (Meta-SecAlign, SecPO, SecOPD) en experimentos de ASR con ataques adaptativos.
- Moderación de contenido generado por terceros: puede analizar texto e imágenes de entrada y señalar intentos de manipulación antes de que lleguen a otro modelo del sistema.

## Benchmarks y rendimiento

Los datos disponibles en la model card y en los resúmenes de los papers permiten esta comparación de tasas de éxito de ataque (ASR, menor es mejor):

| Evaluacion | Modelo | ASR |
|---|---|---|
| PISmith (inyeccion adaptativa SoTA) | Qwen3.6-27B-Thinking-SecOPD | 9,0% |
| PISmith (inyeccion adaptativa SoTA) | Meta-SecAlign (SoTA previo) | 94,0% |
| AgentDojo ASR@800, ataque AttackerMovesSecond | SecPO + AT Qwen3.6-27B | 8,8% |
| AgentDojo ASR@800, ataque AttackerMovesSecond | Meta-SecAlign | 78,8% |
| Agentic tool calling (dominio no visto) | SecOPD | 4,7% |
| Agentic tool calling (dominio no visto) | Meta-SecAlign | 5,5% |

Los papers indican ademas que el entrenamiento adversarial reduce el ASR entre 1,5 y 14,5 veces frente a Meta-SecAlign en tres ataques adaptativos SoTA, y que la pérdida SecPO reduce el ASR entre 2,4 y 4,6 veces adicionales frente a usar pérdida DPO. La utilidad benigna se mantiene sin reducción apreciable en nueve benchmarks que cubren tool calling agéntico, seguimiento de instrucciones, ciencia y matemáticas. No se publican en la información disponible valores concretos de MMLU, HumanEval o GSM8K para este checkpoint.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para inferencia cómoda.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU con tensor parallelism.
- En GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB). Sería necesario cuantizar a 8 o 4 bits, y no se documentan en la información disponible cuantizaciones publicadas ni su impacto en la defensa.
- Opciones de despliegue: transformers (librería declarada), con compatibilidad de endpoints; vLLM, TGI o llama.cpp no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles. El modo thinking incrementa el número de tokens generados y, por tanto, la latencia frente al modo instruct.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Defensa frente a inyeccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-Thinking-SecOPD | 27,78 mil millones | no disponible | ASR 9,0% en PISmith; 8,8% en AgentDojo | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-Instruct-SecPO | 27,78 mil millones (base) | no disponible | SecPO con datos optimizados, modo sin thinking | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-Instruct-Meta-SecAlign | 27,78 mil millones (base) | no disponible | ASR 94,0% en PISmith | Apache 2.0 | Hugging Face |
| Qwen3.6-27B (base) | 27,78 mil millones | no disponible | sin defensa especifica | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Qwen3.6 porque la información disponible no incluye datos de modelos de otros fabricantes con defensa equivalente. El checkpoint SecOPD es el que reporta menor ASR de la familia en los ataques citados.

## Limitaciones y advertencias

- El ajuste defensivo se entrena contra un conjunto concreto de ataques optimizados; ataques adaptativos nuevos o no representados en el entrenamiento pueden evadir la defensa, como muestran los ASR residuales del 9,0% y 8,8%.
- Riesgo de alucinación inherente al modelo base Qwen3.6-27B; la defensa no lo elimina.
- Idiomas: la model card declara solo inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada en la información disponible; conviene verificar la del modelo base antes de desplegarlo en flujos con entradas largas.
- El checkpoint está pensado para `enable_thinking=True`; usarlo con thinking deshabilitado puede degradar tanto la seguridad como la utilidad, y para ese caso los autores remiten a la variante Instruct-SecPO.
- La licencia Apache 2.0 permite uso comercial, pero queda sujeta a las condiciones del modelo base Qwen3.6-27B; conviene revisar los términos de Qwen.
- No se documentan cuantizaciones oficiales ni su efecto sobre la robustez frente a inyecciones; cuantizar puede alterar el comportamiento defensivo.
- El repositorio tiene pocas descargas (152) y ningún like en el momento de la consulta, lo que limita la evidencia de uso en producción por terceros.
- Los resultados de seguridad provienen de los papers de los propios autores; no se han reproducido de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset
- Variante sin thinking: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Variante Meta-SecAlign: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-Meta-SecAlign
- Paper SecOPD: https://arxiv.org/abs/2608.21500
- Paper SecPO: https://arxiv.org/abs/2610.41998
- Tabla 6 del paper SecPO: https://arxiv.org/html/2610.41998v1#S4.T6
- Codigo SecPO: https://github.com/Sizhe-Chen/SecPO
- Codigo SecOPD: https://github.com/pppyb/SecOPD
- Autor Yibo Peng: https://pppyb.github.io/
- Autor Long Lian: https://tonylian.com/
- Autor David Wagner: https://people.eecs.berkeley.edu/~daw/
- Autor Sizhe Chen: https://sizhe-chen.github.io/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

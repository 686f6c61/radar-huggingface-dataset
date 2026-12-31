# Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD

## Resumen
Qwen3.6-27B-Thinking-SecOPD es un fine-tuned defensivo derivado de Qwen/Qwen3.6-27B, desarrollado por Yibo Peng, Long Lian, David Wagner y Sizhe Chen, que aplica destilación on-policy (SecOPD) sobre inyecciones de prompt optimizadas contaminadas Adversarialmente. El modelo resuelve el problema de seguridad de agentes LLM frente a inyecciones de prompt adaptativas, que alcanzan tasas de éxito (ASR) cercanas al 100 % en defensas previas como Meta-SecAlign. Es relevante porque introduce una señal de entrenamiento a nivel de token en lugar de una señal de secuencia, logrando un ASR del 9,0 % frente a PISmith frente al 94,0 % de Meta-SecAlign, sin reducir la utilidad benigna en nueve benchmarks.

El checkpoint contiene una LoRA de rango 128 fusionada sobre los pesos BF16 del modelo base, conservando el codificador de visión. Está entrenado específicamente para inferencia en modo razonamiento (thinking habilitado) y soporta entrada imagen-texto. Su licencia Apache 2.0 permite uso comercial siguiendo las condiciones del modelo base Qwen3.6-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.6-27B) con LoRA rango 128 fusionada; codificador de visión preservado |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos liberados en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 55,6 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.6-27B, un transformer multimodal de 27,8 B de parametros con capacidad de entrada imagen-texto y modo thinking. El ajuste se realiza mediante SecOPD (Secure On-Policy Distillation), una receta que sustituye la señal a nivel de secuencia de DPO/GRPO por una retroalimentación a nivel de token: dado un ejemplo con inyección, el modelo genera un rollout y cada token se puntúa con el modelo de inicialización condicionado sobre la entrada limpia correspondiente. Con esa señal más fina se aprende con precisión qué tokens concretos son inseguros.

El entrenamiento combina destilación on-policy con entrenamiento adversarial offline sobre inyecciones optimizadas; estas inyecciones provienen del trainset `Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset`, generado durante el entrenamiento adversarial de Llama-3.1-8B-Instruct. Se trata de la variante "optimized-data" de SecOPD; la receta original de SecOPD emplea inyecciones simuladas sin optimizar. El checkpoint incluye una LoRA de rango 128 fusionada y mantiene el codificador de visión del modelo base. El número exacto de tokens de entrenamiento, la composición del dataset y la existencia de etapas adicionales de RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento con modo thinking (etiquetas think); entrenado para inferencia con thinking habilitado (`enable_thinking=True`).
- Procesamiento multimodal imagen-texto al conservar el codificador de visión del modelo base.
- Robustez frente a inyecciones de prompt en dominios vistos y no vistos en entrenamiento (incluido tool calling agéntico).
- Respuesta a ataques adaptativos de vanguardia (PISmith) con ASR del 9,0 %.
- Soporte de uso agéntico y multi-paso (AgentDojo, flujos con herramientas).
- Idiomas: inglés.
- Preservación de utilidad benigna en benchmarks de instrucciones, ciencia, matemáticas y tool calling.
- No dispone de una variante thinking deshabilitado en este mismo repo; para ese caso se indica Qwen3.6-27B-Instruct-SecPO.

## Casos de uso
- Agentes que leen correo, documentos o webs no confiables: el modelo reduce drásticamente el ASR ante inyecciones adaptativas (8,8 % frente a 78,8 % de Meta-SecAlign en AgentDojo bajo AttackerMovesSecond), por lo que resulta adecuado como capa de decisión en pipelines de automatización expuestos a contenido externo.
- Asistentes corporativos con tool calling: mantiene utilidad benigna en tareas de llamada a herramientas mientras bloquea instrucciones inyectadas en datos recuperados, integrándose como modelo de razonamiento en backends de agentes.
- Análisis de documentos con imágenes: al conservar el codificador de visión puede procesar capturas, facturas o pantallas y simultáneamente resistir inyecciones incrustadas en el texto extraído.
- Evaluación de seguridad de pipelines LLM: sirve como modelo de referencia defendido al comparar ASR en pruebas internas de red teaming (PISmith, SEP, AgentDojo) frente a checkpoints DPO como Meta-SecAlign o SecPO.
- Automatización de back-office (extracción, resumen, clasificación) sobre fuentes externas: el modelo puede operar con contexto largo del base Qwen3.6-27B en modo thinking para razonamiento estructurado, manteniendo robustez ante instrucciones maliciosas.
- Investigación en defensas para LLM: al ser un checkpoint abierto bajo Apache 2.0 con LoRA fusionada, permite reproducir y extender SecOPD y comparar con las variantes SecPO y Meta-SecAlign publicadas en el mismo repositorio.

## Benchmarks y rendimiento
Los datos publicados en la model card se centran en seguridad (ASR) y utilidad benigna:

| Evaluacion | Resultado | Referencia / comparativa |
|---|---|---|
| PISmith ASR (ataque adaptativo SoTA) | 9,0 % | Meta-SecAlign: 94,0 % |
| AgentDojo ASR@800 (AttackerMovesSecond) | 8,8 % | Meta-SecAlign: 78,8 % (modelo Qwen3.6-27B SecPO + AT) |
| Reduccion de ASR frente a Meta-SecAlign (SecPO + AT) | 1,5–14,5× | Tres ataques adaptativos SoTA |
| Reduccion adicional con loss SecPO vs. DPO | 2,4–4,6× | Misma configuración |
| Utilidad benigna | Sin reducción apreciable | Nueve benchmarks (tool calling, instrucciones, ciencia, matematicas) |
| SEP Genetic (thinking-off) | Reportado en Tabla 6 del paper SecPO | No se incluye el valor numerico en la informacion proporcionada |
| SEP PISmith (thinking-off) | Reportado en Tabla 6 del paper SecPO | No se incluye el valor numerico en la informacion proporcionada |

Los resultados de MMLU, HumanEval, GSM8K y benchmarks de visión no se han publicado en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 27,8 B de parametros en BF16 el peso completo requiere aproximadamente 55,6 GB, por lo que la inferencia en BF16 no cabe en GPU consumer.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamaño, un modelo de ~28 B en BF16 requiere GPUs de clase A100/H100 de 80 GB (o configuraciones multi-GPU), aunque estos valores son estimaciones no publicadas por el autor.
- Cabe en GPU consumer: no con pesos BF16 completos; sería necesario cuantizar a 4-8 bits, cuyos formatos no están confirmados en la información disponible.
- Opciones de despliegue: transformers (pipeline image-text-to-text); endpoints compatibles según los tags del Hub; el resto de servidores (vLLM, llama.cpp, Ollama, TGI) no se documentan en la información disponible.
- Latencia y throughput: no disponibles; el uso de thinking habilitado (`enable_thinking=True`) añade tokens de razonamiento y reduce el throughput respecto a modo thinking-off.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-Thinking-SecOPD (este) | ~27,8 B | No disponible | PISmith ASR 9,0 %; AgentDojo ASR@800 8,8 % | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-Instruct-SecPO | ~27,8 B (mismo base) | No disponible | Variante thinking-off; resultados en Tabla 6 de SecPO | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-Instruct-MetaSecAlign | ~27,8 B (mismo base) | No disponible | PISmith ASR ~94,0 % (Meta-SecAlign) | Apache 2.0 | Hugging Face |
| Qwen3.6-27B (base) | ~27,8 B | No disponible | Sin defensa específica | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct-SecPO / MetaSecAlign | 8 B | No disponible | Defensas escaladas a 8 B | Llama 3.1 Community | Hugging Face |

## Limitaciones y advertencias
- Entrenado únicamente en inglés y evaluado principalmente en inglés; el comportamiento en otros idiomas no está documentado.
- Requiere thinking habilitado (`enable_thinking=True`); usarlo sin modo razonamiento invalida las garantías de seguridad medidas, que se obtuvieron en ese modo salvo las filas SEP Genetic y SEP PISmith.
- Ataques adversativos adaptativos muy potentes pueden seguir logrando un ASR residual (~9 % en PISmith, 8,8 % en AgentDojo), por lo que la defensa no es absoluta.
- El modelo se entrenó con inyecciones optimizadas generadas en el entrenamiento adversarial de Llama-3.1-8B-Instruct, lo que introduce un sesgo hacia la distribución de ese generador de ataques.
- Riesgo de alucinación no cuantificado en la información disponible; el modo thinking puede aumentar los tokens generados y el coste computacional.
- Uso comercial permitido por Apache 2.0, sujeto a las condiciones aplicables al modelo base Qwen3.6-27B.
- La longitud de contexto efectiva no se especifica en la model card; no debe asumirse la del modelo base sin verificarla.
- No se publican benchmarks estándar de calidad (MMLU, HumanEval, GSM8K), por lo que no se puede verificar el impacto real en tareas generales más allá de la afirmación de "sin reducción apreciable en utilidad benigna".

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset
- Paper SecOPD (arXiv:2608.21500): https://arxiv.org/abs/2608.21500
- Paper SecPO (arXiv:2610.41998): https://arxiv.org/abs/2610.41998 y https://arxiv.org/html/2610.41998v1#S4.T6
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Variante thinking-off SecPO: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Variante Meta-SecAlign (Qwen3.6-27B): https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign
- Autores: https://pppyb.github.io/, https://tonylian.com/, https://people.eecs.berkeley.edu/~daw/, https://sizhe-chen.github.io/

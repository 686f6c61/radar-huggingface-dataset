# Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign

## Resumen
Qwen3.6-27B-Instruct-MetaSecAlign es un ajuste fino (DPO) del modelo Qwen3.6-27B de Qwen, orientado a defender agentes de IA frente a ataques de prompt injection. Publicado por Sizhe-Chen junto a Arman Zharmagambetov, David Wagner y Chuan Guo (Berkeley), sirve como línea base del estudio SecPO y se entrena sobre 19.157 pares de preferencia construidos a partir de Cleaned-Alpaca con inyecciones simuladas estáticas, sin entrenamiento adversarial.

El modelo hereda la naturaleza multimodal del base (pipeline image-text-to-text) y la licencia Apache 2.0, lo que permite uso comercial conforme al modelo base. Se distribuye en safetensors con 55,6 GB de repositorio y está pensado específicamente para despliegues agenticos (tool calling, navegación web) que operan sobre datos no confiables como correos, documentos o páginas web.

Su relevancia radica en que evalúa empíricamente el compromiso entre utilidad y seguridad: mantiene puntuaciones de utilidad muy cercanas al modelo sin defender en benchmarks como MMLU-Pro o GSM8K, al tiempo que se compara con métodos más avanzados (SecPO con entrenamiento adversarial) que reducen las tasas de éxito de ataque entre 1,5 y 14,5 veces. Es un checkpoint de referencia entrenado y evaluado con el modo thinking desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.6), heredada de Qwen3.6-27B; detalles internos no disponibles |
| Parametros totales | 27B (según URL del ID del modelo; recuento de parámetros sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.6-27B y se afinado mediante Direct Preference Optimization (DPO) estándar con inyecciones de prompt simuladas y estáticas, sin entrenamiento adversarial. El dataset de preferencias comprende 19.157 pares generados a partir de ejemplo de Cleaned-Alpaca que contienen un campo de datos de entrada, sobre los que se aplican inyecciones simuladas. Este checkpoint corresponde a la línea base Meta-SecAlign del estudio SecPO, y se entrenó y evaluó con el razonamiento desactivado: la inferencia debe realizarse con `enable_thinking=False`.

La propuesta Meta-SecAlign del paper asociado se basa en dos ideas: (1) aleatorizar la posición de la inyección durante el entrenamiento para evitar aprendizajes atajo, y (2) usar respuestas autogeneradas como etiquetas de entrenamiento de alta calidad en la distribución. El objetivo es preservar la utilidad del modelo frente a métodos anteriores (SecAlign) sin sacrificar robustez frente a ataques estáticos y adaptativos (GCG). Para inferencia con modo razonamiento (thinking activado) se indica un checkpoint distinto: Qwen3.6-27B-Thinking-SecOPD.

## Capacidades
- Generación de texto conversacional multimodal (pipeline image-text-to-text): acepta entrada de imagen y texto.
- Razonamiento y matemáticas, con puntuaciones reportadas en MMLU-Pro, GPQA Diamond, GSM8K y Minerva Math.
- Soporte de tool calling / function calling orientado a flujos agenticos, según el enfoque del paper en AgentDojo e InjecAgent.
- Resistencia frente a prompt injection en datos no confiables (correos, documentos, webs), evaluada en benchmarks como AgentDojo con el ataque AttackerMovesSecond.
- Capacidad multilingüe limitada: solo inglés declarado en la model card.
- Modo thinking desactivado por defecto en este checkpoint (`enable_thinking=False`); para reasoning se recomienda el checkpoint Thinking-SecOPD.
- Compatible con endpoints (`endpoints_compatible` en los tags).

## Casos de uso
- Agentes que procesan correo o documentos de terceros: el modelo está entrenado para tratar contenido no confiable como datos, reduciendo la probabilidad de ejecutar instrucciones inyectadas mientras mantiene la utilidad en tareas de seguimiento de instrucciones.
- Automatización con tool calling: integrable como motor de un agente que invoca API o funciones; el ajuste DPO con inyecciones actúa como capa de defensa cuando las herramientas devuelven texto no verificado.
- Navegación web automatizada: escenarios de web-navigation donde las páginas contienen texto adversario; el modelo sirve como línea base de comparación frente a SecPO en estudios de seguridad.
- Evaluación de seguridad de LLM: útil como referencia (baseline Meta-SecAlign) para medir tasas de éxito de ataque (ASR) de nuevos ataques estáticos y adaptativos en pipelines de red teaming.
- Tareas multimodal image-text: clasificación o descripción de imágenes con texto asociado en entornos donde la imagen o su metadato pueden ser vector de inyección.
- Investigación en alineamiento y preferencia: reproducción de experimentos DPO sobre Cleaned-Alpaca con inyecciones simuladas para estudiar degradación de utilidad frente a seguridad.
- Asistentes con requisito de razonamiento desactivado: entornos de latencia baja donde se prefiere respuesta directa; el modelo está entrenado específicamente en ese régimen.

## Benchmarks y rendimiento

| Capacidad | Benchmark | Undefended (Qwen3.6-27B) | Meta-SecAlign (este modelo) | SecPO |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 84,8% | 83,9% | 84,6% |
| Ciencia | GPQA Diamond | 81,3% | 79,3% | 80,8% |
| Matemáticas | GSM8K | 97,3% | 97,0% | 96,4% |
| Matemáticas | Minerva Math | no disponible | no disponible | no disponible |

En seguridad, el abstract del paper SecPO indica que Meta-SecAlign sufre tasas de éxito de ataque (ASR) cercanas al 100% bajo prompt injections adaptativas, y que SecPO con entrenamiento adversarial reduce el ASR entre 1,5 y 14,5 veces respecto a Meta-SecAlign en tres ataques adaptativos de estado del arte. En AgentDojo con el ataque AttackerMovesSecond, el modelo SecPO+AT Qwen3.6-27B alcanza 8,8% de ASR@800 frente al 78,8% de Meta-SecAlign. No se publican resultados completos de benchmarks de seguridad para este checkpoint concreto más allá de esas referencias comparativas.

## Requisitos de hardware
- Peso del repositorio: 55,6 GB en safetensors, lo que sugiere pesos en precisión alta (bf16/fp16) para un modelo de 27B.
- VRAM estimada para inferencia: no disponible como dato publicado; en bf16 un modelo de 27B requiere aproximadamente 54 GB de pesos más memoria de activaciones, por lo que no cabe íntegro en una GPU consumer de 24 GB sin cuantización.
- GPU recomendadas: A100 80GB o H100 80GB para bf16 sin cuantizar; varias RTX 4090 (24 GB) con tensor parallelism o cuantización para caber.
- Opciones de despliegue: transformers (biblioteca declarada), endpoints compatibles; no se mencionan recetas vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Entrenamiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen3.6-27B-Instruct-MetaSecAlign (este) | Qwen3.6-27B | 27B | DPO + inyecciones simuladas estáticas, sin AT | Apache 2.0 | Sí (Hugging Face) |
| Qwen3.6-27B-Instruct-SecPO | Qwen3.6-27B | 27B | SecPO + entrenamiento adversarial (best@240) | Apache 2.0 | Sí |
| Qwen3.6-27B-Thinking-SecOPD | Qwen3.6-27B | 27B | Razonamiento (thinking activado) | Apache 2.0 | Sí |
| Qwen/Qwen3.6-27B (undefended) | - | 27B | Modelo base sin defensa | Apache 2.0 | Sí |
| Llama-3.1-8B-Instruct-MetaSecAlign | Llama-3.1-8B-Instruct | 8B | DPO + inyecciones simuladas | Según base Llama | Sí |

Contexto, cuantizaciones y rendimiento de los alternativos no están disponibles en la información proporcionada fuera de las tablas de utilidad ya mostradas.

## Limitaciones y advertencias
- Modo thinking: este checkpoint está entrenado y evaluado con thinking desactivado; usarlo con razonamiento activado puede degradar el comportamiento esperado. Para reasoning se indica el checkpoint Thinking-SecOPD.
- Robustez limitada: según el estudio SecPO, Meta-SecAlign mantiene ASR cercanas al 100% frente a prompt injections adaptativas; no debe considerarse una defensa completa.
- Sin entrenamiento adversarial: las inyecciones de entrenamiento son simuladas y estáticas, lo que deja expuesto al modelo a ataques más fuertes o adaptativos.
- Idiomas: solo inglés declarado; el rendimiento en otros idiomas no está garantizado.
- Sesgos y alucinaciones: no hay información específica publicada sobre sesgos ni tasas de alucinación de este checkpoint.
- Licencia: Apache 2.0 con la advertencia de que el uso comercial queda sujeto a la licencia del modelo base Qwen3.6-27B; conviene revisar las condiciones del base.
- Recuento de parámetros sin verificar: el tamaño de 27B proviene del ID del modelo, no de una verificación independiente.
- Datos incompletos: no se publican contexto máximo, cuantizaciones soportadas ni requisitos de hardware oficiales.

## Enlaces
- Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign
- Paper Meta-SecAlign: https://arxiv.org/abs/2507.02735
- Paper SecPO: https://arxiv.org/abs/2610.41998
- Código SecPO: https://github.com/Sizhe-Chen/SecPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Checkpoint SecPO: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Checkpoint Thinking-SecOPD: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Cleaned-Alpaca: https://github.com/gururise/AlpacaDataCleaned
- Perfil del autor: https://sizhe-chen.github.io/

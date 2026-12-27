# Proplayer079928/Qwen3-Coder-Next

## Resumen

Qwen3-Coder-Next es un modelo de lenguaje de pesos abiertos diseñado específicamente para agentes de programación y desarrollo local. Desarrollado por el equipo Qwen (Alibaba), se publica en el Hub bajo la cuenta Proplayer079928, con licencia Apache 2.0 y referencia de licencia al repositorio oficial de Qwen. Su propuesta principal es una arquitectura híbrida Mixture-of-Experts con 80.000 millones de parámetros totales y solo 3.000 millones activos, lo que equilibra una calidad comparable a modelos con 10-20 veces más parámetros activos con un coste de despliegue mucho menor.

El modelo combina capas Gated DeltaNet (atención lineal) con capas Gated Attention clásica, alternadas en un diseño de 48 capas, lo que le permite operar con una longitud de contexto nativa de 262.144 tokens. Está entrenado para razonamiento de horizonte largo, uso avanzado de herramientas y recuperación de fallos de ejecución, lo que lo hace adecuado para integrarse en IDE y plataformas CLI tipo Claude Code, Qwen Code, Qoder, Kilo, Trae o Cline mediante plantillas de scaffold adaptables.

Su relevancia inmediata radica en que reproduce en un modelo local un comportamiento propio de agentes de código: llamadas a herramientas con parser específico (`qwen3_coder`), contexto de 256K y soporte de servidores compatibles con OpenAI a través de SGLang y vLLM. No dispone de modo de razonamiento explícito: solo genera en modo no-think, sin bloques de etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM híbrido: Gated DeltaNet (atención lineal) y Gated Attention, con Mixture-of-Experts en cada bloque |
| Parametros totales | 80.000 millones (79.000 millones sin embeddings; 79.674.391.296 según metadatos del Hub) |
| Parametros activos | 3.000 millones |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | No disponible en la información proporcionada; se menciona soporte de llama.cpp, Ollama, LMStudio, MLX-LM y KTransformers para uso local |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Detalles adicionales de la arquitectura, según la model card:

| Componente | Valor |
|---|---|
| Dimension oculta | 2048 |
| Numero de capas | 48 |
| Disposicion híbrida | 12 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)) |
| Cabezas de atención (Gated Attention) | 16 para Q, 2 para KV; dimensión de cabeza 256; RoPE 64 |
| Cabezas de atención lineal (Gated DeltaNet) | 32 para V, 16 para QK; dimensión de cabeza 128 |
| Mezcla de expertos | 512 expertos, 10 activados, 1 compartido, dimensión intermedia 512 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida en la que se intercalan bloques de Gated DeltaNet, una forma de atención lineal con estado recurrente, con bloques de Gated Attention clásica con RoPE. Cada bloque incluye una capa MoE con 512 expertos, de los que se activan 10 más un experto compartido, con dimensión intermedia de 512 por experto. El layout concreto es de 12 repeticiones de la secuencia 3x (Gated DeltaNet -> MoE) seguida de 1x (Gated Attention -> MoE), según indica la model card. Este diseño busca mantener una ventana nativa de 262.144 tokens sin el coste cuadrático de la atención completa al usar atención lineal en la mayoría de las capas.

El modelo pasa por dos fases de entrenamiento: preentrenamiento y post-entrenamiento. La model card menciona una "receta de entrenamiento elaborada" orientada a capacidades agénticas, pero no detalla el número de tokens, la composición del corpus ni si se aplicaron técnicas concretas de RLHF, DPO u otras tareas de alineamiento. Tampoco se documentan innovaciones como decodificación especulativa en la información disponible. El modelo opera exclusivamente en modo no-think y no emite bloques con etiquetas think, sin necesidad de pasar `enable_thinking=False` como ocurría en versiones anteriores de Qwen3.

## Capacidades

- Generación de código y razonamiento de horizonte largo, con foco declarado en tareas de programación agéntica.
- Llamada a herramientas (tool calling / function calling) con parser dedicado `qwen3_coder` en SGLang y vLLM.
- Operación como agente multi-paso con recuperación de fallos de ejecución, según la model card.
- Adaptación a plantillas de andamiaje (scaffold) para integrarse en IDE y CLIs como Claude Code, Qwen Code, Qoder, Kilo, Trae y Cline.
- Contexto largo de 262.144 tokens para manejar repositorios extensos, historiales de conversación y códigos completos.
- Compatibilidad con endpoints OpenAI a través de SGLang (>=0.5.8) y vLLM (>=0.15.0).
- Ejecución local mediante Ollama, LMStudio, MLX-LM, llama.cpp y KTransformers, según la model card.
- Capacidades multilingües: no detalladas (idiomas soportados no disponibles).
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de visión o audio documentadas.

## Casos de uso

- Asistente de programación integrado en IDE: el modelo puede recibir el contexto del repositorio abierto y generar ediciones propuestas usando su ventana de 262.144 tokens y sus herramientas de edición de ficheros, con la ventaja de un coste de inferencia bajo por sus 3.000 millones de parámetros activos.
- Agente de línea de comandos (CLI): integrable en herramientas tipo Claude Code o Qwen Code como motor de razonamiento y ejecución de herramientas, con recuperación de errores de ejecución cuando un comando falla.
- Automatización de tareas de refactorización a gran escala: al soportar contexto de 256K tokens puede cargar módulos completos o varios ficheros relacionados y aplicar cambios coherentes en una sola pasada, reduciendo idas y vueltas con el IDE.
- Revisión de código y triaje de errores en CI/CD: el modelo puede analizar trazas de fallos, ficheros modificados y logs de compilación, y proponer parches mediante llamadas a herramientas expuestas por el pipeline.
- Generación de pruebas unitarias sobre proyectos existentes: con parser de tool calling puede invocar scripts de ejecución de pruebas y verificar sus resultados en un bucle multi-paso, ajustando las pruebas según los fallos detectados.
- Atención a desarrolladores con contexto de documentación: el modelo puede cargar documentación técnica y responder consultas con referencias concretas, aprovechando el contexto de 256K para incluir manuales enteros.
- Delegación de tareas en local sin conexión: gracias al soporte mencionado de llama.cpp, Ollama y LMX-LM, se puede desplegar en máquinas de desarrollo personales o servidores internos sin exponer datos de código a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card incluye dos imágenes de resultados (una de benchmarks generales y otra específica de SWE-bench Pro) alojadas en un CDN de Qwen, pero los valores no están transcritos en el texto proporcionado, por lo que no se presentan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no está indicada en la información proporcionada. Como orientación derivada del tamaño (79.674.391.296 parámetros), en precisión nativa fp16 serían necesarios del orden de 160 GB de VRAM, mientras que quantizaciones de 8 bits rondarían 80 GB y las de 4 bits aproximadamente 40 GB. Este cálculo no consta en la model card y debe tomarse solo como referencia práctica.
- GPU recomendadas: la configuración de ejemplo de SGLang y vLLM usa `--tp-size 2` o `--tensor-parallel-size 2` (aunque un comentario menciona 4 GPUs en la descripción), lo que sugiere despliegue multi-GPU con al menos dos aceleradores de alta capacidad de memoria. No se listan modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: no confirmado. El modelo card sugiere usar herramientas como Ollama, llama.cpp y LMX-LM para uso local, lo que abre la puerta a quantizaciones agresivas en GPU de consumo, pero no se aportan cifras de memoria verificadas.
- Opciones de despliegue: SGLang >=0.5.8 con `--tool-call-parser qwen3_coder`, vLLM >=0.15.0 con `--enable-auto-tool-choice --tool-call-parser qwen3_coder`,transformers con `AutoModelForCausalLM.from_pretrained`, y herramientas locales (llama.cpp, Ollama, LMStudio, MLX-LM, KTransformers).
- Latencia y throughput: no disponibles en la información proporcionada.
- Advertencia de la model card: si el servidor no arranca o se produce OOM, reducir la longitud de contexto a un valor más bajo, como 32768.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-Next (esta ficha) | 80B | 3B | 262.144 | Apache 2.0 | Hub de Hugging Face, SGLang, vLLM, formato safetensors |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No dispongo de datos de modelos comparables en la información proporcionada, por lo que la comparación se limita a esta fila. El modelo se posiciona, según la model card, frente a modelos con "10-20 x más parámetros activos", sin nombrar alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la model card no incluye una evaluación específica.
- Idiomas soportados: no disponibles. El entrenamiento parece orientado a código y a inglés técnico, pero no se confirma.
- Contexto: la ventana nativa es de 262.144 tokens, pero la model card advierte explícitamente de posibles fallos de arranque y OOM, recomendando bajar a 32768 si es necesario.
- Licencia: Apache 2.0 permite uso comercial, pero el enlace de licencia apunta al repositorio Qwen/Qwen3-Coder-Next, no al Hub de Proplayer079928; conviene verificar la procedencia de los pesos antes de producción.
- Modo de razonamiento: el modelo solo funciona en modo no-think; si el pipeline del usuario espera bloques con etiquetas think, habrá que adaptar los prompts.
- Repositorio: la cuenta publicadora (Proplayer079928) es distinta de la oficial (Qwen). Procede comprobar trazabilidad y verificar el hash/origen de los pesos en producción.
- Compatibilidad de servidores: SGLang y vLLM requieren versiones concretas (0.5.8 y 0.15.0 respectivamente), lo que limita entornos antiguos.
- Longitud de contexto alta: usar 256K completos exige memoria muy superior a la del despliegue con 32K; habrá que planificar la infraestructura en concordancia.
- No constan benchmarks numéricos publicados en el texto de esta ficha, por lo que no se deben citar cifras de rendimiento sin consultar las imágenes enlazadas en la model card.

## Enlaces

- Hugging Face (repositorio de esta ficha): https://huggingface.co/Proplayer079928/Qwen3-Coder-Next
- Repositorio oficial referenciado en la licencia: https://huggingface.co/Qwen/Qwen3-Coder-Next/blob/main/LICENSE
- Blog oficial: https://qwen.ai/blog?id=qwen3-coder-next
- GitHub de Qwen3-Coder: https://github.com/QwenLM/Qwen3-Coder
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- SGLang: https://github.com/sgl-project/sglang y documentación de instalación https://docs.sglang.ai/get_started/install.html
- vLLM: https://github.com/vllm-project/vllm y documentación https://docs.vllm.ai/en/stable/getting_started/installation/index.html
- Imagen de benchmarks: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3-Coder-Next/benchmarks.png
- Imagen de SWE-bench Pro: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3-Coder-Next/swebench_pro.png

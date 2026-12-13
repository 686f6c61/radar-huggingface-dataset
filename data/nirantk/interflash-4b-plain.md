# nirantk/interflash-4B-plain

## Resumen

Interflash-4B-plain es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario nirantk en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. El repositorio contiene únicamente los pesos en formato safetensors para la librería transformers, con 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones) y un tamano de repositorio de 9,3 GB.

El modelo hereda la arquitectura y capacidades del Qwen3.5-4B de Alibaba, que combina atención lineal (Gated DeltaNet) con atención clásica (Gated Attention) en un esquema híbrido, e incorpora un encoder de visión para el procesamiento multimodal. La model card del repositorio reproduce la informacion del modelo base Qwen3.5-4B, sin que se detallen los datos especificos del ajuste realizado por nirantk. El sufijo "plain" sugiere un ajuste sin modificaciones adicionales de formato o plantillas, aunque esto no se confirma en la informacion disponible.

La relevancia de este modelo radica en su tamano compacto (4B) combinado con soporte multimodal y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens, lo que lo situa en una categoria de modelos pequenos pero con contexto muy largo. Al estar basado en Qwen3.5, hereda el soporte declarado de 201 idiomas y dialectos. No obstante, al tratarse de un fine-tune con cero descargas y cero likes en el momento de la consulta, no hay evidencia publica de su rendimiento real tras el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con encoder de vision; híbrido de Gated DeltaNet (atención lineal) y Gated Attention |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no se especifica si es MoE en la informacion del fine-tune; la model card del base menciona "sparse Mixture-of-Experts" como caracteristica de la familia, pero no se confirma para el 4B) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | 201 idiomas y dialectos (heredado de Qwen3.5, segun la model card del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida con 32 capas organizadas en 8 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimension de cabeza 128. La Gated Attention emplea 16 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de Rotary Position Embedding de 64. La dimension oculta es 2560, la dimension intermedia del FFN es 9216 y el embedding de tokens tiene 248.320 entradas (con padding), atado a la salida del LM. Incluye un modulo MTP (Multi-Token Prediction) entrenado con multiples pasos. El modelo incorpora un encoder de vision para el procesamiento image-text-to-text.

El entrenamiento del base comprende pre-entrenamiento y post-entrenamiento, con fusión temprana de tokens multimodales y aprendizaje por refuerzo escalado en entornos multiagente, segun la model card de Qwen3.5. No se dispone de informacion sobre el dataset, numero de tokens ni el procedimiento especifico (RLHF/DPO) empleado por nirantk para producir este fine-tune "plain". Tampoco se detalla si el ajuste fue supervisado, con preferencias o meramente de formato.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto y genera respuestas de texto.
- Comprension visual: al heredar el encoder de vision de Qwen3.5, puede describir imagenes y responder preguntas sobre ellas (segun la model card del base).
- Razonamiento, codigo y matematicas: la model card del base declara paridad con Qwen3 en razonamiento, codigo, agentes y comprension visual.
- Soporte multilingue: 201 idiomas y dialectos declarados en el modelo base.
- Contexto largo: ventana nativa de 262.144 tokens, extensible hasta 1.010.000.
- Tool calling / function calling: no confirmado especificamente para este fine-tune; la familia Qwen3.5 lo soporta en el base, pero no hay evidencia en la informacion proporcionada para este repositorio.
- Modo thinking: no confirmado para este fine-tune; la model card del base menciona variantes Thinking en la familia, pero no se especifica para el 4B ni para este ajuste.
- Capacidades de agente y razonamiento multi-paso: declaradas para el base (entrenamiento RL en entornos multiagente), no verificadas para el fine-tune.

## Casos de uso

- Descripcion y analisis de imagenes en pipelines de accesibilidad: el modelo puede recibir una imagen y generar una descripcion textual detallada, aprovechando el encoder de vision y el contexto largo para procesar lotes de imagenes con instrucciones extensas.
- Documentos escaneados con texto e imagenes: al aceptar image-text-to-text y disponer de 262.144 tokens de contexto, puede procesar documentos completos con figuras y tablas y extraer informacion estructurada.
- Asistentes conversacionales multimodales: integrable en aplicaciones de chat donde el usuario adjunta capturas o fotos y espera respuestas contextualizadas, con soporte declarado de 201 idiomas.
- Analisis de capturas de pantalla en soporte tecnico: el modelo puede interpretar capturas de errores o interfaces y generar diagnosticos o pasos de resolucion en texto.
- Procesamiento de informes con graficos: en entornos de investigacion o finanzas, puede recibir paginas de informes con graficos y generar resumenes textuales, apoyandose en el contexto largo para mantener coherencia entre secciones.
- Prototipado rapido de aplicaciones multimodales: al ser un modelo de 4B con licencia Apache 2.0 y pesos safetensors, es adecuado para experimentacion en entornos con recursos limitados y para integracion con transformers, vLLM o SGLang (compatibilidad declarada para el base).
- Fine-tuning posterior sobre dominios especificos: su tamano compacto y licencia permisiva permiten ajustes adicionales en tareas verticales (medicina, legal, industrial) sin costes de licencia.

## Benchmarks y rendimiento

La model card del repositorio reproduce los resultados del modelo base Qwen3.5-4B frente a GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507 y Qwen3.5-9B. No se han publicado resultados de benchmarks especificos del fine-tune nirantk/interflash-4B-plain en la informacion disponible.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B (base) |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible en el extracto | no disponible en el extracto |

Nota: la tabla anterior refleja solo las filas de benchmarks incluidas en el extracto de la model card proporcionado; el resto de resultados no esta disponible en la informacion recibida. Estos datos corresponden al modelo base Qwen3.5-4B, no al fine-tune.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomiendan 16-24 GB para contexto largo.
- Cuantizacion a 8 bits: aproximadamente 4,7-5 GB de pesos; a 4 bits: aproximadamente 2,4-3 GB, aunque no se listan variantes GGUF/AWQ/GPTQ en el repositorio.
- GPU recomendadas: A100 (40/80 GB), H100, L40S para despliegues con contexto completo de 262.144 tokens; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 con contexto moderado; GPUs consumer de 8-12 GB solo con cuantizacion agresiva y contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090/3090 con fp16 y contexto moderado, o en GPUs de 8-12 GB con cuantizacion (no se proporcionan pesos cuantizados en el repo).
- Opciones de despliegue: transformers (libreria declarada), vLLM, SGLang y KTransformers (compatibilidad declarada para el base). No se confirma soporte de llama.cpp u Ollama al no haber pesos GGUF en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este fine-tune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| nirantk/interflash-4B-plain | ~4,66B | 262.144 (ext. 1.010.000) | Apache 2.0 | Si (image-text-to-text) | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B-Base | ~4B | 262.144 (ext. 1.010.000) | Apache 2.0 | Si | Hugging Face (modelo base oficial) |
| Qwen3.5-9B | ~9B | no disponible en el extracto | Apache 2.0 (presumible, no confirmado) | Si | Hugging Face |
| GPT-OSS-20B | ~20B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos mencionados en la model card del base. No se dispone de datos de rendimiento del fine-tune para comparar directamente; los benchmarks de la seccion anterior corresponden al base Qwen3.5-4B.

## Limitaciones y advertencias

- Ausencia de evaluacion publica: el fine-tune no presenta benchmarks propios ni descargas, por lo que su rendimiento real tras el ajuste es desconocido.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para este ajuste.
- Sesgos: no se documentan sesgos especificos; al heredar el base, puede reproducir sesgos presentes en los datos de Qwen3.5.
- Idiomas: aunque el base declara 201 idiomas, no se confirma que el fine-tune preserve esa cobertura; la model card no detalla idiomas del ajuste.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datos de ajuste, no documentados.
- Contexto: la extension hasta 1.010.000 tokens puede degradar la calidad y aumentar el consumo de memoria; no hay mediciones de rendimiento a esa longitud para este fine-tune.
- Formato: solo se ofrecen pesos safetensors; no hay variantes cuantizadas oficiales, lo que limita el despliegue en hardware modesto sin conversion manual.
- Tool calling y modo thinking: no confirmados para este repositorio; no asumir su disponibilidad en produccion sin validacion.
- Modelo "plain": el sufijo sugiere ausencia de plantillas o formato conversacional especifico, pero no se documenta; puede requerir configuracion manual del chat template.

## Enlaces

- Hugging Face: https://huggingface.co/nirantk/interflash-4B-plain
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Qwen Chat: https://chat.qwen.ai

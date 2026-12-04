# samuelmanoizy/Qwen3.5-0.8B-Base

## Resumen

Qwen3.5-0.8B-Base es el modelo fundacional preentrenado de menor tamano de la familia Qwen3.5, desarrollada por el equipo Qwen de Alibaba. Se distribuye en el repositorio de Hugging Face del usuario samuelmanoizy como espejo de los pesos oficiales, con licencia Apache 2.0. Con 873 millones de parametros reales (etiquetado comercialmente como "0.8B"), es un modelo causal multimodal que integra un codificador de vision, pensado para fine-tuning, experimentacion con in-context learning y desarrollo de investigaciones, no para interaccion directa.

La relevancia de este modelo radica en su arquitectura hibrida: combina capas de atencion lineal basadas en Gated DeltaNet con capas de atencion completa (Gated Attention) en un patron de 6 bloques de tres capas lineales por cada capa de atencion completa. Esta mezcla reduce el coste computacional del contexto largo, que alcanza 262.144 tokens de forma nativa y puede extenderse hasta 1.010.000. Ademas, incorpora un vocabulario de 248.320 tokens, lo que mejora la eficiencia multilingue y multimodal.

El modelo forma parte de una generacion que, segun su model card, unifica vision y lenguaje mediante entrenamiento con fusion temprana de tokens multimodales, alcanzando paridad con Qwen3 en razonamiento, codigo, agentes y comprension visual. Al ser una version "Base" (solo preentrenamiento), no incluye alineamiento conversacional completo, aunque los tokens de control de chat fueron entrenados para facilitar LoRA-style PEFT con la plantilla oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; hibrida de Gated DeltaNet (atencion lineal) y Gated Attention |
| Parametros totales | 873.438.784 (etiquetado como 0.8B) |
| Parametros activos | no disponible (no se especifica configuracion MoE en la model card) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en el repo) |
| Idiomas soportados | 201 idiomas y dialectos (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido con un codificador de vision integrado. El layout de capas sigue el patron 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), es decir, 24 capas en total. Las capas Gated DeltaNet usan 16 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Las capas Gated Attention usan 8 cabezas para Q y 2 para KV, con dimension de cabeza 256 y RoPE de dimension 64. La dimension oculta es 1024, la dimension intermedia de la FFN es 3584 y el embedding de tokens (248.320, con padding) esta atado a la salida LM.

El entrenamiento combina preentrenamiento y postentrenamiento, con fusion temprana de tokens multimodales (vision y texto) desde la fase de preentrenamiento. La model card menciona entrenamiento con multi-step MTP (multi-token prediction) y escalado de reinforcement learning en entornos multiagente. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset. La innovacion tecnica principal es la hibridacion de atencion lineal (Gated DeltaNet) con atencion completa, que reduce el coste de inferencia en contextos largos manteniendo capacidad expresiva.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen) gracias al codificador de vision integrado.
- Comprension visual: el pipeline declarado es image-text-to-text, con paridad declarada frente a Qwen3-VL en benchmarks de comprension visual.
- Razonamiento, codigo, matematicas y tareas de agentes (segun la model card, con paridad con Qwen3).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible para la version Base.
- Capacidades multilingues amplias: 201 idiomas y dialectos.
- Tokens de control de chat (`<|im_start|>`, `<|im_end|>`) entrenados para permitir LoRA-style PEFT con la plantilla oficial.
- Contexto largo nativo de 262.144 tokens, extensible a 1.010.000.
- Modo thinking: no confirmado en la informacion disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Fine-tuning para dominios especializados: al ser un modelo Base con licencia Apache 2.0 y 873M de parametros, es adecuado para ajuste supervisado o LoRA sobre datasets propios (legal, medico, financiero) con coste computacional bajo.
- Experimentacion con in-context learning: su contexto nativo de 262.144 tokens permite incluir muchos ejemplos en el prompt sin fine-tuning, util para prototipado rapido en investigacion.
- Procesamiento de documentos largos con imagen: el pipeline image-text-to-text permite extraer y razonar sobre informacion de documentos escaneados, graficos o capturas en un unico flujo.
- Investigacion en arquitecturas hibridas: sirve como banco de pruebas para estudiar el comportamiento de Gated DeltaNet frente a atencion completa en tareas de contexto largo.
- Base para asistentes conversacionales ligeros: mediante PEFT con la plantilla de chat oficial, se puede adaptar a dialogos multi-turno en entornos con recursos limitados.
- Generacion de codigo asistida en pipelines de desarrollo: tras fine-tuning, puede integrarse en herramientas de autocompletado o revision, aunque requiere validacion por su tamano reducido.
- Despliegue en edge o entornos con poca VRAM: sus 873M de parametros permiten inferencia en GPUs de consumo tras cuantizacion, aunque el repo no distribuya versiones GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona paridad con Qwen3 y superioridad frente a Qwen3-VL en razonamiento, codigo, agentes y comprension visual, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K, etc.) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, unos 3-4 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB para pesos; en 4 bits, unos 0,5-0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16 en contextos cortos (RTX 3060, RTX 4060, RTX 4090); para contextos largos (262K tokens) se requiere memoria adicional significativa por el KV cache, lo que puede exigir A100 o H100.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12GB, RTX 4060 Ti 16GB o RTX 4090, especialmente con cuantizacion.
- Opciones de despliegue: transformers, vLLM, SGLang (segun la model card); llama.cpp y Ollama no estan confirmados para esta arquitectura hibrida.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Base | 873M | 262.144 (ext. 1.010.000) | Apache 2.0 | Si (vision) | Hugging Face |
| Qwen3-VL (variante pequena) | no disponible | no disponible | no disponible | Si (vision) | Hugging Face |
| Qwen3 (variante pequena) | no disponible | no disponible | no disponible | No | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las variantes comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo Base sin alineamiento completo: no esta disenado para interaccion directa; su uso previsto es fine-tuning, in-context learning e investigacion.
- Riesgo de alucinacion: al no haber pasado por un postentrenamiento conversacional completo, puede generar contenido incorrecto o incoherente en dialogos directos.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datos web a gran escala, es probable que herede sesgos de esos datos.
- Limitaciones de contexto: aunque el contexto nativo es de 262.144 tokens, el rendimiento en contextos muy largos puede degradarse y el coste de memoria del KV cache es elevado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia oficial enlazada en la model card.
- Caveat de produccion: el repositorio es un espejo de un usuario tercero (samuelmanoizy) con solo 24 descargas y 0 likes; se recomienda verificar la integridad de los pesos frente al repositorio oficial de Qwen antes de usarlo en produccion.
- Idiomas: aunque se declaran 201 idiomas, no se especifica el rendimiento por idioma; el castellano puede tener calidad variable.
- Soporte de tool calling y modo thinking: no confirmado para esta version Base.

## Enlaces

- Hugging Face: https://huggingface.co/samuelmanoizy/Qwen3.5-0.8B-Base
- Blog oficial Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia oficial: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base/blob/main/LICENSE

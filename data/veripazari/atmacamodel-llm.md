# veripazari/AtmacaModel-llm

## Resumen

AtmacaModel-llm es un modelo de lenguaje de tipo micro-LLM desarrollado originalmente por DoganAtmaca y archivado por VeriPazarı. Se trata de una implementación de arquitectura transformer decoder-only construida íntegramente desde cero en PyTorch puro, sin recurrir a plantillas de modelos preentrenados ni a pesos de terceros. El objetivo del proyecto es didáctico: demostrar cómo funcionan internamente los grandes modelos de lenguaje (cita explícitamente a Llama-3 y Qwen como referencia) implementando atención, RoPE, SwiGLU y KV-cache de forma manual.

El modelo está especializado en textos de derecho turco y se ofrece en cuatro escalas de parámetros (25M, 35M, 40M y 60M), con una configuración recomendada de ~35M y una configuración por defecto de ~40M. Su ventana de contexto es de 512 tokens y su vocabulario de 16.384 tokens basado en un BPE byte-level específico para turco. Está optimizado para ejecutarse en una única GPU de consumo (se cita una NVIDIA RTX 4070 Ti de 12 GB).

Su relevancia es fundamentalmente educativa y de investigación: sirve como referencia para entender la mecánica interna de un transformer y como base para experimentos de dominio jurídico en turco. No es un modelo de propósito general ni compite en capacidad con LLMs de escala moderna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM) construido desde cero en PyTorch puro |
| Parametros totales | 25,2M (preset 25m) / 34,1M (preset 35m, recomendado) / 40,5M (preset 40m, por defecto) / 57,5M (preset 60m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (no se documentan en la model card) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | No disponible (la model card describe el código `atmaca_model.py`, no los ficheros de pesos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con normalización Pre-Norm mediante `AtmacaRMSNorm` (epsilon 1e-6), embeddings posicionales rotatorios RoPE con `rope_theta` de 10000.0 y caché dinámica, y bloque MLP con activación SwiGLU (puerta SiLU). El modelo emplea weight tying entre `embed_tokens` y `lm_head`, comparte la matriz de entrada y salida, y utiliza KV-cache (`past_key_value`) para acelerar la generación autoregresiva. Incluye una máscara de aislamiento de documentos (`belge_izolasyon_maskesi`) de dimensiones `[B, 1, T, T]` que impide la fuga de atención entre documentos separados por el token `<|endoftext|>` durante el entrenamiento.

El vocabulario es de 16.384 tokens con un BPE byte-level específico para turco. Las dimensiones internas (512, 64, 1408, 16384) se eligen como múltiplos de 64 y 128 para maximizar la eficiencia en GPU. El entrenamiento se realizó sobre textos de derecho turco, aunque la model card no especifica el número de tokens, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla la estrategia de decodificación más allá de la mención a temperatura 0.0 en los ejemplos de salida.

## Capacidades

- Generación de texto causal en turco, orientada a la predicción del siguiente token.
- Respuesta a preguntas de dominio jurídico turco (la model card muestra un ejemplo correcto sobre el término "iddianame" con referencia al artículo 170 del CMK).
- Definiciones y explicaciones de conceptos legales en turco.
- Soporte de escalado mediante presets de 25M, 35M, 40M y 60M parámetros desde un mismo código.
- Gestión de contexto de hasta 512 tokens con aislamiento entre documentos durante el entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Docencia y aprendizaje de arquitecturas transformer: el código `atmaca_model.py` permite estudiar atención, RoPE, SwiGLU y KV-cache sin depender de `transformers`, lo que resulta idóneo para cursos y talleres prácticos.
- Experimentación académica en PLN jurídico turco: sirve como línea base de bajo coste para comparar tokenizadores, máscaras de documento o estrategias de normalización en corpus legales.
- Prototipado rápido en una GPU de consumo: con ~35M-40M parámetros cabe holgadamente en una RTX 4070 Ti de 12 GB, lo que permite iterar sobre datos y hiperparámetros sin infraestructura dedicada.
- Generación de borradores de definiciones jurídicas: útil para producir textos preliminares sobre conceptos legales turcos que luego un experto revisa y valida.
- Investigación sobre tokenización turca: el vocabulario BPE byte-level de 16.384 tokens puede evaluarse frente a otros tokenizadores en tareas de morfología aglutinante.
- Base para fine-tuning de dominio: al estar construido desde cero y con licencia MIT, puede adaptarse a subdominios jurídicos concretos (penal, civil, laboral) con recursos limitados.
- Pruebas de eficiencia de kernels y atención: el diseño con dimensiones múltiplas de 64/128 y KV-cache lo hace adecuado para medir throughput en GPUs consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente incluye ejemplos cualitativos de salida a temperatura 0.0 (una definición de "iddianame" con referencia al CMK m. 170), sin métricas cuantitativas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamaño (25M-60M parámetros); en precisión FP32 un modelo de 40M ocupa aproximadamente 160 MB de pesos, y en FP16 alrededor de 80 MB, a lo que se suma la KV-cache para 512 tokens.
- GPU recomendadas: el autor cita una NVIDIA RTX 4070 Ti de 12 GB como objetivo de optimización; cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente.
- Cabe en GPU consumer: sí, con amplio margen, incluidas GPUs de gama baja y posiblemente CPU para inferencia.
- Opciones de despliegue: la model card no documenta integración con vLLM, llama.cpp, Ollama o TGI; el despliegue previsto es mediante el código PyTorch propio (`atmaca_model.py`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| AtmacaModel-llm | 25M-60M | 512 | Turco | MIT | Micro-LLM jurídico turco desde cero |
| TinyLlama-1.1B | 1,1B | 2048 | Inglés principalmente | Apache 2.0 | LLM pequeño preentrenado |
| Qwen2.5-0.5B | 0,5B | 32.768 | Multilingüe | Apache 2.0 | LLM pequeño multilingüe |
| SmolLM2-135M | 135M | 8192 | Inglés | Apache 2.0 | LLM educativo pequeño |

La comparación es asimétrica: AtmacaModel-llm es entre dos y cuatro órdenes de magnitud menor que los modelos pequeños habituales y su contexto es mucho más corto, por lo que no es directamente comparable en capacidad. Su interés radica en la implementación didáctica y en la especialización jurídica turca, no en el rendimiento bruto.

## Limitaciones y advertencias

- Tamaño muy reducido (25M-60M parámetros): la capacidad de razonamiento, coherencia y conocimiento factual es limitada en comparación con LLMs modernos.
- Contexto de solo 512 tokens, insuficiente para documentos jurídicos largos o conversaciones multi-turno extensas.
- Entrenado exclusivamente en turco; no se documenta soporte de otros idiomas.
- Riesgo elevado de alucinación en materia jurídica: las salidas no deben usarse como asesoramiento legal sin revisión experta.
- Posibles sesgos derivados del corpus jurídico turco de entrenamiento, no documentados ni evaluados.
- La model card no especifica el volumen de datos, la composición del dataset ni si hubo alineación (RLHF/DPO), lo que dificulta evaluar su fiabilidad.
- No se documentan formatos de pesos ni herramientas de despliegue estándar, lo que complica su integración en producción.
- Licencia MIT: permite uso comercial, pero sin garantías del autor.
- El proyecto es un archivo de VeriPazarı del trabajo original de DoganAtmaca; conviene verificar el repositorio original para estado y mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/AtmacaModel-llm
- Repositorio original en GitHub: https://github.com/DoganAtmaca/AtmacaModel-llm
- Plataforma VeriPazarı: https://veripazari.com.tr

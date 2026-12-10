# zadaniamm/qwen-2.5-7b-mai-friend-lora

## Resumen

qwen-2.5-7b-mai-friend-lora es un adaptador LoRA desarrollado por el usuario zadaniamm sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Su objetivo es ajustar el comportamiento conversacional del modelo para que responda de forma mas cercana y amable en indonesio, idioma en el que el modelo base no esta especialmente optimizado. El adaptador se entrena mediante SFT con QLoRA sobre un dataset sintetico generado con ayuda de Google Gemini.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con 7.600 millones de parametros aproximadamente y una ventana de contexto de 32.768 tokens en el modelo base. El adaptador en si ocupa solo 0,1 GB, lo que lo hace muy ligero y facil de distribuir, aunque requiere cargar el modelo base completo para su uso.

Es relevante para quienes necesitan un asistente conversacional en indonesio con un tono mas natural y cercano que el del modelo base, y como ejemplo de pipeline de fine-tuning ligero con QLoRA en hardware consumer (dos T4 en Kaggle). No obstante, su alcance es limitado: un unico idioma, licencia no comercial y ausencia de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre modelo base |
| Parametros totales | Aproximadamente 7.600 millones (modelo base Qwen2.5-7B-Instruct); adaptador LoRA de 0,1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | QLoRA en entrenamiento; versiones GGUF Q4_K_M e IQ4_NL publicadas por el autor |
| Idiomas soportados | Indonesio (id); el modelo base soporta multiples idiomas pero el adaptador esta especializado en indonesio |
| Licencia | CC-BY-NC-4.0 (no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en repos separados |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atencion por ventanas deslizantes y RoPE, que en su version Instruct ha pasado por SFT y RLHF. El adaptador en si es un conjunto de pesos LoRA entrenados con QLoRA, tecnica que cuantiza el modelo base a 4 bits durante el entrenamiento y entrena solo las matrices de bajo rango, reduciendo drasticamente los requisitos de memoria.

El entrenamiento consistio en SFT sobre un dataset sintetico generado con Google Gemini, centrado en conversaciones naturales en indonesio. Se realizo en un notebook de Kaggle con dos GPU Nvidia T4. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, el rango de LoRA ni los hiperparametros. Tampoco se indica si hubo etapas adicionales de alineacion mas alla del SFT.

## Capacidades

- Generacion de texto conversacional en indonesio con un tono mas amable y cercano que el modelo base.
- Razonamiento y respuesta a preguntas generales heredados de Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas basicas, aunque no es el foco del adaptador.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en el adaptador).
- Capacidad multilingue limitada por el ajuste: el adaptador esta entrenado solo en indonesio, por lo que su comportamiento en otros idiomas puede degradarse.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Asistencia conversacional en indonesio: el adaptador mejora la naturalidad y cercania del trato, adecuado para chatbots de atencion al cliente en ese idioma.
- Prototipado rapido de asistentes personales: al ser un adaptador ligero de 0,1 GB, se puede cargar junto al modelo base en entornos de desarrollo sin apenas coste de almacenamiento.
- Investigacion sobre fine-tuning con QLoRA: sirve como ejemplo reproducible de pipeline SFT con dataset sintetico en hardware consumer (dos T4).
- Generacion de respuestas empaticas en indonesio: util para aplicaciones de acompanamiento o educacion que requieran un tono calido.
- Evaluacion de adaptadores de bajo rango: permite comparar el efecto de un LoRA pequeno frente al modelo base en tareas conversacionales.
- Despliegue local con GGUF: gracias a las versiones Q4_K_M e IQ4_NL, se puede ejecutar en portatiles con llama.cpp u Ollama para pruebas en indonesio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en BF16: aproximadamente 15-16 GB; en cuantizacion 4 bits (GGUF Q4_K_M o IQ4_NL): aproximadamente 4,5-5,5 GB.
- GPU recomendadas: A100 40 GB o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 sin contexto maximo; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU consumer: si, en RTX 3060 12 GB o superior con cuantizacion 4 bits; en RTX 4090 con BF16.
- Opciones de despliegue: llama.cpp y Ollama para las versiones GGUF; vLLM o TGI para el modelo merged en BF16; transformers + PEFT para cargar el adaptador sobre el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| qwen-2.5-7b-mai-friend-lora | 7,6B (base) + LoRA | 32.768 | Indonesio | CC-BY-NC-4.0 | safetensors (PEFT), GGUF |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 | Multiples | Apache 2.0 | safetensors, GGUF |
| SeaLLM-7B-v2 | 7B | 4.096-32.768 | Sudeste asiatico | Apache 2.0 (verificar) | safetensors |
| Meraj-7B (indonesio) | 7B | 4.096-8.192 | Indonesio | Verificar | safetensors |

La ventaja principal del adaptador frente a Qwen2.5-7B-Instruct es el tono conversacional en indonesio; su desventaja es la licencia no comercial y la falta de benchmarks. Frente a modelos especializados en indonesio como Meraj, ofrece la base solida de Qwen2.5 pero con menor validacion publica.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Entrenado exclusivamente en indonesio: el rendimiento en castellano u otros idiomas puede degradarse respecto al modelo base.
- Dataset sintetico generado con Gemini: riesgo de sesgos y errores heredados del generador, sin validacion humana documentada.
- Riesgo de alucinacion inherente a modelos de 7B, no mitigado por el adaptador.
- Ausencia de benchmarks: no hay evidencia cuantitativa de mejora frente al modelo base.
- El adaptador requiere cargar el modelo base completo; no es un modelo autonomo.
- No se documentan hiperparametros de entrenamiento ni composicion del dataset, lo que dificulta la reproducibilidad.
- Fecha de creacion futura (2026) en los metadatos: verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/zadaniamm/qwen-2.5-7b-mai-friend-lora
- Version merged BF16: https://huggingface.co/zadaniamm/qwen-2.5-7b-mai-friend-merged-bf16
- Version GGUF Q4_K_M: https://huggingface.co/zadaniamm/qwen-2.5-7b-mai-friend-Q4_K_M-GGUF
- Version GGUF IQ4_NL: https://huggingface.co/zadaniamm/qwen-2.5-7b-mai-friend-IQ4_NL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct

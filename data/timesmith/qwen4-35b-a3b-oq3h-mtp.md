# timesmith/Qwen4-35B-A3B-oQ3h-mtp

## Resumen

Qwen4-35B-A3B-oQ3h-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, publicada por el usuario timesmith en Hugging Face. Se trata de un checkpoint en formato MLX (Apple Silicon) generado con la herramienta oQ de oMLX v0.8.5, que aplica precisión mixta por tensor en lugar de una cuantización uniforme. El resultado es un artefacto de 30,9 GB con un promedio efectivo de 8,768 bits por peso sobre el checkpoint completo, o 18,831 bits por peso si se excluye la tabla de embeddings N-gram.

El modelo base pertenece a la familia Qwen4 con arquitectura MoE (mezcla de expertos), según indica la etiqueta `qwen4_moe`, y el sufijo A3B sugiere aproximadamente 3.000 millones de parámetros activos sobre un total nominal de 35.000 millones. El checkpoint real contiene 28.149 millones de parámetros lógicos, de los cuales 20.480 millones corresponden a una tabla de embeddings N-gram cuantizada a 4 bits. Incorpora además componentes de visión (0,447B) y una cabeza MTP (multi-token prediction, 0,859B), lo que apunta a un modelo multimodal con decodificación especulativa.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo de cuantización mixta agresiva orientada a ejecución local en hardware Apple; por otro, advierte de que el autor no ha publicado model card sustantiva, licencia ni idiomas, y de que el repositorio no tiene descargas ni validación de la comunidad. Cualquier uso en producción requiere verificar el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`); incluye vision y cabeza MTP |
| Parametros totales | 28.149.086.867 (28,149B) |
| Parametros activos | no disponible (el nombre sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4/5/6/8 bits (grupo 64 y 128), BF16, U32, N-gram affine 4 bits (grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización, no un entrenamiento. La model card solo documenta el proceso de cuantización con oQ (oMLX v0.8.5), que asigna precisión por componente: la tabla de embeddings N-gram (20,480B, el 72,76% de los pesos lógicos) se almacena en affine 4 bits con grupo 32, ocupando 11,921 GiB; el cuerpo del modelo de lenguaje (6,363B) se reparte entre affine 4, 5, 6 y 8 bits, BF16 y tensores U32 (3,506B, probablemente relacionados con el enrutamiento MoE o metadatos); la torre de visión (0,447B) y la cabeza MTP (0,859B) se almacenan por separado.

La presencia de una cabeza MTP indica que el modelo base soporta predicción multi-token, técnica habitual para decodificación especulativa y aceleración de inferencia. La etiqueta `oq` y el desglose por bits confirman que la estrategia busca maximizar la calidad retenida a un tamaño manejable en memoria unificada de Apple Silicon. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento: el cuerpo del modelo de lenguaje conserva 6,363B parámetros lógicos con precisión mixta, suficiente para tareas de comprensión y generación.
- Procesamiento de visión: incluye una torre de visión de 0,447B parámetros, por lo que el modelo base es presumiblemente multimodal imagen-texto.
- Predicción multi-token: la cabeza MTP de 0,859B permite decodificación especulativa, con la consiguiente mejora de latencia en inferencia autoregresiva.
- Mezcla de expertos: la etiqueta `qwen4_moe` implica enrutamiento por expertos, con activación parcial por token.
- Tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 30,9 GB cabe en equipos Apple Silicon con 36 GB o más de RAM unificada, lo que permite ejecutar un modelo MoE multimodal sin GPU dedicada.
- Prototipado de aplicaciones multimodales: la torre de visión integrada permite experimentar con pipelines imagen-texto en local antes de migrar a infraestructura cloud.
- Evaluación de técnicas de cuantización mixta: investigadores pueden comparar la salida de este checkpoint con el modelo base en BF16 para medir la degradación introducida por la cuantización a 4-8 bits.
- Aceleración mediante decodificación especulativa: la cabeza MTP puede aprovecharse para reducir latencia en generación de texto largo, útil en asistentes interactivos.
- Experimentación con modelos MoE de gran tamaño en entornos con recursos limitados: el reparto de precisión permite mantener el enrutamiento en U32 mientras se comprime el resto, un compromiso relevante para estudiar el comportamiento de MoE cuantizados.
- Docencia y formación: sirve como ejemplo práctico de cuantización por componente y de formato MLX en cursos sobre despliegue de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 30,9 GB de almacenamiento; en ejecución se requiere memoria unificada o VRAM suficiente para cargar el checkpoint completo más el espacio de activaciones y KV cache (estimación práctica: 36-48 GB).
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (M1/M2/M3/M4 Pro, Max y Ultra). No es directamente compatible con CUDA sin conversión.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en su formato actual; requeriría reconversión a GGUF y cuantización adicional.
- Opciones de despliegue: MLX (librería nativa), oMLX. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3h-mtp (este) | 28,149B lógicos | no disponible | MLX safetensors | no disponible | repo con 0 descargas |
| Qwen4-35B-A3B (base, presumible) | ~35B nominales | no disponible | no disponible | no disponible | no verificado en la información |
| Alternativas MoE cuantizadas en MLX | no disponible | no disponible | MLX | variable | no disponible |

No se dispone de datos verificables de modelos comparables en la información proporcionada; la comparativa con el modelo base no puede confirmarse porque su existencia y especificaciones no aparecen en la búsqueda.

## Limitaciones y advertencias

- La model card no declara licencia: no se puede asumir uso comercial permitido. Es imprescindible consultar la licencia del modelo base Qwen4-35B-A3B original.
- Repositorio sin descargas ni likes: no hay validación de la comunidad sobre la fidelidad de la cuantización.
- La cuantización mixta a 4 bits en la tabla N-gram (72,76% de los pesos) puede degradar la calidad de representación de tokens frecuentes; no se han publicado evaluaciones comparativas frente al modelo base.
- Riesgo de alucinación inherente a los LLM, potencialmente amplificado por la compresión a 4-6 bits en partes del cuerpo del modelo.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado en castellano.
- Formato MLX exclusivo: no es portable a CUDA, ROCm ni CPU sin conversión, lo que limita su uso en producción fuera del ecosistema Apple.
- El desglose de bits incluye 3,506B parámetros en U32 (13,062 GiB): un 42% del almacenamiento total se dedica a tensores de 32 bits, lo que reduce la compresión efectiva frente a lo que sugiere el nombre "3h".
- No hay información sobre el pipeline, la tokenizer ni los ficheros de configuración; la integración en herramientas estándar requeriría inspección manual del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/timesmith/Qwen4-35B-A3B-oQ3h-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx

# SourceHat-Labs/Cyber-Frost-35B-EXL3-8.68bpw

## Resumen

Cyber-Frost-35B-EXL3-8.68bpw es una cuantización EXL3 del checkpoint post-entrenado Cyber-Frost-35B, publicada por SourceHat-Labs. Se trata de un modelo de mezcla de expertos (MoE) basado en la arquitectura Qwen4, orientado a generación de texto y ciberseguridad, con una ventana de contexto nativa de 1.048.576 tokens. El paquete modifica únicamente la precisión de los pesos: no añade entrenamiento, ajuste de seguridad ni cambios de comportamiento respecto al modelo original.

La relevancia de esta release es que comprime los pesos de texto a 8,681 bits por peso efectivos (8,0 bpw en los expertos enrutados antes del sobrecoste de escalas, 8,039 bpw almacenados), manteniendo en BF16 original las capas densas, de atención, la cabeza de salida, el módulo MTP y la visión. El resultado son 81,61 GB repartidos en 64 ficheros safetensors, lo que permite ejecutar un MoE de aproximadamente 40.800 millones de parámetros en GPUs de 48 o 64 GiB de VRAM con cuantización KV de 8 bits.

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para runtimes EXL3 que soporten MoE condicional de Qwen4 y el layout de shards de expertos enrutados del paquete. No es un checkpoint compatible con Transformers, GGUF, AWQ ni GPTQ, lo que limita su uso a herramientas específicas del ecosistema ExLlamaV3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) de la familia Qwen4, con módulo MTP y torre de visión |
| Parametros totales | 40.795.777.683 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M, nativo, sin cambios) |
| Tipos de cuantizacion | EXL3: 8,681 bpw efectivos en texto; expertos enrutados a 8,0 bpw (8,039 bpw almacenado); capas densas, atención, cabeza de salida, MTP y visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 64 ficheros, 81.607.947.944 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos de la familia Qwen4, con atención estándar, RoPE, tokenizador propio y una configuración de contexto nativo de 1.048.576 tokens. Incluye un módulo MTP (multi-token prediction) y una torre de visión que se conservan en BF16. La cuantización EXL3 actúa sobre los expertos enrutados, mientras que el resto de tensores de texto mantienen su precisión original.

Esta release no incorpora entrenamiento adicional, RLHF, DPO ni ajuste de seguridad: es una conversión de precisión del checkpoint Cyber-Frost-35B en la revisión fijada `b29059d794f1d1f6f91ee501f881e16b54a4abd3`. La innovación técnica destacable es el formato EXL3 con layout de shards por experto enrutado y soporte de decodificación especulativa mediante MTP de profundidad dos con cabeza y expertos borrador en INT8. El modelo requiere un runtime EXL3 compatible con MoE condicional de Qwen4; la variante K7 necesita además soporte de grouped-MoE para sus tiles Mul1 de 112 palabras. Las mediciones de capacidad se realizaron con AmpWeave sobre tarjetas CMP 170HX.

## Capacidades

- Generación de texto conversacional y de propósito general, heredadas del checkpoint base Cyber-Frost-35B.
- Razonamiento multi-paso con ventana de contexto de hasta 1.048.576 tokens, adecuada para documentos y repositorios extensos.
- Especialización declarada en ciberseguridad (etiqueta `cybersecurity` en la model card).
- Soporte de tool calling y function calling, validado en la suite de pruebas del autor (sin fallos de forma de herramienta ni respuestas vacías en modo tool).
- Capacidades de agente y razonamiento multi-paso, con soporte de caché de prefijo y concurrencia verificados en las pruebas locales.
- Decodificación especulativa mediante MTP de profundidad dos, con cabeza y expertos borrador en INT8.
- Capacidades de visión mediante la torre visual conservada en BF16 (aunque la cuantización no la modifica, su disponibilidad depende del runtime).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de código y repositorios de gran tamaño: con 1M tokens de contexto, el modelo puede ingerir un repositorio completo o varios ficheros de configuración y trazas para auditoría de seguridad en una sola pasada.
- Revisión de logs y tráfico de red: la ventana de contexto permite cargar volúmenes amplios de eventos y correlacionarlos en una única conversación, apoyándose en el perfil de ciberseguridad del checkpoint base.
- Asistente de respuesta a incidentes: el soporte de tool calling permite conectar el modelo a APIs de SIEM, EDR o ticketing para consultar y actuar sobre alertas en flujos multi-paso.
- Generación y revisión de código en pipelines CI/CD: la validación de tool-shape y de decodificación restringida en las pruebas del autor respalda su integración en herramientas que requieren salidas estructuradas.
- Procesamiento de documentación técnica extensa: contratos, normativas o manuales de más de 100K tokens caben en contexto, con pruebas de recuperación superadas en el rango de 95K a 120K tokens según el autor.
- Despliegue en hardware con VRAM limitada: al ocupar 81,61 GB en disco y caber en configuraciones de 48 o 64 GiB con KV Q8, permite servir un MoE de ~40.800 millones de parámetros en GPUs de gama profesional sin recurrir a precisión completa.
- Evaluación comparativa de cuantizaciones: las variantes K6, K7 y K8 del mismo paquete permiten medir el compromiso entre precisión y capacidad de contexto simultáneo en un mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta mediciones locales de capacidad y comportamiento con KV Q8, MTP de profundidad dos y cabeza/expertos borrador en INT8, ejecutadas con AmpWeave sobre CMP 170HX:

| Variante | KV Q8 en 48 GiB (tokens / slots) | KV Q8 en 64 GiB (tokens / slots) | Estado |
|---|---:|---:|---|
| K6 (6,84 bpw efectivos) | 1.267.456 / 2 | 2.559.488 / 4 | recomendada |
| K7 (7,76 bpw efectivos) | 949.504 / 2 | 2.313.216 / 4 | referencia |
| K8 (8,68 bpw efectivos) | 700.672 / 2 | 1.945.344 / 3 | referencia |

La suite agregada estándar completó 22 peticiones por ejecución válida sin fallos de petición, bucles de 8-gramas repetidos, respuestas vacías o solo de longitud en modo no-tool, fallos de forma de herramienta, fallos de recuperación, fallos de caché de prefijo ni fallos de concurrencia. En un seguimiento separado de cuatro casos con 95K-120K tokens, K6 y K8 superaron recuperación, código y decodificación restringida (3 de 4); todas las variantes fallaron el mismo caso aritmético multi-salto deliberadamente difícil. K7 completó recuperación y código pero alcanzó el límite de 1.024 tokens en decodificación restringida sin final visible. El propio autor advierte que son mediciones locales acotadas y no una afirmación de equivalencia de calidad general entre cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload de pesos es de 81,61 GB; con KV Q8 la variante K8 soporta 700.672 tokens y 2 slots simultáneos en 48 GiB, o 1.945.344 tokens y 3 slots en 64 GiB.
- GPU recomendadas: tarjetas de 48 GiB (por ejemplo, CMP 170HX, usadas por el autor) y de 64 GiB; no se documentan pruebas en A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No con los datos disponibles: el peso de los pesos (81,61 GB) excede la VRAM de cualquier GPU de consumo actual, y el autor solo reporta configuraciones de 48 y 64 GiB.
- Opciones de despliegue: exclusivamente runtimes EXL3 (ExLlamaV3) compatibles con MoE condicional de Qwen4 y el layout de shards de expertos enrutados; K7 requiere además grouped-MoE para sus tiles Mul1 de 112 palabras. No es compatible con Transformers, GGUF, AWQ ni GPTQ, por lo que llama.cpp, Ollama y TGI no son opciones válidas.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-EXL3-8.68bpw (K8) | 40.795.777.683 | 1.048.576 | EXL3 8,681 bpw efectivos | Apache 2.0 | Hugging Face, runtime EXL3 |
| Cyber-Frost-35B-EXL3 K6 | mismo checkpoint base | 1.048.576 | EXL3 6,84 bpw efectivos | Apache 2.0 | Hugging Face, runtime EXL3 |
| Cyber-Frost-35B (base) | no disponible en la información | 1.048.576 | BF16 original | Apache 2.0 | Hugging Face |
| Otras cuantizaciones EXL3 de Qwen4 MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de otros autores en la información proporcionada, por lo que la comparación se limita a las variantes del mismo paquete y al checkpoint base.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos, el comportamiento y las limitaciones del checkpoint Cyber-Frost-35B sin ajuste de seguridad adicional.
- Riesgo de alucinación no evaluado de forma independiente; las pruebas del autor se centran en forma de salida, recuperación y estabilidad, no en veracidad factual.
- El caso aritmético multi-salto deliberadamente difícil falló en todas las variantes, lo que sugiere debilidad en razonamiento aritmético complejo con contexto largo.
- K7 no completó la decodificación restringida dentro del límite de 1.024 tokens en las pruebas del autor; si se necesita salida estructurada, K8 o K6 son opciones más seguras según esos datos.
- Compatibilidad restringida: solo funciona en runtimes EXL3 con soporte de MoE condicional de Qwen4; no se puede cargar en Transformers, llama.cpp, Ollama, TGI, AWQ ni GPTQ.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe concreto.
- Las mediciones de capacidad proceden de tarjetas CMP 170HX y de una suite local acotada; no deben extrapolarse a otros hardware o cargas sin validación propia.
- Aunque la licencia es Apache 2.0, conviene revisar la model card del repositorio upstream fijado para condiciones de atribución y uso previsto del modelo original.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/Cyber-Frost-35B-EXL3-8.68bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B/tree/b29059d794f1d1f6f91ee501f881e16b54a4abd3
- Licencia Apache 2.0: https://huggingface.co/SourceHat-Labs/Cyber-Frost-35B-EXL3-8.68bpw/blob/main/LICENSE
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo (los resultados devueltos corresponden a perfiles de LinkedIn sin relación con el proyecto).

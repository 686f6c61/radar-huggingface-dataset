# varuny/CMTP

## Resumen

CMTP (Continuous Chain of Thought Models Project) es una familia de modelos publicada por el investigador Varun Y (usuario `varuny`) como parte del trabajo "Training Continuous Chain of Thought Models: A Tale of two regimes" (arXiv:2607.16972). El modelo se presenta como un ajuste fino (fine-tune) sobre dos modelos base distintos: Qwen/Qwen2.5-1.5B-Instruct y meta-llama/Llama-3.2-1B-Instruct, lo que sugiere una arquitectura transformer decoder-only de aproximadamente 1.000 a 1.500 millones de parámetros según la variante.

El objetivo declarado del proyecto es el entrenamiento de modelos de razonamiento con "cadena de pensamiento continua" (continuous chain of thought), una línea de investigación que busca que el modelo razone en un espacio latente continuo en lugar de generar tokens de razonamiento discretos. La model card es extremadamente escueta: no detalla arquitectura específica, datos de entrenamiento, número de tokens ni resultados de evaluación, y remite al paper y al repositorio de código para obtener información técnica.

La relevancia del modelo es principalmente académica: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia llama3.2 y con un repositorio de 200,1 GB, lo que indica la presencia de múltiples checkpoints o pesos en precisión completa. No está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct y Llama-3.2-1B-Instruct); detalles específicos no disponibles |
| Parametros totales | Aproximadamente 1,5 mil millones (variante Qwen) y aproximadamente 1,2 mil millones (variante Llama); no confirmado en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos sin cuantizar; tamaño de 200,1 GB) |
| Idiomas soportados | Inglés (`en` según los tags de Hugging Face) |
| Licencia | llama3.2 |
| Formato de pesos | No disponible (el tamaño del repo sugiere safetensors en precisión completa, sin confirmar) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de los modelos base declarados. Ambos bases son transformers decoder-only con atención causal estándar: Qwen2.5-1.5B-Instruct emplea atención con GQA y RoPE, y Llama-3.2-1B-Instruct sigue la misma familia arquitectónica con normalización RMSNorm y activación SwiGLU. El ajuste fino se orienta, según el título del paper, al entrenamiento de "cadenas de pensamiento continuas", lo que implica modificar el proceso de razonamiento para operar en un espacio latente continuo en lugar de depender exclusivamente de tokens de razonamiento explícitos.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o supervisión con datos de razonamiento. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. Cualquier detalle adicional debe consultarse en el paper (arXiv:2607.16972) y en el repositorio https://github.com/Varun221/cmtp_research.

## Capacidades

- Generación de texto en inglés, heredada de los modelos base instruct.
- Razonamiento con cadena de pensamiento continua (objeto principal del entrenamiento), presumiblemente mediante representaciones latentes; el mecanismo exacto no está documentado en la model card.
- Capacidad de instrucción conversacional multi-turno, heredada de Qwen2.5-1.5B-Instruct y Llama-3.2-1B-Instruct.
- Soporte de tool calling y function calling: no confirmado para este fine-tune; los bases Qwen2.5-Instruct lo soportan de forma nativa, pero no hay evidencia de que se haya preservado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según los tags; no se declaran otros idiomas.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles.

## Casos de uso

- Investigación en razonamiento latente: el modelo sirve como artefacto reproducible para estudiar si el razonamiento en espacio continuo mejora frente a la cadena de pensamiento discreta, comparando las dos variantes (Qwen y Llama) bajo el mismo protocolo.
- Reproducción de experimentos del paper: permite a otros grupos replicar los regímenes de entrenamiento descritos en arXiv:2607.16972 y validar sus conclusiones con los checkpoints publicados.
- Ablaciones sobre modelos base pequeños: al existir dos variantes de distinto tamaño (1B y 1,5B), facilita estudiar el efecto del tamaño del base en la eficacia del entrenamiento continuo.
- Prototipado de pipelines de razonamiento en entornos con recursos limitados: con 1-1,5B parámetros, la inferencia cabe en GPUs de consumo una vez cuantizado, lo que permite experimentar con el formato de razonamiento sin infraestructura de datacenter.
- Evaluación comparativa de metodologías de CoT: útil como baseline "continuo" frente a modelos entrenados con CoT discreta del mismo tamaño en benchmarks de matemáticas y lógica.
- Docencia y formación: ejemplo práctico de fine-tuning sobre modelos instruct pequeños para ilustrar técnicas de razonamiento en cursos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un modelo de 1-1,5B parámetros en FP16 requiere aproximadamente 2-3 GB de VRAM para los pesos, más el espacio de activaciones y KV cache; en cuantización de 4 bits, alrededor de 1 GB.
- GPU recomendadas: no especificadas por el autor. Para FP16, una RTX 3060 de 12 GB o superior es suficiente; para entrenamiento o evaluación a contexto largo, se recomiendan A100 o H100.
- Compatibilidad con GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060 Ti, RTX 4070 y superiores, siempre que se cuantice o se use FP16 con contexto moderado.
- Opciones de despliegue: no documentadas. Los formatos estándar (vLLM, llama.cpp, Ollama, TGI) serían aplicables si los pesos se convierten a GGUF o se sirven con transformers, pero no hay confirmación de compatibilidad con el formato de razonamiento continuo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CMTP (varuny) | ~1-1,5B | No disponible | llama3.2 | Hugging Face, 0 descargas | Fine-tune de investigación sobre CoT continua |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según documentación de Qwen) | Apache 2.0 | Ampliamente disponible | Base del CMTP; soporte multilingüe y tool calling |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens (según documentación de Meta) | Llama 3.2 Community License | Ampliamente disponible | Base del CMTP; optimizado para diálogo y resumen |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (según documentación de Hugging Face) | Apache 2.0 | Ampliamente disponible | Alternativa pequeña para razonamiento ligero |

Los datos de contexto de los modelos comparables provienen de su documentación pública; los de CMTP no están confirmados en la información disponible.

## Limitaciones y advertencias

- Model card mínima: no se documentan datos de entrenamiento, evaluación ni limitaciones, lo que impide una validación rigurosa.
- Cero adopción: 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en producción ni validación por terceros.
- Riesgo de alucinación: no evaluado; los modelos base de 1-1,5B presentan tasas de alucinación relativamente altas en tareas de conocimiento factual.
- Sesgos: no documentados; heredados presumiblemente de los datasets de los modelos base.
- Idioma: solo inglés declarado; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue productivo. La combinación de un base Qwen (Apache 2.0) con una licencia Llama 3.2 es un punto que conviene aclarar con el autor.
- Tamaño del repositorio (200,1 GB): sugiere múltiples checkpoints o pesos en precisión completa; la descarga y el almacenamiento requieren planificación.
- Formato de razonamiento continuo: al no estar documentado el mecanismo de inferencia, es posible que el modelo no funcione correctamente con pipelines estándar de generación de texto.
- Fecha de creación (2026-09-02) y paper asociado (arXiv:2607.16972): verificar la vigencia y revisión del paper antes de basar trabajo en él.

## Enlaces

- Hugging Face: https://huggingface.co/varuny/CMTP
- Paper: https://arxiv.org/abs/2607.16972
- Repositorio de código: https://github.com/Varun221/cmtp_research
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Llama: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct

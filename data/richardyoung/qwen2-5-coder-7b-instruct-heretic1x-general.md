# richardyoung/Qwen2.5-Coder-7B-Instruct-heretic1x-general

## Resumen

Qwen2.5-Coder-7B-Instruct-heretic1x-general es una variante "abliterated" (decensored) del modelo Qwen2.5-Coder-7B-Instruct de Alibaba Qwen, publicada por el usuario richardyoung en Hugging Face. Se trata de un fine-tune de investigación orientado a eliminar los mecanismos de rechazo del modelo original mediante técnicas de abliteration, un procedimiento que identifica y suprime las direcciones de activación asociadas a la negativa a responder. El resultado es un modelo conversacional que responde a peticiones que el modelo base rechazaría, manteniendo la arquitectura y capacidades subyacentes.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5 con 7.615.616.512 parámetros totales (aproximadamente 7,6 mil millones), contexto nativo de 32.768 tokens extensible hasta 131.072, y está especializado en generación de código y texto general. La modificación heretic 1.x se aplica sobre el checkpoint Instruct, por lo que hereda el entrenamiento en instrucciones y la capacidad de tool calling del original.

Es relevante ahora porque representa un caso típico de la comunidad de fine-tunes de investigación que exploran los límites del alineamiento, y porque la información pública sobre estos modelos suele ser escasa: la model card no documenta el dataset de abliteration, los benchmarks post-modificación ni las tasas de degradación. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), atención con RoPE, GQA y SwiGLU |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; extensible a 131.072 con YaRN (heredado del base) |
| Tipos de cuantizacion | no disponible en la model card; compatible con GPTQ, AWQ, GGUF y bitsandbytes por ser arquitectura Qwen2 |
| Idiomas soportados | en (inglés declarado); el base Qwen2.5 soporta multilingüe amplio, no verificado tras el fine-tune |
| Licencia | apache-2.0 (metadato del repo); el acceso está restringido y requiere aceptar condiciones |
| Formato de pesos | safetensors (transformers) |
| Modelo base | Qwen/Qwen2.5-Coder-7B-Instruct |
| Técnica de modificación | abliteration / heretic 1.x (decensored) |
| Tamaño del repo | 15,2 GB |
| Descargas | 758 |
| Likes | 4 |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-Coder-7B-Instruct: transformer decoder-only denso de 7,6 mil millones de parámetros, con atención de múltiples cabezas con consultas agrupadas (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). El modelo base fue entrenado por Alibaba Qwen con un corpus masivo que combina código, texto general y datos de instrucciones, e incluye fases de post-entrenamiento con SFT y optimización preferencial (DPO/RLHF según la documentación oficial del base).

Sobre este checkpoint, richardyoung aplica una técnica de abliteration etiquetada como "heretic 1.x". La abliteration consiste en calcular las direcciones de activación que discriminan entre respuestas aceptadas y rechazadas, y proyectar fuera esas direcciones de los pesos de atención y MLP para suprimir el comportamiento de negativa. La model card no especifica el dataset de calibración, el número de capas modificadas, la magnitud de la proyección ni si hubo reentrenamiento posterior. No se documenta ningún proceso de RLHF o DPO adicional tras la modificación. El tag `arxiv:2612.06691` apunta a un paper referenciado, pero su contenido no está disponible en la información proporcionada.

## Capacidades

- Generación de texto y código: hereda las capacidades de Qwen2.5-Coder-7B-Instruct en autocompletado, generación de funciones, refactorización y explicación de código.
- Razonamiento y matemáticas: mantiene el rendimiento del base en tareas de razonamiento de nivel medio, aunque no hay benchmarks post-modificación publicados.
- Tool calling / function calling: soportado por herencia del checkpoint Instruct original.
- Conversación multi-turno: formato chat de Qwen2.5, con plantilla de mensajes system/user/assistant.
- Multilingüe: el base cubre decenas de idiomas, pero la model card solo declara inglés; el efecto de la abliteration sobre idiomas distintos del inglés no está documentado.
- Modo "decensored": responde a peticiones que el modelo base rechazaría, que es el propósito declarado del fine-tune.
- Sin capacidades de visión ni audio: es un modelo exclusivamente de texto.
- Sin modo thinking explícito: no se documenta un modo de razonamiento extendido tipo etiquetas think.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo sirve como caso de estudio para medir cuánto se degrada la utilidad y la seguridad al aplicar abliteration, comparando respuestas con el base en un conjunto de prompts de evaluación.
- Generación de código en entornos controlados: puede usarse en pipelines internos de autocompletado o generación de tests donde el equipo acepta el riesgo de contenido sin filtro y valida la salida con revisión humana.
- Red teaming y evaluación de robustez: útil para generar respuestas adversarias y probar clasificadores de contenido o guardarraíles en un sistema de moderación.
- Análisis de sesgos y contenido dañino: al no rechazar peticiones, facilita la recolección de respuestas para estudiar sesgos del modelo base sin la capa de negativa que enmascara el comportamiento subyacente.
- Prototipado de asistentes conversacionales sin restricciones temáticas: en entornos de investigación donde se necesita explorar respuestas a temas sensibles (ficción, debates, contenido para adultos consentido) sin que el modelo se niegue.
- Fine-tuning posterior: al ser un checkpoint Apache 2.0, puede servir como punto de partida para experimentos de investigación que requieran un modelo sin rechazos y con contexto de 32k tokens.
- Evaluación comparativa de checkpoints: útil para medir el impacto de la abliteration en benchmarks de código (HumanEval, MBPP) frente al base Qwen2.5-Coder-7B-Instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de HumanEval, MBPP, MMLU, GSM8K ni evaluaciones de seguridad post-abliteration. Tampoco se documenta la tasa de degradación respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB de pesos, más overhead de KV cache; se recomienda 18-20 GB en GPU.
- Cuantización 8 bits: ~8 GB de VRAM; cuantización 4 bits (GPTQ/AWQ/GGUF Q4): ~4-5 GB.
- GPU profesionales: A100 40/80 GB, H100, L40S, A10G; caben holgadamente en una sola GPU.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 y en RTX 3090/4080 (16-24 GB) con cuantización; en GPUs de 8-12 GB requiere cuantización 4 bits.
- Opciones de despliegue: transformers, vLLM, TGI (text-generation-inference), llama.cpp, Ollama y servidores compatibles con la API de endpoints.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modificación | Licencia | Acceso |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-Coder-7B-Instruct-heretic1x-general | 7,6 B | 32k (131k con YaRN) | Abliteration heretic 1.x | apache-2.0 | Gated |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7,6 B | 32k (131k con YaRN) | Ninguna | apache-2.0 | Abierto |
| Qwen/Qwen2.5-Coder-7B (base pre-instruct) | 7,6 B | 32k | Ninguna | apache-2.0 | Abierto |
| Modelos abliterated de la comunidad (p. ej. variantes de Llama 3.1 8B) | ~8 B | 128k | Abliteration | según base | Variable |

La comparación directa con el base es la más informativa: mismo tamaño, misma arquitectura y misma licencia, con la única diferencia de la supresión de rechazos. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- La abliteration degrada típicamente la coherencia y la utilidad del modelo; no se documenta cuánto en este caso.
- Riesgo elevado de generar contenido dañino, ilegal o sexualmente explícito sin filtro; no es apto para producción orientada al público sin moderación externa.
- Riesgo de alucinación heredado del base, potencialmente agravado por la modificación de pesos.
- La model card solo declara inglés; el comportamiento multilingüe no está verificado tras el fine-tune.
- Licencia Apache 2.0 declarada en los metadatos, pero el acceso está restringido y requiere aceptar condiciones; conviene revisar los términos del repo antes de uso comercial.
- El tag `arxiv:2612.06691` no está verificado en la información disponible; no se puede confirmar qué paper respalda la técnica.
- Sin benchmarks ni evaluaciones de seguridad publicadas: no hay evidencia de que el modelo mantenga las capacidades de código del base.
- El checkpoint base Qwen2.5-Coder-7B-Instruct tiene su propia licencia Apache 2.0, pero el uso de variantes decensored puede violar políticas de plataformas o términos de servicio de proveedores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-Coder-7B-Instruct-heretic1x-general
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio Qwen2.5-Coder (GitHub): https://github.com/QwenLM/Qwen2.5-Coder
- Blog oficial de Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder/
- Paper referenciado en tags (no verificado): arxiv:2612.06691

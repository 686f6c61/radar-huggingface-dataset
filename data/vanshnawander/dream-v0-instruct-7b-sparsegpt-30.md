# vanshnawander/Dream-v0-Instruct-7B-SparseGPT-30

## Resumen

Dream-v0-Instruct-7B-SparseGPT-30 es una versión podada del modelo de difusión para texto Dream-v0-Instruct-7B, publicado por el usuario vanshnawander en Hugging Face. El modelo base lo desarrolla Dream-org y emplea una arquitectura de difusión discreta para generación de lenguaje (masked diffusion), alternativa a los modelos autorregresivos habituales. Sobre ese checkpoint se ha aplicado una poda estructurada con SparseGPT con un objetivo del 30 % de parámetros eliminados y un patrón de bloque 3:10, lo que reduce el coste computacional de la inferencia manteniendo la mayor parte de las capacidades del modelo original.

El checkpoint se publica con pesos en formato safetensors, requiere código personalizado (`trust_remote_code=True`) para cargarse con `transformers` y se ha verificado mediante una pasada forward tras recargar los pesos. El repositorio ocupa 15,3 GB y contiene 7.615.616.512 parámetros en los metadatos del Hub. La relevancia de esta ficha radica en que muestra una técnica de compresión (poda estructurada con calibración) aplicada a un modelo de difusión de texto, un nicho poco explorado frente a la poda de transformers autorregresivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión discreta para texto (masked diffusion), variante Dream; modelo base transformer con código personalizado |
| Parametros totales | 7.615.616.512 (metadatos del Hub, tras poda; el base tiene ~7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se publican variantes GGUF ni AWQ/GPTQ en el repo) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Poda | 30 % estructurada, patrón 3:10, calibración WikiText-2 (128 x 2048 tokens, seed 42) |
| Modelo base | Dream-org/Dream-v0-Instruct-7B (commit 05334cb9faaf763692dcf9d8737c642be2b2a6ae) |

## Arquitectura y entrenamiento

El modelo base Dream-v0-Instruct-7B sigue la familia Dream de Dream-org, un modelo de difusión discreta para generación de texto que genera secuencias enmascarando y desenmascarando tokens de forma iterativa en lugar de predecir token a token de forma autorregresiva. Esta variante concreta no ha sido reentrenada: es un checkpoint podado del base mediante SparseGPT con poda estructurada al 30 % y patrón 3:10 (tres de cada diez pesos eliminados por bloque), calibrado con WikiText-2 (128 secuencias de 2048 tokens, semilla 42). El autor indica que la configuración de poda es idéntica a la usada en los checkpoints LLaDA y Dream Base de su colección.

El checkpoint se ha guardado y verificado mediante una pasada forward tras recargar los pesos, según la model card. No se proporcionan detalles sobre datos de entrenamiento del modelo base, número de tokens, composición del dataset ni si hubo RLHF o DPO. Tampoco se documenta si la poda afectó a capas de atención, MLP o ambas, más allá del patrón 3:10 y del porcentaje global del 30 %. La carga requiere `AutoModel.from_pretrained(repo_id, trust_remote_code=True)`.

## Capacidades

- Generación de texto mediante difusión discreta (desenmascarado iterativo), no autorregresiva.
- Instrucciones: el base es un modelo Instruct, por lo que se espera seguimiento de instrucciones y formato conversacional, aunque la poda puede degradar ligeramente esta capacidad.
- Razonamiento, código y matemáticas: capacidades heredadas del base Dream-v0-Instruct-7B, no verificadas en esta variante podada.
- Tool calling / function calling: no documentado en la información disponible.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (el base es principalmente inglés, pero no se confirma en esta ficha).
- Capacidades especiales: generación por difusión con posible control de pasos de denoising (característica de la familia Dream), no documentado en esta variante.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- **Despliegue en entornos con VRAM limitada**: la poda del 30 % reduce el tamaño de pesos y el coste de memoria frente al base de 7,6B, permitiendo servir el modelo en GPUs de 16-24 GB con cuantización adicional (aunque no se publican variantes cuantizadas).
- **Investigación en poda de modelos de difusión**: este checkpoint sirve como referencia reproducible para estudiar el impacto de SparseGPT con patrón 3:10 en modelos de difusión de texto, comparándolo con el base y con las variantes LLaDA/Dream Base de la misma colección.
- **Generación de texto con latencia controlable**: al ser un modelo de difusión, permite ajustar el número de pasos de denoising para intercambiar calidad por velocidad, útil en aplicaciones donde se necesita un compromiso flexible entre throughput y calidad.
- **Prototipado de asistentes conversacionales**: el base es Instruct, por lo que puede usarse en prototipos de chat y seguimiento de instrucciones en inglés, siempre que se valide la degradación introducida por la poda.
- **Benchmarking de técnicas de compresión**: comparar métricas de perplejidad y calidad generativa en WikiText-2 (el conjunto de calibración) frente al modelo original para medir la pérdida real de la poda.
- **Educación y experimentación**: modelo pequeño (7,6B) y de código abierto para estudiar arquitecturas de difusión discreta en texto sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente la verificación mediante una pasada forward tras recargar los pesos y remite a `pruning_statistics.json` para las métricas de poda, sin incluir valores de MMLU, HumanEval, GSM8K ni perplejidad en el texto proporcionado.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con pesos en fp16/bf16 (~15,3 GB de checkpoint), se necesitan aproximadamente 16-18 GB de VRAM para cargar el modelo completo; con cuantización a 8 bits bajaría a ~8-9 GB y a 4 bits a ~5-6 GB, aunque no se publican variantes cuantizadas oficiales.
- **GPU recomendadas**: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4080 (16-24 GB) para cuantización 8 bits.
- **Consumer GPU**: cabe en RTX 4090 (24 GB) en fp16 con margen ajustado; en GPUs de 16 GB requeriría cuantización.
- **Opciones de despliegue**: `transformers` con `trust_remote_code=True` es el método documentado. No se confirma soporte en vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura de difusión con código personalizado suele requerir integración específica.
- **Latencia y throughput**: no disponibles. En modelos de difusión, la latencia depende del número de pasos de denoising, que no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-SparseGPT-30 (este) | 7,6B (podado 30 %) | No disponible | Difusión discreta | No disponible | Hugging Face (0 descargas) |
| Dream-org/Dream-v0-Instruct-7B (base) | ~7,6B | No disponible | Difusión discreta | No disponible | Hugging Face |
| LLaDA (variante podada en la misma colección) | No disponible | No disponible | Difusión discreta | No disponible | Hugging Face (colección del autor) |
| Dream Base (variante podada en la misma colección) | No disponible | No disponible | Difusión discreta | No disponible | Hugging Face (colección del autor) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- **Degradación por poda**: la eliminación del 30 % de parámetros con patrón 3:10 puede reducir la calidad de generación, el seguimiento de instrucciones y el razonamiento frente al modelo base; no se publican métricas que cuantifiquen esta pérdida.
- **Licencia no especificada**: la ficha no indica licencia, por lo que el uso comercial no está claramente autorizado; debe consultarse la licencia del modelo base Dream-org/Dream-v0-Instruct-7B antes de cualquier despliegue.
- **Idiomas no confirmados**: no se documentan los idiomas soportados; se asume inglés por herencia del base, pero no está verificado.
- **Contexto no documentado**: se desconoce la longitud máxima de contexto, lo que impide planificar aplicaciones con ventanas largas.
- **Riesgo de alucinación**: como todo modelo de lenguaje de 7,6B, y agravado por la poda, puede generar contenido factualmente incorrecto; requiere validación en producción.
- **Soporte de ecosistema limitado**: al requerir `trust_remote_code=True` y no publicarse variantes GGUF/AWQ/GPTQ, el despliegue en motores de inferencia estándar (vLLM, llama.cpp) no está garantizado.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación comunitaria.
- **Verificación limitada**: el autor solo reporta una pasada forward tras recargar los pesos, sin evaluación de calidad generativa.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SparseGPT-30
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Commit del base referenciado: 05334cb9faaf763692dcf9d8737c642be2b2a6ae
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

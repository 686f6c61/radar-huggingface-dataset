# nirwan1265/biodes-intent-1.5b-r3

## Resumen

biodes-intent-1.5b-r3 es un modelo especializado de extracción de intención experimental para el dominio de la biología. Lo desarrolla el autor nirwan1265 como componente del proyecto Biodes (parte de la suite Biodes / Simitall / Bioana, con código en el repositorio BioCore). El modelo recibe la descripción en lenguaje natural de un experimento redactada por un investigador y devuelve, en formato JSON, el objetivo del análisis (efecto de tratamiento, interacción, curso temporal, supervivencia, asociación, mapeo de QTL, etc.), los factores implicados y sus roles, la variable respuesta y los elementos que faltan en la descripción.

Técnicamente es un ajuste fino mediante LoRA sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones). El entrenamiento se realizó con preguntas extraídas de secciones de métodos de artículos publicados y pares mínimos generados, etiquetados por un modelo profesor de mayor tamaño y validados con reglas. El resultado se distribuye también como GGUF cuantizado Q8_0 de 1,65 GB para ejecución en CPU con llama.cpp.

Su relevancia es acotada pero clara: demuestra un patrón de despliegue de modelos pequeños y especializados como "lectores de intención" dentro de pipelines de agentes científicos, donde la salida estructurada y verificable importa más que la fluidez general. No es un modelo de propósito general ni un asistente estadístico: el propio autor lo describe como una ayuda de planificación cuyas respuestas son contrastadas por el sistema Biodes contra el diseño y, en su defecto, sustituidas por reglas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA sobre el modelo base |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración de despliegue indicada en la model card); contexto nativo del modelo base no especificado en la información disponible |
| Tipos de cuantización | GGUF Q8_0 (1,65 GB); pesos safetensors en el repositorio |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar, y sobre él se aplica un adaptador LoRA. No se documentan en la información disponible cambios arquitectónicos propios ni innovaciones como atención lineal, decodificación especulativa o arquitecturas híbridas SSM; la contribución es el ajuste de comportamiento, no la arquitectura.

El corpus de entrenamiento combina preguntas tomadas de secciones de métodos de artículos publicados y pares mínimos generados de forma sintética. Las etiquetas las produce un modelo profesor de mayor tamaño y se verifican mediante reglas, un esquema de destilación con validación programática que busca reducir el ruido de etiquetado en una tarea de extracción estructurada. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO. La model card remite a `intent/README.md` del repositorio Biodes para consultar las puntuaciones y los datos de entrenamiento.

## Capacidades

- Extracción de intención experimental: identifica el objetivo del análisis a partir de una descripción en lenguaje natural.
- Clasificación de objetivos: efecto de tratamiento, interacción, curso temporal, supervivencia, asociación, mapeo de QTL y otras categorías del esquema.
- Identificación de factores y roles: distingue factores experimentales, niveles, covariables y variable respuesta.
- Detección de información faltante: señala qué elementos del diseño no aparecen en la descripción.
- Salida estructurada en JSON conforme a un esquema (`json_schema`), lo que permite validación automática.
- Compatibilidad con endpoints tipo OpenAI (`/v1/chat/completions`), según las etiquetas del repositorio.
- Despliegue en CPU mediante llama.cpp y llama-server.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Triaje de solicitudes de análisis estadístico: un servicio recibe la descripción de un experimento redactada por un investigador y el modelo devuelve el objetivo del análisis en JSON, lo que permite enrutar la petición al módulo de Biodes correspondiente sin intervención manual.
- Validación de formularios de diseño experimental: el modelo detecta campos ausentes (por ejemplo, ausencia de variable respuesta o de niveles de un factor) y devuelve la lista de omisiones para que la interfaz solicite la información que falta.
- Preprocesado en pipelines de agentes científicos: la salida estructurada alimenta pasos posteriores del sistema BioCore, que contrasta la propuesta con el diseño real y aplica reglas de respaldo cuando la extracción no es fiable.
- Catalogación de métodos en repositorios de artículos: procesar secciones de métodos de forma masiva para etiquetar el tipo de análisis estadístico empleado y construir índices consultables.
- Asistencia en la redacción de protocolos: comprobar que una descripción de experimento contiene los elementos mínimos que un análisis posterior necesita, antes de enviarla a revisión.
- Despliegue ligero en entornos con recursos limitados: con el GGUF Q8_0 de 1,65 GB puede ejecutarse en CPU dentro de un servidor modesto o incluso en un portátil, lo que facilita prototipos y entornos docentes sin GPU.
- Extracción de metadatos en herramientas de gestión de laboratorio: integrar el modelo en un LIMS para derivar automáticamente el tipo de análisis previsto a partir de notas libres del investigador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `intent/README.md` del repositorio Biodes para consultar las puntuaciones del modelo, pero esos datos no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 3,1 GB solo para pesos (1,54 mil millones de parámetros), más overhead de contexto y caché KV; aproximadamente 4 GB en la práctica.
- GGUF Q8_0: 1,65 GB en disco, ejecutable en CPU sin GPU.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en centros de datos, A100 o H100 quedan muy sobredimensionadas para este tamaño.
- Cabe holgadamente en GPU consumer; también en placas integradas y CPU.
- Opciones de despliegue: llama.cpp y llama-server (documentado en la model card con `-c 4096`), servidores compatibles con la API de OpenAI, y previsiblemente vLLM o TGI con los pesos safetensors, aunque estas últimas no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño y la cuantización, se espera una latencia de decodificación baja en CPU para salidas JSON cortas, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparación se limita a características estructurales frente a alternativas de tamaño y propósito parecidos.

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| biodes-intent-1.5b-r3 | 1,54 B | 4096 (configuración de despliegue) | Extracción de intención experimental en biología | Apache 2.0 | Hugging Face, GGUF incluido |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | Contexto nativo de Qwen2.5 (no detallado aquí) | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| Modelos de extracción JSON de propósito general (p. ej., variantes ajustadas de Llama 3.2 1B) | ~1-3 B | Variable | Salida estructurada genérica | Varía (Llama con licencia comunitaria) | Hugging Face |

La ventaja diferencial del modelo frente a un modelo general del mismo tamaño es la salida ceñida a un esquema JSON específico del dominio; su desventaja es que no sirve para tareas fuera de esa extracción y que su calidad solo puede evaluarse contra el conjunto de validación interno del proyecto Biodes.

## Limitaciones y advertencias

- No es un estadístico: el autor advierte explícitamente que es una ayuda de planificación y que Biodes verifica cada respuesta contra el diseño y recurre a reglas cuando falla.
- Riesgo de alucinación en la identificación de factores o en la detección de información faltante, especialmente con descripciones ambiguas o muy alejadas del estilo de las secciones de métodos usadas en el entrenamiento.
- Sesgo de dominio: entrenado con preguntas de artículos publicados y pares sintéticos, puede degradarse con jerga de laboratorio, idiomas distintos del inglés o descripciones coloquiales.
- Solo inglés: no hay soporte documentado de castellano ni de otros idiomas.
- Ventana de contexto de 4096 tokens en la configuración recomendada, suficiente para descripciones de experimentos pero no para documentos completos.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor y con la obligación habitual de conservar avisos de licencia; conviene verificar la licencia del modelo base Qwen2.5-1.5B-Instruct, también Apache 2.0.
- Proyecto con muy poca tracción (230 descargas, 0 likes en el momento de la consulta) y sin benchmarks públicos en la información disponible; no se recomienda para producción sin una evaluación propia sobre el dominio objetivo.
- La fecha de creación del repositorio (2026) debe tratarse con cautela en cualquier referencia externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirwan1265/biodes-intent-1.5b-r3
- Repositorio Biodes (BioDesignGPT): https://github.com/nirwan1265/BioDesignGPT
- Repositorio BioCore: https://github.com/nirwan1265/BioCore
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct

# nirwan1265/biodes-intent-1.5b-r2

## Resumen

biodes-intent-1.5b-r2 es un modelo de lenguaje especializado en la lectura de intenciones de diseño experimental biológico. Desarrollado por el usuario nirwan1265, parte de Qwen/Qwen2.5-1.5B-Instruct (licencia Apache 2.0) y se ha ajustado mediante un adaptador LoRA para recibir la descripción de un experimento en lenguaje natural y devolver, en formato JSON, el objetivo del análisis (efecto del tratamiento, interacción, curso temporal, supervivencia, asociación, mapeo de QTL, etc.), los factores implicados y sus roles, la variable respuesta y la información que falta.

El modelo actúa como el "lector de intención" del sistema Biodes, integrado en la suite Biodes / Simitall / Bioana (BioCore). Su función es convertir preguntas de investigadores en estructuras de datos que el resto del pipeline pueda validar y procesar. Está pensado para ejecutarse en CPU con llama.cpp, lo que facilita su despliegue en entornos de investigación sin GPU dedicada.

Con 1.543.714.304 parámetros y una ventana de contexto de 4096 tokens (según el ejemplo de arranque de llama-server), es un modelo compacto y orientado a una tarea muy concreta. Su relevancia radica en la especialización: en lugar de competir en capacidades generales, resuelve un paso específico del flujo de diseño experimental con salida estructurada y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-1.5B-Instruct, ajustado con LoRA) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (según el ejemplo de llama-server de la model card) |
| Tipos de cuantizacion | Q8_0 (GGUF publicado); el repo incluye safetensors y GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. Sobre esa base se ha entrenado un adaptador LoRA con preguntas extraídas de secciones de métodos de publicaciones científicas y pares mínimos generados, etiquetados por un modelo profesor de mayor tamaño y verificados mediante reglas. El resultado es un modelo que no genera texto libre, sino una estructura JSON conforme a un esquema predefinido.

La model card indica que el prompt exacto (instrucciones de sistema v2, esquema JSON y ajustes de decodificación) se distribuye en el archivo prompt.json. El entrenamiento se orienta a una tarea de extracción de intención con salida restringida por esquema (json_schema), con temperatura 0 recomendada para inferencia. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO más allá del ajuste supervisado con etiquetas del profesor.

## Capacidades

- Lectura de intención experimental: interpreta la descripción de un experimento y devuelve el objetivo de análisis en categorías como efecto del tratamiento, interacción, curso temporal, supervivencia, asociación o mapeo de QTL.
- Extracción estructurada: identifica los factores del objetivo y sus roles, la variable respuesta y los elementos que faltan en la descripción.
- Salida JSON conforme a esquema: soporta response_format con json_schema para restringir la respuesta a la estructura esperada.
- Integración con llama.cpp: ejecutable en CPU mediante llama-server y compatible con la API de chat completions.
- Especialización en biología y diseño experimental: el ajuste se ha realizado sobre preguntas de métodos publicados y pares mínimos del dominio.
- Capacidades generales heredadas de Qwen2.5-1.5B-Instruct: generación de texto y conversación, aunque el ajuste está orientado a la tarea de extracción.
- No se documentan en la información disponible capacidades de visión, audio, tool calling general ni modo de razonamiento extendido.

## Casos de uso

- Asistente de diseño experimental en laboratorio: el investigador describe su experimento en lenguaje natural y el modelo devuelve el objetivo de análisis, los factores y la variable respuesta, lo que permite al sistema Biodes validar el diseño antes de generar un plan estadístico.
- Preprocesamiento en pipelines de análisis biológico: la salida JSON se consume directamente por módulos posteriores (BioCore, Simitall, Bioana) que comprueban la coherencia del diseño y aplican reglas de respaldo.
- Detección de información faltante: el campo de "qué falta" permite al sistema solicitar al investigador los datos ausentes (réplicas, niveles de factor, covariables) antes de continuar.
- Clasificación de objetivos analíticos en grandes volúmenes de métodos: se puede procesar secciones de métodos de publicaciones para etiquetar automáticamente el tipo de análisis empleado.
- Despliegue en servidores sin GPU: al ejecutarse con llama.cpp en CPU y ocupar 1,65 GB en Q8_0, es adecuado para entornos de investigación con recursos limitados.
- Integración como microservicio: el endpoint /v1/chat/completions compatible con la API de OpenAI permite conectarlo a aplicaciones existentes que ya usan ese formato.
- Prototipado de asistentes científicos: sirve como componente de extracción de intención en herramientas de apoyo a la redacción de protocolos experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a intent/README.md del repositorio Biodes para consultar las puntuaciones y los datos de entrenamiento, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en Q8_0 el archivo GGUF ocupa 1,65 GB y puede ejecutarse en CPU.
- GPU recomendadas: no disponibles en la información; al ser un modelo de 1,5B, cabría en GPUs de consumo como RTX 3060 o superiores si se desea aceleración, aunque no se documenta.
- Cabe en GPU de consumo: sí, por tamaño (1,5B parámetros), aunque el caso de uso documentado es CPU.
- Opciones de despliegue: llama.cpp (llama-server) según la model card; el repo incluye safetensors y GGUF, por lo que también sería compatible con otros runners, aunque no se documentan explícitamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| biodes-intent-1.5b-r2 | 1,54B | 4096 | Lectura de intención de diseño experimental biológico | Apache 2.0 | Hugging Face (328 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 (según ficha del modelo base) | Asistente general | Apache 2.0 | Hugging Face |
| Modelos generales de 1-2B (p. ej. Llama 3.2 1B) | ~1,2B | 128K | Asistente general | Licencia comunitaria | Hugging Face |

La comparación directa con alternativas especializadas en lectura de intención experimental no está disponible en la información proporcionada. Frente al modelo base, biodes-intent-1.5b-r2 sacrifica generalidad por una salida estructurada y específica del dominio, con un contexto documentado menor (4096 tokens) que el del modelo base.

## Limitaciones y advertencias

- Es una ayuda de planificación, no un estadístico: la model card advierte que Biodes comprueba cada respuesta contra el diseño y recurre a sus reglas como respaldo.
- Riesgo de alucinación en la identificación de factores o variables respuesta cuando la descripción del experimento es ambigua o incompleta.
- Solo soporta inglés (language: en); no se documenta soporte multilingüe.
- Contexto limitado a 4096 tokens según el ejemplo de despliegue, lo que restringe la longitud de las descripciones de experimentos que puede procesar de una vez.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con métodos publicados, puede reflejar sesgos de la literatura científica utilizada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está diseñado para una tarea muy concreta y su uso fuera de ese dominio no está validado.
- El ajuste se realizó con etiquetas de un modelo profesor y verificación por reglas; la calidad depende de la cobertura de esos datos.
- No se documentan capacidades de tool calling general, agentes multi-paso ni visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirwan1265/biodes-intent-1.5b-r2
- Repositorio Biodes: https://github.com/nirwan1265/BioDesignGPT
- Repositorio BioCore: https://github.com/nirwan1265/BioCore
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct

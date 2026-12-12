# Pranavqwerty/text2sql-qwen-lora

## Resumen

Pranavqwerty/text2sql-qwen-lora es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante Supervised Fine-Tuning (SFT) sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct. El nombre del repositorio sugiere que el ajuste fino está orientado a la tarea de conversión de lenguaje natural a SQL (text-to-SQL), aunque la model card no documenta explícitamente ni el conjunto de datos ni los objetivos de entrenamiento. El autor es el usuario de Hugging Face Pranavqwerty y el artefacto se publicó en diciembre de 2026.

El modelo hereda la arquitectura y las capacidades del Qwen2.5-Coder-1.5B-Instruct original, un transformer decoder-only de 1.500 millones de parámetros especializado en generación de código, y añade encima un adaptador PEFT de bajo rango. Esto lo convierte en un artefacto ligero (el repositorio ocupa aproximadamente 0,1 GB) que debe cargarse junto con el modelo base para poder utilizarse. No es un modelo autónomo: requiere descargar Qwen2.5-Coder-1.5B-Instruct y aplicar el adaptador con la librería PEFT.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo típico de adaptador comunitario sin documentación, sin métricas publicadas y sin licencia declarada, lo que obliga a evaluar con cautela cualquier uso en producción. Sirve como referencia de cómo se estructuran los LoRA sobre modelos Qwen2.5-Coder y de los riesgos asociados a artefactos de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base); rango y dimensiones del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible; al ser un adaptador PEFT, la cuantizacion aplica al modelo base al que se fusiona o se carga |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT 0.22.0 |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |
| Tags | peft, lora, sft, transformers, trl, text-generation, conversational |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. La arquitectura subyacente es la del Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). Sobre esa base, el autor ha insertado matrices de bajo rango en las proyecciones del transformer, siguiendo el esquema clásico de LoRA descrito en el paper arXiv:1910.09700 (Hu et al., 2021), que aparece referenciado en los tags del repositorio.

El entrenamiento se realizó con Supervised Fine-Tuning (SFT) usando las librerías TRL y Transformers, según los tags. Sin embargo, la model card no especifica el número de tokens de entrenamiento, la composición del dataset, los hiperparámetros (rango del LoRA, alpha, dropout, tasa de aprendizaje, épocas) ni si se aplicaron técnicas adicionales como DPO o RLHF. Tampoco se documenta la infraestructura de cómputo ni el impacto ambiental. Toda esta información figura como "[More Information Needed]" en la model card original.

## Capacidades

- Generación de texto y código: hereda las capacidades del modelo base Qwen2.5-Coder-1.5B-Instruct, orientado a generación de código en múltiples lenguajes de programación.
- Conversión de lenguaje natural a SQL (text-to-SQL): el nombre del repositorio indica que el ajuste fino se orienta a esta tarea, aunque no se documenta el esquema de entrenamiento ni los dialectos SQL cubiertos.
- Formato conversacional: el tag "conversational" sugiere que el adaptador mantiene el formato de chat del modelo base, con roles de sistema, usuario y asistente.
- Tool calling / function calling: no documentado en la información disponible; el modelo base Qwen2.5-Coder-Instruct lo soporta, pero no se confirma que el adaptador lo preserve.
- Razonamiento multi-paso y agentes: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas; el modelo base es solo texto.

## Casos de uso

- Generación de consultas SQL en asistentes de análisis de datos: el adaptador puede integrarse en un chatbot que traduzca preguntas de negocio en lenguaje natural a sentencias SELECT sobre un esquema de base de datos conocido, aprovechando el ajuste específico text-to-SQL. Requiere validación humana antes de ejecutar las consultas.
- Prototipado rápido de interfaces de consulta: para demos internas donde un equipo quiere explorar la viabilidad de un asistente text-to-SQL sin desplegar un modelo grande, el tamaño del adaptador (0,1 GB) y del base (1,5B) permite ejecutarlo en una GPU consumer.
- Educación y formación en SQL: como generador de ejemplos de consultas a partir de descripciones en lenguaje natural, útil en entornos docentes para ilustrar cómo se traduce un requisito a SQL.
- Automatización de tareas de reporting: en pipelines internos que generan consultas parametrizadas sobre tablas conocidas, el modelo puede servir como borrador inicial que luego se revisa y se ejecuta con permisos restringidos.
- Investigación sobre adaptadores LoRA: como caso de estudio de un adaptador comunitario sin documentación, útil para analizar qué información mínima debería acompañar a un artefacto PEFT antes de publicarlo.
- Evaluación comparativa de técnicas de fine-tuning: para investigadores que quieran reproducir o contrastar el efecto de un SFT sobre Qwen2.5-Coder-1.5B-Instruct en tareas text-to-SQL, siempre que se construya un conjunto de evaluación propio dado que el autor no publica métricas.
- Integración en entornos de bajo recursos: al ser un adaptador pequeño, puede cargarse junto al base en GPUs con 8-12 GB de VRAM en cuantización de 4 bits, lo que facilita pruebas en portátiles con GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor no incluye métricas de evaluación (ni MMLU, ni HumanEval, ni GSM8K, ni métricas específicas de text-to-SQL como execution accuracy o exact match), ni comparaciones con otros modelos. Tampoco se documenta el conjunto de test utilizado.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa unos 0,1 GB; el modelo base Qwen2.5-Coder-1.5B-Instruct requiere aproximadamente 3 GB en FP16, unos 1,5-2 GB en cuantización de 8 bits y alrededor de 1 GB en 4 bits. La VRAM total debe sumar base + adaptador + overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Para cuantización de 4 bits basta con GPUs de 4 GB o incluso CPU con llama.cpp.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 6 GB o más en FP16, y en tarjetas de 4 GB con cuantización.
- Opciones de despliegue: Transformers + PEFT (carga del adaptador sobre el base), vLLM (soporta adaptadores LoRA), TGI, llama.cpp (requiere fusionar el adaptador y convertir a GGUF), Ollama (tras conversión a GGUF), y despliegue con Text Generation Inference.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al tratarse de un modelo de 1,5B, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pranavqwerty/text2sql-qwen-lora | 1,5B (base) + LoRA | No disponible | Adaptador PEFT sobre Qwen2.5-Coder-1.5B-Instruct | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 tokens (según documentación del modelo base) | Modelo completo | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente utilizado |
| Defog/sqlcoder-7b-2 | 7B | 16.384 tokens (según documentación del modelo) | Modelo completo especializado en text-to-SQL | CC BY-SA 4.0 (según el modelo) | Hugging Face |
| NumbersStation/nsql-350M | 350M | 2.048 tokens (según documentación del modelo) | Modelo completo especializado en text-to-SQL | CC BY-NC 4.0 (según el modelo) | Hugging Face |

La comparativa se basa en datos públicos de los modelos alternativos; para el adaptador de esta ficha no hay métricas publicadas que permitan comparar rendimiento en text-to-SQL. La principal diferencia es que los alternativos son modelos completos con licencia declarada, mientras que este es un adaptador sin licencia ni evaluación.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card es una plantilla sin rellenar; no se especifican datos de entrenamiento, hiperparámetros, licencia, idiomas ni limitaciones.
- Licencia no disponible: no se puede asumir ningún permiso de uso comercial. Cualquier despliegue en producción requiere contactar con el autor o sustituir el artefacto.
- Sin métricas de evaluación: no hay evidencia publicada de que el adaptador mejore al modelo base en text-to-SQL ni de que no degrade otras capacidades.
- Riesgo de alucinación: al ser un modelo de 1,5B ajustado con SFT, puede generar SQL sintácticamente válido pero semánticamente incorrecto, o inventar tablas y columnas que no existen en el esquema.
- Dependencia del modelo base: el adaptador no funciona de forma autónoma; requiere descargar Qwen2.5-Coder-1.5B-Instruct y cargarlo con PEFT 0.22.0 o compatible.
- Idiomas no declarados: no se puede garantizar un buen rendimiento en castellano ni en otros idiomas distintos del inglés, dado que no se documenta la composición del dataset.
- Contexto no confirmado: aunque el modelo base soporta contextos largos, el adaptador podría haber sido entrenado con secuencias más cortas, lo que limitaría su uso con esquemas de base de datos extensos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación por terceros.
- Riesgo de seguridad en SQL: si se integra en un sistema que ejecuta las consultas generadas, es imprescindible aplicar validación, permisos de solo lectura y revisión humana para evitar inyecciones o consultas destructivas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pranavqwerty/text2sql-qwen-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Paper de LoRA (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL: https://github.com/huggingface/trl
- Calculadora de impacto ambiental (referenciada en la model card): https://mlco2.github.io/impact

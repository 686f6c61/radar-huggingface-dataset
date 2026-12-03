# sweetand/qwen3.8-27b-1C

## Resumen

Qwen3.8-27B-1C es una adaptación mediante Supervised Fine-Tuning (SFT) del modelo base Qwen/Qwen3.8-27B, desarrollada por el usuario sweetand y publicada en Hugging Face. Su propósito es especializar un modelo de lenguaje de gran tamaño en el desarrollo sobre la plataforma 1C:Enterprise, incluyendo el lenguaje BSL (el equivalente a VBA/VB.NET dentro del ecosistema 1C), la estructura de volcados BSL+XML, los esquemas XML de configuración y las prácticas habituales de codificación de la plataforma.

El modelo hereda la arquitectura y ventana de contexto del Qwen3.8-27B original (hasta 262K tokens según la model card), con 27.320.697.856 parámetros totales confirmados en los pesos safetensors. Se distribuye tanto en formato safetensors como en GGUF, e incluye un adaptador LoRA separado (adapter_model.safetensors) para quienes quieran convertir a otros formatos o servir con vLLM, TensorRT-LLM u otros motores.

Es relevante porque el ecosistema 1C es enorme en Rusia y países de su órbita, pero está muy poco cubierto por los modelos generalistas. Esta adaptación ofrece asistencia concreta para navegación de metadatos, generación y refactorización de BSL, revisión de código y comprensión del lenguaje de consultas 1C, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.8-27B; detalles específicos no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262K tokens (ventana nativa de Qwen3.8, según model card) |
| Tipos de cuantizacion | GGUF (incluye variante Q4_K_M experimental); safetensors en precisión original; adaptador LoRA separado |
| Idiomas soportados | Ruso (principal), inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se afina mediante SFT (Supervised Fine-Tuning) sobre datos de dominio 1C:Enterprise. No se especifica en la información disponible si se emplearon técnicas adicionales como RLHF o DPO; la model card solo menciona la etapa SFT. El entrenamiento se realizó sobre datasets instruccionales y de formato chat con contextos largos (pares user → assistant), orientados a tareas reales de desarrollo y no a conversación general.

Los datos de SFT cubren: comprensión de la estructura de proyectos BSL+XML, estándares de desarrollo de la plataforma 1C:Enterprise, particularidades de los esquemas XML de los ficheros de configuración, lectura y modificación de bases de código abiertas de 1C, datasets de nombrado semántico de procedimientos, funciones, métodos, parámetros, variables y entidades de dominio (nombres basados en rol, efecto, resultado y dominio, no aleatorios), y datasets de comprensión del lenguaje de consultas 1C. No se indica el número total de tokens de entrenamiento ni la composición exacta del dataset. Se publica además un adaptador LoRA para quienes prefieran fusionarlo o convertirlo a otros formatos (nvfp4, vLLM, etc.).

## Capacidades

- Generación y refactorización de código BSL con adherencia al estilo y estándares de 1C:Enterprise.
- Navegación y explicación de la estructura de volcados BSL+XML y de los esquemas XML de configuración.
- Comprensión del lenguaje de consultas 1C.
- Nombrado semántico de procedimientos, funciones, parámetros, variables y entidades de dominio.
- Explicación de mecanismos típicos de la plataforma y de configuraciones.
- Asistencia en code review y análisis de código BSL ajeno.
- Modo thinking / non-thinking heredado de Qwen3.8.
- Tool calling / function calling heredado del modelo base.
- Capacidades de imagen a texto (pipeline image-text-to-text declarado en Hugging Face), heredadas del modelo base.
- Multilingüe limitado a ruso (principal) e inglés.

## Casos de uso

- Asistente de desarrollo 1C en el IDE: el modelo responde preguntas sobre dónde se ubica cada objeto o módulo dentro de un volcado XML, aprovechando su contexto de hasta 262K tokens para cargar fragmentos extensos de configuración.
- Generación de BSL en producción: puede integrarse en pipelines de generación de código con tool calling y validación posterior en el configurador o en tests (por ejemplo, Vanessa), reduciendo el trabajo repetitivo de escribir módulos y procedimientos.
- Refactorización y revisión de código: analiza módulos BSL existentes, propone mejoras alineadas con los estándares de 1C y detecta patrones problemáticos en revisiones de pull requests.
- Formación y onboarding de desarrolladores 1C: explica mecanismos de la plataforma, la organización de las configuraciones y el significado de los esquemas XML, sirviendo como asistente de documentación interna.
- Migración y análisis de bases de código abiertas: lee, explica y adapta patrones de proyectos 1C de código abierto, útil para reutilizar soluciones en configuraciones propias.
- Consultas y extracción de datos: ayuda a redactar y entender consultas 1C sobre las estructuras de metadatos, apoyándose en el conocimiento del lenguaje de consultas incluido en el entrenamiento.
- Nombrado consistente de entidades: genera nombres de procedimientos, funciones y variables según rol, efecto y dominio, útil para homogeneizar convenciones en equipos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27.320 millones de parámetros, en FP16/BF16 se requieren aproximadamente 55 GB de VRAM solo para pesos; en cuantización de 8 bits, unos 28 GB; en Q4_K_M (GGUF), alrededor de 16-18 GB, aunque estas cifras son estimaciones de cálculo y no datos publicados por el autor.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para FP16/BF16 con contexto largo; L40S 48 GB o A6000 48 GB para cuantizaciones de 8 bits; RTX 4090 24 GB solo viable con cuantizaciones de 4 bits y contextos moderados.
- Cabe en GPU de consumo: sí, con cuantización GGUF Q4_K_M o similar en RTX 4090 (24 GB) o RTX 3090 (24 GB); el contexto de 128K+ depende en gran medida del hardware, según advierte el autor.
- Opciones de despliegue: transformers (código de ejemplo en la model card), llama.cpp / Ollama con GGUF, vLLM y otros motores OpenAI-compatible tras fusionar el adaptador LoRA; el autor menciona explícitamente conversión a nvfp4, vLLM, strata y tensor fold.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-1C | 27,3B | hasta 262K | 1C:Enterprise / BSL / XML | Apache-2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen/Qwen3.8-27B (base) | 27,3B (aprox.) | hasta 262K | Generalista | Apache-2.0 | Hugging Face |
| Alternativas especializadas en 1C | no disponible | no disponible | 1C / BSL | no disponible | no disponible |

No se dispone de información sobre otros modelos especializados en 1C:Enterprise comparables en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinación de nombres de objetos de metadatos, rutas XML y APIs "típicas"; las respuestas deben validarse en el configurador o con tests (por ejemplo, Vanessa) antes de llevarlas a producción.
- El comportamiento fuera del dominio 1C puede ser más débil o inestable que el del modelo base.
- El contexto largo (128K+) depende fuertemente del hardware disponible.
- Idiomas limitados a ruso (principal) e inglés; no se garantiza un rendimiento equivalente en castellano.
- No sustituye la documentación oficial de 1C ni una auditoría de seguridad de la información.
- No es fuente de verdad sobre configuraciones cerradas o propietarias sin verificación del usuario.
- No garantiza código compilable o reglamentariamente correcto sin ejecución en el configurador o en CI.
- Uso comercial permitido bajo Apache-2.0, pero deben respetarse las licencias de las bases de código abierto de 1C incluidas en el entrenamiento.
- La model card incluye parámetros de muestreo recomendados ligeramente distintos en dos secciones (temperature 0,6-0,7 y repetition_penalty 1,1 frente a 1,3); conviene experimentar con ambos conjuntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sweetand/qwen3.8-27b-1C
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Artículo del autor en Habr: https://habr.com/ru/articles/1104848/

# Rolbol07/RolBol-Code-11B-GGUF

## Resumen

RolBol Code 11B es un modelo de lenguaje especializado en generación de código, desarrollado por RolBol Systems. Esta ficha corresponde concretamente a la publicación oficial de pesos cuantizados en formato GGUF del modelo instruct `RolBolSystems/RolBol-Code-11B-Instruct`, orientada a ejecución local mediante Ollama, llama.cpp, LM Studio y vLLM. El modelo cuenta con 12.276.772.352 parámetros reales (12,28B) y una arquitectura transformer densa de 48 capas, descrita por el autor como una profundización (depth-upscaling) desde una base de 36 capas de la familia Qwen2.5.

El modelo se posiciona para tareas de ingeniería de sistemas, desarrollo backend de producción y operaciones técnicas en Linux/DevOps, con una ventana de contexto nativa de 32.768 tokens y RoPE theta de 1.000.000. La publicación GGUF incluye cuantización Q4_K_M de aproximadamente 6,9 GB, lo que permite su despliegue en hardware de consumo.

La relevancia de esta ficha radica en que ofrece una vía práctica para probar un modelo de código de ~12B en local con licencia Apache 2.0, aunque la información pública disponible es limitada: no se detallan datos de entrenamiento, benchmarks ni composición del dataset, y el repositorio tiene un volumen de descargas e interacción bajo (415 descargas, 1 like en el momento de la consulta).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, 48 capas (depth-upscaled desde base de 36 capas Qwen2.5) |
| Parámetros totales | 12.276.772.352 (12,28B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (RoPE theta 1.000.000) |
| Tipos de cuantización | Q4_K_M (k-quants medium, ~6,9 GB); el repositorio GGUF puede contener otras variantes, no detalladas |
| Idiomas soportados | No disponible (la model card no especifica idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base Instruct se distribuye presumiblemente en safetensors, no confirmado en la información disponible |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 48 capas, descrito por el autor como una profundización desde una base de 36 capas de la familia Qwen2.5. Emplea RoPE con theta de 1.000.000, lo que habilita la ventana de 32.768 tokens. El modelo base es `RolBolSystems/RolBol-Code-11B-Instruct`, del que esta publicación es una cuantización oficial en GGUF. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste instruct adicional más allá de lo que indica el nombre del modelo base.

Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa, atención lineal o mecanismos híbridos. La model card se limita a indicar el enfoque en código de sistemas, backend de producción y resolución autónoma de problemas, sin detallar el proceso de entrenamiento ni las fuentes de datos.

## Capacidades

- Generación de texto y código, con foco declarado en código de sistemas, backend de producción y tareas técnicas de Linux/DevOps.
- Resolución autónoma de problemas de ingeniería, según la descripción del autor.
- Conversación multi-turno (tag `conversational`), con plantilla de chat basada en tokens `im_start`/`im_end` al estilo Qwen.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integración en servicios de inferencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el autor menciona "resolución autónoma de problemas" sin detallar mecanismos.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente de código en local: el modelo puede ejecutarse con Ollama o llama.cpp en una estación de trabajo y emplearse para autocompletar, explicar y refactorizar código sin enviar datos a servicios externos, gracias a su formato GGUF Q4_K_M de ~6,9 GB.
- Generación de código de sistemas en Rust/C/C++: la model card incluye ejemplos de prompts como la implementación de una caché LRU optimizada en Rust, lo que sugiere un uso orientado a estructuras de datos y código de bajo nivel.
- Automatización de tareas DevOps: con 32.768 tokens de contexto puede procesar logs extensos, ficheros de configuración y scripts de despliegue para generar diagnósticos o parches.
- Integración en pipelines de CI/CD: mediante su compatibilidad con endpoints y llama.cpp, puede desplegarse como servicio de revisión de código o generación de tests en un runner con GPU.
- Desarrollo backend de producción: adecuado para generar y revisar código de APIs, consultas SQL y lógica de servidor, según el enfoque declarado por el autor.
- Prototipado rápido en entornos con hardware limitado: al caber en GPUs de consumo con cuantización Q4_K_M, sirve para experimentar con un modelo de ~12B especializado en código sin infraestructura dedicada.
- Educación y análisis de código: puede emplearse para explicar fragmentos de código o traducir entre lenguajes en entornos docentes, con la ventaja de la licencia Apache 2.0 para uso comercial y de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB con cuantización Q4_K_M (~6,9 GB de pesos más overhead de contexto y KV cache); el modelo sin cuantizar en FP16 requeriría del orden de 24-25 GB.
- GPU recomendadas: para FP16, A100 40 GB, H100 o RTX 4090 (24 GB) con margen limitado; para Q4_K_M, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores.
- Cabe en GPU de consumo: sí, con Q4_K_M en GPUs de 8-12 GB o más, ajustando la longitud de contexto.
- Opciones de despliegue: Ollama (incluye comando directo desde Hugging Face Hub), llama.cpp, LM Studio y vLLM, según la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RolBol Code 11B (GGUF) | 12,28B | 32.768 | Apache 2.0 | Hugging Face | Especializado en código; sin benchmarks publicados |
| Qwen2.5-Coder 14B | 14B (no confirmado en la información) | No disponible | No disponible en la información | Hugging Face | Familia base citada por el autor; datos no verificados en esta ficha |
| Modelos de código de ~12-14B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos verificados |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas; los datos de modelos comparables no están confirmados en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni otras pruebas, lo que dificulta evaluar su calidad frente a alternativas.
- Información de entrenamiento opaca: no se detallan tokens, composición del dataset ni proceso de alineación, lo que limita la evaluación de sesgos y robustez.
- Idiomas no especificados: la model card no declara idiomas soportados; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks ni documentación de alineación, no puede acotarse su magnitud.
- Trazabilidad limitada: el modelo base es una profundización de una arquitectura Qwen2.5 según el autor, pero no se aportan detalles verificables del proceso de upscaling.
- Licencia Apache 2.0: permite uso comercial y de investigación, pero conviene revisar las obligaciones de atribución y las posibles licencias heredadas del modelo base.
- Madurez del proyecto: con 415 descargas y 1 like, el ecosistema y la validación comunitaria son reducidos; para producción conviene realizar una evaluación propia antes de adoptarlo.
- Contexto de 32.768 tokens: suficiente para muchos casos, pero inferior a modelos con ventanas de 128K o superiores; además, el rendimiento en contextos largos no está documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rolbol07/RolBol-Code-11B-GGUF
- Modelo base Instruct: https://huggingface.co/RolBolSystems/RolBol-Code-11B-Instruct
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo (el único resultado devuelto corresponde a una página de tiendas de Lidl, sin relación con el modelo).

# RepublicOfModders/DeepSeek-V4-Flash-DSpark

## Resumen

DeepSeek-V4-Flash-DSpark es una variante del checkpoint DeepSeek-V4-Flash, el modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek AI dentro de la serie DeepSeek-V4. El modelo base cuenta con 284.000 millones de parámetros totales (13.000 millones activados por token) y una ventana de contexto de un millón de tokens. La versión DSpark publicada por el usuario RepublicOfModders no introduce cambios en los pesos: añade un módulo de decodificación especulativa sobre el mismo checkpoint, orientado a acelerar la inferencia.

La relevancia de esta ficha radica en dos factores. Por un lado, DeepSeek-V4-Flash es una de las propuestas abiertas más eficientes en contexto largo gracias a su arquitectura de atención híbrida (CSA + HCA), que reduce drásticamente el coste de inferencia y de caché KV en ventanas de 1M de tokens. Por otro lado, la variante DSpark demuestra cómo acoplar decodificación especulativa a un MoE ya entrenado sin reentrenar el modelo principal, algo útil para despliegues con restricciones de latencia.

El repositorio tiene un tamaño aproximado de 166,9 GB, se distribuye en formato safetensors con cuantización mixta FP4/FP8 y declara licencia MIT. No consta información sobre idiomas soportados ni sobre parámetros verificados por el recuento automático de la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención híbrida CSA + HCA y conexiones mHC |
| Parametros totales | 284B (modelo base DeepSeek-V4-Flash) |
| Parametros activos | 13B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP4 + FP8 mixto (expertos MoE en FP4, resto en FP8); tags del repo: 8-bit, fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

DeepSeek-V4-Flash es un modelo MoE de 284B parámetros totales con 13B activados por token. Su arquitectura introduce dos innovaciones principales respecto a DeepSeek-V3.2: un mecanismo de atención híbrida que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA), y conexiones residuales mejoradas denominadas Manifold-Constrained Hyper-Connections (mHC). Según la documentación del autor, en el escenario de 1M de tokens el modelo Pro de la familia requiere solo el 27 % de los FLOPs de inferencia por token y el 10 % de la caché KV de DeepSeek-V3.2, lo que da una idea de la ganancia de eficiencia del diseño de atención.

El entrenamiento se realizó sobre más de 32 billones (32T) de tokens diversos. El post-entrenamiento sigue un paradigma en dos fases: primero se cultivan expertos de dominio mediante SFT y RL con GRPO, y después se consolida un modelo unificado mediante destilación on-policy. Para el optimizador se emplea Muon, que según la documentación acelera la convergencia y mejora la estabilidad del entrenamiento.

La variante DSpark añade un módulo de decodificación especulativa sobre el mismo checkpoint, sin modificar los pesos del modelo base. El código de ejemplo de inferencia se encuentra en la carpeta `inference` del repositorio y el proyecto asociado es DeepSpec, del propio DeepSeek.

## Capacidades

- Generación de texto y razonamiento en contexto largo, con ventana de hasta 1M de tokens.
- Razonamiento matemático y de código de nivel competitivo (el modelo Pro-Max se sitúa en la parte alta de los benchmarks de código abierto según la documentación).
- Modo de razonamiento extendido (variantes Max) con mayor presupuesto de pensamiento; en Flash-Max el rendimiento de razonamiento se acerca al de la versión Pro.
- Capacidades agénticas y de razonamiento multi-paso, con soporte para flujos de trabajo complejos.
- Decodificación especulativa integrada en la variante DSpark para reducir la latencia de generación.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Análisis de repositorios completos y documentación técnica extensa: con 1M de tokens de contexto, el modelo puede ingerir un proyecto entero o un corpus de documentación y responder preguntas cruzadas sin trocear, algo útil para asistentes de código.
- Atención al cliente de largo recorrido: conversaciones multi-turno con historial extenso y base de conocimiento adjunta, aprovechando la ventana de 1M y el bajo coste de caché KV del diseño CSA/HCA.
- Generación de código en producción: integración en pipelines de CI/CD para revisión de cambios, generación de tests y explicación de errores, con la variante DSpark para reducir latencia en entornos interactivos.
- Procesamiento de documentos legales o financieros: contratos, expedientes o informes anuales de cientos de miles de tokens donde se requiere coherencia global y citas precisas.
- Agentes autónomos de múltiples pasos: planificación y ejecución de tareas con herramientas externas, aprovechando el razonamiento extendido de las variantes Max.
- Investigación y análisis científico: resumen y síntesis de bibliografía extensa, extracción estructurada de datos y comparación entre decenas de artículos en una sola pasada.
- Servicios de búsqueda aumentada (RAG) de gran escala: recuperación sobre corpus masivos sin necesidad de reordenar o comprimir el contexto agresivamente.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación del modelo base (DeepSeek-V4-Flash-Base) frente a DeepSeek-V3.2-Base y DeepSeek-V4-Pro-Base. La información disponible solo muestra la primera fila de esa tabla:

| Benchmark (metrica) | Shots | DeepSeek-V3.2-Base | DeepSeek-V4-Flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---|---|---|
| Arquitectura | - | MoE | MoE | MoE |
| Parametros activados | - | 37B | 13B | 49B |
| Parametros totales | - | 671B | 284B | 1.6T |
| AGIEval (EM) | 0-shot | 80.1 | 82.6 | 83.1 |

No se han publicado en la información disponible el resto de resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) ni métricas específicas de la variante DSpark.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 166,9 GB en cuantización mixta FP4/FP8. Con 13B parámetros activos por token, el cuello de botella es la memoria para cargar los 284B totales, no el coste por token.
- GPU recomendadas: para servir el modelo completo en FP4/FP8 se necesitan nodos multi-GPU (varias H100 o A100 de 80 GB). No es viable en una única GPU consumer.
- GPU consumer: no cabe en RTX 4090 ni en tarjetas de 24 GB. Solo sería posible con cuantizaciones agresivas adicionales no documentadas en el repositorio.
- Opciones de despliegue: la librería declarada es transformers; la model card referencia un ejemplo de inferencia propio en la carpeta `inference` del repositorio y el proyecto DeepSpec para la decodificación especulativa. No se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa de DSpark está orientada a reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-DSpark | 284B | 13B | 1M | MIT | Variante con decodificación especulativa |
| DeepSeek-V4-Flash | 284B | 13B | 1M | MIT | Modelo base sin módulo especulativo |
| DeepSeek-V4-Pro | 1.6T | 49B | 1M | MIT | Versión superior de la familia |
| DeepSeek-V3.2 | 671B | 37B | no disponible | no disponible | Generación anterior; AGIEval 80.1 frente a 82.6 de V4-Flash |

La comparativa con modelos de otras familias (Llama, Qwen, Mistral) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La variante DSpark no es un modelo nuevo: es el mismo checkpoint con un módulo de decodificación especulativa. Cualquier limitación de DeepSeek-V4-Flash aplica igualmente aquí.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, publicado por un usuario tercero (RepublicOfModders) y no por la organización oficial deepseek-ai. Conviene verificar la integridad de los pesos frente al checkpoint oficial antes de usarlo en producción.
- El recuento de parámetros de la plataforma no está verificado; el tamaño de 284B/13B procede de la model card del modelo base.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- Licencia MIT declarada, permisiva para uso comercial, pero al tratarse de un repositorio de tercero conviene revisar el LICENSE del repositorio oficial de DeepSeek-V4 antes de desplegar.
- El tamaño de 166,9 GB implica requisitos de almacenamiento y memoria muy altos; no es desplegable en hardware consumer.
- No se documentan benchmarks específicos de la variante DSpark ni del modo de razonamiento extendido de Flash-Max.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RepublicOfModders/DeepSeek-V4-Flash-DSpark
- Informe técnico (arXiv): https://arxiv.org/abs/2606.19348
- Proyecto DeepSpec: https://github.com/deepseek-ai/DeepSpec
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Modelo base DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Modelo base DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Modelo DeepSeek-V4-Pro: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
- Modelo DeepSeek-V4-Pro-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-Base
- Página oficial de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai

# yugeshkarunamurthy/Nanbeige4.3-3B-oQ8e

## Resumen

Nanbeige4.3-3B-oQ8e es una conversión cuantizada en formato MLX del modelo Nanbeige4.3-3B, desarrollado originalmente por Nanbeige LLM Lab y publicado en este repositorio por el usuario yugeshkarunamurthy. Se trata de un modelo de lenguaje causal de tipo agente ("agentic") con 3.000 millones de parámetros no de embedding, pensado para tareas de ingeniería de software, razonamiento, planificación y uso de herramientas en múltiples pasos. La versión original emplea una arquitectura Looped Transformer, que reutiliza capas del transformer para aumentar la profundidad computacional efectiva sin incrementar proporcionalmente el número de parámetros.

La relevancia de esta ficha concreta radica en la cuantización: se aplica un esquema oQ8e de precisión mixta sensible a la sensibilidad de cada peso ("sensitivity-aware mixed precision"), orientado a preservar las capacidades de razonamiento, codigo y planificación del modelo original mientras se reduce el consumo de memoria en Apple Silicon. El modelo base soporta una ventana de contexto de hasta 512K tokens, modos de pensamiento ("thinking") y no pensamiento, y llamadas a herramientas.

El repositorio ocupa 4,5 GB y se distribuye bajo licencia Apache-2.0. No incluye ajuste fino adicional, destilación ni reentrenamiento respecto al modelo base; es únicamente una conversión cuantizada para MLX-LM y oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer con reutilización de capas) |
| Parametros totales | 3B no de embedding (recuento no verificado por el repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 512K tokens en el modelo original; la capacidad efectiva depende del motor de inferencia y de la memoria unificada disponible |
| Tipos de cuantizacion | oQ8e (precisión mixta sensible a la sensibilidad, 8 bits); el ecosistema oQ incluye además oQ4e, oQ5e y oQ6e como presets alternativos |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX Safetensors (formato MLX, no GGUF ni safetensors estándar de PyTorch) |

Datos adicionales del repositorio: biblioteca `mlx`, pipeline `text-generation`, etiqueta de cuantización `8-bit`, modelo base `Nanbeige/Nanbeige4.3-3B`, 83 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B deriva de Nanbeige4.2-3B y conserva la arquitectura Looped Transformer: en lugar de apilar un número fijo de capas, el modelo reutiliza las capas existentes en varios ciclos, lo que incrementa la profundidad computacional efectiva y, con ello, la capacidad de razonamiento, manteniendo un recuento de parámetros reducido (3B no de embedding). Esta es la innovación arquitectónica principal frente a un transformer convencional del mismo tamaño.

El entrenamiento del modelo original combina varias etapas: ajuste fino supervisado (SFT), destilación on-policy (OPD) a partir del modelo profesor Nanbeige4.3-33B, aprendizaje por refuerzo (RL), optimización a nivel de token guiada por el profesor, optimización de respuestas ponderada por recompensa, entrenamiento específico en interacciones de agente difíciles, formatos de entrenamiento con y sin modo de pensamiento, y supervisión de recuperación de errores en tareas de horizonte largo. La destilación on-policy desde un profesor de 33B es el mecanismo clave para trasladar capacidades de razonamiento y agente a un modelo compacto. La conversión aquí publicada no añade entrenamiento alguno: es una cuantización oQ8e del modelo base.

## Capacidades

- Generación de texto y razonamiento en modo pensamiento ("thinking mode") y modo directo ("non-thinking mode"), lo que permite ajustar profundidad de razonamiento frente a latencia.
- Generación de código y tareas de ingeniería de software, con soporte de planificación en múltiples pasos.
- Llamadas a herramientas y function calling, según el modelo original.
- Comportamiento de agente: razonamiento multi-paso, supervisión de tareas de horizonte largo y recuperación de errores.
- Capacidades matemáticas y científicas, según los objetivos declarados de la cuantización oQ8e.
- Generación de salida estructurada y formatos de función.
- Multilingüe limitado a inglés y chino.
- Contexto largo de hasta 512K tokens en el modelo original (sujeto al motor de inferencia y a la memoria disponible).

## Casos de uso

- Asistente de programación local en Apple Silicon: el modelo puede ejecutarse en MLX-LM u oMLX sobre un Mac con memoria unificada suficiente, generando código y planificando cambios en repositorios sin depender de la nube. La cuantización oQ8e reduce el consumo de memoria respecto a BF16 manteniendo alta fidelidad en tareas de código.
- Agente de automatización de tareas de desarrollo: gracias al soporte de tool calling y razonamiento multi-paso, puede encadenar llamadas a herramientas (lectura de ficheros, ejecución de comandos, consultas a APIs) en flujos de trabajo de horizonte largo.
- Generación de salida estructurada y function calling en pipelines de datos: el modelo puede producir JSON u otras estructuras para integraciones con sistemas externos, aprovechando el formato de entrenamiento con herramientas.
- Razonamiento matemático y científico asistido: el modo pensamiento permite resolver problemas paso a paso; el modo no pensamiento sirve para consultas rápidas donde la latencia importa más que la profundidad.
- Análisis de documentos largos en inglés o chino: la ventana de hasta 512K tokens del modelo original permite procesar contratos, informes o bases de código extensas, siempre que la memoria unificada del equipo lo permita.
- Prototipado de agentes de investigación: el modelo puede planificar búsquedas, sintetizar resultados y recuperarse de errores en tareas de investigación multi-paso, con el modo pensamiento activado para tareas complejas.
- Atención al cliente bilingüe (inglés/chino): conversaciones multi-turno con contexto largo, aunque la cobertura idiomática se limita a esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los beneficios de la cuantización oQ8e son objetivos previstos y que se requieren benchmarks independientes para establecer el rendimiento real de este checkpoint. No se deben asumir cifras de MMLU, HumanEval, GSM8K u otros conjuntos sin medición propia.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 4,5 GB, lo que da una cota superior del peso en disco; la memoria unificada necesaria para inferencia será algo mayor por el estado de la caché KV, especialmente con contextos largos.
- GPU recomendadas: el modelo está optimizado exclusivamente para Apple Silicon (MLX). No está pensado para GPUs NVIDIA ni para CUDA.
- Cabe en equipos consumer Apple Silicon: Macs con chip de la serie M y memoria unificada suficiente (orientativamente 8 GB o más para contextos cortos; más memoria para contextos largos). No se dispone de cifras oficiales de memoria mínima.
- Opciones de despliegue: MLX-LM y oMLX (se requiere una versión que soporte la arquitectura Looped Transformer de Nanbeige4.3). No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles. Dependen del chip Apple, de la memoria unificada y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-oQ8e (este) | 3B no de embedding | Hasta 512K (modelo original) | MLX Safetensors, Apple Silicon | Apache-2.0 | Cuantización oQ8e de precisión mixta; sin entrenamiento adicional |
| Nanbeige4.3-3B (base) | 3B no de embedding | Hasta 512K | Safetensors (formato original) | Apache-2.0 | Referencia BF16; mayor memoria, máxima fidelidad |
| Nanbeige4.3-33B (profesor) | 33B (no disponible el detalle) | no disponible | no disponible | no disponible | Modelo profesor usado en la destilación on-policy; mucho mayor |
| Otros presets oQ (oQ4e, oQ5e, oQ6e) | 3B no de embedding | Hasta 512K | MLX Safetensors | Apache-2.0 | Menor memoria y menor fidelidad objetivo que oQ8e |

No se dispone de datos de rendimiento comparativo medido entre estas variantes; la model card solo describe objetivos cualitativos de retención de calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se han publicado evaluaciones de sesgo para este checkpoint ni para el modelo base en la información proporcionada.
- Riesgo de alucinación: como todo modelo de lenguaje de 3B, puede generar contenido incorrecto, especialmente en tareas de razonamiento complejo; la cuantización puede introducir degradación adicional no medida.
- Limitaciones de idioma: solo inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- Contexto: aunque el modelo original soporta hasta 512K tokens, la capacidad efectiva depende del motor de inferencia, la memoria unificada y la configuración; no se garantiza el contexto completo en todos los equipos.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del repositorio de cuantización.
- Compatibilidad: requiere MLX-LM u oMLX con soporte de la arquitectura Looped Transformer; no funciona en ecosistemas CUDA, GGUF ni con motores estándar como vLLM u Ollama.
- Calidad de la cuantización: los beneficios declarados (fidelidad de razonamiento, retención de código) son objetivos del método, no resultados medidos; se recomienda validar en el caso de uso concreto antes de producción.
- Recuento de parámetros no verificado por el repositorio; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Repositorio con muy poca tracción (83 descargas, 0 likes) y creado recientemente; no hay garantía de mantenimiento ni de soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yugeshkarunamurthy/Nanbeige4.3-3B-oQ8e
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos del modelo.

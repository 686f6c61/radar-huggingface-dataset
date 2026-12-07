# scottlowry/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de la familia Qwen4 que combina 35.038B parámetros lógicos en el modelo de lenguaje con una tabla de embeddings N-gram de 20.480B parámetros, un codificador visual de 0.447B y una cabeza MTP (multi-token prediction) de 0.859B, sumando 56.823B parámetros totales en el checkpoint. El autor de esta versión cuantizada es scottlowry, que la ha generado con la herramienta oQ (oMLX v0.8.6rc1) en formato MLX para ejecución en hardware Apple Silicon.

El interés de esta ficha radica en su estrategia de cuantización mixta: asigna 4 bits por grupo de 64 a la mayoría de los pesos del transformer (33.018B, 58,1% del total), 8 bits a capas sensibles (2.218B) y mantiene en BF16 0.470B de pesos críticos, logrando un promedio efectivo de 4.958 bits por peso para el checkpoint completo. La tabla de embeddings N-gram ocupa 20.480B parámetros a 4 bits con grupo 32 (11.921 GiB), lo que supone el 36% del cómputo lógico pero solo el 36,3% del almacenamiento.

El modelo resuelve el problema de desplegar un MoE de gran tamaño con capacidades multimodales (visión) y decodificación especulativa (cabeza MTP) en memoria unificada de equipos Apple, con un repo de 35,2 GB que cabe en configuraciones de 64 GB o superiores. No obstante, la información pública disponible es muy limitada: no hay model card del modelo base, no se especifican benchmarks, licencia ni idiomas, y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con codificador visual y cabeza MTP; cuantización mixta oQ |
| Parámetros totales | 56.823.261.843 (56.823B) |
| Parámetros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: affine 4-bit grupo 64, 6-bit grupo 64, 8-bit grupo 64 y 128, BF16, N-gram affine 4-bit grupo 32; promedio 4.958 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), librería mlx |
| Componentes | LM 35.038B (19.569 GiB), N-gram embedding 20.480B (11.921 GiB), visión 0.447B (0.832 GiB), MTP head 0.859B (0.475 GiB) |
| Tamaño del repo | 35,2 GB (32.797 GiB de pesos) |
| Fecha de creación | 2026-12-07 |

## Arquitectura y entrenamiento

La información disponible solo cubre el proceso de cuantización, no el entrenamiento del modelo base. Se trata de una arquitectura MoE de la familia Qwen4 con 35.038B parámetros en el modelo de lenguaje, a la que se añaden tres componentes diferenciados: una tabla de embeddings N-gram de 20.480B parámetros (probablemente asociada a una estrategia de decodificación especulativa o de recuperación léxica), un codificador visual de 0.447B parámetros que habilita entrada de imágenes, y una cabeza MTP de 0.859B parámetros para predicción multi-token, técnica habitual para acelerar la generación mediante decodificación especulativa.

La cuantización, realizada con oQ (oMLX v0.8.6rc1), aplica precisión mixta según la sensibilidad de cada tensor: la mayoría de pesos del transformer van a 4 bits con grupo de 64 (4,50 bits/peso efectivos), un 3,9% de los pesos (2.218B) se mantiene a 8 bits con grupo 64 (8,50 bits/peso) y un 0,83% (0.470B) permanece en BF16 sin cuantizar. La tabla N-gram usa 4 bits con grupo 32 (5,00 bits/peso). El promedio resultante es de 4.934 bits/peso excluyendo la tabla N-gram y 4.958 bits/peso para el checkpoint completo. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el modelo de lenguaje de 35.038B parámetros soporta tareas generativas y de razonamiento multi-paso.
- Procesamiento de visión: el codificador visual de 0.447B parámetros permite entrada de imágenes, lo que habilita tareas de descripción, VQA y comprensión de documentos visuales.
- Decodificación especulativa: la cabeza MTP de 0.859B parámetros está diseñada para predecir múltiples tokens por paso y acelerar la inferencia.
- Embeddings N-gram: la tabla de 20.480B parámetros sugiere una estrategia de modelado léxico o de recuperación que puede mejorar la coherencia en secuencias largas.
- Tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamaño de 32.797 GiB permiten ejecutar el modelo en Mac Studio o MacBook Pro con 64 GB o más de memoria unificada, útil para desarrollo y pruebas sin depender de la nube.
- Asistentes multimodales en local: gracias al codificador visual, se puede usar para responder preguntas sobre capturas de pantalla, diagramas o documentos escaneados sin enviar datos a servicios externos.
- Prototipado de agentes con decodificación acelerada: la cabeza MTP permite generar respuestas más rápido en bucles de agente donde la latencia por token es crítica, aunque la integración con frameworks de agentes requiere validación adicional.
- Investigación en cuantización mixta: el checkpoint sirve como referencia para estudiar el impacto de distintas precisiones (4, 6, 8 bits y BF16) en la calidad de un MoE grande, comparando la distribución de bits documentada por el autor.
- Generación de código asistida en local: si el modelo base conserva las capacidades de código de la familia Qwen, podría integrarse en editores o pipelines de CI/CD en entornos con requisitos de privacidad, aunque no hay benchmarks que lo confirmen.
- Análisis de documentos largos con recuperación léxica: la tabla N-gram de 20.480B parámetros podría emplearse en tareas de búsqueda o grounding sobre corpus extensos, pendiente de validación empírica.
- Evaluación comparativa de decodificación especulativa: la cabeza MTP permite medir ganancias de throughput frente a decodificación autoregresiva estándar en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 32.797 GiB de pesos en el checkpoint; se recomienda al menos 40-48 GB libres para margen de activaciones y caché KV, por lo que un equipo de 64 GB es el mínimo práctico.
- Hardware objetivo: Apple Silicon con memoria unificada (M2 Ultra, M3 Ultra, M4 Max con 64 GB o más); el formato MLX no está pensado para GPUs NVIDIA.
- GPU consumer: no aplicable directamente por el formato MLX; para GPUs NVIDIA habría que reconvertir los pesos a otro formato, lo que no está soportado por este repo.
- Opciones de despliegue: mlx-lm y ecosistema MLX (oMLX); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la cabeza MTP está diseñada para mejorar la velocidad de generación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp | 56.823B totales (35.038B LM) | no disponible | MLX safetensors 4.958 bits/peso | no disponible | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | ~35B LM | no disponible | safetensors/BF16 | no disponible | no verificada en la información |
| Alternativas MoE cuantizadas para MLX | no disponible | no disponible | MLX | varía | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas; los datos de benchmarks y licencia del modelo base no están publicados en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits en la mayor parte de los pesos puede degradar la calidad frente al modelo base en tareas sensibles, como matemáticas o código; no hay evaluación publicada que lo cuantifique.
- No se especifica la licencia, lo que impide confirmar si el uso comercial está permitido; es un riesgo legal relevante para producción.
- El repositorio no registra descargas ni likes, y la model card se limita a la tabla de cuantización: no hay garantías de mantenimiento ni soporte.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a GPUs NVIDIA sin reconversión.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide planificar aplicaciones multilingües o de contexto largo con garantías.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la falta de benchmarks que permitan calibrar su fiabilidad.
- La tabla N-gram de 20.480B parámetros añade complejidad de implementación: requiere que el runtime MLX soporte esa arquitectura específica.
- No hay información sobre sesgos conocidos ni sobre el proceso de alineación del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx

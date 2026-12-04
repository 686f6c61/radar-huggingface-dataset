# vogel61/Qwen4-35B-A3B-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-oQ6h-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, publicada por el usuario vogel61 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint original de Qwen mediante la herramienta oQ (oMLX v0.8.5), que aplica cuantización de precisión mixta y genera pesos en formato MLX para su ejecución en hardware Apple Silicon. El modelo base emplea una arquitectura MoE (mezcla de expertos) con 31.389 millones de parámetros totales, de los cuales aproximadamente 3.000 millones se activan por token según la nomenclatura "A3B" del nombre, e incluye capacidades de visión (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction) para decodificación especulativa.

La relevancia de esta ficha radica en que documenta una de las primeras cuantizaciones comunitarias de la familia Qwen4 en el ecosistema MLX, lo que permite ejecutar un modelo multimodal de ~31B en equipos Apple con memoria unificada. El checkpoint ocupa 48,7 GB en el repositorio y emplea una distribución de bits muy heterogénea: desde 6 bits afines en la tabla de embeddings N-gram hasta BF16 en componentes sensibles, con una media efectiva de 12,399 bits por peso sobre el checkpoint completo.

Es importante señalar que la información pública disponible es muy limitada: la model card solo describe el proceso de cuantización y el desglose de almacenamiento, sin detallar datos de entrenamiento, licencia, idiomas o benchmarks. Esta ficha refleja exclusivamente lo que puede verificarse a partir de los metadatos y la documentación del autor, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con vision y cabeza MTP; pesos en formato MLX |
| Parametros totales | 31.389.186.707 (31,389B) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, U32, N-gram affine 6-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE), según se deduce de la etiqueta `qwen4_moe` y del sufijo A3B (aproximadamente 3.000 millones de parámetros activos por token sobre 31,389B totales). Incorpora además un codificador visual (0,447B de parámetros lógicos, 0,832 GiB en almacenamiento) que habilita el pipeline image-text-to-text, y una cabeza MTP (multi-token prediction) de 0,859B de parámetros lógicos (0,663 GiB) pensada para decodificación especulativa y aceleración de la generación.

La cuantización aplicada por oQ (oMLX v0.8.5) es de precisión mixta y asigna distintos niveles de bits según la sensibilidad de cada componente. La tabla de embeddings N-gram, que concentra 20,480B de pesos lógicos (65,247% del total), se almacena a 6 bits afines con grupo 32 y 7,00 bits efectivos por peso. El modelo de lenguaje (9,604B lógicos) se reparte entre affine 6-bit grupo 64 (0,805B), affine 8-bit grupo 128 (0,129B), affine 8-bit grupo 64 (2,726B), BF16 (0,973B) y U32 (6,275B, que ocupa 23,375 GiB y corresponde probablemente a los expertos o a componentes que requieren precisión completa). El resultado es una media efectiva de 22,536 bits por peso excluyendo la tabla N-gram, o 12,399 bits por peso sobre el checkpoint completo. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite tareas de visión-lenguaje como descripción de imágenes, VQA o extracción de información de documentos.
- Decodificación especulativa mediante la cabeza MTP, que puede acelerar la inferencia al predecir varios tokens por paso.
- Capacidades multilingües: no disponibles en la documentación (el modelo base Qwen suele ser multilingüe, pero no se confirma aquí).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantización mixta permiten ejecutar un modelo de ~31B en equipos con memoria unificada de 64 GB o superior, usando la librería mlx y el runtime de oMLX.
- Análisis de documentos con imagen: al ser image-text-to-text, puede procesar capturas, escaneos o figuras y generar descripciones o extraer datos estructurados en un flujo local sin depender de la nube.
- Asistente de código en local: el modelo base Qwen4 está orientado a tareas de código; esta versión cuantizada permite autocompletado y explicación de código en un portátil o estación Mac sin GPU dedicada.
- Prototipado de agentes multimodales: la combinación de visión, generación de texto y cabeza MTP facilita experimentar con pipelines de razonamiento multi-paso que alternan imágenes y texto.
- Investigación sobre cuantización: el desglose de bits por componente lo convierte en un caso de estudio útil para analizar el impacto de la precisión mixta en calidad y velocidad.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, es apto para procesar datos sensibles (informes médicos, documentos legales) sin enviarlos a servicios externos.
- Aceleración de inferencia con decodificación especulativa: la cabeza MTP permite medir la ganancia de throughput frente a la decodificación autoregresiva estándar en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint completo ocupa 48,65 GB (45,309 GiB) en disco; en memoria se requiere al menos esa cantidad más el overhead del runtime, por lo que se recomienda un mínimo de 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o más (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). No está pensado para GPUs NVIDIA/AMD, ya que los pesos están en formato MLX.
- Cabe en consumer GPU: no en GPUs de consumo tradicionales por el formato MLX; en Apple Silicon de gama alta sí es viable.
- Opciones de despliegue: librería mlx y runtime oMLX (oQ); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6h-mtp (este) | 31,389B totales, ~3B activos | no disponible | no disponible | MLX safetensors | Cuantización mixta comunitaria, con visión y MTP |
| Qwen/Qwen4-35B-A3B (base) | 31,389B totales, ~3B activos | no disponible | no disponible | safetensors | Checkpoint original sin cuantizar |
| Otras cuantizaciones comunitarias de Qwen4-35B-A3B | ~31,389B | no disponible | no disponible | GGUF / MLX | No se dispone de datos específicos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser una cuantización, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización mixta puede incrementar la degradación en tareas de razonamiento fino respecto al checkpoint original.
- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial; es imprescindible verificar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en producción.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe concreto.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo sin verificar la configuración del modelo base.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA sin reconversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación comunitaria ni de pruebas de calidad publicadas.
- La cuantización asigna U32 a 6,275B de pesos (23,375 GiB), lo que sugiere que una parte sustancial del modelo conserva alta precisión; conviene verificar el impacto real en memoria durante la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/vogel61/Qwen4-35B-A3B-oQ6h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx

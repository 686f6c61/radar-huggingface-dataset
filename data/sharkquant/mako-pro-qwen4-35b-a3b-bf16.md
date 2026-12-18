# SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16

## Resumen

Mako-Pro-Qwen4-35B-A3B-BF16 es un checkpoint de investigación en precisión BF16 publicado por SharkQuant, derivado del modelo base Qwen/Qwen4-35B-A3B mediante la fusión de adaptadores de código (Fable, DeepSeek y Kimi, a partes iguales). El modelo conserva la arquitectura Qwen4 MoE con capas GatedDeltaNet, codificador de visión, tensores nativos de predicción multi-token y una tabla completa de embeddings n-gram, lo que lo convierte en una fuente completa para conversión y cuantización posterior.

La relevancia de esta release radica en que es el checkpoint fuente completo del que se derivan las builds cuantizadas EXL3 de la serie Mako (Speed y Pro), publicadas para despliegue en hardware Intel Arc Pro B70. El autor advierte de que no dispone de benchmarks directos en BF16: las métricas reportadas corresponden a las versiones EXL3 a 4,17 bpw. El repositorio ocupa 113,7 GB (34 archivos safetensors) y está etiquetado como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE con capas GatedDeltaNet (Qwen4MoeForConditionalGeneration) |
| Parametros totales | 35B (denominacion del modelo; recuento sin verificar) |
| Parametros activos | 3B (denominacion A3B; 8 de 256 expertos enrutados por token mas experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint fuente); builds derivadas EXL3 a 4,17 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (34 archivos, 113,65 GB / 105,84 GiB) |

## Arquitectura y entrenamiento

El modelo tiene 40 capas de decodificador, con ocho expertos enrutados activos de 256 por token y un experto compartido separado. Incluye 30 capas GatedDeltaNet con pesos integrados, codificador de visión, tensores de predicción multi-token y tabla de embeddings n-gram. El índice contiene 1.466 tensores: 1.463 en BF16 y tres enteros.

El proceso de construcción partió de Swift Qwen4-35B-A3B y combinó adaptadores de código Fable, DeepSeek y Kimi (un tercio cada uno, omitiendo GLM). La actualización combinada se comprimió a rango 64 y se aplicó con fuerza 1,00 de forma uniforme en las 30 capas GatedDeltaNet, usando aritmética FP32 y un único redondeo a BF16. Solo cambiaron los tensores `in_proj_qkv`, `in_proj_z` y `out_proj` de esas capas; los 1.376 tensores restantes mantienen sus valores originales. El manifiesto de integración documenta cada tensor modificado con hashes SHA-256 de origen y fusión.

## Capacidades

- Generación de texto y razonamiento en siete dominios sintéticos evaluados: código, depuración multiarchivo, matemáticas, ciencia, finanzas cuantitativas, planificación y uso exacto de herramientas.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión integrado.
- Uso de herramientas y function calling, evaluado en el dominio de "exact tool use".
- Predicción multi-token nativa (tensores MTP incluidos en el checkpoint).
- Codificación asistida por adaptadores de código fusionados (Fable, DeepSeek, Kimi).
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación y revisión de código en pipelines de desarrollo: el modelo incorpora adaptadores de código fusionados y puede usarse como checkpoint fuente para derivar versiones cuantizadas destinadas a asistentes de programación.
- Depuración multiarchivo: evaluado específicamente en este dominio dentro del conjunto sintético de siete tareas, adecuado para análisis de errores que cruzan varios ficheros.
- Automatización con uso de herramientas: el dominio de "exact tool use" sugiere idoneidad para agentes que invocan funciones con argumentos precisos, aunque el autor recomienda revisar las llamadas generadas antes de ejecutarlas.
- Conversión y cuantización como fuente: al ser el checkpoint BF16 completo con índice y hashes, sirve como base reproducible para generar builds EXL3 u otras cuantizaciones.
- Investigación sobre fusión de adaptadores: los manifiestos de procedencia permiten reproducir y auditar la integración de adaptadores a rango 64.
- Evaluación comparativa de precisión: útil para estudiar la degradación entre BF16 y cuantizaciones de 4,17 bpw en tareas de razonamiento y código.
- Procesamiento imagen-texto: el codificador de visión integrado habilita tareas de descripción y razonamiento sobre imágenes, aunque no se han publicado evaluaciones específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en BF16 en la información disponible. Las únicas métricas reportadas corresponden a las builds EXL3 a 4,17 bpw ejecutadas en una Intel Arc Pro B70, sobre 1.400 tareas sintéticas con temperatura 0, semilla 472 y límite de 512 tokens:

| Modelo EXL3 | Aciertos / 1.400 | Precisión | Resueltas por minuto | Julios por resolución |
|---|---:|---:|---:|---:|
| Swift original | 1.167 | 83,36% | 74,87 | 189,44 |
| Mako Speed | 1.154 | 82,43% | 81,70 | 173,78 |
| Mako Pro | 1.165 | 83,21% | 80,23 | 177,10 |

Mako Pro resolvió 11 tareas más que Speed, con un 1,80% menos de resoluciones por minuto y un 1,91% más de energía por resolución. El intervalo de confianza pareado al 95% frente a Speed fue de −0,64 a +2,29 puntos porcentuales, por lo que el autor concluye que la evidencia no establece una mejora.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible; el autor advierte de que el almacenamiento (113,65 GB) incluye la tabla de embeddings y no predice la memoria en tiempo de ejecución, y que la inferencia BF16 puede requerir sustancialmente más recursos que la release cuantizada.
- GPU recomendadas: no disponible para BF16. El despliegue probado por el autor es en Intel Arc Pro B70 usando el checkpoint EXL3 enlazado.
- Cabe en GPU de consumo: no disponible; el tamaño del repositorio (113,7 GB) excede la VRAM de las GPU de consumo habituales en BF16.
- Opciones de despliegue: software que soporte explícitamente `Qwen4MoeForConditionalGeneration`, incluidos los embeddings n-gram; la configuración registra Transformers 5.26.0.dev0. Se recomienda verificar compatibilidad antes de asignar memoria.
- Latencia y throughput: no disponibles en BF16. En EXL3 sobre Arc Pro B70, Mako Pro alcanzó 80,23 resoluciones por minuto en el conjunto de evaluación descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mako-Pro-Qwen4-35B-A3B-BF16 | 35B (3B activos) | no disponible | Sin benchmark BF16; EXL3: 83,21% en 1.400 tareas | Apache 2.0 | Hugging Face (experimental) |
| Swift Qwen4-35B-A3B | 35B (3B activos) | no disponible | EXL3: 83,36% en 1.400 tareas | no disponible | Hugging Face (ukisai) |
| Mako Speed (EXL3) | 35B (3B activos) | no disponible | EXL3: 82,43%; 81,70 resoluciones/min | Apache 2.0 | Hugging Face (SharkQuant) |
| Mako Pro EXL3 4,17 bpw | 35B (3B activos) | no disponible | EXL3: 83,21%; 80,23 resoluciones/min | Apache 2.0 | Hugging Face (SharkQuant) |

## Limitaciones y advertencias

- Etiqueta experimental: el autor la incluye explícitamente en los tags del repositorio.
- Sin benchmarks directos en BF16: las métricas publicadas son de las builds EXL3 y no son extrapolables sin verificación.
- Riesgo de alucinación y errores en código o llamadas a herramientas: el autor recomienda revisar el código y las llamadas generadas antes de su uso.
- No apto para decisiones de alto riesgo: los tests no establecen idoneidad para trading u otras decisiones críticas.
- Requisitos de software específicos: necesita soporte de `Qwen4MoeForConditionalGeneration` y de los embeddings n-gram; la configuración apunta a Transformers 5.26.0.dev0.
- Descarga incompleta si se omiten archivos: la secuencia numerada de safetensors no es suficiente; es necesario descargar el repositorio completo siguiendo el índice.
- Ejecución de código remoto: revisar el código fuente incluido antes de habilitarla.
- Restricciones de licencia: Apache 2.0 exige conservar los avisos de atribución y modificación (NOTICE.md) al redistribuir el checkpoint o derivados.
- Idiomas soportados y longitud de contexto: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16
- Checkpoint EXL3 relacionado: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw
- Colección Mako: https://huggingface.co/collections/SharkQuant/sharkquant-mako-qwen4-fusion-series-6b254d8cd4b4c1d0ded8c41c
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Swift Qwen4-35B-A3B (origen de la fusión): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Guía del tokenizer: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16/blob/main/README-tokenizer.md
- Archivos de compatibilidad del tokenizer: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-BF16/tree/main/tokenizer-compat

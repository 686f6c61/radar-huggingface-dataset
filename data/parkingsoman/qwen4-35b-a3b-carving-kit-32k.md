# parkingsoman/Qwen4-35B-A3B-Carving-Kit-32K

## Resumen

Qwen4-35B-A3B-Carving-Kit-32K es un paquete de datos de investigación publicado por el usuario parkingsoman, no un modelo entrenado de forma convencional. Contiene estadísticas numéricas de activación precalculadas (un "vault" de activaciones compacto de 32K de contexto) y matrices Gram de retropropagación ("consumer pullback Grams") para las 40 capas del modelo base Qwen4-35B-A3B en su variante cuantizada oQ3e-mtp de mlx-community.

El kit está pensado para el proyecto Cale_Experimentation: permite aplicar técnicas de programable pruning y zero-SGD ("carving") para extraer especialistas más pequeños (por ejemplo, un especialista de 6B o un clasificador con el 99,5% de los parámetros eliminados) a partir del modelo base, sin necesidad de reconstruir el vault original de 54 GB.

Su relevancia actual radica en que reduce de forma drástica (17x) el almacenamiento necesario para experimentar con poda programable sobre un modelo MoE, manteniendo una paridad bit-exacta en el modo fit_mode="base". El repositorio ocupa 3,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo independiente: kit de estadisticas de activacion para el modelo base Qwen4 (qwen4_moe, MoE) |
| Parametros totales | No disponible (el modelo base se denomina 35B-A3B; el kit contiene solo estadisticas cuantizadas) |
| Parametros activos | No disponible (segun el nombre del modelo base, ~3B activos; no confirmado en la ficha) |
| Longitud de contexto | 32K (vault de activaciones compacto de 32K) |
| Tipos de cuantizacion | int8 (x_q), fp16 (escalas, pesos de router y Gram matrices); modelo base en oQ3e |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Estructura de estadisticas para libreria mlx (no safetensors; repo de 3,3 GB) |

## Arquitectura y entrenamiento

El kit no incluye un modelo entrenado, sino artefactos derivados del modelo base mlx-community/Qwen4-35B-A3B-oQ3e-mtp. Concretamente, proporciona estadísticas de activación cuantizadas a int8 (x_q), escalas en fp16, los 8 índices y pesos principales del router por token o capa, puntuaciones de energía base por neurona y matrices Gram de pullback en fp16 para 40 capas.

El proceso de construcción original del vault implicaba procesar el modelo completo y generaba aproximadamente 54 GB de datos con un tiempo de cómputo de 14 a 40 minutos; este kit lo reduce a 3,3 GB (17x menos) con paridad bit-exacta verificada en el modo fit_mode="base" del proceso de carving. El contenido se declara libre de texto crudo y sin solapamiento con conjuntos de evaluación.

## Capacidades

- Generación de texto, razonamiento y matemáticas: atribuibles al modelo base Qwen4-35B-A3B, no directamente al kit.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: atribuible al modelo base; no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidad especial del kit: adquisición de estadísticas de activación y matrices Gram para poda programable (programmable pruning) y extracción de especialistas.
- Modo "zero-SGD": permite procedimientos de carving sin descenso de gradiente estocástico.
- Compatibilidad con el modo fit_mode="base" del flujo de carving.

## Casos de uso

- Extracción de especialistas compactos: a partir del vault de 32K, se puede aplicar el proceso de carving para obtener un especialista de aproximadamente 6B parámetros en 1-4 minutos en un Mac de 24 GB o más, útil para tareas acotadas.
- Clasificadores extremadamente reducidos: el kit permite generar un clasificador "Micro-Jev" con el 99,5% de los parámetros eliminados en 1-2 minutos, adecuado para pipelines de clasificación de bajo coste.
- Investigación en poda programable: el kit proporciona las estadísticas necesarias para reproducir experimentos de pruning sin recomputar el vault de 54 GB, acelerando ciclos de investigación.
- Evaluación de técnicas zero-SGD: permite comparar metodologías de extracción de subredes sin gradiente, manteniendo paridad bit-exacta con el proceso completo.
- Desarrollo en Apple Silicon: al estar orientado a MLX, es adecuado para flujos de trabajo locales en Mac con memoria unificada de 24 GB o más.
- Reproducibilidad de experimentos: al no contener texto crudo ni solapamiento con evaluación, se puede compartir como artefacto de auditoría para experimentos de poda.
- Prototipado rápido de variantes del modelo base: se pueden generar variantes especializadas mediante el script carve a partir de ficheros de tarea JSON sin pasar por un entrenamiento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible para el kit en sí (3,3 GB en disco); el proceso de carving requiere 24 GB o más de memoria unificada en Mac según la documentación del autor.
- GPU recomendadas: Apple Silicon (Mac con memoria unificada de 24 GB o más) según el flujo documentado; no se especifican GPU NVIDIA/AMD.
- Tamaño en disco del kit: 3,3 GB.
- Tiempo de build del vault original: 14-40 minutos; con el kit se omite ese paso.
- Tiempo de carving: 1-4 minutos para un especialista de ~6B; 1-2 minutos para un clasificador con 99,5% de parámetros eliminados.
- Opciones de despliegue: librería mlx y el repositorio Cale_Experimentation; no se documentan vLLM, llama.cpp, Ollama ni TGI para este kit.
- Latencia y throughput de inferencia: no disponibles (no es un modelo desplegable por sí mismo).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Carving-Kit-32K | Kit de estadisticas para pruning | No aplica (repo 3,3 GB) | 32K | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-oQ3e-mtp | Modelo base cuantizado oQ3e | 35B-A3B | No disponible | No disponible | Hugging Face, MLX |
| Vault de investigación original | Estadisticas completas | No aplica (54 GB) | No disponible | No disponible | No publicado como kit |

No disponible para modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El kit no es un modelo autónomo: no puede usarse para inferencia directa; requiere el flujo de carving y el repositorio Cale_Experimentation.
- Requiere el modelo base mlx-community/Qwen4-35B-A3B-oQ3e-mtp, que no está incluido en este repositorio.
- Los artefactos están diseñados para MLX y Apple Silicon; el uso en CUDA o CPU no está confirmado.
- El kit incluye estadísticas numéricas del modelo base, pero no texto crudo ni solapamiento con evaluación; se recomienda revisar su encaje con los términos del modelo base previo a uso en producción.
- No se han publicado benchmarks de rendimiento de los especialistas resultantes en la información disponible.
- Se trata de un artefacto de investigación (etiqueta research) sinPipeline definido y con 0 descargas y 0 likes en el momento de la consulta; no hay indicios de validación comunitaria.
- Riesgo de sesgos y de alucinación: atribuible al modelo base, no cuantificado en la información disponible.
- Licencia Apache 2.0 en el kit; conviene verificar la licencia del modelo base y de las dependencias antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parkingsoman/Qwen4-35B-A3B-Carving-Kit-32K
- Repositorio Cale_Experimentation: https://github.com/ParkingSoman/Cale_Experimentation
- Guía de carving: https://github.com/ParkingSoman/Cale_Experimentation/blob/main/prototypes/CARVE_YOUR_OWN.md
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp

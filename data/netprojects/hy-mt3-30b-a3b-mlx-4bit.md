# netprojects/Hy-MT3-30B-A3B-MLX-4bit

## Resumen

Hy-MT3-30B-A3B es el modelo de traducción multilingüe más grande de la familia Hy-MT3 de Tencent, publicada el 24 de noviembre de 2026 en tres tamaños (1,8B, 7B y 30B-A3B). Se trata de un modelo de arquitectura mixta de expertos (MoE) con 30.064 millones de parámetros totales y aproximadamente 3.000 millones activos por token, distribuidos en 128 expertos. Su propósito es la traducción entre cerca de 100 idiomas y dialectos, incluyendo los 33 idiomas de Hy-MT2, cinco lenguas minoritarias y dialectos chinos, y 64 idiomas añadidos en esta versión (griego, rumano, húngaro, lenguas nórdicas y bálticas, entre otros).

El repositorio que nos ocupa, `netprojects/Hy-MT3-30B-A3B-MLX-4bit`, no es el modelo original de Tencent sino una conversión comunitaria a formato MLX cuantizada a 4 bits (afín, grupo 64) para su ejecución en Apple Silicon. Ocupa 16,9 GB en disco y está pensada para Macs con 32 GB de memoria unificada o más. Incluye una implementación propia de la arquitectura `hy_v3` (no soportada de serie por mlx-lm) que el autor distribuye dentro del repositorio y que se carga mediante `trust_remote_code`.

La relevancia de esta ficha es doble: por un lado, documenta el modelo base de traducción de Tencent y sus cifras de calidad declaradas; por otro, describe una conversión práctica que permite ejecutar un modelo de traducción de 30B en hardware de consumo Apple, algo que hasta hace poco requería GPUs de centro de datos. El autor advierte de que existe una compilación más reciente con cuantización por capas (LayerFit) y que esta se mantiene por compatibilidad con instalaciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`hy_v3`), 128 expertos, router sigmoide con sesgo por puntuación de experto, un experto compartido, primera capa densa |
| Parametros totales | 30.064.725.888 (30,06B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | Entrada de hasta ~8K tokens; hasta 4.096 tokens nuevos de salida (ajustes recomendados por Tencent) |
| Tipos de cuantizacion | 4 bits afín, grupo 64 (esta build); existen builds de 6 y 8 bits del mismo autor; router en float32 sin cuantizar |
| Idiomas soportados | Cerca de 100 idiomas y dialectos (33 de Hy-MT2, 5 lenguas minoritarias chinas, 64 nuevos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos denominada `hy_v3` por el autor de la conversión. Según la implementación MLX incluida en el repositorio, incorpora normalización RMS por cabeza en las proyecciones q/k, un router sigmoide con un sesgo ligado a la puntuación de cada experto, un experto compartido y una primera capa densa. Los pesos del router permanecen en float32 y no se cuantizan, lo que preserva la fidelidad del enrutamiento. La implementación fue validada contra la referencia `HYV3` de Hugging Face Transformers sobre un modelo aleatorio pequeño, con una diferencia relativa máxima de 3e-7 y decodificación con caché idéntica a un forward completo.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición exacta del dataset ni del detalle del proceso de alineación (RLHF/DPO). Tencent sí declara mejoras respecto a Hy-MT2 sobre datos reales: un 43% menos de errores de traducción, un 74% menos de omisiones o adiciones y un 40% menos de errores de seguimiento de instrucciones. El informe técnico completo se remite a arXiv 2611.27673. La conversión a MLX se realizó con mlx-lm sobre la revisión `08ae9ac` del modelo original, verificando que cada archivo fuente coincide con los hashes SHA-256 del Hub.

## Capacidades

- Traducción multilingüe entre cerca de 100 idiomas y dialectos, incluyendo lenguas minoritarias chinas y 64 idiomas añadidos respecto a Hy-MT2.
- Traducción con instrucciones de estilo, terminología y preferencias personales mediante plantillas de prompt.
- Traducción preservando delimitadores y datos estructurados (JSON, XML).
- Gestión de listas de terminología con el formato "`term` translates to `translation`".
- Modo no-thinking: Tencent declara que Hy-MT3-30B-A3B obtiene los mejores resultados globales de todos los modelos evaluados en modo no-thinking.
- Salida controlada: el prompt recomendado restringe la respuesta a la traducción sin explicaciones adicionales.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión o audio.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el modelo traduce entre idiomas europeos y asiáticos con instrucciones de estilo y listas de terminología, integrándose vía servidor compatible con OpenAI (`mlx_lm.server`) en flujos automatizados sobre Macs de desarrollo.
- Localización de productos de software: con soporte para JSON y XML y preservación de delimitadores, permite traducir ficheros de recursos y cadenas de interfaz sin romper la estructura.
- Traducción jurada o técnica asistida: las plantillas de terminología obligatoria permiten fijar glosarios por dominio (legal, médico, industrial) y reducir variaciones terminológicas.
- Atención al cliente multilingüe: con entradas de hasta ~8K tokens puede procesar hilos de conversación completos y traducir respuestas manteniendo el contexto del diálogo.
- Investigación lingüística sobre lenguas de bajos recursos: al cubrir cinco lenguas minoritarias chinas y dialectos, sirve para experimentos de traducción y evaluación en idiomas poco representados.
- Prototipado en Apple Silicon: desarrolladores que trabajan en MacBook Pro con 32 GB o más pueden desplegar un traductor de 30B en local sin GPU dedicada, usando `mlx_lm.generate`, Python o el servidor HTTP.
- Traducción de correspondencia y documentos personales con requisitos de privacidad: al ejecutarse íntegramente en local, los textos no salen del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de la conversión aporta únicamente pruebas internas de fidelidad y una prueba de humo de traducción:

| Build | Tamano | Mismo siguiente token que bf16 | Prueba de humo de traduccion | Memoria de Mac sugerida |
|---|---|---|---|---|
| MLX-6bit (recomendada) | 24,4 GB | 100,0% | 10/10 | 48 GB+ |
| MLX-8bit | 32,0 GB | 100,0% | 10/10 | 48 GB+ |
| MLX-4bit (esta build) | 16,9 GB | 97,1% | 10/10 | 32 GB+ |

Las cifras de calidad del modelo base (43% menos errores de traducción, 74% menos omisiones, 40% menos errores de instrucciones frente a Hy-MT2) son declaraciones de Tencent recogidas en la model card, no resultados reproducidos de forma independiente en esta ficha.

## Requisitos de hardware

- VRAM/memoria: 16,9 GB de pesos en 4 bits; el autor recomienda 32 GB o más de memoria unificada en Mac, dejando margen para macOS y prompts largos.
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX). Probado en un MacBook Pro M5 Max de 128 GB con mlx-lm 0.32.2. No es ejecutable en GPUs NVIDIA/AMD con este formato.
- Cabe en GPU de consumo: sí, en Macs con 32 GB o más (M1 Pro/Max en adelante con esa memoria); para 6 y 8 bits se recomiendan 48 GB o más.
- Opciones de despliegue: `mlx_lm.generate` (CLI), API de Python de mlx-lm y `mlx_lm.server` con endpoint compatible con OpenAI. Requiere `mlx-lm>=0.32.2` y `trust_remote_code=True`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B (MLX 4-bit, esta build) | 30,06B totales / ~3B activos | Entrada ~8K, salida 4K | Apache 2.0 | Hugging Face, formato MLX | Conversion comunitaria para Apple Silicon |
| Hy-MT3-30B-A3B (MLX 6-bit) | 30,06B totales / ~3B activos | Entrada ~8K, salida 4K | Apache 2.0 | Hugging Face, formato MLX | 100% de coincidencia con bf16 en siguiente token; 24,4 GB |
| Hy-MT3-30B-A3B (MLX 8-bit) | 30,06B totales / ~3B activos | Entrada ~8K, salida 4K | Apache 2.0 | Hugging Face, formato MLX | 32,0 GB; requiere 48 GB+ |
| Hy-MT3-7B (MLX 4/6/8-bit) | 7B | No disponible | Apache 2.0 | Hugging Face, formato MLX | Alternativa para Macs de 8-16 GB |
| Hy-MT3-1.8B (MLX 4/8-bit) | 1,8B | No disponible | Apache 2.0 | Hugging Face, formato MLX | Opción más ligera (1,0-1,9 GB) |

No se dispone de datos de benchmarks comparativos con otros modelos de traducción en la información proporcionada.

## Limitaciones y advertencias

- Build superada: el autor indica que existe una compilación más reciente con cuantización por capas (LayerFit) y que esta se mantiene solo por compatibilidad; para nuevas instalaciones recomienda la nueva o la de 6 bits.
- Pérdida de fidelidad: la cuantización a 4 bits reproduce el 97,1% de los siguientes tokens del modelo bf16, frente al 100% de las builds de 6 y 8 bits; puede degradar traducciones en casos límite.
- Exclusiva de Apple Silicon: el formato MLX no es portable a GPUs NVIDIA ni a servidores x86 convencionales; limita el despliegue en producción a hardware Apple.
- Dependencia de código remoto: requiere `trust-remote-code` para cargar `hy_v3.py`; conviene auditar el código antes de usarlo en entornos sensibles.
- Contexto limitado: entradas de hasta ~8K tokens y salidas de hasta 4.096 tokens según los ajustes recomendados; textos muy largos deben fragmentarse.
- Riesgo de alucinación y errores en idiomas de bajos recursos: aunque Tencent declara mejoras, no se han publicado evaluaciones independientes en la información disponible.
- Idiomas no verificados: la model card no enumera la lista completa de los ~100 idiomas; la cobertura real por par de lenguas no está documentada en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución y revisarse las condiciones del modelo base de Tencent.
- Sin datos de sesgos: no se documentan en la información proporcionada evaluaciones de sesgo demográfico o cultural.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Build de 6 bits (recomendada por el autor): https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Build más reciente con LayerFit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Hy-MT3-7B en MLX 4 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Hy-MT3-1.8B en MLX 8 bits: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Perfil del autor de las conversiones: https://huggingface.co/netprojects
- Informe técnico citado: arXiv 2611.27673

# netprojects/Hy-MT3-30B-A3B-MLX-6bit

## Resumen

Hy-MT3-30B-A3B-MLX-6bit es la conversión a formato MLX, cuantizada a 6 bits, del modelo de traducción multilingüe tencent/Hy-MT3-30B-A3B, desarrollado por Tencent y publicado el 24 de noviembre de 2026. La conversión la firma el usuario NetProjects y está pensada específicamente para ejecutarse en Apple Silicon mediante la librería mlx-lm. El modelo resuelve traducción automática entre aproximadamente 100 idiomas y dialectos, incluyendo las 33 lenguas de Hy-MT2, cinco lenguas minoritarias y dialectos chinos, y 64 lenguas añadidas como griego, rumano, húngaro y las lenguas nórdicas y bálticas.

Arquitectónicamente es un transformer de mezcla de expertos (MoE) con 30.064.725.888 parámetros totales y unos 3B activos por token, distribuidos en 128 expertos más un experto compartido. La arquitectura interna se denomina `hy_v3` y no está incluida de serie en mlx-lm, por lo que el repositorio incorpora una implementación propia (`hy_v3.py`) que se carga con `trust_remote_code`.

La relevancia de esta ficha radica en que permite ejecutar un modelo de traducción de 30B en un Mac con 48 GB o más de memoria unificada, manteniendo el 100 % de coincidencia con el siguiente token del modelo bf16 original según las comprobaciones del autor de la conversión. Frente a Hy-MT2, Tencent reporta un 43 % menos de errores de traducción, un 74 % menos de omisiones o adiciones y un 40 % menos de errores de seguimiento de instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`hy_v3`), 128 expertos + 1 experto compartido, primera capa densa |
| Parámetros totales | 30.064.725.888 |
| Parámetros activos | Aproximadamente 3B por token |
| Longitud de contexto | Entradas de hasta ~8K tokens; hasta 4096 tokens nuevos de salida (ajustes recomendados por Tencent) |
| Tipos de cuantización | 6 bits afín, grupo 64 (existen builds 4-bit y 8-bit del mismo autor) |
| Idiomas soportados | ~100 idiomas y dialectos (33 de Hy-MT2, 5 lenguas minoritarias chinas, 64 nuevas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con enrutador sigmoide y sesgo de puntuación por experto, normalización RMS por cabeza en q/k, un experto compartido y primera capa densa. Los pesos del enrutador se mantienen en float32 y no se cuantizan. La implementación MLX incluida en el repositorio fue validada contra la referencia `HYV3` de Hugging Face Transformers sobre un modelo aleatorio pequeño, con una diferencia relativa máxima de 3e-7 y decodificación con caché idéntica a una pasada forward completa.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO). Tencent publica un informe técnico en arXiv (2611.27673) que recoge los resultados completos, pero su contenido no está incluido en los datos disponibles. La model card menciona que el modelo tiene modos con y sin razonamiento (thinking y non-thinking), y que en modo non-thinking obtiene los mejores resultados globales entre todos los modelos evaluados por Tencent.

## Capacidades

- Traducción automática multilingüe entre aproximadamente 100 idiomas y dialectos, incluyendo griego, rumano, húngaro, lenguas nórdicas y bálticas, y cinco lenguas minoritarias chinas.
- Traducción con listas de terminología mediante plantillas de prompt del tipo "`term` translates to `translation`".
- Traducción con estilo requerido y preferencias personales especificadas en el prompt.
- Traducción preservando delimitadores y datos estructurados (JSON, XML).
- Seguimiento de instrucciones de formato: puede limitarse a emitir solo la traducción sin explicaciones adicionales.
- Modo de razonamiento (thinking) y modo sin razonamiento (non-thinking), con etiquetas think.
- Capacidades multilingües amplias tanto en entrada como en salida.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el modelo puede traducir ficheros Markdown o JSON preservando delimitadores y estructura, con la ventaja de ejecutarse localmente en un Mac sin enviar contenido a servicios externos.
- Localización de productos de software: gracias a las plantillas de terminología, se puede forzar el uso de glosarios corporativos ("`term` translates to `translation`") para mantener coherencia entre versiones y equipos.
- Atención al cliente multilingüe: traduce conversaciones en tiempo real entre unos 100 idiomas, con instrucciones de estilo para adaptar el tono al contexto de soporte.
- Traducción de documentación legal o médica con preservación de estructura: el soporte de JSON y XML permite traducir campos estructurados sin romper el esquema, útil en integraciones con sistemas de gestión documental.
- Procesamiento por lotes de corpus multilingües en investigación: al ejecutarse en local con MLX, permite traducir grandes volúmenes de texto sin coste por token ni dependencia de API, siempre que se disponga de un Mac con 48 GB o más.
- Traducción de subtítulos y contenido audiovisual: la ventana de entrada de ~8K tokens y la salida de hasta 4096 tokens permiten procesar bloques largos de diálogo manteniendo contexto entre intervenciones.
- Prototipado y evaluación de sistemas de traducción: el servidor compatible con OpenAI (`mlx_lm.server`) permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI, facilitando pruebas A/B frente a otros motores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos (MMLU, HumanEval, GSM8K, BLEU, COMET, etc.) en la información disponible. La model card incluye únicamente métricas relativas de mejora frente a Hy-MT2 reportadas por Tencent y comprobaciones de fidelidad de la cuantización realizadas por el autor de la conversión:

| Comprobación | Resultado |
|---|---|
| Coincidencia del siguiente token con bf16 (6-bit) | 100,0 % sobre 204 posiciones |
| Coincidencia del siguiente token con bf16 (8-bit) | 100,0 % sobre 204 posiciones |
| Coincidencia del siguiente token con bf16 (4-bit) | 97,1 % sobre 204 posiciones |
| Prueba de humo de traducción (6-bit) | 10/10 |
| Prueba de humo de traducción (8-bit) | 10/10 |
| Prueba de humo de traducción (4-bit) | 10/10 |
| Reducción de errores de traducción vs Hy-MT2 | 43 % menos |
| Reducción de omisiones o adiciones vs Hy-MT2 | 74 % menos |
| Reducción de errores de seguimiento de instrucciones vs Hy-MT2 | 40 % menos |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24,4 GB de pesos en 6 bits; el autor recomienda un Mac con 48 GB o más para dejar espacio a macOS y a prompts largos.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o más (probado en un MacBook Pro M5 Max de 128 GB). Para GPUs NVIDIA no se proporcionan builds MLX; sería necesario usar el modelo base en otro formato.
- Cabe en GPU de consumo: en el ecosistema Apple, sí, en Mac con 48 GB o más (por ejemplo, configuraciones de M5 Max o superiores). En el ecosistema NVIDIA no se documenta soporte para esta build.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python), servidor compatible con OpenAI mediante `mlx_lm.server`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-MLX-6bit (esta ficha) | 30B totales / ~3B activos | Entrada ~8K, salida 4096 | Apache 2.0 | MLX 6-bit, Apple Silicon | 24,4 GB, 100 % coincidencia con bf16 |
| Hy-MT3-30B-A3B-MLX-8bit | 30B totales / ~3B activos | Entrada ~8K, salida 4096 | Apache 2.0 | MLX 8-bit, Apple Silicon | 32,0 GB, requiere 64 GB o más |
| Hy-MT3-30B-A3B-MLX-4bit | 30B totales / ~3B activos | Entrada ~8K, salida 4096 | Apache 2.0 | MLX 4-bit, Apple Silicon | 16,9 GB, requiere 32 GB o más, 97,1 % de coincidencia |
| Hy-MT3-7B-MLX-6bit | 7B | No disponible | Apache 2.0 | MLX 6-bit, Apple Silicon | 6,1 GB, para Mac de 16 GB |
| Hy-MT3-1.8B-MLX-8bit | 1,8B | No disponible | Apache 2.0 | MLX 8-bit, Apple Silicon | 1,9 GB, para Mac de 8 GB |

No se dispone de datos de benchmarks comparativos frente a otros modelos de traducción de la competencia en la información proporcionada.

## Limitaciones y advertencias

- La arquitectura `hy_v3` no está incluida de serie en mlx-lm; es obligatorio pasar `trust_remote_code=True` o `--trust-remote-code`, lo que implica ejecutar código del repositorio.
- El modelo está diseñado específicamente para traducción; no se documentan capacidades generales de razonamiento, código o matemáticas, y forzarlas puede producir resultados pobres.
- Riesgo de alucinación y de omisiones o adiciones en textos largos, aunque Tencent reporta una reducción del 74 % frente a Hy-MT2.
- La ventana de entrada recomendada es de aproximadamente 8K tokens; textos más largos deben dividirse en fragmentos.
- No se documentan sesgos concretos ni el conjunto de idiomas con cobertura débil dentro de los ~100 soportados.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el informe técnico y la model card original de Tencent para condiciones adicionales.
- El rendimiento y la fidelidad de la cuantización se han validado en un único hardware (MacBook Pro M5 Max, 128 GB) con mlx-lm 0.32.2; otros equipos o versiones pueden comportarse de forma distinta.
- El repositorio tiene 124 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es muy limitada.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Modelo base original: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Build 8-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-4bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build 7B 6-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Build 7B 8-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Build 7B 4-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Build 1.8B 8-bit: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Build 1.8B 4-bit: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Perfil del autor de las conversiones: https://huggingface.co/netprojects
- Informe técnico (arXiv 2611.27673): no disponible como enlace directo en la información proporcionada

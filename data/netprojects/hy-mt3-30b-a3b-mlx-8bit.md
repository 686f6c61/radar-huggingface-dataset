# netprojects/Hy-MT3-30B-A3B-MLX-8bit

## Resumen

Hy-MT3-30B-A3B-MLX-8bit es una conversión a formato MLX, cuantizada a 8 bits, del modelo de traducción multilingüe Hy-MT3-30B-A3B desarrollado por Tencent. El modelo original se publicó el 24 de noviembre de 2026 en tres tamaños (1.8B, 7B y 30B-A3B) y forma parte de la familia Hy-MT3, especializada en traducción automática entre aproximadamente 100 idiomas y dialectos. Esta conversión concreta la mantiene el usuario netprojects y está pensada para ejecutarse en Apple Silicon mediante la librería mlx-lm.

La arquitectura del modelo es de mezcla de expertos (MoE) con 30.064.725.888 parámetros totales y aproximadamente 3.000 millones activos por token, distribuidos en 128 expertos. Incorpora una arquitectura propia denominada hy_v3, que mlx-lm no soporta de serie; por ello el repositorio incluye una implementación en MLX del grafo del modelo. El contexto de entrada recomendado por Tencent ronda los 8K tokens, con hasta 4.096 tokens nuevos de salida.

Su relevancia radica en que ofrece traducción de alta calidad en local sobre hardware de Apple, sin depender de servicios en la nube. Según Tencent, el modelo reduce un 43% los errores de traducción, un 74% las omisiones o adiciones y un 40% los fallos de seguimiento de instrucciones frente a Hy-MT2. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hy_v3), 128 expertos, 1 experto compartido, primera capa densa |
| Parametros totales | 30.064.725.888 (~30B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | Entrada recomendada ~8K tokens; salida hasta 4.096 tokens nuevos |
| Tipos de cuantizacion | 8 bits afín, grupo 64 (esta build); también existen 6 bits y 4 bits |
| Idiomas soportados | ~100 idiomas y dialectos (33 de Hy-MT2, 5 lenguas minoritarias chinas, 64 nuevos como griego, rumano, húngaro, nórdicos y bálticos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización 8-bit |

## Arquitectura y entrenamiento

Hy-MT3-30B-A3B emplea una arquitectura de mezcla de expertos con 128 expertos enrutados, un experto compartido y una primera capa densa. El enrutador es de tipo sigmoide con sesgo por puntuación de experto, e incorpora RMSNorm por cabeza en las proyecciones q/k. La implementación MLX incluida en el repositorio (`hy_v3.py`) replica esta arquitectura y fue validada contra la referencia `HYV3` de Hugging Face Transformers sobre un modelo aleatorio pequeño, con una diferencia relativa máxima de 3e-7 y decodificación con caché idéntica a un forward completo. Los pesos del enrutador se mantienen en float32 y no se cuantizan.

No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset del modelo original. Tencent reporta mejoras frente a Hy-MT2 medidas sobre datos reales: 43% menos errores de traducción, 74% menos omisiones o adiciones y 40% menos errores de seguimiento de instrucciones. El modelo opera en modo no-thinking por defecto y Tencent lo sitúa con los mejores resultados globales entre los modelos evaluados en ese modo.

## Capacidades

- Traducción multilingüe entre aproximadamente 100 idiomas y dialectos, incluyendo lenguas minoritarias chinas y europeas de reciente incorporación.
- Seguimiento de instrucciones de traducción: estilo requerido, preferencias personales y preservación de delimitadores.
- Traducción de datos estructurados (JSON, XML) manteniendo la estructura.
- Uso de listas de terminología mediante plantillas de prompt (formato `term` se traduce como `translation`).
- Traducción con plantillas de prompt específicas por idioma y por caso de uso.
- Servidor compatible con la API de OpenAI mediante `mlx_lm.server`.
- No se documentan capacidades de tool calling, visión, audio ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Traducción de documentación técnica en local: el modelo traduce entre idiomas europeos y asiáticos respetando terminología mediante listas de términos, útil para equipos que no pueden enviar contenido a la nube.
- Localización de aplicaciones con datos estructurados: su soporte para JSON y XML con preservación de delimitadores permite traducir ficheros de recursos sin romper la estructura.
- Atención al cliente multilingüe: con una ventana de entrada de ~8K tokens puede procesar conversaciones multi-turno y traducir respuestas en tiempo real sobre hardware Apple.
- Traducción de correspondencia y documentos internos: el modo no-thinking y la temperatura recomendada de 0.7 ofrecen salidas directas sin explicaciones adicionales, adecuadas para pipelines automatizados.
- Investigación en traducción automática: la build MLX permite reproducir experimentos y comparar cuantizaciones (4, 6 y 8 bits) en un MacBook sin GPU dedicada.
- Prototipado de productos de traducción en Apple Silicon: el servidor compatible con OpenAI facilita integrar el modelo en aplicaciones existentes durante el desarrollo.
- Traducción de contenido para comunidades lingüísticas minoritarias: cubre lenguas chinas minoritarias y lenguas bálticas y nórdicas que a menudo quedan fuera de otros modelos.

## Benchmarks y rendimiento

La información disponible no incluye resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Tencent remite al informe técnico (arXiv 2611.27673) para los resultados completos. Los datos de validación de la conversión son los siguientes:

| Build | Tamano | Mismo siguiente token que bf16 | Prueba de traducción | Memoria Mac sugerida |
|---|---|---|---|---|
| 6 bits (recomendada) | 24.4 GB | 100.0% | 10/10 | 48 GB+ |
| 8 bits (esta build) | 32.0 GB | 100.0% | 10/10 | 48 GB+ |
| 4 bits | 16.9 GB | 97.1% | 10/10 | 32 GB+ |

La comparación de siguiente token se realizó sobre 204 posiciones generadas con decodificación greedy y hasta 128 tokens, en un MacBook Pro M5 Max con 128 GB y mlx-lm 0.32.2.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 32.0 GB para la build de 8 bits; 24.4 GB para 6 bits; 16.9 GB para 4 bits.
- Memoria recomendada: 48 GB o más para las builds de 6 y 8 bits; 32 GB o más para la de 4 bits.
- GPU: exclusivamente Apple Silicon (MLX); no está pensada para GPUs NVIDIA ni AMD.
- Cabe en Mac con 48 GB o más (por ejemplo, MacBook Pro M5 Max de 128 GB, equipo usado en la validación).
- Despliegue: mlx-lm >= 0.32.2 con `--trust-remote-code`; servidor compatible con OpenAI mediante `mlx_lm.server`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy-MT3-30B-A3B-MLX-8bit (esta ficha) | ~30B totales, ~3B activos | ~8K entrada / 4K salida | Apache 2.0 | MLX, Apple Silicon |
| Hy-MT3-30B-A3B-MLX-6bit | ~30B totales, ~3B activos | ~8K entrada / 4K salida | Apache 2.0 | MLX, Apple Silicon |
| Hy-MT3-30B-A3B-MLX-4bit | ~30B totales, ~3B activos | ~8K entrada / 4K salida | Apache 2.0 | MLX, Apple Silicon |
| Hy-MT3-7B (original) | ~7B | no disponible | Apache 2.0 | Pesos originales |
| Hy-MT3-1.8B (original) | ~1.8B | no disponible | Apache 2.0 | Pesos originales |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en traducción: no está diseñado para generación general, razonamiento o código.
- Riesgo de alucinación y de omisiones en textos muy largos o ambiguos, aunque Tencent reporta reducciones frente a Hy-MT2.
- Ventana de entrada limitada a ~8K tokens; textos más largos requieren fragmentación.
- No hay información sobre sesgos específicos por idioma o cultura.
- Requiere `--trust-remote-code` y ejecución de código incluido en el repositorio (`hy_v3.py`); conviene auditar el código antes de usarlo en producción.
- Exclusivo para Apple Silicon; no funciona en CUDA ni en CPU convencional sin adaptación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y esta conversión deben citarse adecuadamente.
- La build de 8 bits requiere al menos 48 GB de memoria unificada; en equipos de 32 GB debe usarse la de 4 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Build de 6 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build de 4 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-4bit
- Build de 4 bits LayerFit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build de 7B en 4 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Build de 7B en 6 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Build de 7B en 8 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Build de 1.8B en 8 bits: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Build de 1.8B en 4 bits: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Informe técnico: arXiv 2611.27673
- Perfil del autor de las conversiones: https://huggingface.co/netprojects

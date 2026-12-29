# vaibhav-vibe/sieve-modernbert-v2

## Resumen

Sieve-ModernBERT-v2 es un modelo de clasificación de tokens (token classification) desarrollado por el usuario vaibhav-vibe, especializado en detectar a nivel de palabra fragmentos de texto generados por LLM con relleno genérico, conocido como "AI slop", dentro de corpus destinados al preentrenamiento de modelos. A diferencia de los filtros a nivel de documento, que descartan textos completos ante la presencia de un solo párrafo artificial, este modelo etiqueta cada token como `CLEAN` o `AI_SLOP` para que los pipelines puedan enmascarar únicamente los tramos problemáticos y conservar aproximadamente el 97 % de la prosa humana limpia.

El modelo se construye como un ajuste fino de `answerdotai/ModernBERT-base`, una arquitectura transformer encoder con atención de contexto largo, y cuenta con 149.606.402 parámetros según los metadatos del Hub. Su relevancia actual radica en la creciente necesidad de curar corpus de preentrenamiento frente a la contaminación por texto sintético de baja información, un problema que afecta a la calidad de los modelos entrenados sobre datos web a gran escala. La licencia MIT y el formato safetensors facilitan su integración en infraestructuras de filtrado existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base, fine-tuned) |
| Parametros totales | 149.606.402 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estándar de transformers, pero no se documenta) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Token classification (etiquetas CLEAN / AI_SLOP) |
| Umbral recomendado | 0.60 |
| Temperatura de calibracion | 1.0004 (incluida en los pesos) |
| Tamaño del repositorio | 0.6 GB |
| Descargas | 12 |
| Likes | 1 |
| Fecha de creacion | 2026-12-28 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un transformer encoder optimizado para contexto largo. Sobre esa base se ha realizado un ajuste fino para token classification con dos clases: `0 = CLEAN` y `1 = AI_SLOP`. La temperatura de calibración (T = 1.0004) está incorporada directamente en `model.safetensors`, de modo que las probabilidades de salida pueden usarse sin post-procesado adicional, con un umbral recomendado de 0.60 recogido en `sieve_calibration.json`.

El entrenamiento combina artículos humanos anteriores a 2023 de `FineWeb-Edu` y `Common Corpus` con tramos sintéticos generados por múltiples proveedores de LLM, junto con controles negativos de escritura IA factual y concisa etiquetados como `label = 0`. Esta composición busca que el detector distinga relleno genérico de texto sintético de alta calidad, evitando falsos positivos sobre contenido IA denso en información. Con 2,23 millones de tokens de test reservados, el modelo reporta un F1 de tokens del 99,88 %.

## Capacidades

- Detección a nivel de token (palabra) de fragmentos de "AI slop" frente a texto limpio.
- Etiquetado granular que permite enmascarar solo los tramos artificiales sin descartar el documento completo.
- Calibración de probabilidades integrada en los pesos (T = 1.0004) con umbral operativo de 0.60.
- Generalización a texto generado por distintos proveedores: OpenAI (gpt-4o-mini), DeepSeek (deepseek-chat) y Anthropic (claude-haiku-4-5), con recalls superiores al 99,5 %.
- Capacidad de preservar escritura IA factual y concisa (100 % de retención en el conjunto `clean_synthetic`).
- Tasa de falsos positivos del 0,000 % sobre texto humano no visto (WikiText-2).
- Procesamiento de texto en inglés a escala de corpus (103.465 tokens por segundo en A40 con BF16).
- No dispone de capacidades generativas, de razonamiento, tool calling, visión ni audio: es un clasificador puro.

## Casos de uso

- **Curacion de corpus de preentrenamiento**: enmascarar tramos de AI slop en documentos web largos antes de entrenar un LLM, conservando el resto del texto humano. El modelo está diseñado específicamente para este escenario y reporta un 0,003 % de texto limpio desperdiciado frente al 40,73 % de un filtro a nivel de documento.
- **Pipeline de filtrado en produccion a gran escala**: integrar el modelo con `transformers.pipeline("token-classification")` en flujos de procesamiento de miles de millones de tokens, dado su throughput de 103.465 tokens por segundo en A40 BF16.
- **Auditoria de datasets existentes**: puntuar corpus ya publicados para cuantificar la proporción de texto sintético de baja información y decidir si requieren re-filtrado.
- **Enriquecimiento de metadatos de calidad**: generar etiquetas a nivel de span que acompañen a cada documento en un almacen de datos, permitiendo filtrar dinámicamente según el umbral de confianza en cada experimento de entrenamiento.
- **Validacion de sinteticos de alta calidad**: verificar que datos generados por LLM destinados a entrenamiento no contienen relleno genérico; el modelo retiene el 100 % de escritura IA factual y concisa en el conjunto de evaluación.
- **Investigacion sobre contaminacion de datos**: comparar la prevalencia de AI slop entre distintas fuentes web o entre distintos proveedores de LLM generadores (OpenAI, DeepSeek, Anthropic), usando las métricas de recall por proveedor publicadas.
- **Construccion de benchmarks de calidad de datos**: servir como detector de referencia en estudios académicos o industriales sobre calidad de corpus, con métricas de precisión, recall y F1 a nivel de token reproducibles.

## Benchmarks y rendimiento

Los resultados publicados corresponden a 2,23 millones de tokens de test reservados.

| Detector | Precision (token) | Recall (token) | F1 (token) | Texto limpio desperdiciado | Throughput (A40 BF16) |
|---|---|---|---|---|---|
| Sieve-ModernBERT-v2 (word-level) | 99,93 % | 99,83 % | 99,88 % | 0,003 % | 103.465 tok/s |
| ModernBERT Document Filter emparejado | 8,81 % | 100,00 % | 16,20 % | 40,73 % | 103.879 tok/s |
| Baseline regex / palabras clave cliché | 79,98 % | 6,96 % | 12,80 % | 0,07 % | 373.214 tok/s |

Recall y calibración por proveedor:

| Rebanada de evaluacion | Resultado |
|---|---|
| Recall sobre slop de OpenAI (gpt-4o-mini) | 99,84 % |
| Recall sobre slop de DeepSeek (deepseek-chat) | 99,79 % |
| Recall sobre slop de Anthropic (claude-haiku-4-5) | 99,57 % |
| Escritura IA factual y concisa preservada (`clean_synthetic`) | 100,00 % |
| Tasa de falsos positivos sobre texto humano no visto (WikiText-2) | 0,000 % |

## Requisitos de hardware

- Inferencia en BF16: el modelo tiene 149,6 millones de parámetros, lo que supone aproximadamente 0,3 GB de pesos en BF16 y alrededor de 0,6 GB en el repositorio completo.
- Cabe holgadamente en cualquier GPU de consumo reciente (RTX 3060, RTX 4070, RTX 4090) y en incluso CPUs modernas para trabajos puntuales, aunque no se publican cifras de latencia en CPU.
- Throughput publicado: 103.465 tokens por segundo en una A40 con BF16.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), con soporte estándar para batching. No se documentan exportaciones a GGUF, vLLM, TGI ni Ollama en la información disponible.
- Longitud de contexto: no disponible, aunque al derivar de ModernBERT-base se espera soporte de secuencias largas no especificado en la ficha.
- VRAM estimada: no disponible de forma explícita; la magnitud de los parámetros permite inferir que un entorno con 2-4 GB de VRAM es suficiente para lotes reducidos en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | F1 (token) | Texto limpio desperdiciado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sieve-ModernBERT-v2 | 149,6 M | Token classification, detección de AI slop | 99,88 % | 0,003 % | MIT | Hugging Face |
| ModernBERT Document Filter emparejado | No disponible (deriva de ModernBERT-base, 149 M) | Filtrado a nivel de documento | 16,20 % | 40,73 % | No disponible | Comparativa interna del autor |
| Baseline regex / palabras clave cliché | No aplica | Reglas heurísticas | 12,80 % | 0,07 % | No disponible | Comparativa interna del autor |

No se han encontrado en la información proporcionada otros detectores públicos de AI slop a nivel de token para comparar directamente. Las dos alternativas incluidas son las referencias internas del propio autor en su informe de evaluación.

## Limitaciones y advertencias

- Diseñado específicamente para curación de corpus de preentrenamiento; no debe usarse como detector académico de plagio ni para evaluar redacciones de estudiantes.
- Entrenado únicamente con prosa en inglés; el rendimiento en otros idiomas, en código o en fragmentos muy cortos de una sola frase no ha sido evaluado.
- El rendimiento puede degradarse sobre textos con estructuras poco comunes o dominios muy especializados no representados en `FineWeb-Edu` y `Common Corpus`.
- La clase `AI_SLOP` identifica relleno genérico y sobre-pulido, no todo texto generado por IA; contenido IA factual y denso se etiqueta como `CLEAN` por diseño.
- La calibración de probabilidades incorporada en los pesos asume el umbral recomendado de 0.60; otros umbrales pueden alterar el equilibrio precisión-recall.
- Licencia MIT sin restricciones de uso comercial conocidas, pero el autor no documenta garantías de robustez adversarial ni auditorías de sesgo.
- Solo se registran 12 descargas y 1 like en el Hub, por lo que la validación por parte de la comunidad es todavía muy limitada.
- No se publica información sobre cuantizaciones, exportaciones a motores de inferencia alternativos ni longitud máxima de contexto efectiva en la ficha del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vaibhav-vibe/sieve-modernbert-v2
- Repositorio de código y cuaderno reproducible: https://github.com/vaifai/Sieve
- Experimentos y checkpoints de 60M y 125M: https://huggingface.co/vaibhav-vibe/sieve-v2-experiments
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Common Corpus: https://huggingface.co/datasets/PleIAs/common_corpus

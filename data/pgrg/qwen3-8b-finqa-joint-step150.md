# PGRG/Qwen3-8B-FinQA-Joint-step150

## Resumen

Qwen3-8B-FinQA-Joint-step150 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-8B de Alibaba, publicado por el usuario PGRG en Hugging Face el 24 de diciembre de 2026. El modelo está especializado en tareas de pregunta-respuesta sobre documentos financieros (FinQA), partiendo de una arquitectura transformer densa de 8.190.735.360 parámetros y un tamaño de repositorio de 16,4 GB en formato safetensors.

La innovación declarada por el autor es el uso de un único optimizador Adam compartido entre los gradientes de prompt y de respuesta durante el entrenamiento (de ahí la denominación "Joint"), con 150 pasos de entrenamiento, una tasa de aprendizaje de 1e-6 y semilla 42. El modelo reporta una precisión in-domain del 72,62% en tres semillas de evaluación con un límite de 8192 tokens de contexto.

Su relevancia es limitada pero concreta: sirve como referencia reproducible de un ajuste fino de bajo coste (150 pasos) sobre un modelo base abierto, con licencia Apache 2.0 y pesos listos para inferencia en BF16. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que se trata de un experimento de investigación recién publicado más que de un modelo de producción consolidado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (límite usado en la evaluación declarada; no se especifica la ventana nativa del base) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; precisión de inferencia declarada: BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen/Qwen3-8B, con 8.190.735.360 parámetros. No se introduce ninguna modificación arquitectónica respecto al base; el ajuste se limita al entrenamiento supervisado sobre datos financieros.

El entrenamiento se realizó sobre el conjunto de datos MMOPD Finance (evaluación FinQA), durante 150 pasos, con tasa de aprendizaje 1e-6 y semilla 42. La peculiaridad metodológica es que los gradientes de prompt y de respuesta comparten un único optimizador Adam, enfoque que el autor etiqueta como "Joint". No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO. El autor advierte que los pesos están destinados a inferencia y publica digests SHA256 en `checksums.json`.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Pregunta-respuesta sobre documentos financieros (FinQA), con precisión in-domain declarada del 72,62%.
- Razonamiento multi-paso orientado a la interpretación de tablas y textos financieros, dentro de un límite de 8192 tokens.
- Hereda las capacidades generales del Qwen3-8B base (generación, código, matemáticas), si bien no se documenta su rendimiento tras el ajuste fuera del dominio financiero.
- Idiomas soportados: no disponible en la información proporcionada.
- Soporte de tool calling, function calling y agentes: no documentado para este ajuste.

## Casos de uso

- Extracción de respuestas en informes financieros: el modelo puede recibir un documento contable (por ejemplo, un 10-K o un informe anual) y devolver respuestas numéricas concretas a preguntas de tipo FinQA, aprovechando el contexto de 8192 tokens.
- Automatización de análisis de tablas financieras: útil en pipelines internos que extraigan magnitudes (ingresos, márgenes, variaciones interanuales) de tablas convertidas a texto.
- Evaluación comparativa de técnicas de ajuste fino: al estar entrenado con 150 pasos y semilla fija, sirve como línea base reproducible en experimentos de investigación sobre optimizador compartido ("Joint") frente a ajustes estándar.
- Generación de borradores de resúmenes financieros: con supervisión humana, puede redactar síntesis de estados financieros a partir de contexto extraído.
- Entrenamiento en cascada: como paso intermedio (step150) en un proceso más largo de ajuste fino, útil para equipos que reproduzcan la curva de entrenamiento.
- Investigación académica sobre optimización conjunta de prompt y respuesta: permite comparar el efecto de compartir Adam entre ambos gradientes frente a optimizadores separados.

## Benchmarks y rendimiento

El único dato reportado por el autor es la precisión in-domain en FinQA:

| Métrica | Resultado | Condiciones |
|---|---|---|
| Precisión in-domain (FinQA) | 72,62% | Media de tres semillas de evaluación, límite de 8192 tokens, BF16 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas frente a modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo de pesos, más KV-cache y activaciones; en la práctica se recomiendan 24 GB o más para contexto completo de 8192 tokens.
- En cuantización de 8 bits: aproximadamente 8-9 GB de VRAM; en 4 bits: aproximadamente 5-6 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas para BF16: A100 40GB, H100 80GB, L40S, RTX 4090 (24 GB, ajustado para contexto reducido).
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 (24 GB) en BF16 con contexto moderado; en GPUs de 8-16 GB requiere cuantización.
- Opciones de despliegue: `transformers` con safetensors (documentado por el autor); vLLM, TGI, llama.cpp y Ollama son compatibles con la familia Qwen3-8B en formato safetensors/GGUF, aunque no se documenta conversión específica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-FinQA-Joint-step150 | 8,19 B | 8192 (evaluado) | FinQA / finanzas | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-8B (base) | 8,19 B | No disponible en esta ficha | Generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros fine-tunes FinQA de tamaño similar | No disponible | No disponible | FinQA | No disponible | No disponible |

La única comparativa fiable es frente al Qwen3-8B base: el ajuste especializa el modelo en FinQA a cambio de un posible deterioro en capacidades generales no evaluadas. No se dispone de datos de rendimiento del base en FinQA para cuantificar la mejora.

## Limitaciones y advertencias

- Riesgo de alucinación en cifras financieras: los modelos de pregunta-respuesta sobre documentos pueden generar valores numéricos plausibles pero incorrectos; se requiere verificación contra la fuente.
- Precisión in-domain moderada (72,62%): aproximadamente uno de cada cuatro casos evaluados falla, lo que limita su uso autónomo en contextos críticos.
- Entrenamiento muy corto (150 pasos, lr 1e-6): el ajuste puede ser insuficiente para generalizar más allá del conjunto FinQA.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe tras el ajuste.
- Sin documentación sobre sesgos, datos de entrenamiento (composición, licencias de origen) ni fases de alineación (RLHF/DPO).
- Licencia Apache 2.0 permite uso comercial, pero el origen y licencia del dataset MMOPD Finance no se detallan y conviene verificarlos antes de producción.
- Repositorio sin comunidad (0 descargas, 0 likes): no hay validación externa ni issues conocidos.
- Orientado exclusivamente a inferencia según el autor; no se garantiza su uso como punto de partida para nuevos entrenamientos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Joint-step150
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.

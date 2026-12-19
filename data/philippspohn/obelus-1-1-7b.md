# PhilippSpohn/obelus-1-1.7b

## Resumen

Obelus-1-1.7B es un clasificador de texto diseñado para detectar si un texto ha sido generado por inteligencia artificial. Lo desarrolla PhilippSpohn y se publica en Hugging Face bajo el identificador `PhilippSpohn/obelus-1-1.7b`. El modelo se basa en BidirLM-1.7B-Base, un modelo de lenguaje bidireccional, y se distribuye empaquetado como un pipeline de `text-classification` con pesos en safetensors y variantes ONNX cuantizadas.

Su relevancia actual radica en que ofrece una salida doble: un logit de "contiene IA" y un logit de "fracción de IA", lo que permite no solo clasificar un documento como humano o sintético, sino estimar qué proporción del texto es artificial. Además, incluye umbrales operativos calibrados para tasas de falsos positivos del 1,0 % y del 0,1 %, algo poco habitual en detectores publicados de forma abierta.

El modelo tiene 1.720.591.362 parámetros y un repositorio de 12,7 GB que incluye pesos en BF16, FP16, INT8 e INT4 (bloque de 32). La model card lo describe como multilingüe, aunque no se detallan los idiomas concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BidirLM (modelo de lenguaje bidireccional) con cabeza de clasificación de dos logits; requiere `custom_code` (`modeling_obelus.py`) |
| Parametros totales | 1.720.591.362 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos PyTorch), FP16 (ONNX), INT8 (ONNX), INT4 con bloque de 32 (ONNX) |
| Idiomas soportados | multilingüe según la model card; lista concreta no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX (FP16, INT8, INT4) |

## Arquitectura y entrenamiento

El modelo parte de BidirLM-1.7B-Base, una arquitectura de lenguaje bidireccional (no autorregresiva) de 1,7 mil millones de parámetros. Sobre esa base se añade una cabeza de clasificación que produce dos logits por secuencia: `logits[:, 0]` para la probabilidad de que el texto contenga IA (aplicando `sigmoid(logits[:, 0] / T)`) y `logits[:, 1]` para la fracción de IA estimada (`sigmoid(logits[:, 1])`). El uso de una temperatura `T` específica por variante cuantizada permite recalibrar los umbrales de decisión tras la cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card remite al informe técnico de Obelus-1 para los detalles completos de arquitectura, entrenamiento y benchmarks. La cuantización INT4 se presenta como QAT (quantization-aware training), lo que sugiere que el proceso de cuantización se integró durante el entrenamiento o el ajuste.

## Capacidades

- Clasificación binaria de presencia de texto generado por IA mediante el logit `logits[:, 0]`.
- Estimación de la fracción de texto generado por IA mediante el logit `logits[:, 1]`.
- Detección multilingüe (idiomas concretos no especificados).
- Umbrales operativos calibrados para tasas de falsos positivos del 1,0 % y del 0,1 %, con temperatura específica por variante (Q4: T=2,04; Q8/FP16: T=1,87).
- Ejecución en ONNX Runtime en FP16, INT8 e INT4, además de PyTorch en BF16.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente de clasificación.

## Casos de uso

- Moderación de contenido en plataformas: integrar el clasificador en el pipeline de revisión para marcar publicaciones o comentarios con alta probabilidad de ser generados por IA, usando el umbral de 0,1 % de FPR cuando se requiere minimizar falsos positivos.
- Detección de ensayos y trabajos académicos: estimar la fracción de IA (`logits[:, 1]`) en entregas de estudiantes para priorizar revisiones manuales, aprovechando la salida continua en lugar de una decisión binaria.
- Verificación de contenido editorial: comprobar si artículos o notas de prensa recibidos de fuentes externas contienen secciones generadas automáticamente antes de su publicación.
- Filtrado de datasets de entrenamiento: clasificar corpus masivos para eliminar o etiquetar muestras sintéticas antes de entrenar otros modelos, usando la variante INT4 para reducir coste de cómputo.
- Análisis forense de documentos: en investigaciones sobre desinformación, aplicar el modelo a lotes de textos para identificar campañas con contenido generado por IA y cuantificar la proporción sintética.
- Monitorización de reseñas y opiniones: detectar reseñas de productos o valoraciones generadas automáticamente en plataformas de comercio electrónico, con despliegue en ONNX Runtime sobre CPU para alto volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente proporciona los umbrales operativos calibrados por variante:

| Variante | Temperatura T | Umbral FPR 1,0 % | Umbral FPR 0,1 % |
|---|---:|---:|---:|
| Q4 | 2,04 | 0,9300 | 0,9846 |
| Q8 / FP16 | 1,87 | 0,9121 | 0,9876 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en BF16/FP16, 1,7 GB en INT8 y 1,2 GB en INT4 (tamaños de fichero ONNX indicados en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; para INT4 basta con GPUs de gama de entrada o incluso CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; la variante INT4 también es viable en CPU.
- Opciones de despliegue: ONNX Runtime (FP16, INT8, INT4) y PyTorch con `custom_code` (`modeling_obelus.py`) para los pesos safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada que permitan contrastar Obelus-1-1.7B con otros detectores de texto generado por IA. La model card remite al informe técnico para benchmarks, pero no incluye cifras en el repositorio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Obelus-1-1.7B | 1,72 B | no disponible | no disponible | no disponible | Hugging Face (safetensors, ONNX) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor o consultar el informe técnico antes de desplegarlo en producción.
- Sesgos conocidos: no disponibles. Al ser un detector entrenado sobre datos no documentados, puede heredar sesgos de dominio, idioma o estilo de escritura.
- Riesgo de alucinación: no aplica como generador, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; los umbrales calibrados solo garantizan las tasas de FPR indicadas, no las de FNR.
- Limitaciones de contexto e idioma: la longitud máxima de secuencia no está documentada y la lista de idiomas soportados no se detalla, pese a describirse como multilingüe.
- Requiere `custom_code` (`modeling_obelus.py`) para cargar los pesos PyTorch, lo que implica confiar en código remoto del repositorio (`trust_remote_code`).
- Las variantes cuantizadas requieren aplicar la temperatura `T` correspondiente a los umbrales; usar los umbrales de Q8/FP16 con el modelo Q4 produce decisiones mal calibradas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/PhilippSpohn/obelus-1-1.7b
- Informe técnico de Obelus-1: https://athetize.com/#obelus-1

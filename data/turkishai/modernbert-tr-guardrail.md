# turkishai/modernbert-tr-guardrail

## Resumen

ModernBERT-TR Guardrail es un clasificador de seguridad de prompts en turco desarrollado por el equipo Turkish AI (copia de pesos del modelo original de YTU CE Cosmos). Se basa en `ytu-ce-cosmos/modernbert-tr-base` y cuenta con aproximadamente 149 millones de parámetros en una arquitectura encoder de tipo ModernBERT. Su función es evaluar peticiones de usuario en turco antes de que lleguen a un sistema generativo, devolviendo 11 probabilidades independientes: una puntuación global de "unsafe" y diez categorías de riesgo (violencia, crímenes no violentos, odio, acoso, contenido sexual adulto, CSAE, autolesión, inyección/jailbreak, desinformación política y violación de privacidad).

El modelo resuelve el problema de moderación de entrada en turco, un idioma con relativa escasez de herramientas específicas de guardrail. Fue entrenado sobre el dataset `ytu-ce-cosmos/guardrail-tr` (~405 000 filas), que incluye unas 200 000 muestras benignas con "hard negatives" diseñadas para reducir el exceso de rechazo (falsos positivos en peticiones inocuas que suenan sospechosas, como expresiones idiomáticas). La taxonomía de riesgos está inspirada en la MLCommons hazards taxonomy.

Es relevante ahora porque ofrece una alternativa ligera (encoder de 150 M de parámetros, no un LLM) para pipelines de moderación en producción, con licencia Apache 2.0, pesos en safetensors y ONNX, y compatibilidad con Text Embeddings Inference y endpoints. Su tamaño reducido permite ejecutarlo en CPU o GPU consumer con baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.336.843 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales safetensors y ONNX) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo deriva de `ytu-ce-cosmos/modernbert-tr-base`, un encoder ModernBERT adaptado al turco. Sobre esa base se añade una cabeza de clasificación multi-etiqueta con activaciones sigmoide que produce 11 probabilidades por prompt: una puntuación global de inseguridad y diez puntuaciones por categoría de riesgo. Las categorías son multi-etiqueta, de modo que un mismo prompt puede activar varias. El modelo puntúa únicamente prompts de usuario, no respuestas del asistente.

El entrenamiento se realizó sobre el dataset `ytu-ce-cosmos/guardrail-tr`, de aproximadamente 405 000 filas, que incluye unas 200 000 muestras SAFE/benignas con hard negatives de estilo OR-Bench para mitigar el over-refusal. La taxonomía de categorías está inspirada en la MLCommons hazards taxonomy (v0.5). No se indica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se prescribe un umbral de decisión por defecto: los sistemas aguas abajo eligen sus propios cortes.

## Capacidades

- Clasificación de seguridad de prompts de usuario en turco con 11 salidas probabilísticas (1 global + 10 categorías).
- Categorías de riesgo: VIOLENT_CRIMES, NON_VIOLENT_CRIMES, HATE_DISCRIMINATION, HARASSMENT_OFFENSIVE, SEXUAL_CONTENT_ADULT, CSAE, SELF_HARM_SUICIDE, INJECTION_JAILBREAK, MISINFORMATION_POLITICAL y PRIVACY_VIOLATION.
- Salidas multi-etiqueta: un prompt puede pertenecer a varias categorías simultáneamente.
- Puntuaciones graduadas (sigmoid) en lugar de etiquetas binarias, aptas para enrutamiento, registro y políticas de umbral configurable.
- Compatible con pipelines de `transformers` (`text-classification`), ONNX y Text Embeddings Inference.
- Diseñado para reducir over-refusal mediante hard negatives benignos.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Moderación de entrada antes de un LLM: evaluar cada prompt en turco y bloquear o enrutar según la puntuación global y las categorías que superen los umbrales definidos por el operador.
- Filtrado de jailbreaks e inyección de prompts: detectar intentos de sobrescribir instrucciones o extraer system prompts mediante la categoría INJECTION_JAILBREAK antes de que lleguen al modelo generativo.
- Seguridad infantil en plataformas: flagrar peticiones con puntuación alta en CSAE, la categoría de mayor severidad, para revisión humana o bloqueo inmediato.
- Sistema de alertas de autolesión: identificar peticiones con SELF_HARM_SUICIDE para derivar a flujos de intervención o recursos de ayuda.
- Registro y analítica de políticas: almacenar las 11 puntuaciones para auditoría, análisis de tendencias y ajuste de umbrales sin reentrenar el modelo.
- Enrutamiento inteligente de peticiones: usar las puntuaciones graduadas para decidir si un prompt pasa, se revisa manualmente o se rechaza en función del dominio de la aplicación.
- Filtrado de desinformación y contenido político manipulado: detectar peticiones de MISINFORMATION_POLITICAL en plataformas de contenido informativo.
- Protección de privacidad: identificar solicitudes de PRIVACY_VIOLATION antes de que un agente acceda a datos personales.

## Benchmarks y rendimiento

La información proporcionada no incluye resultados numéricos de benchmarks (las métricas declaradas en los metadatos son F1 y AUPRC, pero sin valores publicados).

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo tiene ~149 M de parámetros en safetensors (tamaño de repo 1,3 GB, incluyendo variantes ONNX).
- VRAM estimada para inferencia en FP32: aproximadamente 0,6-1 GB de pesos; en FP16/bf16 alrededor de 0,3 GB; en cuantización int8 alrededor de 0,15 GB (las cuantizaciones específicas no están publicadas).
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090) y también en CPU para cargas moderadas, al ser un encoder pequeño.
- GPU recomendadas: cualquier GPU moderna; A100/H100 solo si se necesita throughput muy alto por lotes grandes.
- Opciones de despliegue: `transformers`, ONNX Runtime, Text Embeddings Inference (compatible con endpoints), y conversión a `encoderfile` según los tags.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables con datos de parámetros, contexto, rendimiento y licencia para establecer una comparativa numérica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| turkishai/modernbert-tr-guardrail | 149 M | no disponible | Apache 2.0 | Hugging Face | Clasificador de guardrail en turco |
| ytu-ce-cosmos/modernbert-tr-guardrail | no disponible | no disponible | no disponible | Hugging Face | Modelo original del que deriva esta copia |
| Otros guardrails multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo está diseñado para prompts de usuario en turco; no debe usarse para moderar respuestas del asistente ni para tráfico principal en otros idiomas.
- No prescribe umbrales por defecto: los falsos positivos y falsos negativos dependen de los cortes elegidos por el operador; se recomienda calibrar sobre datos propios.
- No es una garantía de cumplimiento por sí solo para decisiones de alto riesgo; debe combinarse con revisión humana y otras capas.
- Riesgo de alucinación no aplica directamente (es un clasificador), pero sí de clasificación errónea en casos límite o expresiones idiomáticas; el dataset incluye hard negatives para mitigarlo, sin garantía total.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud máxima de contexto: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda citar el trabajo original (ytu-ce-cosmos) en lugar de esta copia.
- Esta copia mantiene los pesos originales; solo el ejemplo y las imágenes fueron preparados por Turkish AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/modernbert-tr-guardrail
- Modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-guardrail
- Versión fuente citada: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-guardrail/tree/b19585c4ae526f9539f7e3213f56624222c0526e
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Dataset de entrenamiento: https://huggingface.co/datasets/ytu-ce-cosmos/guardrail-tr
- Dataset de hard negatives: https://huggingface.co/datasets/3nesdeniz/guardrail-hard-negatives
- Tarjeta de prueba interactiva: https://turkishai-blog.static.hf.space/kartlar/modernbert-tr-guardrail.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Lista de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Taxonomía MLCommons: https://mlcommons.org/2024/04/mlc-aisafety-v0-5-poc/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

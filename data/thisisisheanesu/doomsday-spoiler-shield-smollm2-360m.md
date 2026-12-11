# thisisisheanesu/doomsday-spoiler-shield-smollm2-360m

## Resumen

Doomsday Spoiler Shield SmolLM2-360M es un clasificador de texto de 362 millones de parámetros que puntúa si un comentario de redes sociales revela contenido de una película (spoiler), frente a especulación, hype o conversación ordinaria. Lo desarrolla el usuario independiente thisisisheanesu como herramienta no oficial del proyecto Doomsday Spoiler Shield, sin afiliación con Marvel ni Disney. Se construye mediante fine-tuning completo de HuggingFaceTB/SmolLM2-360M con una cabeza lineal sobre pooling del último token.

El modelo resuelve un problema concreto de filtrado de contenido: distinguir comentarios que destripan una película de aquellos que solo especulan o hablan de ella sin revelar nada. Se entrena con etiquetas generadas por un LLM profesor (Qwen3.6-35B-A3B-FP8) sobre comentarios de Reddit acerca de 22 películas de Marvel, con un segundo profesor (phi-4) para medir acuerdo en un subconjunto.

Es relevante porque demuestra un flujo de destilación de etiquetas desde modelos grandes hacia clasificadores pequeños y desplegables en servidor, con métricas publicadas sobre películas retenidas. Aun así, su tamaño (1,45 GB en fp32) y la ausencia de una cuantización int8 viable lo sitúan en servidor o GPU, no en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-360M) con cabeza lineal de clasificación y pooling del último token con EOS añadido |
| Parametros totales | 362 millones (modelo base SmolLM2-360M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 256 tokens de entrada (límite de uso documentado) |
| Tipos de cuantizacion | fp32 ONNX únicamente; int8 dinámico descartado (AUC 0,922 a 0,816); variante per-channel peor |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (opset 17), `onnx/model_fp32.onnx` de 1.448,6 MB; tokenizador en JSON |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M, un transformer decoder-only de 362 millones de parámetros, y se ajusta completamente (no LoRA) añadiendo una cabeza lineal que opera sobre el pooling del último token, con token EOS añadido a la secuencia. La salida son dos logits: el logit 0 puntúa "revela algo menor o mayor" (la puntuación principal) y el logit 1 puntúa "revela algo mayor" (auxiliar, con peso 0,5 en la pérdida). Positivos y negativos llevan el mismo peso total.

Los datos son comentarios de Reddit sobre 22 películas de Marvel: 13 para entrenamiento, 4 para ajuste y selección de modelo, y 5 retenidas. Las etiquetas las generó el profesor Qwen3.6-35B-A3B-FP8 (Apache 2.0), que leía cada comentario con el título y la fecha de estreno y respondía si revela algo (nada, menor o mayor), si trata de la película y si es especulación. Un segundo prompt y un segundo profesor, microsoft/phi-4 (MIT), etiquetaron un subconjunto de 5.000 comentarios para medir acuerdo. Se etiquetaron 36.040 comentarios de desarrollo (27.560 de entrenamiento, 8.480 de ajuste) y 7.000 retenidos, estratificados por película, tipo de hilo y longitud, con sobremuestreo de comentarios cortos. Antes del entrenamiento se enmascararon nombres de una lista del proyecto y el título de la película, sustituyéndolos por `ENTITY`. El ajuste usó tasa de aprendizaje 2e-5, mejor paso 862, una GPU A10G durante unos 19 minutos, semilla 20261210, y se exportó a ONNX opset 17.

## Capacidades

- Clasificación binaria de texto: puntúa si un comentario revela contenido de una película (spoiler) frente a especulación o charla ordinaria.
- Salida de dos logits: puntuación principal "revela algo" y auxiliar "revela algo mayor".
- Umbrales calibrados a tasas de falsos positivos del 1 % (careful, 2,4688) y del 5 % (balanced, 0,6914) sobre comentarios de fondo de las películas de ajuste.
- Funcionamiento con enmascaramiento de nombres (`ENTITY`) para que aprenda qué dice el comentario y no qué nombres contiene.
- Procesamiento de una publicación a la vez (batch 1, sin padding), con entradas `input_ids` y `attention_mask` int64 de hasta 256 tokens.
- Capacidades multilingües: no disponible (solo inglés).
- Tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible (es un clasificador, no un modelo generativo).

## Casos de uso

- Filtrado de spoilers en comunidades de cine: el modelo puntúa cada comentario antes de publicarlo o mostrarlo, y con el umbral balanced (5 % de falsos positivos) se ocultan las publicaciones que revelan contenido, reduciendo la exposición accidental en hilos de estreno.
- Moderación de foros y redes sociales: integrado como paso previo a la publicación, permite marcar o colapsar comentarios con spoiler en tiempo casi real, dado que procesa una entrada de hasta 256 tokens por inferencia.
- Etiquetado asistido para curaduría humana: los logits permiten ordenar comentarios por probabilidad de spoiler y priorizar la revisión manual de los casos límite, usando el umbral careful (1 %) cuando se prefiere minimizar falsos positivos.
- Investigación sobre detección de spoilers: sirve como referencia reproducible (semilla, pasos, AUC por película) para comparar estrategias de etiquetado por profesor y de enmascaramiento de entidades.
- Construcción de datasets filtrados: puede usarse para limpiar corpus de comentarios antes de reutilizarlos en otros entrenamientos, descartando los que revelan contenido.
- Despliegue en servidor como servicio de clasificación: el export ONNX fp32 se ejecuta con onnxruntime en Python o en Node, adecuado para un endpoint interno que recibe texto y devuelve logit y decisión según umbral.
- Destilación hacia modelos más pequeños: este modelo actúa como profesor del modelo Lite (5,1 millones de parámetros) del mismo proyecto, útil para pipelines que necesitan un clasificador ligero en producción.

## Benchmarks y rendimiento

Resultados sobre 5 películas de Marvel retenidas (nunca usadas para entrenamiento, ajuste ni umbrales), frente a las etiquetas del profesor, promediados macro sobre películas. AUC de "revela algo" frente a todo lo demás:

| Modelo | AUC |
|---|---|
| Standard (fine-tune de MiniLM-L6) | 0,901 |
| Lite (destilado, 5,1M) | 0,866 |
| SmolLM2-360M fine-tune (este modelo) | 0,922 |

Datos adicionales del modelo: AUC 0,922 en fp32 y 0,899 dentro de comentarios que tratan de la película. El enmascaramiento no produjo diferencia medible (una ejecución sin enmascarar alcanzó 0,924). El export ONNX fp32 coincide con PyTorch dentro de 3e-5 de logit en 300 comentarios comprobados. La cuantización int8 dinámica de onnxruntime bajó el AUC de 0,922 a 0,816.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,45 GB en fp32 para los pesos ONNX, más overhead de runtime; el modelo base en fp32 ocupa ese orden de magnitud.
- GPU recomendadas: una A10G fue suficiente para el fine-tuning en unos 19 minutos; para inferencia basta cualquier GPU con al menos 2-3 GB de VRAM libre.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, RTX 3050, RTX 4060, RTX 4090), aunque el tamaño fp32 lo hace poco práctico en navegador.
- Opciones de despliegue: onnxruntime en Python (`examples/usage_python.py`) y onnxruntime-web en Node o navegador (`examples/usage_onnxruntime_web.mjs`); el ejemplo web no se ejecutó para esta versión y un modelo fp32 de 1,45 GB es poco práctico en la mayoría de navegadores, por lo que se recomienda el ejemplo Python o un runtime de servidor.
- Latencia y throughput estimados: no disponible (no se publican cifras de latencia ni throughput).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AUC (retenido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M fine-tune (este) | 362M | 256 tokens de entrada | 0,922 | apache-2.0 | ONNX fp32 en HF |
| Standard (MiniLM-L6 fine-tune) | no disponible | no disponible | 0,901 | no disponible | no disponible |
| Lite (destilado) | 5,1M | no disponible | 0,866 | no disponible | no disponible |

Los tres modelos pertenecen al mismo proyecto y comparten protocolo de evaluación; no se dispone de comparación con clasificadores de spoiler externos.

## Limitaciones y advertencias

- Solo inglés: no se documenta soporte de otros idiomas.
- Dominio restringido: entrenado con comentarios de Reddit sobre películas de Marvel; el rendimiento en otros géneros, plataformas o formatos de texto no está medido.
- Riesgo de falsos positivos y negativos inherente al clasificador; los umbrales se calibraron sobre comentarios de fondo de las películas de ajuste y pueden no transferirse a otros contextos.
- Dependencia del enmascaramiento: fue entrenado y medido con nombres sustituidos por `ENTITY`; sin enmascarar sigue funcionando, pero las métricas corresponden al texto enmascarado.
- La lista de máscaras del proyecto contiene términos que revelan spoilers y no se incluye en el repositorio, lo que complica reproducir el preprocesamiento exacto.
- Sin cuantización int8 viable: la pérdida de AUC (0,922 a 0,816) limita el despliegue en entornos con poca memoria; no se probó un esquema de cuantización mejor.
- El export ONNX fp32 es de 1,45 GB, poco práctico en navegador; el ejemplo onnxruntime-web no se ejecutó para esta versión.
- Herramienta no oficial, sin afiliación con Marvel ni Disney; posible riesgo de uso de marcas en producción.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento (comentarios de Reddit, etiquetas de profesores) pueden tener condiciones propias que conviene revisar.
- No se publican datos de sesgo, robustez ante texto adversarial ni evaluación fuera del conjunto retenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thisisisheanesu/doomsday-spoiler-shield-smollm2-360m
- Modelo base SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Repositorio del proyecto: https://github.com/thisisisheanesu/doomsday-spoiler-shield
- Lista de máscaras (contiene spoilers): https://github.com/thisisisheanesu/doomsday-spoiler-shield (`lists/compact/mask.json`)
- Matcher de palabras completas: https://github.com/thisisisheanesu/doomsday-spoiler-shield (`tools/tester/matcher.js`)

# veripazari/mt5-small-turkish-summarization

## Resumen

El modelo `veripazari/mt5-small-turkish-summarization` es un ajuste fino de mT5-small, el transformer encoder-decoder multilingüe de Google Research, especializado en la tarea de resumen extractivo-abstraactivo de noticias en turco. El desarrollo original corresponde a Özcan Gündeş (usuario `ozcangundes` en Hugging Face) y esta réplica ha sido archivada y documentada en turco por la plataforma VeriPazarı, que mantiene una copia del repositorio con fines de preservación para la comunidad de IA en turco.

El modelo parte de la arquitectura T5-small multilingüe, con aproximadamente 300 millones de parámetros y un tamaño de pesos de alrededor de 1,2 GB. Se ha afinado sobre el subconjunto turco del corpus MLSUM (noticias con sus correspondientes resúmenes), empleando 20.000 ejemplos de entrenamiento y 4.000 de validación, con una longitud máxima de entrada de 784 tokens y una longitud máxima de resumen de 64 tokens.

Su relevancia radica en que cubre una tarea concreta (resumen de noticias en turco) con un modelo ligero, desplegable en hardware modesto, y con licencia MIT, lo que facilita su integración en productos editoriales, agregadores de noticias y pipelines de procesamiento de lenguaje natural en turco.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5-small multilingüe, mT5-small) |
| Parametros totales | ~300 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrada hasta 784 tokens; salida de resumen hasta 64 tokens (configurable en generación, hasta 120 en el ejemplo de la model card) |
| Tipos de cuantizacion | no disponible (pesos en fp32 por defecto; compatible con cuantización a int8/fp16 vía bibliotecas estándar) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors / PyTorch (repo de 2,4 GB); compatible con JAX según tags |

## Arquitectura y entrenamiento

Se trata de un modelo seq2seq basado en la arquitectura T5 (encoder-decoder con atención completa, sin mecanismos de atención lineal ni decodificación especulativa). El checkpoint base es mT5-small de Google Research, preentrenado únicamente sobre el corpus mC4 sin supervisión, lo que implica que requiere ajuste fino para cualquier tarea downstream. El ajuste se realizó con PyTorch Lightning durante 10 épocas, con batch size de 8 y learning rate de 1e-4, empleando aproximadamente 4 horas de cómputo.

El corpus de entrenamiento es el subconjunto turco de MLSUM, un dataset de más de 250.000 noticias en turco con sus resúmenes asociados. Por limitaciones de tamaño del vocabulario y del modelo, se seleccionaron 20.000 ejemplos para entrenamiento y 4.000 para validación. No se documenta en la model card el uso de RLHF, DPO ni técnicas de alineación adicionales; el ajuste es puramente supervisado sobre pares noticia-resumen.

## Capacidades

- Generación de resúmenes abstractivos de noticias en turco, con salida de una o dos frases que condensan el contenido principal.
- Comprensión de textos periodísticos largos (hasta 784 tokens de entrada) con truncado automático.
- Generación controlada mediante parámetros de decodificación: `num_beams`, `repetition_penalty`, `length_penalty`, `early_stopping`.
- Capacidad multilingüe heredada del checkpoint mT5 base, aunque el ajuste fino está orientado exclusivamente al turco.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- No está diseñado para clasificación, extracción de entidades ni traducción; su uso previsto es el resumen.

## Casos de uso

- Agregadores de noticias en turco: el modelo puede generar titulares-resumen automáticos para cada artículo, reduciendo el coste editorial y permitiendo indexar grandes volúmenes de noticias con descripciones cortas.
- Alertas y boletines por correo: integrado en un pipeline que recibe el cuerpo de una noticia y produce un resumen de una o dos frases para incluir en newsletters o notificaciones push.
- Moderación y triaje editorial: resumir automáticamente noticias entrantes para que los editores puedan revisar rápidamente el contenido antes de su publicación.
- Sistemas de recomendación de contenido: generar descripciones cortas y homogéneas que acompañen a cada artículo en interfaces de usuario, mejorando la legibilidad y la consistencia del feed.
- Archivo y preservación documental: crear resúmenes indexables de hemerotecas digitales en turco para facilitar búsquedas semánticas y recuperación de información.
- Asistentes de lectura para investigación: resumir artículos periodísticos largos para investigadores que necesitan un primer contacto rápido con el contenido antes de leer el texto completo.
- Preprocesamiento para otros modelos: usar el resumen como paso previo para reducir la longitud de entrada antes de pasarla a un modelo de clasificación o de análisis de sentimiento en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas ROUGE, BLEU ni comparaciones cuantitativas con otros modelos; únicamente se muestran dos ejemplos cualitativos de resumen (uno deportivo y otro político) junto con la salida esperada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5-2 GB, suficiente para GPUs consumer de gama baja.
- VRAM estimada en fp16: alrededor de 1 GB; en int8, por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3050, T4, L4). También puede ejecutarse en CPU con latencias aceptables para volúmenes moderados.
- Cabe en GPUs consumer: sí, en todas las NVIDIA con 2 GB o más, y en las integradas modernas con suficiente memoria compartida.
- Opciones de despliegue: Hugging Face Transformers (PyTorch y JAX), vLLM (soporte seq2seq limitado), TGI, llama.cpp (con conversión a GGUF), Ollama (previa conversión).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dado el tamaño de 300 M de parámetros, se espera un throughput de decenas a cientos de resúmenes por segundo en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veripazari/mt5-small-turkish-summarization | ~300 M | 784 tokens entrada / 64 salida | Turco | MIT | Hugging Face |
| ozcangundes/mt5-small-turkish-summarization (original) | ~300 M | 784 / 64 | Turco | MIT | Hugging Face |
| mT5-small base (Google) | ~300 M | 512 tokens | Multilingüe | Apache 2.0 | Hugging Face |
| mT5-base (Google) | ~580 M | 512 tokens | Multilingüe | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El modelo está afinado exclusivamente para turco; su uso en otros idiomas producirá resultados degradados o incoherentes.
- La ventana de entrada está limitada a 784 tokens; noticias más largas se truncan, lo que puede provocar la pérdida de información relevante del final del texto.
- La longitud de salida está acotada a 64 tokens en el ajuste, aunque en generación puede extenderse hasta 120; resúmenes más largos pueden perder coherencia.
- Riesgo de alucinación: al ser un modelo generativo, puede introducir detalles no presentes en el texto original, especialmente en noticias con cifras, nombres propios o citas.
- Sesgos: al entrenarse sobre MLSUM (noticias turcas), puede heredar sesgos editoriales, políticos y culturales del corpus; no se documenta ningún proceso de mitigación.
- No se han publicado evaluaciones cuantitativas (ROUGE, BLEU) que permitan estimar su calidad objetiva frente a alternativas.
- El repositorio de VeriPazarı es una copia archivada del original de Özcan Gündeş; la autoría real y el mantenimiento corresponden al autor original.
- Aunque la licencia es MIT y permite uso comercial, el modelo base mT5 está bajo Apache 2.0, por lo que conviene verificar la compatibilidad de licencias en despliegues comerciales.
- No dispone de mecanismos de seguridad, filtrado ni alineación; en producción debe combinarse con capas de validación y revisión humana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/mt5-small-turkish-summarization
- Modelo original: https://huggingface.co/ozcangundes/mt5-small-turkish-summarization
- Plataforma VeriPazarı: https://veripazari.com.tr
- Repositorio mT5 de Google Research: https://github.com/google-research/multilingual-t5
- Dataset MLSUM: https://github.com/recitalAI/MLSUM
- Paper MLSUM: https://arxiv.org/abs/2004.14900
- Perfil del autor original en Twitter: https://twitter.com/ozcangundes
- Perfil del autor original en LinkedIn: https://www.linkedin.com/in/%C3%B6zcan-g%C3%BCnde%C5%9F-7693055b/
- Perfil del autor original en Medium: https://medium.com/@ozcangundes

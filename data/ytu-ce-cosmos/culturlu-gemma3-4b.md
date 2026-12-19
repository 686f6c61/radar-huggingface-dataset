# ytu-ce-cosmos/CulTURLU-Gemma3-4B

## Resumen

CulTURLU-Gemma3-4B es un modelo de lenguaje de 4.300 millones de parametros derivado de google/gemma-3-4b-it, desarrollado por el grupo ytu-ce-cosmos (H. Toprak Kesgin y M. Fatih Amasyali) en el marco del proyecto CulTURLU: Learning Turkish Culture, Keeping General Skills. Su objetivo es reforzar el conocimiento de la cultura turca en un modelo pequeno que pueda ejecutarse en hardware local, sin degradar las capacidades generales del modelo base.

La receta combina preentrenamiento continuado y ajuste supervisado (CPT+SFT) con unos 17.000 millones de tokens ponderados hacia contenido cultural turco, seguido de destilacion on-policy en matematicas desde Gemma 3 12B durante 19 rondas y una fusion esferica (SLERP) con el modelo base original (t = 0.5). El resultado es un modelo bilingue turco-ingles con arquitectura transformer multimodal (image-text-to-text en los metadatos) y licencia Gemma.

Es relevante porque demuestra que es posible especializar un modelo de 4B en un dominio cultural concreto manteniendo, e incluso mejorando ligeramente, metricas generales como HellaSwag o el seguimiento de instrucciones, con un coste de entrenamiento modesto y un despliegue viable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3, multimodal image-text-to-text) |
| Parametros totales | 4.300.079.472 (4,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de gemma-3-4b-it) |
| Tipos de cuantizacion | no disponible explicitamente; pesos en safetensors, compatible con cuantizacion estandar de transformers |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer de 4,3B parametros con soporte multimodal (pipeline image-text-to-text). Sobre esa base se aplica una receta en tres fases: primero CPT+SFT con aproximadamente 17.000 millones de tokens ponderados hacia cultura turca, usando el corpus CulTURLU-Corpus (datos culturales turcos verificados y anclados a fuentes) mezclado con datos generales en turco e ingles; despues destilacion on-policy en matematicas desde Gemma 3 12B durante 19 rondas; y finalmente una fusion esferica SLERP con el modelo base gemma-3-4b-it con parametro t = 0.5.

La innovacion principal es el equilibrio entre especializacion cultural y retencion de capacidades generales: la fusion SLERP con el modelo original actua como regularizador, de modo que las ganancias en el benchmark cultural (CulTURLU-Bench pasa de 0,528 a 0,653) no se pagan con una caida significativa en tareas generales. No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con plantilla de chat compatible con transformers.
- Conocimiento reforzado de cultura turca: historia, personajes publicos, tradiciones, literatura y contexto social.
- Razonamiento general y respuesta a preguntas de opcion multiple (evaluado en MMLU-TR, TurkishMMLU, ARC).
- Matematicas: entrenado con destilacion on-policy desde Gemma 3 12B; GSM8K 0,750 y GSM8K-TR 0,498.
- Seguimiento de instrucciones: 58 de 60 items superados en la evaluacion del autor.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque no se detallan evaluaciones de vision.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Atencion al cliente en turco: el modelo mantiene conversaciones multi-turno con plantilla de chat y responde con contexto cultural local (tratamiento formal, referencias locales), lo que reduce friccion en soporte para usuarios turcos.
- Asistente educativo de historia y cultura turca: con una mejora de 12,5 puntos porcentuales en CulTURLU-Bench (0,528 a 0,653), es adecuado para aplicaciones de estudio, quiz y explicaciones culturales en colegios o plataformas educativas.
- Chatbot de turismo y patrimonio: responde preguntas sobre ciudades, tradiciones y personajes turcos con conocimiento verificable, en un tamano que cabe en una GPU de consumo para despliegue on-premise.
- Generacion de contenido editorial local: redaccion de articulos, fichas y resenas en turco con sensibilidad cultural, manteniendo calidad general en ingles para contenidos bilingues.
- Tutoria de matematicas en turco: con GSM8K-TR de 0,498, puede usarse como asistente de refuerzo para problemas aritmeticos de nivel escolar, siempre con verificacion humana.
- Evaluacion comparativa de modelos culturales: sirve como referencia de 4B para investigadores que estudian adaptacion cultural sin perdida de capacidades, usando los scripts y test sets publicados por los autores.
- Prototipado en local: al ser de 4,3B y licencia Gemma, es viable para pruebas de concepto en portatiles con GPU de 8-16 GB mediante cuantizacion.

## Benchmarks y rendimiento

Resultados publicados por los autores, con los mismos scripts y conjuntos de prueba para todos los modelos. CulTURLU-Bench usa plantilla de chat y log-probabilidades de la letra de respuesta con 5 ejemplos previos; el resto con lm-evaluation-harness.

| Benchmark | gemma-3-4b-it | CulTURLU-Gemma3-4B |
|---|---:|---:|
| CulTURLU-Bench (cultura turca, 1.000 preguntas, 5-shot) | 0,528 | 0,653 |
| TurkishMMLU (5-shot) | 0,432 | 0,446 |
| MMLU-TR (4-shot) | 0,475 | 0,482 |
| Seguimiento de instrucciones (items superados / 60) | 55 | 58 |
| GSM8K (5-shot) | 0,759 | 0,750 |
| GSM8K-TR (5-shot) | 0,510 | 0,498 |
| ARC-Challenge (25-shot) | 0,608 | 0,590 |
| ARC-TR (25-shot) | 0,494 | 0,468 |
| HellaSwag (10-shot) | 0,756 | 0,764 |
| HellaSwag-TR (10-shot) | 0,492 | 0,520 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 8,6-9 GB solo para pesos, mas overhead de activaciones y cache KV; con cuantizacion de 8 bits baja a unos 4,5-5 GB y en 4 bits a unos 2,5-3 GB (estimaciones a partir de los 4,3B parametros, no publicadas por el autor).
- GPU recomendadas para bfloat16: A100 40GB, H100, L40S o RTX 4090 (24 GB) con holgura; para cuantizacion 4/8 bits, RTX 3060 12 GB, RTX 4070 o superiores.
- Cabe en GPU de consumo: si, en RTX 4090 y en tarjetas de 12-16 GB con cuantizacion; en 8 GB requiere cuantizacion agresiva (4 bits) y contexto reducido.
- Opciones de despliegue: transformers (codigo de ejemplo en la model card), text-generation-inference (tag en metadatos), endpoints compatibles; llama.cpp/Ollama no estan confirmados en la informacion disponible, aunque al ser safetensors de Gemma 3 son convertibles a GGUF con herramientas externas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento cultural TR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CulTURLU-Gemma3-4B | 4,3B | no disponible | CulTURLU-Bench 0,653 | Gemma Terms | Hugging Face (153 descargas) |
| gemma-3-4b-it | 4,3B | no disponible | CulTURLU-Bench 0,528 | Gemma Terms | Hugging Face, ampliamente usado |
| Gemma 3 12B (profesor en destilacion) | 12B | no disponible | no disponible | Gemma Terms | Hugging Face |
| Alternativas turcas de 4B (p. ej. variantes de Qwen/Llama ajustadas a turco) | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa directa mas solida es con su modelo base: CulTURLU-Gemma3-4B gana en cultura turca (+12,5 puntos), TurkishMMLU (+1,4), MMLU-TR (+0,7), seguimiento de instrucciones (+3 items) y HellaSwag-TR (+2,8), con ligeras perdidas en GSM8K (-0,9), GSM8K-TR (-1,2) y ARC (-1,8 en ingles, -2,6 en turco).

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte explicitamente de que el modelo puede producir hechos incorrectos y recomienda verificar informacion importante.
- Datos de entrenamiento generados automaticamente a partir de textos web y respuestas de modelos Gemini, lo que puede introducir errores, informacion incorrecta y sesgos.
- Evaluacion principalmente con pruebas de opcion multiple; el rendimiento en generacion abierta y tareas de agente no esta medido en la informacion disponible.
- Limitacion idiomatica: solo turco e ingles; el rendimiento en otros idiomas no esta documentado.
- Ligeras regresiones frente al base en GSM8K, GSM8K-TR y ARC, por lo que no es la mejor opcion si la prioridad es razonamiento matematico o cientifico puro.
- Restricciones de licencia: Gemma Terms of Use (ai.google.dev/gemma/terms), con obligaciones y prohibiciones de uso que deben revisarse antes de uso comercial.
- Longitud de contexto no documentada en la ficha; conviene consultar la del modelo base gemma-3-4b-it antes de disenar aplicaciones con contexto largo.
- Modelo con pocas descargas (153) y un solo like: ecosistema de soporte limitado y sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-4B
- Dataset CulTURLU-Corpus: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Corpus
- Benchmark CulTURLU-Bench: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Bench
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Imagen de portada: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-4B/resolve/main/culturlu-cover-v1-1024.jpg
- Cita: Kesgin, H. Toprak and Amasyali, M. Fatih (2026), "CulTURLU: Learning Turkish Culture, Keeping General Skills" (sin enlace de paper disponible en la informacion proporcionada)

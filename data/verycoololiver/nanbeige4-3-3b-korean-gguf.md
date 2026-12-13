# verycoololiver/Nanbeige4.3-3B-Korean-GGUF

## Resumen

Nanbeige4.3-3B-Korean es una adaptación al coreano del modelo Nanbeige/Nanbeige4.3-3B, un transformer de 3B parámetros con arquitectura de bucles (looped Transformer, `num_loops=2`) desarrollado originalmente por Nanbeige con soporte únicamente para inglés y chino. Esta variante, publicada por el desarrollador independiente verycoololiver (obstudio.org), añade capacidades en coreano mediante un ajuste fino con LoRA sobre 2.000 ejemplos limpios y se distribuye exclusivamente en formato GGUF cuantizado para su uso en llama.cpp, Ollama, LM Studio y PocketPal.

El modelo resuelve un problema concreto: la fuga de caracteres chinos (CJK) y la baja fluidez en coreano del modelo base. Según las mediciones del autor, la adaptación mejora el exact match en KMMLU de 36,7% a 46,7% y en GSM8K coreano de 28,0% a 40,0%, manteniendo la licencia Apache-2.0 del modelo original. Soporta dos modos de inferencia: respuesta rápida sin razonamiento y modo thinking con etiquetas think.

Los pesos completos declarados en los metadatos del Hub son 4.169.800.704 parámetros, aunque la model card describe el modelo como un transformer de 3B con bucles. El repositorio ocupa 15,8 GB e incluye cinco cuantizaciones que van de 2,24 GB (IQ4_XS) a 4,13 GB (Q8_0), lo que lo hace desplegable en hardware de consumo e incluso en teléfonos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped Transformer, `num_loops=2`); modelo base Nanbeige4.3-3B |
| Parametros totales | 4.169.800.704 (metadatos del Hub); descrito como 3B en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de Ollama usa `num_ctx 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS |
| Idiomas soportados | Coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (solo cuantizado; no se publican safetensors en este repo) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles, en la que el bloque se reutiliza dos veces (`num_loops=2`), un enfoque que aumenta la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Sobre esa base, el autor aplicó un ajuste fino con LoRA de rango 16 y alpha 32, con tasa de aprendizaje 5e-05, durante 169,8 minutos en una Tesla T4. El adaptador se fusionó en FP16 y se cuantizó con llama.cpp (commit `196ccf48fc73`), preservando la configuración de bucles.

Los datos de entrenamiento son 2.000 ejemplos de instrucciones en coreano procedentes de cinco conjuntos con licencias permisivas: MarkrAI/KoCommercial-Dataset (MIT), heegyu/open-korean-instructions (MIT), coastral/korean-writing-style-instruct (Apache-2.0), HAERAE-HUB/KMMLU y kuotient/gsm8k-ko. No se documenta el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La innovación principal es la adaptación de un modelo EN+ZH a coreano sin degradar el rendimiento en las seis materias evaluadas de KMMLU.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento en modo thinking con etiquetas think, con cierre limpio de la etiqueta en el 56% de los casos evaluados en GSM8K coreano.
- Modo rápido sin razonamiento (non-thinking) para respuestas de baja latencia.
- Razonamiento matemático en coreano, evaluado sobre GSM8K traducido.
- Conocimiento académico en coreano en seis áreas de KMMLU: historia, derecho, economía, informática, psicología y bienestar social.
- Escritura natural en coreano con estilos instructivos.
- Reducción de la fuga de caracteres CJK chinos: la tasa de fuga medida es del 0,0% antes y después del ajuste.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistente conversacional en coreano para atención al cliente: el modelo mantiene conversaciones multi-turno con contexto configurable hasta 8192 tokens según el ejemplo de Ollama, y su tasa de respuesta puramente en hangul (52%) reduce la mezcla de caracteres chinos en respuestas al usuario.
- Tutoría académica en coreano: con un 46,7% de exact match en KMMLU en seis materias, es adecuado para preguntas de repaso de historia, derecho o economía, siempre con verificación humana dada la tasa de error.
- Resolución de problemas matemáticos escolares en coreano: el modo thinking y el 40% de exact match en GSM8K coreano permiten usarlo como apoyo en ejercicios de primaria y secundaria, con revisión del resultado.
- Generación de textos con estilo coreano: el ajuste con coastral/korean-writing-style-instruct lo hace útil para redactar correos, publicaciones y contenido editorial en coreano con registro natural.
- Despliegue en dispositivos móviles y portátiles de 4 GB: la cuantización IQ4_XS de 2,24 GB está pensada explícitamente para PocketPal y portátiles con 4 GB de memoria, lo que permite asistentes locales sin conexión.
- Prototipado rápido de aplicaciones en coreano: al ser un GGUF de 2,40 GB (Q4_K_M, recomendado por el autor), se puede cargar en LM Studio u Ollama en minutos para validar flujos de producto antes de invertir en modelos mayores.
- Investigación sobre adaptación lingüística de bajo coste: el repositorio documenta el proceso completo (LoRA, fusión en FP16, cuantización) y publica `eval_results.json`, lo que sirve como referencia reproducible para adaptar modelos EN+ZH a otros idiomas.

## Benchmarks y rendimiento

Resultados medidos por el autor con decodificación determinista (`do_sample=False`) sobre 60 preguntas de test de KMMLU (6 materias), 25 problemas retenidos de GSM8K coreano y una partición de evaluación coreana de 100 filas:

| Metrica | Base Nanbeige4.3-3B | Ajuste coreano | Delta |
|---|---:|---:|---:|
| KMMLU 6 materias (exact match, 60 preguntas) | 36,7% (22/60) | 46,7% (28/60) | +10,0% |
| GSM8K coreano (exact match, 25 problemas) | 28,0% (7/25) | 40,0% (10/25) | +12,0% |
| Tasa de respuesta puramente coreana (sin fuga CJK, >=55% hangul) | 48,0% | 52,0% | +4,0% |
| Tasa de fuga de caracteres CJK chinos | 0,0% | 0,0% | +0,0% |
| Tasa de cierre limpio de la etiqueta think (GSM8K-ko) | 48,0% | 56,0% | +8,0% |
| Pérdida de evaluación coreana retenida (100 filas) | 2,2483 | 1,6225 | -0,6258 |

Desglose por materia de KMMLU:

| Materia KMMLU | Base | Ajuste coreano | Delta |
|---|---:|---:|---:|
| Korean-History | 30,0% (3/10) | 40,0% (4/10) | +10,0% |
| Law | 40,0% (4/10) | 50,0% (5/10) | +10,0% |
| Economics | 40,0% (4/10) | 70,0% (7/10) | +30,0% |
| Computer-Science | 40,0% (4/10) | 50,0% (5/10) | +10,0% |
| Psychology | 40,0% (4/10) | 40,0% (4/10) | +0,0% |
| Social-Welfare | 30,0% (3/10) | 30,0% (3/10) | +0,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K en inglés) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB para Q8_0, 3,5 GB para Q6_K, 3,0 GB para Q5_K_M, 2,6 GB para Q4_K_M y 2,4 GB para IQ4_XS, sumando overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones bajas; una RTX 3060, RTX 4060 o superior permite cargar Q8_0 con contexto amplio. Para servir varias peticiones concurrentes conviene una A100 o H100, aunque el tamaño del modelo no las hace necesarias.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones; IQ4_XS está pensado para portátiles de 4 GB y teléfonos mediante PocketPal.
- Opciones de despliegue: llama.cpp (incluido `llama-cli` con descarga directa desde el Hub), Ollama mediante Modelfile, LM Studio y PocketPal. No se documenta soporte de vLLM ni TGI, que no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento del adaptador se completó en 169,8 minutos en una Tesla T4, dato de entrenamiento y no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Korean (este) | ~4,17B (metadatos) | 8192 (ejemplo de uso) | ko, en, zh | Apache-2.0 | GGUF |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17B (metadatos) | no disponible | en, zh | Apache-2.0 | safetensors y GGUF de terceros |
| verycoololiver/Nanbeige4.3-3B-Korean-LoRA | ~4,17B (adaptador) | no disponible | ko, en, zh | Apache-2.0 | adaptador LoRA |

No se dispone de datos de benchmarks comparativos con otras familias de modelos de 3B en la información proporcionada; la única comparación publicada es contra el modelo base, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- El ajuste se realizó sobre solo 2.000 ejemplos, por lo que la cobertura de dominios y estilos en coreano es limitada y puede degradarse fuera de los temas de los conjuntos de entrenamiento.
- La tasa de exact match en KMMLU es del 46,7% y en GSM8K coreano del 40,0%: más de la mitad de las respuestas evaluadas son incorrectas, lo que exige verificación humana en usos académicos o profesionales.
- Solo el 56% de las respuestas en modo thinking cierran limpiamente la etiqueta think, lo que puede romper parsers que dependan de esa estructura.
- Solo el 52% de las respuestas son puramente en hangul según el criterio del autor (>=55% hangul y sin fuga CJK), de modo que la mezcla de idiomas sigue siendo frecuente.
- Los benchmarks publicados son de tamaño reducido (60 y 25 preguntas) y proceden del propio autor, sin validación independiente; los intervalos de confianza son amplios.
- El repositorio solo distribuye pesos GGUF cuantizados; no hay safetensors en este repo, lo que limita el reentrenamiento o la fusión directa desde aquí (el adaptador LoRA está en un repositorio aparte).
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad; el modelo base tampoco las publica en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías y la responsabilidad sobre el contenido generado recae en el desplegador.
- El contexto máximo real del modelo base no está documentado; el valor de 8192 procede únicamente del ejemplo de configuración de Ollama.

## Enlaces

- Repositorio GGUF: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Korean-GGUF
- Adaptador LoRA: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Korean-LoRA
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset MarkrAI/KoCommercial-Dataset: https://huggingface.co/datasets/MarkrAI/KoCommercial-Dataset
- Dataset heegyu/open-korean-instructions: https://huggingface.co/datasets/heegyu/open-korean-instructions
- Dataset coastral/korean-writing-style-instruct: https://huggingface.co/datasets/coastral/korean-writing-style-instruct
- Sitio del autor: https://obstudio.org

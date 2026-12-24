# Thox-ai/ThoxIntel-27B

## Resumen
ThoxIntel-27B es un modelo de lenguaje de 27.000 millones de parametros derivado de Qwen3.6-27B mediante una línea de fusion comunitaria ("merge") de 7 entradas, empaquetado por THOX.ai como un GGUF Q4_K_M de 18,05 GB con un proyector de visión emparejado. THOX.ai no entrenó los pesos: el repositorio de Hugging Face es solo documental y la build ejecutable se distribuye a través de Ollama como `thox-ai/thoxintel`. El modelo está orientado a inferencia local, razonamiento con cadenas de pensamiento largas (long-CoT) y uso de herramientas, con licencia Apache-2.0.

La propuesta de valor es un modelo de 27B con capacidades de razonamiento (GSM8K 84,0 %, MATH L1–4 52,0 %, ARC-Challenge 86,0 %) y llamadas a función (92 % de llamadas nativas, 72 % de coincidencia exacta con la herramienta ofrecida), disponible en formato GGUF para llama.cpp y Ollama. Presenta una huella de memoria de 18 GB, lo que lo sitúa por encima de dispositivos de 12 GB de RAM y lo obliga a ejecutarse en PC o GPU.

El estado de la documentación es heterogéneo: la evaluación estándar THOX solo cubre un run con 50 ítems por conjunto, y la propia ficha advierte de que las cifras con menos de 150 ítems tienen un margen de ±4 a ±7 puntos. Además, la línea de fusión incorpora fine-tunes "uncensored", por lo que el comportamiento de rechazo es reducido.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3.6-27B) |
| Parámetros totales | 27B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (único archivo publicado, 18,05 GB) |
| Idiomas soportados | en, zh, ja, es (la metadata del repositorio lista en, zh, ja, es; la model card declara solo en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

Datos adicionales de distribución: fichero `thoxintel:27b` de 18.047.255.072 B, SHA256 `8440f2a076f149f65bf16975f3a08359936ba2658fc1827b51a30b717de49acb`. Fecha de creación del repo: 2026-10-31; última actualización: 2026-12-14. Descargas y likes en el momento de la consulta: 0.

## Arquitectura y entrenamiento
No hay detalles arquitectónicos publicados en la información disponible (número de capas, tipo de atención, tamaño de ventana, vocabulario). El modelo es un derivado de `Qwen/Qwen3.6-27B` obtenido por fusión de 7 modelos de la comunidad, sobre una base que THOX describe como "un derivado fusionado comunitario". THOX.ai no entrenó los pesos: su aportación se limita al empaquetado en GGUF Q4_K_M, un proyector de visión emparejado, una configuración de servicio y un system prompt propietario.

El pipeline de inferencia usa etiquetas think para el razonamiento (modo "thinking" activable). THOX indica que su evaluación estándar se ejecuta con el modelo publicado en Ollama 0.40.22, con el "thinking" activado, semilla por ítem y un system prompt plano (el prompt de personalidad propio se sustituye). No se documentan datos de entrenamiento, composición del dataset, ni procesos de RLHF/DPO; la línea de fusión incluye fine-tunes "uncensored", lo que reduce los rechazos.

## Capacidades
- Generación de texto y razonamiento con cadenas de pensamiento largas (long-CoT), con etiquetas think.
- Llamada a herramientas / function calling nativo: 92 % de llamadas nativas y 72 % de coincidencia exacta en el conjunto THOX de 146 indicaciones retenidas; 100 % de abstención cuando ninguna herramienta aplica (100 preguntas).
- Razonamiento matemático: resolución de problemas tipo GSM8K (84,0 %) y MATH niveles 1–4 (52,0 %).
- Razonamiento científico y de sentido común: ARC-Challenge con 86,0 % de precisión.
- Soporte multimodal: proyector de visión emparejado; la sonda de servicio de visión pasó el 2026-11-01 (es una prueba de funcionalidad, no un benchmark).
- Capacidades multilingües: etiquetado para en, zh, ja y es.
- Ejecución local en llama.cpp / Ollama mediante GGUF Q4_K_M.
- Comportamiento "sin censura" (fine-tunes uncensored en la línea de fusión): menor tasa de rechazo.

## Casos de uso
- Asistente de razonamiento local con privacidad de datos: el modelo corre en GGUF sobre llama.cpp u Ollama sin salida de datos a la nube; adecuado para entornos con requisitos de soberanía del dato.
- Agentes con function calling en producción: el 72 % de coincidencia exacta (y 100 % de abstención cuando no hay herramienta) permite integrarlo como planificador de llamadas a API internas, aunque la tasa de acierto exige validación adicional antes de automatizar acciones con consecuencias.
- Automatización de soporte técnico multi-turno con acceso a herramientas de consulta (tickets, catálogo) en desplegables on-premise.
- Generación y explicación de código con soporte de tool calling en pipelines de desarrollo, ejecutando localmente sobre una GPU de un solo nodo.
- Razonamiento matemático en educación o análisis interno: GSM8K 84 % y MATH L1–4 52 % sirven para problemas de nivel escolar y medio, no para matemáticas avanzadas.
- Clasificación y triage asistido por preguntas abiertas: ARC-Challenge 86 % sobre preguntas de ciencia muestra utilidad como base para clasificación temática con respuestas cortas (mediana de 622 tokens en ARC).
- Despliegue con visión emparejada: el proyector permite tareas de descripción de imagen en entornos locales, aunque sin métricas de evaluación multimodales publicadas.
- Prototipos de asistentes conversacionales sin restricciones de contenido corporativo, con revisión de moderación añadida por el integrador.

## Benchmarks y rendimiento
Evaluación estándar THOX (un único run el 2026-12-13, 50 ítems por conjunto, Ollama 0.40.22, thinking activado, seed por ítem, GPU NVIDIA L40S en AWS). Se reproduce tal como aparece publicado:

| Prueba | Base Qwen/Qwen3.6-27B | ThoxIntel-27B |
|---|---|---|
| GSM8K (precisión) | 84,0 % | 84,0 % |
| MATH L1–4 (precisión) | 52,0 % | 52,0 % |
| ARC-Challenge (precisión) | 94,0 % | 86,0 % |
| Tool calls: llamada nativa | 100,0 % | 92,0 % |
| Tool calls: coincidencia exacta | 64,0 % | 72,0 % |
| Sin llamada cuando no hay herramienta | 100,0 % | 100,0 % |
| GSM8K t. mediana de respuesta | 980 | 1.038 |
| MATH t. mediana de respuesta | 2.232 | 1.982 |
| ARC t. mediana de respuesta | 797 | 622 |

Nota del autor: conjuntos de 50 ítems con margen de ±7 puntos; cifras cercanas deben interpretarse como empate. No hay benchmarks de visión, MMLU ni HumanEval en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~18 GB para el único archivo Q4_K_M (18,05 GB en disco); con overhead de contexto y KV cache, una GPU de 24 GB es la opción cómoda.
- GPU recomendadas: NVIDIA L40S (usada por el autor en la evaluación), A100 u H100 para mayor headroom; RTX 3090/4090 de 24 GB es el mínimo práctico de consumo.
- Consumer GPU: cabe en GPUs de 24 GB (RTX 3090, RTX 4090) y no en tarjetas de 12 o 16 GB a esta cuantización.
- Dispositivos THOX: la ficha indica explícitamente que no está dimensionado para ThoxMini ni ThoxClip (12 GB de RAM); requiere PC o GPU a través de Ollama.
- Despliegue: Ollama (`ollama run Thox-ai/thoxintel:27b`) y llama.cpp por formato GGUF; no se documentan configuraciones de vLLM ni TGI.
- Latencia y throughput: no disponibles; solo se publican medianas de longitud de respuesta (por ejemplo, 1.038 tokens en GSM8K y 1.982 en MATH), lo que implica respuestas largas y coste computacional considerable por consulta.
- Memoria del sistema: al superar los 12 GB del archivo, un PC sin GPU dedicada necesitará al menos 24 GB de RAM para evitar swap excesivo.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxIntel-27B | 27B | no disponible | GSM8K 84,0 %, MATH L1–4 52,0 %, ARC-C 86,0 %, tool exacto 72,0 % | Apache-2.0 | GGUF en Ollama; Hugging Face solo con model card |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible | GSM8K 84,0 %, MATH L1–4 52,0 %, ARC-C 94,0 %, tool exacto 64,0 % | no disponible | Repositorio de Qwen |
| Fusiones comunitarias de Qwen3.6-27B (7 entradas en la línea) | 27B | no disponible | sin datos individuales publicados | aparentemente Apache-2.0 (no verificado) | repositorios comunitarios dispares |

Frente a su base, ThoxIntel-27B empata en matemáticas, cede 8 puntos en ARC-Challenge (94 % → 86 %), duplica aproximadamente la calidad exacta en llamada a herramientas (64 % → 72 %) y pierde 8 puntos en tasa de llamada nativa (100 % → 92 %), con respuestas más cortas en MATH y ARC.

## Limitaciones y advertencias
- No es un modelo entrenado por THOX.ai: los pesos son trabajo comunitario de terceros y la línea de fusión no está auditada.
- La ficha advierte de que la línea de fusión incluye fine-tunes "uncensored": el comportamiento de rechazo está reducido, lo que exige moderación externa antes de exponerlo a usuarios finales.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados de fidelidad, veracidad ni seguridad.
- Evaluación estadísticamente débil: 50 ítems por conjunto y un único run, con márgenes declarados de ±4 a ±7 puntos; la mayoría de las diferencias frente a la base son empates.
- El repositorio de Hugging Face está vacío de pesos (0,0 GB): no se puede cargar directamente desde HF; hay que usar Ollama.
- Contexto, arquitectura, datos de entrenamiento y cuantizaciones distintas de Q4_K_M no están documentados.
- La metadata del repositorio lista cuatro idiomas (en, zh, ja, es) pero la model card solo declara inglés; el soporte real de español, chino y japonés no está verificado con métricas.
- THOX declara que su evaluación estaba "pendiente": la sonda de visión del 2026-11-01 es una prueba de funcionalidad, no un benchmark.
- Licencia Apache-2.0 declarada, pero las obligaciones de atribución de los modelos fusionados en la línea de 7 entradas no se detallan.
- Los beneficios declarados de las secciones previas de la ficha ("etiquetas think", proyector de visión) no fueron re-medidos en la última evaluación y deben tratarse como no verificados.

## Enlaces
- Hugging Face: https://huggingface.co/Thox-ai/ThoxIntel-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Ejecución en Ollama: `ollama run Thox-ai/thoxintel:27b`
- Recursos referenciados en la model card: `assets/thoxintel-badges.png`, `assets/thoxintel-stack.png`, `assets/thoxintel-accuracy.png`, `assets/thoxintel-tools.png`, `assets/thoxintel-tokens.png` (dentro del repositorio de Hugging Face)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.

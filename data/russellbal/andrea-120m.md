# russellbal/ANDREA-120M

## Resumen

ANDREA-120M es un modelo de lenguaje decoder-only de 98.698.752 parámetros (aproximadamente 98,7M) desarrollado por russellbal dentro del proyecto permacomputer, una iniciativa de modelos pequeños con código, datos y pesos abiertos. Se entrenó en una única RTX 4090 con un currículo controlado por bandits (UCB1) sobre el corpus megachat-v8, un conjunto de datos conversacionales en inglés.

El modelo destaca por su arquitectura propia, deliberadamente distinta de GPT-2 y LLaMA: usa RMSNorm sin ganancia aprendible, embeddings posicionales absolutos aprendidos (sin RoPE ni ALiBi), MLP ReLU a 4x, sin sesgos en las proyecciones y cabeza LM no atada. Su tokenizador Harris, basado en segmentación por variedad sucesora (Harris, 1955), cubre cualquier secuencia de bytes mediante 256 fallbacks de byte más 8.192 segmentos aprendidos.

Es relevante como artefacto de investigación reproducible: los pesos son bit-idénticos al checkpoint de entrenamiento `step_149700.bin`, la arquitectura es su propia implementación de referencia y todo el historial de entrenamiento está publicado. Con 1.024 tokens de contexto y 98,7M de parámetros, su utilidad práctica es limitada fuera de experimentación, pero sirve como base para estudiar currículos de entrenamiento, tokenizadores alternativos y arquitecturas no estándar en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, implementación propia (RMSNorm sin ganancia, embeddings posicionales absolutos aprendidos, MLP ReLU 4x, sin sesgos, LM head no atada) |
| Parámetros totales | 98.698.752 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (los pesos se publican en float32; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

Datos adicionales de arquitectura: dimensión de embedding 768, 12 cabezas de atención, 12 capas, vocabulario de 8.449 tokens (256 fallbacks de byte + 8.192 segmentos aprendidos + BOS en el id 8448), 149.700 pasos de entrenamiento, precisión float32.

## Arquitectura y entrenamiento

ANDREA-120M es un transformer decoder-only denso con una arquitectura propia que no sigue el diseño de GPT-2 ni de LLaMA. El flujo de cómputo es: suma de embedding de token y embedding posicional, RMSNorm (con epsilon 1e-05 y sin peso aprendible), y por cada capa una atención con conexión residual seguida de un MLP ReLU a 4x con conexión residual; finalmente, la proyección a logits mediante una cabeza LM no atada. No hay norma final antes de la cabeza LM, no hay sesgos en ninguna proyección y la normalización de la suma de embeddings se aplica una sola vez antes de la capa 0.

El entrenamiento se realizó sobre el corpus megachat-v8 con un currículo basado en bandits UCB1 por fases, que repondera las fuentes de datos según la pérdida por fuente del modelo. Antes del entrenamiento se filtró el texto sucio, el contenido no inglés y las respuestas de rechazo del asistente. El tokenizador Harris segmenta morfemas por propiedades distribucionales del texto sin reglas específicas de idioma, lo que garantiza que cualquier secuencia de bytes codifique y se recupere sin tokens desconocidos. No se documenta uso de RLHF, DPO ni ajuste de alineación.

## Capacidades

- Generación de texto en inglés con formato conversacional específico: el corpus escribe diálogos en una línea como `> pregunta / < respuesta`, con turnos separados por ` / `.
- Conversación multi-turno dentro del formato de chat proporcionado por la plantilla del repositorio.
- Conocimiento factual absorbido del corpus, aunque con fiabilidad limitada por el tamaño del modelo.
- Generación condicional y no condicional (muestreo desde BOS).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), visión, audio ni otras modalidades.
- Multilingüismo: únicamente inglés; el contenido no inglés fue filtrado del corpus.

## Casos de uso

- Investigación sobre currículos de entrenamiento: el modelo permite reproducir y analizar el efecto del currículo UCB1 por bandits comparando la pérdida por fuente a lo largo de los 149.700 pasos, con el historial completo publicado en el repositorio de origen.
- Estudio de tokenizadores alternativos: el tokenizador Harris con 8.192 segmentos morfológicos y 256 fallbacks de byte sirve para evaluar segmentación sin reglas lingüísticas frente a BPE o SentencePiece en tareas controladas.
- Experimentos de interpretabilidad: el proyecto incluye 15 sondas de interpretabilidad (ANDREA-PROBES) y el modelo es adecuado como sujeto de análisis de activaciones y representaciones en un tamaño manejable.
- Prototipado de arquitecturas no estándar: los tres archivos `*_andrea.py` del repositorio son la implementación de referencia, útil para validar implementaciones propias de RMSNorm sin ganancia, embeddings posicionales absolutos o MLP ReLU a 4x.
- Generación de diálogo sintético en inglés dentro del formato `> pregunta / < respuesta`: el modelo produce turnos coherentes si se respeta la plantilla de chat, útil para generar datos de entrenamiento de bajo coste.
- Educación y divulgación sobre entrenamiento de LLM en hardware de consumo: el modelo se entrenó en una única RTX 4090, lo que lo convierte en un ejemplo reproducible de extremo a extremo.
- Línea base para comparativas de modelos pequeños: con 98,7M de parámetros y 1.024 tokens de contexto, sirve como referencia en estudios de escalado dentro de la familia ANDREA (12M, 120M, 460M).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, los 98,7M de parámetros ocupan aproximadamente 395 MB de pesos; con caché KV y overhead de ejecución, el consumo se mantiene por debajo de 1 GB en float32 y alrededor de 200-300 MB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el entrenamiento se realizó en una RTX 4090.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, e incluso GPUs integradas con suficiente memoria compartida).
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura propia requeriría implementación específica para esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ANDREA-120M | 98,7M | 1.024 | Inglés | AGPL-3.0 | Arquitectura propia, tokenizador Harris, entrenado en una RTX 4090 |
| ANDREA-12M | 12,8M | 1.024 | Inglés | No disponible en la información proporcionada | Miembro de la misma familia, 384d / 12h / 6L |
| ANDREA-460M | 467,3M | No disponible en la información proporcionada | Inglés | No disponible en la información proporcionada | Flagship de la familia, 1280d / 20Q:4KV GQA / 20L / SwiGLU / RoPE+YaRN |
| GPT-2 small | 124M | 1.024 | Inglés | MIT | Arquitectura estándar, ampliamente soportada por motores de inferencia |

La comparativa con modelos de fuera de la familia no está respaldada por datos de benchmarks en la información disponible; la tabla recoge únicamente los datos de arquitectura y licencia conocidos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; el corpus se filtró por texto sucio, idioma y rechazos, pero no se aplicó ninguna alineación.
- Riesgo de alucinación: el propio autor lo advierte explícitamente; el modelo absorbe material factual real pero inventa con facilidad.
- Sin ajuste de alineación ni filtrado de seguridad más allá de la limpieza del corpus; no debe usarse para consejos, moderación ni decisiones que afecten a personas.
- Limitación de contexto: 1.024 tokens con embeddings posicionales absolutos aprendidos; el modelo no extrapola más allá de esa longitud y lanza un error en lugar de adivinar.
- Dependencia crítica del formato de prompt: una pregunta en prosa sin el formato `> pregunta / < respuesta` produce salida incoherente por estar fuera de distribución.
- La decodificación voraz (greedy) degenera en repetición a esta escala; se recomienda muestreo con temperatura 0,7, que coincide con el muestreo usado durante el entrenamiento.
- Codificar con `add_special_tokens=False` elimina el BOS y degrada mediblemente la generación.
- Restricción de licencia: AGPL-3.0 impone obligaciones de copyleft para uso en red; conviene revisar su compatibilidad antes de integrarlo en productos comerciales.
- Solo inglés; el contenido no inglés fue filtrado del corpus.
- Es un artefacto de investigación, no un modelo de producción.

## Enlaces

- Hugging Face: https://huggingface.co/russellbal/ANDREA-120M
- Hub de la familia ANDREA: https://huggingface.co/russellbal/ANDREA
- ANDREA-460M: https://huggingface.co/russellbal/ANDREA-460M
- ANDREA-120M-ft: https://huggingface.co/russellbal/ANDREA-120M-ft
- ANDREA-120M-jlens: https://huggingface.co/russellbal/ANDREA-120M-jlens
- ANDREA-12M: https://huggingface.co/russellbal/ANDREA-12M
- Repositorio de origen (historial de entrenamiento, sondas y reproducción): https://git.unturf.com
- Papeles complementarios citados: ANDREA-WHITEPAPER (entrenamiento) y ANDREA-PROBES (15 sondas de interpretabilidad); no se proporciona URL directa en la información disponible.

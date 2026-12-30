# NicholasKin/Nik-60M

## Resumen

Nik-60M es un modelo de lenguaje denso de 59.489.792 parámetros, entrenado desde cero y especializado en chino, desarrollado por NicholasKin bajo la etiqueta de investigación y licencia no comercial "nik-studio-noncommercial". Se trata de un transformer de solo decodificador con 15 capas, dimensión oculta de 512, atención causal con GQA (8 cabeceras de consulta compartiendo 4 grupos K/V), RoPE y SwiGLU, junto con un tokenizador SentencePiece BPE de 24.000 entradas.

El modelo se entrenó en una única GPU consumer (RTX 3050 Ti Laptop de 4 GB) con BF16, checkpointing de gradientes y AdamW: primero 1.200.046.080 tokens con ventana de 1.024 tokens (loss 3,48803; PPL 32,721) y después una extensión de contexto con 99.975.168 tokens adicionales hasta 4.096 (loss 2,82422 en ventana 4K; PPL 16,848), con un rendimiento degradado en la ventana original (loss 3,59029 en 1K). Existen además variantes posteriores con contexto 8.192 (R2-Long/R2-Short) y R2.1-Context.

Su relevancia radica en ser un ejercicio reproducible de preentrenamiento completo en hardware de consumo, con 18 checkpoints públicos que cubren base, chat SFT, razonamiento corto, recuperación multi-turno, recuperación vectorial y clasificación multitarea. Es un modelo de nicho con 246 descargas, pensado para investigación local y experimentación didáctica, no para producción generalista, y con una capacidad de razonamiento muy limitada y verificada por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso solo decodificador; 15 capas, dim. oculta 512, RMSNorm, atención causal, GQA (8 Q / 4 KV, 64 dim por cabecera), SwiGLU (dim. intermedia 1.536), RoPE, embedding y salida con pesos atados |
| Parametros totales | 59.489.792 (la etiqueta del repositorio indica 60M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 en base; 4.096 tras extensión (checkpoint ctx4k); 8.192 en R2-Long/R2-Short y R2.1-Context |
| Tipos de cuantizacion | No disponible (solo se documenta entrenamiento e inferencia en BF16) |
| Idiomas soportados | Chino (`zh`); la mezcla de entrenamiento incluye ~85% chino, ~9,3% inglés y ~5,8% código y configuración, pero no se declara soporte multilingüe |
| Licencia | nik-studio-noncommercial (con requisitos de atribución a terceros) |
| Formato de pesos | `.pt` (PyTorch); tokenizador SentencePiece `.model` |

## Arquitectura y entrenamiento

Arquitectura transformer de solo decodificador con normalización RMSNorm previa, atención causal con GQA (8 cabeceras de consulta sobre 4 grupos de K/V de 64 dimensiones cada una), bloque feed-forward SwiGLU con dimensión intermedia de 1.536, codificación posicional RoPE y pesos de entrada/salida atados (24.000 × 512 = 12,288 M parámetros, aproximadamente el 20,7% del total). La tabla de tokens usa SentencePiece BPE de 24.000 entradas con byte fallback.

El preentrenamiento principal consumió 1.200.046.080 tokens en 24.415 pasos, con RoPE θ = 10.000 y una mezcla planificada por fases: 75% preentrenamiento de amplio espectro, 15% subida de calidad y peso de lógica y código, y 10% de annealed hacia diálogo. Posteriormente se realizó una extensión de ventana de 3.051 pasos y 99.975.168 tokens hasta 4.096, con RoPE θ = 100.000; en un mismo conjunto de validación 4K, la loss bajó de 5,02416 a 2,82422. El autor advierte explícitamente del coste: en el conjunto de validación original de 1K la loss pasa de 3,48803 a 3,59029. Todo el entrenamiento se ejecutó en una RTX 3050 Ti Laptop de 4 GB usando BF16, checkpointing de gradientes y AdamW.

Sobre el modelo base se realizaron múltiples post-entrenamientos: SFT conversacional conversacional (Chat v1, v2 y v2.1, con limpieza de 2.312 muestras de estilo rechazo y 2.418 preguntas nuevas de identidad y capacidades en v2.1), dos ramas de razonamiento corto (R1-Direct y R1-Short) con problemas programáticamente sintetizados y formato ChatML, y las extensiones R2 con etiquetas think nativas sobre un base de 8.192 tokens.

## Capacidades

- Generación de texto en chino: el modelo trabaje mejor en el dominio y la distribución de la mezcla de entrenamiento (85% chino).
- Razonamiento corto mediante cadena de pasos breve: la variante R1-Short emite cálculo, evidencia o justificación antes de la respuesta; sobre 704 preguntas sintéticas pasa de 137/704 (19,46%) en Direct a 242/704 (34,38%) en Short.
- Etiquetas think nativas en la rama R2: en 704 preguntas sintéticas de retención, R2-Short acierta 254 y R2-Long 252, y en 16 preguntas de verificación de registros con plantilla nueva Long genera 480 tokens de proceso y respuesta correctos en todos los casos.
- Recuperación dentro de una conversación multi-turno: checkpoints `rec160` (recuerdo de compra en dos turnos, 48/48 en coincidencia estricta con objetos nuevos), `dual162` (recuerdo bidireccional 33/36 con la misma redacción y 3/12 con reescrituras nuevas) y `mix167`; no existe memoria persistente entre sesiones.
- Extracción de valores de entidades a partir de registros de entrada (`ev31`), con respuestas limitadas al valor solicitado.
- Recuperación vectorial: checkpoint `embedding` con pooling medio de 512 dimensiones, R@1 de 98,75% en validación del mismo dominio, pero solo 17,5% de Top-1 en recuperación sobre libros de texto externos (BM25: 70%); existen versiones v4 y v5a con supervisión adicional.
- Clasificación multitarea y decisión, incluida la parte de juicio sobre información insuficiente (64/64 en la tarea de información insuficiente de la comparativa Direct vs Short, frente a 22/64 en Direct).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades.

## Casos de uso

- Investigación didáctica de preentrenamiento desde cero: el repositorio incluye informe de entrenamiento, código fuente y 18 checkpoints, de modo que se puede reproducir el pipeline completo de preentrenamiento, extensión de contexto y SFT en una GPU de 4 GB.
- Prototipado local sin conexión ("local-first" según las etiquetas del modelo): inferencia de texto en chino con pesos `.pt` y el motor Python incluido en el paquete Studio, útil para entornos aislados o demostraciones en portátiles con poca VRAM.
- Extracción estructurada de campos desde registros: el checkpoint `ev31` se entrenó para devolver solo el valor pedido a partir de una historia o registro; sirve como extracción de entidades determinista en pipelines pequeños con plantillas fijas.
- Recuperación vectorial de bajo coste en dominios muy específicos y cerrados: el checkpoint `embedding` (512 dimensiones) alcanza 98,75% de R@1 en muestras con alto solapamiento léxico; es aplicable a búsquedas internas cuando el usuario controla la distribución de las consultas, no a búsqueda generalista (17,5% en top-1 sobre libros de texto frente a 70% de BM25).
- Evaluación de razonamiento de plantilla: los pares R1-Direct y R1-Short permiten estudiar con medidas reproducibles cómo el proceso explícito cambia la exactitud (por ejemplo, +42 en tarea de umbral de reglas y +42 en juicio de información insuficiente) y también cuándo la empeora (de 64 a 44 en ordenamiento de transmisiones).
- Clasificación de decisión multitarea en datos locales y sensibles: al ser un modelo de 59 M parámetros ejecutable en CPU, se puede usar para tareas de clasificación de bajo coste sin sacar datos del entorno, asumiendo licencia no comercial.
- Estudio de los efectos de la extensión de ventana: comparar los checkpoints base (1K) y ctx4k (4K) permite medir cuantificar la degradación en ventanas cortas (3,48803 → 3,59029) y la mejora en 4K (5,02416 → 2,82422) en un caso reproducible.

## Benchmarks y rendimiento

No hay benchmarks públicos estándar (MMLU, HumanEval, GSM8K, etc.) publicados en la información disponible. Los únicos datos son evaluaciones propias del autor sobre conjuntos sintéticos:

| Evaluación | Conjunto | Resultado |
|---|---|---|
| Preentrenamiento base (val. 1.024) | 1.200.046.080 tokens | loss 3,48803; PPL 32,721 |
| Extensión de contexto 4K (val. 4.096) | 99.975.168 tokens adicionales | loss 2,82422; PPL 16,848 |
| Base 1K evaluado en la misma ventana 4K (antes de extensión) | Sin dato de tokens | loss 5,02416 |
| Base 4K evaluado en la ventana original de 1K | Sin dato de tokens | loss 3,59029 |
| Razonamiento corto, 704 preguntas sintéticas (11 tipos × 64) | Chat v2.1 | 0/704; exactitud estricta 0,00% |
| Razonamiento corto, 704 preguntas sintéticas | R1-Direct | 137/704; 19,46%; 5,78 tokens de media; 0 truncamientos |
| Razonamiento corto, 704 preguntas sintéticas | R1-Short | 242/704; 34,38%; 15,76 tokens de media; 3 truncamientos |
| Retención con etiquetas think, 704 preguntas sintéticas | R2-Short / R2-Long | 254 / 252 aciertos; mediana de 11 tokens en preguntas cortas |
| Verificación de registros con plantilla nueva, 16 ítems | R2-Long | 16/16 correctos, 480 tokens generados |
| Recuerdo de compra en dos turnos, objetos nuevos | rec160 | 48/48 con coincidencia estricta |
| Recuerdo bidireccional | dual162 | 33/36 con historia emparejada; 3/12 con redacción nueva |
| Recuperación vectorial R@1 (mismo dominio) / Top-1 en libros de texto externos | embedding | 98,75% / 17,5% (BM25: 70%) |
| Actualización de información en multiturno | R2.1-Context | pasa de 1/16 a 16/16; en 24 tareas de comprobación, 4/4 en proceso y respuesta |
| Arithmetica con desafío correcto/incorrecto | R2.1-Context | 3/16 respuestas correctas ante desafío correcto; 2/16 ante desafío incorrecto |

## Requisitos de hardware

- Tamaño de pesos: 59,49 M parámetros. En BF16 son unos 119 MB en disco; en FP32, unos 238 MB. No se publican versiones cuantizadas (GGUF, AWQ, GPTQ, etc.), por lo que el consumo en VRAM depende de la precisión de inferencia elegida no documentada.
- Entrenamiento real documentado: una RTX 3050 Ti Laptop de 4 GB con BF16, checkpointing de gradientes y AdamW, lo que indica que el preentrenamiento completo cabe en 4 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve para inferencia por su tamaño reducido; el autor no publica una lista de hardware recomendado ni datos de latencia o throughput.
- Cabida en GPU consumer: previsiblemente sí en prácticamente cualquier GPU consumer (por debajo de 1 GB de VRAM en BF16 sin caché KV), y también en CPU, si bien es un dato inferido del número de parámetros y no directamente publicado.
- Opciones de despliegue: motor Python propio (`nik_engine.py`, `nik_studio.py`) incluido en los paquetes Nik-Studio en GitHub Releases, con los pesos `.pt`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama, TGI ni inferencia con formatos estándar de cuantización.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas del autor frente a otros modelos y las evaluaciones son sobre generadores sintéticos propios, no trasladables a benchmarks públicos. La siguiente tabla recoge el propio modelo y el límite explícito de información disponible:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Nik-60M (base 4K) | 59,49 M | 4.096 (8.192 en R2) | Chino (mezcla de entrenamiento ~9,3% inglés, ~5,8% código) | nik-studio-noncommercial | Desde cero, entrenado en 4 GB; sin benchmarks públicos |
| Alternativas de tamaño comparable | No disponible | No disponible | No disponible | No disponible | El autor no proporciona comparación con modelos de la misma categoría |

## Limitaciones y advertencias

- Rendimiento de tareas generales muy limitado: en 704 preguntas sintéticas, la mejor variante (R1-Short) acierta el 34,38%; tareas como extrapolación numérica obtienen 0/64 en ambas variantes.
- Aritmética poco fiable: el propio autor documenta el fallo "2+3=7. 答案：7" en R1-Short y solo 3/16 y 2/16 de acierto en R2.1-Context ante desafíos aritméticos correctos e incorrectos, respectivamente.
- El proceso explícito puede perjudicar: en ordenamiento de transmisiones R1-Short baja de 64 a 44 aciertos frente a R1-Direct.
- Las cifras de las variantes R1 (ev31, rec160, dual162, mix167) provienen de tareas de regresión de desarrollo distintas y no son directamente comparables entre sí ni graduables por puntuación.
- Memoria limitada a la ventana de contexto: no hay memoria persistente entre sesiones. Las pruebas de inserción de 1.200, 4.200 y 7.200 tokens de perturbación con recuperación de un objeto no implican una memoria 8K general y estable, según el autor.
- La extensión de contexto 4K degrada el rendimiento en ventanas cortas (loss de 3,48803 a 3,59029 en 1K).
- La recuperación vectorial no generaliza: 17,5% Top-1 en libros de texto externos frente a 70% de BM25; el 98,75% R@1 del mismo dominio está sobreestimado por el solapamiento léxico.
- Idioma: el modelo se declara solo en chino. La presencia de ~9,3% de inglés en la mezcla no equivale a soporte funcional.
- Licencia nik-studio-noncommercial: uso restringido a investigación no comercial, con requisitos de atribución a terceros; revisar el fichero MODEL_LICENSE.md antes de cualquier uso institucional.
- No hay cuantizaciones ni integración con servidores de inferencia estándar, lo que complica el despliegue en producción.
- Es una vista previa de investigación, con etiquetas `research-preview` y `noncommercial`, y solo 246 descargas y 1 "like" en el momento de la información; no hay evidencia de uso en producción ni mantenimiento a largo plazo.
- La segmentación de evaluaciones de chat (loss 3,2421 en v2.1 frente a 3,1678 en v2) muestra que versiones más nuevas no siempre tienen menor loss general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NicholasKin/Nik-60M
- Informe de entrenamiento: https://huggingface.co/NicholasKin/Nik-60M/blob/main/REPORT.md
- Código fuente en GitHub: https://github.com/Nicholas023/Nik-60M
- Árbol completo de pesos: https://huggingface.co/NicholasKin/Nik-60M/tree/main
- Licencia del modelo: https://huggingface.co/NicholasKin/Nik-60M/blob/main/studio-v1.1.0-preview.2/MODEL_LICENSE.md
- Tokenizador 24K: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/tokenizer/nik24k.model
- Release R2.1-Context (v1.1.0-preview.5): https://github.com/Nicholas023/Nik-60M/releases/tag/v1.1.0-preview.5
- Pesos R2.1-Context: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/context-v1.1.0-preview.5/nik60m-r21-context.pt
- Paquete Studio completo (preview.4): https://github.com/Nicholas023/Nik-60M/releases/tag/v1.1.0-preview.4
- Pesos R2-Long: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/studio-v1.1.0-preview.4/nik60m-r2-long.pt
- Pesos R2-Short: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/studio-v1.1.0-preview.4/nik60m-r2-short.pt
- Release de razonamiento corto (v1.1.0-preview.3): https://github.com/Nicholas023/Nik-60M/releases/tag/v1.1.0-preview.3
- Pesos R1-Direct: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/reasoning-v1.1.0-preview.3/nik60m-r1-direct.pt
- Pesos R1-Short: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/reasoning-v1.1.0-preview.3/nik60m-r1-short.pt
- Pesos ev31: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/reasoning-v1.1.0-preview.3/nik60m-r1-ev31.pt
- Pesos rec160: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/reasoning-v1.1.0-preview.3/nik60m-r1-rec160.pt
- Pesos dual162: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/reasoning-v1.1.0-preview.3/nik60m-r1-dual162.pt
- Pesos mix167: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/reasoning-v1.1.0-preview.3/nik60m-r1-mix167.pt
- Base 1,2B tokens: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/nik60m-base-1.2b.pt
- Context 4K: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/nik60m-ctx4k.pt
- Chat v1: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/nik60m-chat-sft.pt
- Chat v2: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/nik60m-chat-sft-v2.pt
- Chat v2.1: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/nik60m-chat-sft-v2.1.pt
- Embedding: https://huggingface.co/NicholasKin/Nik-60M/resolve/main/nik60m-embedding.pt

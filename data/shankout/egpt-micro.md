# shankout/egpt-micro

## Resumen

EGPT micro es un transformer decoder-only a nivel de carácter, entrenado desde cero (sin base preentrenada ni ajuste fino) por el desarrollador shankout para generar texto en árabe egipcio (masri, código de idioma `arz`), el dialecto hablado en Egipto, en lugar de árabe estándar moderno (MSA). Con 25,8 millones de parámetros y una ventana de contexto de 256 caracteres, su objetivo no es competir en calidad lingüística general, sino servir como referencia didáctica y técnica de un modelo pequeño entrenado de forma íntegra para un dialecto con pocos recursos.

El entrenamiento se realizó en 33 minutos sobre una única RTX 4090 con un coste estimado de 1,14 dólares, procesando 983 millones de tokens (3,75 épocas sobre 262,2 millones de caracteres de tuits egipcios limpios) y alcanzando una pérdida final de validación de 1,3792 (1,990 bits por carácter). La relevancia actual reside en su valor como línea base reproducible: código fuente abierto, registro de experimentos y resultados negativos publicados, licencia MIT y documentación explícita de sus fallos (coherencia global débil, memorización de fragmentos del corpus y ausencia de capa de seguridad).

El modelo no es un asistente conversacional ni sigue instrucciones: continúa texto a partir de unos caracteres iniciales, produciendo publicaciones cortas de estilo tuit en árabe egipcio con guion árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de carácter (RMSNorm pre-norm, RoPE con θ = 10 000, SwiGLU, QKV fusionado, atención con `scaled_dot_product_attention`, embeddings atados entrada/salida) |
| Parametros totales | 25 895 424 (25,7 M sin contar embeddings) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | No disponible (solo se publican pesos en punto flotante con `model.pt`, 103 MB) |
| Idiomas soportados | Árabe egipcio (`arz`) y árabe (`ar`), únicamente en guion árabe |
| Licencia | MIT |
| Formato de pesos | `model.pt` (checkpoint PyTorch, 103 MB, solo pesos) y `tokenizer.json` (tokenizador de caracteres) |

Otros datos de arquitectura: 8 capas, 8 cabezas de atención, `d_model` 512 y vocabulario de 192 caracteres.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de un transformer decoder-only moderno aplicado a modelado de caracteres, con 8 capas, 8 cabezas de atención y dimensión 512, sobre un vocabulario propio de 192 caracteres. Respecto al paper de 2017 («Attention Is All You Need»), el autor introduce cuatro cambios documentados en el código fuente: RMSNorm en lugar de LayerNorm, RoPE en lugar de codificación posicional sinusoidal, SwiGLU en lugar de la red feed-forward con ReLU y normalización pre-norm en lugar de post-norm. Los embeddings de entrada y salida están atados y la atención se implementa con QKV fusionado y `scaled_dot_product_attention` de PyTorch.

El entrenamiento partió de 11,0 millones de tuits egipcios en bruto, de los que se conservó un 41,3 % tras el filtrado (solo guion árabe, eliminación de URL y menciones, longitud entre 20 y 400 caracteres, al menos un 80 % de caracteres árabes, deduplicación y eliminación de teléfonos y correos), resultando en ~4,5 millones de tuits y 262 248 569 caracteres. Se realizaron 30 000 pasos de 32 768 tokens (983 millones de tokens, 3,75 épocas) en precisión bf16 con AdamW y un schedule coseno con calentamiento (warmup), a 535 000 tokens por segundo en una RTX 4090. La pérdida de validación evolucionó de 7,841 bpc en el paso 0 a 2,197 (paso 6 000), 2,111 (12 000), 2,057 (18 000), 2,014 (24 000) y 1,990 en el paso 30 000; la curva seguía descendiendo, por lo que el autor indica que el modelo está limitado por cómputo y no por datos. No se aplicó RLHF ni DPO. El corpus no se redistribuye por no haberse establecido los derechos de redistribución del texto de los tuits.

## Capacidades

- Generación de texto en árabe egipcio a nivel de carácter: continúa una secuencia inicial de caracteres y produce publicaciones cortas de estilo tuit (saludos, quejas, fútbol, fórmulas religiosas, emojis).
- Aprendizaje implícito de la finalización de publicaciones: emite la etiqueta de fin de texto con una tasa de 0,9967, igual que los tuits reales de referencia.
- Preservación del guion árabe: tasa `fully_arabic` de 0,9933 frente a 0,9833 en tuits reales.
- Uso natural de emojis: tasa de 0,0162 frente a 0,0163 en el corpus real, sin ajuste específico para ello.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento.
- No sigue instrucciones ni responde preguntas: únicamente completa texto.
- No soporta árabe estándar moderno, otros dialectos ni árabe escrito en caracteres latinos (franco-árabe o Arabizi).

## Casos de uso

- Investigación y educación sobre transformers: el repositorio está pensado para leerse tanto como ejecutarse; el código comenta cada desviación respecto al paper original y permite reproducir el entrenamiento completo en una sola GPU de consumo en unos 33 minutos.
- Línea base para dialectos con pocos recursos: sirve como referencia de pérdida (1,990 bpc) y de métricas de muestra (longitud, tasa de emoji, terminación) para comparar futuros modelos de árabe egipcio entrenados con el mismo vocabulario de 192 caracteres.
- Generación de prototipos de texto social en egipcio: con prompts de pocos caracteres («النهارده», «مصر») produce frases cotidianas aprovechables como material de ejemplo, siempre con revisión humana previa.
- Aumento de datos sintéticos para tareas de clasificación o etiquetado de dialecto: sus salidas, filtradas por longitud y por coincidencia de n-gramas con el corpus, pueden ampliar conjuntos de entrenamiento pequeños de texto egipcio informal.
- Estudio de memorización y privacidad en modelos pequeños: la métrica `copied_5grams` (0,0584) permite analizar cómo modelos de 25,8 M de parámetros reproducen fragmentos de un corpus social raspado, útil para investigar riesgos de fuga de datos.
- Banco de pruebas de cuantización y despliegue en CPU: al ser un checkpoint de 103 MB con tokens por carácter, es adecuado para validar pipelines de inferencia en entornos sin GPU (por ejemplo, en Python con PyTorch en CPU) antes de escalar a modelos mayores.
- Análisis de trampas de coherencia: su ventana de 256 caracteres y el fallo documentado de coherencia global lo convierten en un caso de estudio didáctico sobre los límites de los modelos a nivel de carácter para mantener el discurso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica una evaluación de muestras frente a tuits reales (300 muestras con temperatura 0,8 y top-k 40 comparadas con 600 000 tuits reales):

| Métrica | Modelo | Tuits reales | Nota |
|---|---|---|---|
| `terminated` | 0,9967 | 0,9967 | Emite fin de texto; ha aprendido dónde termina una publicación |
| `fully_arabic` | 0,9933 | 0,9833 | — |
| `emoji_rate` | 0,0162 | 0,0163 | Coincide sin ajuste específico |
| `len_mean` | 73,7 | 62,7 | Ligeramente largo |
| `looping` | 0,0200 | 0,0033 | 6 veces la tasa del corpus |
| `distinct_1` | 0,4647 | 0,6165 | Vocabulario más estrecho que el de entrenamiento |
| `copied_5grams` | 0,0584 | 0,0000 | Mezcla de memorización (ver limitaciones) |
| `invisible_chars` | 0 | — | — |

Pérdida de validación final: 1,3792 (1,990 bits por carácter). El propio autor advierte de que el valor bpc no es comparable con resultados publicados de modelos a nivel de carácter, al emplear otro idioma, otro corpus y un vocabulario propio de 192 caracteres.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en práctica; los pesos ocupan 103 MB y, con el estado de optimizador no publicado, la huella en memoria es mínima incluso para 256 tokens de contexto.
- GPU recomendadas: cualquiera con suficiente memoria para el checkpoint; el autor entrenó en una RTX 4090, pero la inferencia es viable en GPU de gama media e incluso en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual (por ejemplo RTX 3060, RTX 4060 o superiores) y también en CPU.
- Opciones de despliegue: PyTorch con el código del repositorio `egpt` (`EGPT`, `GPTConfig`, `CharTokenizer`); no se publican artefactos GGUF ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles para inferencia; durante el entrenamiento el throughput medido fue de 535 000 tokens por segundo en una RTX 4090.

## Comparativa con modelos similares

No se han facilitado datos de modelos comparables de 25 M de parámetros a nivel de carácter en árabe egipcio. Como referencia cualitativa de la categoría, la tabla siguiente recoge solo lo que se conoce de este modelo:

| Criterio | EGPT micro | Alternativas comparables |
|---|---|---|
| Parámetros | 25,8 M (25,7 M sin embeddings) | No disponible |
| Contexto | 256 caracteres | No disponible |
| Tokenizador | Carácter, 192 entradas | No disponible |
| Idiomas | Árabe egipcio y árabe, guion árabe | No disponible |
| Licencia | MIT | No disponible |
| Formato de pesos | PyTorch (`model.pt`) | No disponible |
| Rendimiento | 1,990 bpc en su propio corpus y vocabulario | No disponible |

## Limitaciones y advertencias

- Coherencia global fallida: mantiene relaciones entre cinco y ocho palabras y después divaga; produce sinsentidos fluidos, especialmente en temas abstractos (el autor cita como ejemplo «الديمقراطيه اقوي دوله عربيه في مصر»).
- Peor rendimiento en temas políticos, cívicos y argumentativos, precisamente los árabes menos representados en un corpus de tuits informales y fuera del alcance de 25,8 M de parámetros con 256 caracteres de contexto.
- Memorización de datos de entrenamiento: tasa `copied_5grams` de 0,0584 frente a 0,0000 en tuits reales reservados; el autor señala que es un límite inferior porque la evaluación muestrea 600 000 de 4,5 millones de tuits. Se eliminaron teléfonos y correos del corpus, pero otro texto puede aparecer literalmente.
- Salidas ofensivas: el corpus no está filtrado y el modelo reproduce blasfemias e insultos incluso ante prompts inocuos; no existe capa de seguridad y no debe desplegarse de cara al usuario sin filtrado.
- No es un modelo de chat: no sigue instrucciones ni responde preguntas, solo continúa texto.
- Solo árabe egipcio en guion árabe: sin franco-árabe (Arabizi), sin árabe estándar moderno y sin otros dialectos.
- Tasa de repetición en bucle 6 veces superior a la del corpus real (0,0200 frente a 0,0033) y diversidad léxica menor (`distinct_1` 0,4647 frente a 0,6165).
- Sin evaluación humana: no existe un conjunto de referencia de hablantes nativos y ninguna afirmación sobre calidad ha sido verificada por un hablante del dialecto.
- Restricciones de uso: la licencia MIT permite uso comercial del código y los pesos, pero el corpus de tuits no se redistribuye por derechos no aclarados; el autor lo destina a investigación, educación y uso como referencia, no a generación de texto en producción ni a decisiones que afecten a personas.
- Riesgo de alucinación: alto en contenido factual, ya que el modelo genera texto estadísticamente plausible sin ningún anclaje de conocimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shankout/egpt-micro
- Repositorio de código, bitácora de experimentos y resultados negativos: https://github.com/iahmedgamal/egpt
- Paper de referencia de la arquitectura (citado implícitamente): «Attention Is All You Need» (no se incluye enlace en la información disponible)

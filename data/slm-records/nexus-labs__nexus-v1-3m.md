# SLM-Records/Nexus-Labs__Nexus-v1-3M

## Resumen

Nexus-v1-3M es un modelo de lenguaje base de 2.994.304 parámetros (3 millones) desarrollado por Nexus Labs y publicado por SLM-Records, orientado a experimentación con modelos de lenguaje pequeños (SLM). Emplea la arquitectura Qwen2 (`Qwen2ForCausalLM`) con embeddings de entrada y salida atados, y fue entrenado desde cero (inicialización aleatoria, semilla 42) sobre 1.120 millones de tokens en inglés en aproximadamente 40 minutos sobre una única GPU de portátil (RTX 5090 Laptop).

El modelo no está ajustado por instrucciones: es un checkpoint base que completa texto. Su diseño está deliberadamente alineado con las cuatro categorías de evaluación del Open SLM Leaderboard (ARC, HellaSwag, PIQA y ArithMark), con una mezcla de datos repartida al 25 % por categoría. La versión actual sustituye a un checkpoint anterior de 3.018.880 parámetros (revisión `v1-3.02M`), del que solo difiere en el ancho del MLP (512 -> 504) para quedar por debajo de los 3 millones de parámetros.

Es relevante como referencia reproducibility y de bajo coste: demuestra qué rendimiento cabe en 3 millones de parámetros entrenados en menos de una hora en hardware de consumo, con resultados que apenas superan (y en algún caso no alcanzan) el azar en los benchmarks de razonamiento comunes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (`Qwen2ForCausalLM`), embeddings de entrada/salida atados |
| Parametros totales | 2.994.304 (1.048.576 corresponden a la tabla de embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrenamiento); contexto nativo no ampliado documentado |
| Tipos de cuantizacion | No disponible (el autor reporta evaluación en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

Otros detalles arquitectónicos: anchura 128, 8 capas, 4 cabezas de atención de 32 dimensiones, 2 cabezas key-value (grouped-query attention), RoPE con base 1.000.000, MLP SwiGLU de 504 y vocabulario de 8.192 tokens.

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only basada en Qwen2, con grouped-query attention (4 cabezas de consulta y 2 de clave-valor), RoPE con base 1.000.000, activación SwiGLU y embeddings atados entre entrada y salida. El tokenizer es un BPE byte-level de 8.192 tokens entrenado específicamente para el modelo sobre 160 MB de su mezcla de entrenamiento, con normalización NFC y la misma separación previa al tokenizado que el tokenizer de Qwen2.5 (cada dígito es un token independiente); produce aproximadamente 1,19x más tokens que Qwen2.5 sobre el mismo texto. El vocabulario reducido mantiene unos dos tercios de los parámetros en las capas del transformer.

Entrenamiento: una única pasada (una época) sobre 1.120 millones de tokens (1,41 millones de documentos en inglés), 34.272 pasos de 64 secuencias x 512 tokens, optimizador AdamW (beta 0.9/0.95, weight decay 0.1, eps 1e-8), clipping de gradiente 1.0, learning rate pico 1.5e-3 con 500 pasos de warmup y decaimiento coseno hasta 1.5e-4, precisión float32 con autocast en bfloat16, sobre 1x NVIDIA RTX 5090 Laptop GPU. Pérdida de validación final: 2.828 (1.000 secuencias retenidas de la misma mezcla). No hay RLHF, DPO ni ajuste por instrucciones. Mezcla de datos: FineWeb-Edu 28,4 %, Cosmopedia v2 28,2 %, NVIDIA Nemotron-Pretraining-Specialized 18,5 %, FineMath-4+ 11,4 %, NuminaMath-CoT 8,1 %, DCLM-baseline y Ultra-FineWeb 5,4 %. La selección de documentos se hizo con dos clasificadores fastText de relevancia entrenados con los splits de entrenamiento de ARC-Easy/Challenge, HellaSwag y PIQA (para ArithMark se usaron problemas de GSM8K y Orca-Math de NuminaMath-CoT como sustituto), y se eliminaron documentos con secuencias de 10 palabras compartidas con los conjuntos de validación o test.

## Capacidades

- Generación de texto en inglés: completado autoregresivo de documentos y preguntas/respuestas de estilo escolar.
- Capacidad básica de aritmética de primaria y problemas verbales (entrenado con problemas con soluciones razonadas).
- Capacidad básica de sentido común y física cotidiana (dominios ARC, HellaSwag y PIQA).
- Modelo base sin ajuste por instrucciones: no responde a formatos de chat ni sigue instrucciones de forma fiable.
- Sin soporte documentado de tool calling o function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Monolingüe: solo inglés.
- Tamaño de vocabulario reducido (8.192 tokens), lo que aumenta el número de tokens por texto respecto a tokenizers de modelos mayores.

## Casos de uso

- Experimentación y didáctica del entrenamiento desde cero: el modelo y su receta (datos, hiperparámetros, hardware) sirven como referencia reproducible para practicar preentrenamiento de transformers pequeños en una sola GPU de portátil.
- Investigación sobre scaling y tokenizers: permite estudiar el efecto de un vocabulario de 8.192 tokens y de embeddings atados en un presupuesto de 3 millones de parámetros.
- Banco de pruebas para pipelines de inferencia: por su tamaño (unos 12 MB en float32) es útil para validar integraciones con `transformers`, text-generation-inference o endpoints compatibles antes de desplegar modelos mayores.
- Generación de texto sintético de baja calidad para pruebas de carga: sirve para generar volúmenes masivos de texto en pruebas de estrés de sistemas downstream, aceptando su baja fidelidad.
- Evaluación de metodologías de benchmark en modelos diminutos: útil como caso extremo para comprobar que los harnesses de evaluación (lm-eval 0.4.13) funcionan y para estudiar el comportamiento de métricas como log-likelihood normalizada en modelos que apenas superan el azar.
- Prototipado educativo de completado de texto: puede usarse en demos académicas para ilustrar cómo un modelo pequeño produce texto fluido pero a menudo incorrecto, y para discutir riesgos de confiar en modelos mínimos.

## Benchmarks y rendimiento

Evaluación zero-shot con lm-eval harness 0.4.13, en float32 y batch size 16 (números crudos en `eval_results.json`):

| Benchmark | Puntuación | Métrica |
|---|---|---|
| ARC-Easy | 37,08 | acc_norm |
| ARC-Challenge | 21,84 | acc_norm |
| HellaSwag | 27,04 | acc_norm |
| PIQA | 58,38 | acc_norm |
| ArithMark-3 | 36,00 | precisión con log-likelihood normalizada por longitud |
| ArithMark-2 | 29,20 | precisión con log-likelihood cruda |

Sin ArithMark-4 oficial, el Open SLM Leaderboard Intelligence Index resultante es 8,47. Estimación propia del autor (no oficial) para ArithMark-4: ~26 (rango probable 21-31), obtenida a partir de un conjunto propio de 1.210 preguntas de matemáticas de primaria de cuatro opciones, con un error típico de ±4,7 puntos; con ella, el Intelligence Index estimado es ~7,0 (rango probable 5,8-8,3). No se han publicado resultados de benchmarks adicionales (p. ej. MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 MB en float32 (2.994.304 parámetros x 4 bytes) más el coste de activaciones y caché KV para 512 tokens; en bfloat16 rondaría los 6 MB. Cabe en cualquier GPU, integrada o dedicada.
- GPU recomendadas: innecesarias; cualquier GPU consumer (RTX 4090, RTX 5090, e incluso GPUs integradas) o CPU es suficiente. El entrenamiento se realizó con una RTX 5090 Laptop GPU.
- Cabe holgadamente en GPU consumer, incluso en modelos de portátil muy modestos, y también en CPU.
- Opciones de despliegue: `transformers` (ejemplo oficial), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documentan recetas para llama.cpp, Ollama o vLLM, aunque con 3 millones de parámetros la conversión a GGUF es trivial.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nexus-v1-3M | 2.994.304 | 512 | Apache-2.0 | Base Qwen2, entrenado desde cero en 1,12B tokens, solo inglés |
| Qwen2.5 (referencia de tokenizer) | No comparable en versión de 3M | 32.768 (modelos estándar) | Apache-2.0 (mayoría de versiones) | El autor compara solo el tokenizer: Nexus produce ~1,19x más tokens sobre el mismo texto |
| Modelos SLM del Open SLM Leaderboard | No disponibles en la información | No disponible | No disponible | Son la referencia de puntuación del autor (Intelligence Index 8,47 sin ArithMark-4) |

No disponible información detallada de modelos comparables de 3 millones de parámetros en la documentación proporcionada.

## Limitaciones y advertencias

- Un modelo base de 3 millones de parámetros genera texto aparentemente fluido pero con frecuencia incorrecto; no debe usarse en aplicaciones donde la veracidad sea crítica.
- No está ajustado por instrucciones: no sigue instrucciones ni formatos de chat de forma fiable.
- Solo inglés; no ofrece capacidades multilingües.
- Contexto de entrenamiento limitado a 512 tokens; no hay evidencia de buen funcionamiento más allá de esa ventana.
- ARC-Challenge (21,84) está por debajo del azar y HellaSwag (27,04) apenas por encima, lo que refleja razonamiento débil.
- Riesgo alto de alucinación inherente al tamaño y al entrenamiento en un único epoch.
- Sesgos conocidos no documentados; al ser entrenado con datos de inglés de fuentes web y sintéticas, puede heredar sesgos de esas fuentes.
- Licencia de pesos Apache-2.0; los datos de entrenamiento tienen licencias variadas (ODC-By para FineWeb-Edu, FineMath y Cosmopedia v2; Apache-2.0 para NuminaMath-CoT y Ultra-FineWeb; CC-BY-4.0 para DCLM-baseline y la mayoría de subsets de Nemotron; CC-BY-SA-4.0 y GFDL para Nemotron Wiki-Rewrite; condiciones de DeepSeek o Phi-4 para algunos subsets sintéticos de Nemotron). Conviene revisar estas condiciones si se redistribuye el modelo o si el uso comercial es relevante.
- La evaluación incluye una estimación propia del autor para ArithMark-4, no oficial, con error típico de ±4,7 puntos; debe tratarse como orientativa.
- Repositorio con 0 descargas y 0 likes en el momento de consulta; no hay comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/Nexus-Labs__Nexus-v1-3M
- Repositorios, papers, blogs o demos adicionales: no disponibles en la información proporcionada.

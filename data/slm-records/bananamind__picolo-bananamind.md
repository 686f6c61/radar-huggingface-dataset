# SLM-Records/BananaMind__Picolo-BananaMind

## Resumen

Picolo-BananaMind es un transformer causal de atención autoconsciente ("causal self-attention transformer") desarrollado por SLM-Records bajo el paraguas del proyecto BananaMind. Su peculiaridad es extrema: cuenta con exactamente 100 parámetros entrenables únicos (no 100 M, no 100 K), una sola capa, una sola cabeza de atención y una anchura oculta de 2. El modelo se distribuye en formato `safetensors` (100 valores float32, 400 bytes de payload) y se carga mediante `trust_remote_code` de Transformers.

El problema que aborda no es de utilidad práctica sino de investigación y docencia: sirve como caso límite reproducible para estudiar qué aprende (o no) un transformer con un presupuesto de parámetros ínfimo. Fue entrenado sobre 10 millones de tokens objetivo de pérdida del subconjunto `sample-10BT` de `HuggingFaceFW/fineweb-edu`, con secuencias de 256 tokens y un total de 611 actualizaciones del optimizador.

Es relevante ahora porque documenta de forma transparente un experimento de "tiny-model" con métricas de benchmarks publicadas (PIQA, ARC, HellaSwag, ArithMark), código de entrenamiento y JSON de evaluación, lo que permite ilustrar conceptos como líneas base aleatorias, efectos de longitud de respuesta y extropolación posicional. Inspirado en el espíritu de MicroSupra-1k, su arquitectura, tokenizador y texto son originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de una capa con atención escalada producto punto, 1 cabeza, anchura oculta 2, feed-forward SiLU de anchura 9, conexiones residuales, posiciones sinusoidales fijas |
| Parametros totales | 100 parámetros entrenables únicos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento con 256 tokens; ventana evaluada hasta 8192 tokens de 4 bits (extrapolación, no capacidad entrenada) |
| Tipos de cuantizacion | No disponible (pesos en float32; el modelo es demasiado pequeño para cuantización práctica) |
| Idiomas soportados | Inglés (el tokenizador opera a nivel de byte UTF-8 y puede representar cualquier byte, pero no hay entrenamiento multilingüe declarado) |
| Licencia | MIT |
| Formato de pesos | safetensors (100 valores float32, 400 bytes de payload) |

Desglose de parámetros según la model card: embedding de tokens (atado a la cabeza de salida) 20 × 2 = 40; RMSNorm 2; proyecciones query/key/value 2 × 6 = 12; sesgos query/key/value 6; proyección de salida de atención 2 × 2 = 4; proyección up del feed-forward 2 × 9 = 18; proyección down del feed-forward 9 × 2 = 18. Total: 100.

## Arquitectura y entrenamiento

El modelo es un transformer causal de una sola capa con una sola cabeza de atención, anchura oculta de 2, feed-forward con activación SiLU de anchura 9, conexiones residuales y codificación posicional sinusoidal fija. La cabeza de salida comparte la matriz de embedding y no se cuenta dos veces. Todos los parámetros son entrenables; no hay embeddings preentrenados ni profesor congelado.

El tokenizador divide cada byte UTF-8 en dos tokens de 4 bits (dos tokens de modelo por byte) más EOS en cada frontera de documento: dieciséis valores de 4 bits más PAD/EOS/BOS/UNK dan un vocabulario de 20. El texto ordinario ida y vuelta sin pérdida, pero los recuentos de tokens no son comparables a los de modelos BPE convencionales.

El entrenamiento transmitió en streaming la configuración `sample-10BT` de `HuggingFaceFW/fineweb-edu` en orden del dataset, deteniéndose en exactamente 10.000.000 de tokens objetivo de pérdida. Secuencias de 256 tokens, batch de 64 secuencias (el último lote más corto), 611 actualizaciones del optimizador, semilla 42, AdamW con LR inicial 0.003 decayendo linealmente hasta 0.0003, weight decay 0.01 y clipping de gradiente 1.0. Los prefijos BOS son tokens de condicionamiento adicionales, no forman parte del cómputo. No se auditó solapamiento con ejemplos de benchmarks.

Como innovaciones técnicas destacables solo cabe señalar su minimalismo extremo y la ausencia de caché KV: la generación recalcula el prefijo completo. Las posiciones sinusoidales fijas permiten ventanas extendidas en inferencia, pero el contexto de entrenamiento fue de 256 tokens, por lo que alargar la ventana es extrapolación y no capacidad aprendida.

## Capacidades

- Generación de texto a nivel de byte en inglés, con resultados mayoritariamente repetitivos y sin coherencia semántica útil.
- No dispone de razonamiento, matemáticas, código ni visión funcionales; las puntuaciones de benchmarks se sitúan en torno a líneas base aleatorias.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingüe solo a nivel de representación de bytes; no hay capacidad multilingüe entrenada.
- No incluye modo de pensamiento (thinking), entrada de audio ni visión.
- Recupera texto UTF-8 sin pérdida mediante el tokenizador de 4 bits, aunque la generación aleatoria puede producir secuencias de bytes inválidas que se sustituyen al decodificar.
- Las propias métricas del autor advierten de que el puntuado por verosimilitud de opción múltiple no equivale a generar respuestas correctas.

## Casos de uso

- Docencia de transformers: usar el archivo `train.py` y el JSON de resultados para explicar de forma reproducible qué ocurre con 100 parámetros, desde la inicialización hasta el sobreajuste o la línea base aleatoria.
- Estudio de líneas base en evaluación de LLM: comparar las métricas de Picolo con las de modelos grandes para ilustrar efectos de longitud de respuesta y convenciones de normalización en harness como `lm_eval`.
- Pruebas unitarias de pipelines de inferencia: verificar la carga con `trust_remote_code`, el tamaño de pesos (400 bytes) y el comportamiento de decodificación byte a byte en entornos con recursos mínimos.
- Investigación sobre tokenizadores sub-byte: analizar el impacto de un vocabulario de 20 tokens de 4 bits frente a BPE en modelos pequeños.
- Experimentos de extrapolación posicional: medir hasta qué punto las posiciones sinusoidales fijas sostienen secuencias por encima de los 256 tokens de entrenamiento (con la cautela de que es extrapolación).
- Educación sobre seguridad de código remoto: la card señala que el código personalizado es lo bastante pequeño para leerlo antes de confiar en él, útil como ejemplo de auditoría de `trust_remote_code`.
- Demostraciones de humor técnico o arte generativo: salidas repetitivas como `ffffffff` sirven como ejemplo controlado de fallo de generación sin coste de recursos.

## Benchmarks y rendimiento

Evaluación cero-shot con `lm_eval` local, float32, sobre conjuntos completos. Las puntuaciones son porcentajes.

| Benchmark | Preguntas | Precisión bruta | Precisión normalizada |
|---|---:|---:|---:|
| PIQA | 1.838 | 53,10 | 50,71 |
| ARC Challenge | 1.172 | 20,99 | 27,82 |
| ARC Easy | 2.376 | 25,42 | 25,63 |
| HellaSwag | 10.042 | 25,42 | 23,70 |
| ArithMark 3.0 | 1.000 | 27,30 | 28,40 |

Errores estándar de `lm_eval` en puntos porcentuales: PIQA 1,16; ARC Challenge 1,19; ARC Easy 0,89; HellaSwag 0,43. En normalizado: 1,17; 1,31; 0,90; 0,42 respectivamente. El autor subraya que estos resultados reflejan líneas base aleatorias y efectos de longitud de respuesta, no aprendizaje real. ArithMark se ejecutó con el script `bencharithmark-3.py` sin modificar, ventana máxima 1024 y batch 32; en la ejecución local con `lm_eval` se usó longitud máxima de 8192 tokens de 4 bits y batch 8, tras fallar un primer intento con 1024 por exceso de continuación. Los JSON completos están en los enlaces.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula. El payload de pesos son 400 bytes en float32; el consumo lo determina el intérprete de Python y PyTorch, no el modelo.
- GPU recomendadas: ninguna. El propio autor indica que la GPU es "cómicamente innecesaria" y que CPU funciona.
- Cabe en cualquier GPU de consumo mediocre por tamaño; la card no aporta cifras de VRAM porque no son significativas.
- Opciones de despliegue: carga directa con `transformers` usando `AutoModelForCausalLM` y `AutoTokenizer` con `trust_remote_code=True`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el modelo usa `custom_code`, lo que limita estos backends.
- Latencia y throughput: no disponibles como cifras. Se sabe que no hay caché KV y que cada token generado recalcula el prefijo completo, lo que penaliza secuencias largas de forma cuadrática.
- Entorno de reproducción declarado: Python 3.14, torch 2.11.0+cu130, Transformers 5.7.0, RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Picolo-BananaMind | 100 | 256 (entrenamiento) | En torno a línea base aleatoria | MIT | Hugging Face, `trust_remote_code` |
| MicroSupra-1k (inspiración, SupraLabs) | Aproximadamente 10 veces el presupuesto de Picolo según la card | No disponible | No disponible | No disponible | Hugging Face |
| Modelos grandes de referencia (p. ej. familia de miles de millones) | Millones o miles de millones | Miles de tokens | Muy superiores en todos los benchmarks citados | Variable | Amplia |

No se dispone en la información proporcionada de puntuaciones de MicroSupra-1k ni de otros modelos comparables en el mismo rango de 100 parámetros; por tanto, la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- La salida codiciosa suele ser texto repetitivo sin sentido (ejemplo de la card: `ffffffff`); el muestreo puede contener bytes UTF-8 inválidos que se sustituyen al decodificar.
- Las métricas de benchmarks están en el rango de azar; no debe interpretarse ninguna puntuación como capacidad de razonamiento ni de matemáticas.
- Sesgos conocidos: el entrenamiento usa únicamente `fineweb-edu` en inglés y 10 millones de tokens, por lo que refleja los sesgos de ese corpus sin mitigación documentada.
- Riesgo de alucinación: irrelevante en el sentido usual, ya que el modelo no produce respuestas factuales fiables.
- Limitación de contexto: el entrenamiento fue con 256 tokens; ampliar hasta 1024, 8192 o más es extrapolación de las posiciones sinusoidales fijas. Las herramientas de evaluación pueden truncar por la izquierda.
- El tokenizador de 4 bits por byte hace que los recuentos de tokens no sean comparables con BPE: dos tokens por byte, vocabulario de 20.
- Restricción de licencia: MIT, sin restricciones declaradas para uso comercial; cualquier uso en producción sería técnicamente posible pero funcionalmente inútil.
- Seguridad: requiere `trust_remote_code`, lo que ejecuta código del autor; la card indica que el código es pequeño y revisable, pero conviene auditarlo antes de cargarlo en entornos compartidos.
- No se realizó auditoría de solapamiento entre los datos de entrenamiento y los benchmarks.
- No hay caché KV, por lo que la generación es costosa en tiempo para secuencias largas pese al tamaño del modelo.
- No se documentan soportes de servidores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI) ni tipos de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/BananaMind__Picolo-BananaMind
- Modelo de inspiración, MicroSupra-1k: https://huggingface.co/SupraLabs/MicroSupra-1k
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Script de ArithMark 3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0/raw/main/bencharithmark-3.py
- Metadatos de entrenamiento: `training_results.json` (junto al repositorio del modelo)
- Código de entrenamiento: `train.py` (junto al repositorio del modelo)
- Resultados de `lm_eval`: `evaluation/lm_eval_results.json` (junto al repositorio del modelo)
- Resultados de ArithMark con predicciones: `evaluation/arithmark3_results.json` (junto al repositorio del modelo)

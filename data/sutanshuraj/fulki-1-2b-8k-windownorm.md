# SutanshuRaj/Fulki-1.2B-8K-WindowNorm

## Resumen

Fulki-1.2B-8K-WindowNorm es un checkpoint de investigación de 1.185.361.376 parámetros desarrollado por SutanshuRaj (Sutanshu Saksena Raj) como parte de un estudio pre-registrado sobre normalización en modelos de lenguaje. Se trata de un transformer decoder-only de 24 capas y anchura 2.048 con atención de consultas agrupadas (16 cabezas de consulta, 4 grupos clave-valor), entrenado desde cero sobre FineWeb-Edu con 24.000 millones de tokens y una ventana de contexto de 8K. Su rasgo distintivo es una arquitectura híbrida 3:1-NoPE en la que se sustituye RMSNorm por una pre-normalización con ventana (promedio ponderado de los últimos 26 tokens) y se añade QK-norm dentro de la atención.

El modelo es relevante no por su rendimiento absoluto, sino como evidencia empírica controlada: la variante Window+QK es el mejor resultado de 1.2B del estudio, con una pérdida de validación final de 2,3727 en FineWeb-Edu a 8K y una precisión agregada de 47,11 en cinco tareas. El diseño se evaluó con tres semillas y pasos emparejados, mostrando 0,019 por debajo de RMSNorm, 0,0056 por debajo de QK-norm sola y 0,0075 por debajo de la ventana sola.

Es un checkpoint base, no ajustado para chat ni instrucciones, con tokenizador GPT-2 (vocabulario 50.304) y licencia Apache 2.0. No es un modelo de `transformers`: requiere cargar el código incluido en el repositorio con `torch` y `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, híbrido 3:1-NoPE, 24 capas, anchura 2.048, GQA (16 cabezas de consulta, 4 grupos KV), convolución causal de 4 taps en Q/K/V en capas 0-7 |
| Parametros totales | 1.185.361.376 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8K tokens |
| Tipos de cuantizacion | No disponible (el repositorio solo distribuye safetensors en float32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (pesos y código); los datos de entrenamiento mantienen sus propios términos (FineWeb-Edu) |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`, código del modelo y `load.py`) |

## Arquitectura y entrenamiento

El modelo sigue un diseño decoder-only de 24 capas con anchura 2.048 y atención de consultas agrupadas (16 cabezas de consulta frente a 4 grupos de clave-valor), lo que reduce el coste de memoria de la caché KV. La arquitectura es un híbrido 3:1-NoPE: tres de cada cuatro capas prescinden de codificación posicional explícita. En las capas 0-7 se aplica además una convolución causal de 4 taps sobre consultas, claves y valores. El entrenamiento usa enmascaramiento por documento: la atención no cruza el token de fin de texto (50256), que debe anteponerse a cada documento.

La innovación central es la normalización. En lugar de RMSNorm, la pre-normalización calcula una media ponderada de la escala sobre los últimos 26 tokens, con pesos decrecientes según la distancia u: 1/(1 + u/2). A esto se suma QK-norm dentro de la atención, normalizando consultas y claves. El preentrenamiento se realizó sobre FineWeb-Edu con 24.000 millones de tokens a contexto de 8K, tasa de aprendizaje pico de 1e-3 y 45.777 pasos de 524.288 tokens cada uno. La semilla 1 solo varía la inicialización; el orden de los datos es fijo.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto de hasta 8K tokens.
- Modelo base: no está ajustado para chat, instrucciones ni seguimiento de formato conversacional.
- Razonamiento y conocimiento general limitados por el tamaño (1.2B) y por el corpus de entrenamiento (FineWeb-Edu, orientado a contenido educativo).
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés; el tokenizador GPT-2 cubre otros idiomas de forma incidental, pero no hay entrenamiento declarado fuera del inglés.
- Sin capacidades de visión, audio ni modo de razonamiento explícito.
- Soporte de recuperación a larga distancia evaluado mediante ranking, no mediante benchmarks generativos de contexto largo (según el autor, estos quedan por debajo del umbral a este tamaño).

## Casos de uso

- Investigación sobre normalización en transformers: el checkpoint sirve como referencia reproducible para comparar Window+QK frente a RMSNorm y QK-norm sola en condiciones emparejadas de pasos y datos.
- Experimentos de estabilidad de entrenamiento: la combinación de pre-norm con ventana y QK-norm está diseñada para reducir inestabilidades; útil como punto de partida en estudios de dinámica de entrenamiento a escala 1.2B.
- Evaluación de arquitecturas híbridas NoPE: permite medir el efecto de prescindir de codificación posicional en 3 de cada 4 capas con contexto de 8K.
- Generación de texto de dominio educativo en inglés: con FineWeb-Edu como corpus, puede emplearse para completar o parafrasear texto técnico y material didáctico en tareas de investigación, no en producción.
- Banco de pruebas para cuantización y despliegue: al ser un modelo pequeño con safetensors y código propio, es adecuado para validar pipelines de carga, cuantización y perfilado de latencia antes de escalar a modelos mayores.
- Estudio de recuperación por ranking en contexto largo: el autor puntúa la recuperación mediante ranking, por lo que el modelo puede usarse en experimentos de ranking de pasajes dentro de ventanas de 8K.
- Línea base en ablaciones de tokenizador: al usar GPT-2 (50.304 tokens), facilita comparaciones con modelos que emplean el mismo vocabulario.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pérdida de validación final (FineWeb-Edu, 8K) | 2,3727 |
| Pérdida en texto nuevo y deduplicado | 2,4533 |
| Precisión agregada en cinco tareas | 47,11 |
| Diferencia frente a RMSNorm (diseño, 3 semillas, pasos emparejados) | -0,019 |
| Diferencia frente a QK-norm sola | -0,0056 |
| Diferencia frente a la ventana sola | -0,0075 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cinco tareas agregadas no se detallan por nombre en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 4,7 GB solo para pesos (1.185.361.376 parámetros × 4 bytes), más la caché KV y activaciones; con contexto de 8K y GQA (4 grupos KV) la caché es moderada, pero el total práctico ronda los 6-8 GB.
- En float16/bfloat16: unos 2,4 GB de pesos; en cuantización de 8 bits, aproximadamente 1,2 GB; en 4 bits, alrededor de 0,6 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cabe con holgura en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en float16; en float32 requiere al menos 8 GB de VRAM. Para entrenamiento o fine-tuning conviene A100/H100 por el contexto de 8K y el coste de activaciones.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en float16; en cuantización 4/8 bits cabría en GPUs de 8 GB.
- Opciones de despliegue: el modelo no es compatible con `transformers`, por lo que vLLM, TGI y Ollama no lo soportan de forma nativa sin portar el código. La carga documentada es con `torch` y `safetensors` mediante `load.py` del repositorio; llama.cpp requeriría conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Fulki-1.2B-8K-WindowNorm | 1,19B | 8K | Apache 2.0 | Checkpoint de investigación, híbrido 3:1-NoPE, sin soporte en `transformers` |
| GPT-2 XL | 1,5B | 1.024 | MIT | Modelo base clásico, contexto mucho menor, sin GQA |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | Base y chat, soporte en `transformers`, entrenado con más tokens (3T) |
| Qwen2.5-1.5B | 1,54B | 32K | Apache 2.0 | Base e instruct, multilingüe, soporte amplio de despliegue |

La comparación de rendimiento directo no está disponible: el autor solo reporta métricas internas frente a sus propias variantes de normalización, no frente a modelos externos. En términos de ecosistema, Fulki queda por detrás de TinyLlama y Qwen2.5 en contexto, multilingüismo y compatibilidad con herramientas de despliegue, pero su interés es metodológico (ablación controlada de normalización) más que de rendimiento final.

## Limitaciones y advertencias

- Es un checkpoint de investigación y un modelo base: no está ajustado para chat ni instrucciones, por lo que no debe usarse tal cual en aplicaciones conversacionales.
- Riesgo de alucinación propio de un modelo de 1.2B entrenado con 24.000 millones de tokens; el conocimiento factual será limitado.
- Solo inglés declarado; el rendimiento en otros idiomas no está evaluado.
- El autor advierte de que parte del texto de validación y de relleno aparece también en el flujo de entrenamiento; las pruebas de copia se repitieron con relleno limpio sin cambios en las lecturas registradas a 350M.
- La semilla solo varía la inicialización; el orden de los datos es fijo, lo que limita la generalización de las conclusiones del estudio.
- Los benchmarks generativos de contexto largo quedan por debajo del umbral a este tamaño; la recuperación se puntúa por ranking.
- La licencia Apache 2.0 cubre pesos y código, pero los datos de entrenamiento (FineWeb-Edu) mantienen sus propios términos, que deben respetarse en uso comercial.
- No es un modelo de `transformers`: la integración en pipelines estándar requiere código propio o un port, con el coste de mantenimiento asociado.
- No hay datos publicados de cuantización, latencia ni throughput; cualquier cifra de despliegue debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/SutanshuRaj/Fulki-1.2B-8K-WindowNorm
- Cita del estudio (preprint en preparación): Raj, Sutanshu Saksena, "What It Takes to Believe a Normalization Gain: A Pre-Registered Study of Windowed Pre-Norms", 2026.
- No se han encontrado otros enlaces (paper publicado, blog, repositorio o demo) en la información disponible.

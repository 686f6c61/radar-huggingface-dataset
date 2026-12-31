# shankout/egpt-micro

## Resumen

EGPT micro es un transformer decoder-only de 25,8 millones de parametros entrenado desde cero por el desarrollador shankout para generar texto en arabe egipcio (masri), el dialecto hablado y no el arabe estandar moderno. El modelo opera a nivel de caracter sobre un vocabulario propio de 192 simbolos y una ventana de contexto de solo 256 caracteres, lo que lo convierte mas en una pieza educativa y de referencia que en un asistente conversacional.

Su relevancia radica en la combinacion de coste extremo y transparencia: se entreno en 33 minutos sobre una unica RTX 4090 por 1,14 dolares, consumiendo 983 millones de tokens caracter a caracter de tweets egipcios publicos. El repositorio publica la curva de validacion, una evaluacion cuantitativa frente a tweets reales y un registro de resultados negativos, lo que resulta util para quien estudia modelos pequenos en dialectos con pocos recursos.

No es un modelo de chat ni sigue instrucciones: continua texto a partir de unos pocos caracteres, generando publicaciones cortas de estilo tuit. Su licencia MIT y sus pesos en PyTorch lo hacen reutilizable, aunque la propia model card advierte de memorizacion literal de fragmentos del corpus y de la ausencia de cualquier capa de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de caracter (RMSNorm con pre-norm, RoPE con theta 10.000, SwiGLU, atencion QKV fusionada con scaled_dot_product_attention, embeddings atados) |
| Parametros totales | 25.797.120 (25,7 M sin contar embeddings) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | No se documentan cuantizaciones GGUF/AWQ/GPTQ; los pesos se publican en bf16/fp32 en formato PyTorch (no disponible el detalle exacto) |
| Idiomas soportados | Arabe egipcio (arz) en escritura arabe; arabe estandar (ar) como etiqueta secundaria sin capacitacion especifica |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, 103 MB, solo pesos; `training_state.pt`, 296 MB, pesos mas estado del optimizador) |

Otros datos de la arquitectura: 8 capas, 8 cabezas de atencion y dimension de modelo de 512. El repositorio ocupa 0,4 GB e incluye ademas `tokenizer.json` (2 KB) y `config.json` (136 B).

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only clasico con cuatro desviaciones explicitas respecto al articulo original de 2017: RMSNorm en lugar de LayerNorm, RoPE en lugar de codificacion sinusoidal, SwiGLU en lugar de la red feed-forward con ReLU y normalizacion previa en lugar de posterior. El tokenizador es de caracteres, con 192 simbolos definidos por el autor, y la proyeccion de salida comparte pesos con la de entrada. No se empleo base preentrenada ni ajuste fino: el modelo se entreno integramente desde inicializacion aleatoria.

El corpus consiste en 262.248.569 caracteres de tweets egipcios depurados, con eliminacion previa de numeros de telefono y direcciones de correo. El entrenamiento recorrio 983 millones de tokens, equivalentes a 3,75 epocas, en 30.000 pasos de 32.768 tokens cada uno, con precision bf16, optimizador AdamW y calendario coseno con calentamiento. Sobre una RTX 4090 a unos 535.000 tokens por segundo, el proceso completo duro 33 minutos. La perdida final de validacion fue 1,3792, equivalente a 1,990 bits por caracter, partiendo de 7,841 en la inicializacion; la curva seguia descendiendo al terminar, por lo que el autor concluye que el limite es de computo y no de datos. El propio autor advierte de que esa cifra de bits por caracter no es comparable con resultados publicados de otros modelos, dado que se trata de otra lengua, otro corpus y un vocabulario construido ad hoc.

## Capacidades

- Generacion de texto en arabe egipcio escrito en alfabeto arabe, a nivel de caracter, a partir de un prefijo corto.
- Produccion de publicaciones estilo tuit: saludos, quejas, futbol, formulas religiosas y registro coloquial cotidiano.
- Aprendizaje implicito de la longitud de una publicacion: emite token de fin de texto con una tasa de 0,9967, identica a la de tweets reales.
- Uso correcto de emojis en frecuencia (0,0162 frente a 0,0163 en tweets reales) sin haber sido ajustado especificamente para ello.
- No dispone de tool calling ni function calling.
- No soporta modo agente, razonamiento multi-paso ni planificacion.
- No sigue instrucciones ni mantiene conversaciones: solo continua texto.
- No tiene capacidades de vision, audio ni modo de pensamiento; no hay etiquetas think documentadas.
- Multilingue muy limitado: solo arabe egipcio en escritura arabe; sin arabe estandar funcional ni Franco-Arabe (Arabizi).

## Casos de uso

- Investigacion sobre modelos de lenguaje en dialectos con pocos recursos: sirve como linea base reproducible con arquitectura, hiperparametros, curva de perdida y evaluacion completos, ideal para comparar tecnicas de entrenamiento a pequena escala.
- Docencia de arquitecturas transformer: el codigo fuente anota cada desviacion respecto al articulo de 2017 y explica que sustituye y por que, lo que lo convierte en material de lectura y ejecucion en cursos de machine learning.
- Generacion de datos sinteticos de estilo tuit en egipcio: util para aumentar corpus de entrenamiento de clasificadores de sentimiento o de filtros de contenido en ese dialecto, siempre con revision posterior.
- Pruebas de demostracion en CPU: con 25,8 M de parametros y 103 MB de pesos puede ejecutarse en contenedores sin GPU, como demuestra la demo publica del autor, adecuado para talleres y entornos de bajo coste.
- Evaluacion de riesgo de memorizacion: el propio modelo y su metrica de 5-gramas copiados (0,0584 frente a 0,0000 en tweets de reserva) permiten estudiar como modelos pequenos reproducen verbatim fragmentos de datos de entrenamiento.
- Analisis de formacion de vocabulario a nivel de caracter: el vocabulario de 192 simbolos y la metrica de diversidad (distinct_1 de 0,4647 frente a 0,6165 del corpus) sirven para estudiar la diferencia de entropia entre modelo y datos reales.
- Referencia para construir modelos regionales similares para otros dialectos arabes: el repositorio documenta tambien resultados negativos, lo que reduce el coste de iteracion de equipos que afronten un proyecto equivalente.

## Benchmarks y rendimiento

El autor no publica metricas estandar como MMLU o HumanEval; en su lugar ofrece una evaluacion distribucional comparando 300 muestras generadas (temperatura 0,8, top-k 40) con 600.000 tweets reales.

| Metrica | Modelo | Tweets reales |
|---|---|---|
| `terminated` (emite fin de texto) | 0,9967 | 0,9967 |
| `fully_arabic` (texto integro en arabe) | 0,9933 | 0,9833 |
| `emoji_rate` | 0,0162 | 0,0163 |
| `len_mean` (caracteres) | 73,7 | 62,7 |
| `looping` | 0,0200 | 0,0033 |
| `distinct_1` | 0,4647 | 0,6165 |
| `copied_5grams` | 0,0584 | 0,0000 |
| `invisible_chars` | 0 | no disponible |

Evolucion de la perdida durante el entrenamiento:

| Paso | Bits por caracter |
|---|---|
| 0 | 7,841 |
| 6.000 | 2,197 |
| 12.000 | 2,111 |
| 18.000 | 2,057 |
| 24.000 | 2,014 |
| 30.000 | 1,990 |

No se ha realizado evaluacion humana: segun la model card, no existe todavia un conjunto de referencia anotado por hablantes nativos, por lo que ninguna afirmacion sobre calidad ha sido verificada por hablantes del dialecto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (103 MB de pesos mas estado de la clave-valor para 256 caracteres) y del orden de 0,5 GB en fp32; la demo oficial funciona en un contenedor de CPU.
- GPU recomendadas: innecesarias en produccion. Para entrenamiento o reproduccion se uso una unica RTX 4090 a unos 535.000 tokens por segundo.
- Cabe en cualquier GPU de consumo, incluida RTX 3050 o inferiores, y tambien en Raspberry Pi o contenedores CPU sin GPU.
- Opciones de despliegue: PyTorch directo mediante el paquete `egpt` del repositorio del autor; no hay soporte documentado en vLLM, TGI, llama.cpp ni Ollama, ni pesos en GGUF.
- Latencia y throughput estimados: el entrenamiento procesa 535.000 tokens por segundo en una RTX 4090; no se publican cifras de latencia de inferencia, aunque al ser un modelo de 25,8 M de parametros la generacion de 120 caracteres en CPU es practica. La demo del autor opera en CPU y la model card indica que usar GPU en produccion seria gasto innecesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EGPT micro (shankout) | 25,8 M | 256 caracteres | Arabe egipcio (arz) | MIT | Hugging Face, repo GitHub y demo web |
| NanoGPT (Karpathy) | 10,6-124 M | 256-1024 tokens | Ingles (Shakespeare, documento) | MIT | GitHub |
| Pythia-14m | 14 M | 2.048 tokens | Ingles | Apache 2.0 | Hugging Face |
| AraGPT2-small | no disponible | no disponible | Arabe estandar | no disponible | Hugging Face |

No se ha publicado una comparativa de benchmarks frente a los modelos anteriores en la informacion disponible, y las metricas de bits por caracter de EGPT micro no son comparables con las de otros modelos por (segun el autor) diferencias de lengua, corpus y vocabulario.

## Limitaciones y advertencias

- Coherencia global insuficiente: mantiene cinco a ocho palabras y despues divaga; es frecuente el texto fluido pero sin sentido en temas abstractos. Ejemplo citado por el autor: «الديمقراطيه اقوي دوله عربيه في مصر» («la democracia es el pais arabe mas fuerte en Egipto»).
- Rinde peor precisamente en politica, civismo y argumentacion, temas escasos en un corpus de tweets informales y fuera del alcance de 25,8 M de parametros con 256 caracteres de contexto.
- Memorizacion: copia literal de fragmentos del entrenamiento con una tasa de 5-gramas copiados de 0,0584 frente a 0,0000 en tweets de reserva. El autor indica que es una cota inferior, ya que la medicion muestrea 600.000 de 4,5 millones de tweets. El corpus se raspo de publicaciones publicas; se eliminaron telefonos y correos, pero puede aflorar otro texto identico.
- Produccion de contenido ofensivo: entrenado con redes sociales sin filtrar y sin capa de seguridad; reproduce insultos y blasfemias incluso ante prompts inocuos. No debe desplegarse de cara al usuario sin filtrado.
- No es un modelo conversacional: continua texto, no sigue instrucciones ni responde preguntas.
- Cobertura linguistica restringida: solo arabe egipcio en alfabeto arabe; sin Arabizi, sin arabe estandar y sin otros dialectos.
- Repeticiones: tasa de bucle de 0,0200 frente a 0,0033 en el corpus, seis veces superior; vocabulario generado mas estrecho (`distinct_1` de 0,4647 frente a 0,6165) y longitud media algo superior (73,7 frente a 62,7 caracteres).
- Sin evaluacion humana ni conjunto de referencia de hablantes nativos: ninguna afirmacion de calidad esta verificada por un hablante del dialecto.
- La licencia MIT permite uso comercial, pero el autor desaconseja explicitamente su uso en produccion o en cualquier decision que afecte a una persona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shankout/egpt-micro
- Demo en vivo: https://egpt.shankout.dev
- Codigo, registro de experimentos y resultados negativos: https://github.com/iahmedgamal/egpt

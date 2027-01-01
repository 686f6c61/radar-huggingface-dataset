# SLM-Records/Sqersters__MinVoid-1.8

## Resumen

MinVoid-1.8 es un modelo de lenguaje causal de nivel byte (byte-level) entrenado desde cero por SLM-Records, con 2.984.000 parametros y una arquitectura decoder-only de 9 capas que combina Grouped Latent Attention (GLA) y Exclusive Self-Attention (XSA). No utiliza pre-tokenizacion: el texto de entrada se codifica directamente como bytes UTF-8, con un vocabulario de 258 tokens (bytes 0-255 mas BOS y EOS).

El modelo resuelve el problema de entrenar modelos de lenguaje ultrapequenos sin dependencia de un tokenizador subword, lo que simplifica el pipeline y permite modelar cualquier secuencia de bytes, incluidos idiomas y simbolos poco frecuentes. Su relevancia radica en que, con solo 2,98 M de parametros, puede entrenarse e inferirse en una GPU de consumo (se entreno en una AMD RX 7600 XT con ROCm), sirviendo como banco de pruebas para investigacion en arquitecturas de atencion eficientes.

La version 1.8 amplia la longitud de contexto de 512 a 768 bytes y el entrenamiento de 2B a aproximadamente 2,6B tokens de byte, exportando el mejor checkpoint de validacion fija (paso 104.001, perdida de validacion 0,8607) en lugar del paso final. Es un modelo base, no ajustado por instrucciones, orientado a experimentacion y evaluacion comparativa en la Open SLM Leaderboard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GLA (Grouped Latent Attention) y XSA (Exclusive Self-Attention), FFN SwiGLU, RMSNorm paralelo y RoPE (theta 10000) |
| Parametros totales | 2.984.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 768 tokens (bytes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | no disponible (entrenado principalmente con texto en ingles; al ser byte-level puede procesar cualquier UTF-8) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con codigo personalizado, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo tiene `d_model` de 128, 9 capas, 4 cabezas de consulta con `d_head` de 32 y 2 cabezas latentes en GLA con `d_latent` de 64; la cache KV almacena latentes (128 valores por token y capa). Aplica RMSNorm sobre q/k antes de RoPE y XSA, que resta a la salida de atencion su proyeccion sobre el vector de valor propio. El FFN es SwiGLU con dimension oculta 704 (5,5x `d_model`). Usa normalizacion RMSNorm de bloque paralelo (una norma compartida alimenta atencion y FFN), inicializacion estilo muP (std lineal = 0,02 x sqrt(d_model/fan_in), proyecciones de salida residuales divididas por sqrt(2L)) y embeddings de entrada y salida compartidos.

El entrenamiento se realizo con 105.794 pasos de optimizador y aproximadamente 2,600B tokens de byte muestreados, con lote 32 x secuencia 768 en bf16 y schedule coseno. Se expo el mejor checkpoint de validacion en el paso 104.001 (unos 2,556B tokens muestreados, perdida de validacion 0,8607). El optimizador fue FastNorMuon+AdamW: NorMuon (lr 0.02, momentum/beta2 0.95, wd 0.01) sobre todos los pesos 2D ocultos con Newton-Schulz por lotes agrupados por forma, y Adam (lr 6e-4) sobre el embedding compartido y las ganancias de norma. El corpus (5,15 GB reconstruido) mezcla novellas ligeras, TinyStories, wikitext-103, wikipedia-markdown, OASST1, datos de instruccion alpaca/dolly, conversaciones cotidianas, problemas matematicos estilo GSM8K, MathInstruct, OpenMathReasoning-CoT, diccionarios y citas, y datos de ciencia/QA (sciq, openbookqa, qasc, commonsense_qa, camel-ai, squad, boolq, trivia_qa, cosmopedia-100k), excluyendo splits de benchmark.

## Capacidades

- Generacion de texto causal a nivel de byte, sin tokenizador subword.
- Modelado de secuencias UTF-8 arbitrarias, incluidos caracteres no ASCII, mediante el vocabulario de 258 tokens.
- Razonamiento basico y resolucion de problemas aritmeticos de palabras (evaluado con ArithMark-3).
- Conocimiento factual incipiente en dominios de ciencia y sentido comun, dado el corpus de entrenamiento.
- Aprendizaje de estilos conversacionales e instrucciones de forma implicita, por el corpus de chat/instruccion incluido.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni capacidades multimodales (vision, audio).
- Multilinguismo no garantizado: el entrenamiento es principalmente en ingles.

## Casos de uso

- Investigacion en arquitecturas de atencion: sirve como referencia reproducible para comparar GLA y XSA frente a atencion estandar a pequena escala, ya que todo el codigo y los hiperparametros estan documentados.
- Experimentacion en tokenizacion byte-level: permite estudiar el comportamiento de modelos sin tokenizador en tareas de reconstruccion de bytes y modelado de idiomas con alfabetos no latinos.
- Educacion y formacion: su tamano (2,98 M) y su entrenamiento en una GPU de consumo (AMD RX 7600 XT) lo hacen apto para demostrar el ciclo completo de entrenamiento de un SLM desde cero.
- Evaluacion comparativa en la Open SLM Leaderboard: participa en la categoria de modelos ultrapequenos con el protocolo 0-shot, sirviendo de punto de comparacion para nuevas variantes.
- Pruebas de inferencia en CPU o GPU de gama baja: el modelo cabe en cualquier dispositivo y permite validar pipelines de despliegue (generacion de bytes, cache KV con latentes).
- Generacion de texto de dominio acotado en entornos embebidos: por su tamano minimo, puede integrarse en prototipos de autocompletado o continuacion de texto muy limitada, siempre que no se requiera calidad conversacional.
- Analisis de cache KV: la GLA almacena latentes (128 valores por token y capa), lo que permite investigar estrategias de compresion de memoria en atencion.

## Benchmarks y rendimiento

Evaluacion 0-shot con el protocolo de la Open SLM Leaderboard (lm-evaluation-harness para HellaSwag, ARC y PIQA; ArithMark-3 con su protocolo oficial):

| Benchmark | Resultado |
|---|---:|
| HellaSwag (acc_norm) | 28,76 |
| ARC-Easy (acc_norm) | 30,22 |
| ARC-Challenge (acc_norm) | 21,33 |
| ARC combinado | 25,77 |
| PIQA (acc_norm) | 53,05 |
| ArithMark-3 (acc_norm) | 33,80 |
| Int Index | 5,42 |

Las puntuaciones se normalizan con N(score, chance) = 100*(score-chance)/(100-chance), con azar de 25/25/50/25, y el Int Index se calcula como (HellaSwag + ARC + PIQA + 0,65*ArithMark-3)/3,65. No se han publicado comparaciones numericas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en bf16/fp32 para los 2,984 M de parametros; la cache KV es pequena (128 valores por token y capa en GLA), por lo que cualquier GPU con unos pocos cientos de MB libres es suficiente.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una AMD RX 7600 XT con ROCm, lo que indica que cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 4090, RTX 3060, RX 7600 XT, incluso iGPU) y tambien en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (metodo `generate_bytes`); el script incluido `run.py` permite ejecutar prompts. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF disponibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El propio autor referencia la Open SLM Leaderboard (graficos `leaderboard_scatter.png` y `leaderboard_comparison.png`), pero no se incluyen cifras de los modelos rivales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MinVoid-1.8 | 2.984.000 | 768 bytes | Apache-2.0 | Hugging Face (SLM-Records) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base extremadamente pequeno: no es un modelo de chat ajustado por instrucciones; las respuestas conversacionales seran de baja calidad.
- El contexto de 768 bytes es semanticamente mucho mas corto que 768 tokens subword de un modelo con tokenizador convencional (equivalente aproximado a unas pocas frases), por lo que tareas con contexto largo no son viables.
- Riesgo alto de alucinacion y de incoherencia gramatical por la escala del modelo (2,98 M de parametros) y las puntuaciones de benchmark cercanas al azar en varias tareas (p. ej., ARC-Challenge 21,33).
- Idiomas: entrenado principalmente con texto en ingles; aunque el nivel byte permite procesar cualquier UTF-8, el rendimiento en otros idiomas no esta documentado.
- Sesgos: el corpus incluye datos de instruccion, conversacion y QA de terceros; no se documentan analisis de sesgo.
- Licencia Apache-2.0 permisiva para uso comercial, pero el codigo personalizado requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- El repositorio figura con 0 descargas y 0 likes, y el tamano de repo reportado es 0,0 GB; los pesos pueden no estar disponibles o ser de muy pocos bytes, por lo que conviene verificar su integridad antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/Sqersters__MinVoid-1.8
- Paper GLA (Grouped Latent Attention): https://arxiv.org/abs/2505.21487
- Paper XSA (Exclusive Self-Attention): https://arxiv.org/abs/2603.09078
- Repositorio de pesos referenciado en el ejemplo: https://huggingface.co/Sqersters/MinVoid-1.8
- No se disponen de otros enlaces (blog, demo, repositorio de codigo) en la informacion proporcionada.

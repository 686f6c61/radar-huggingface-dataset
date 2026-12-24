# ryuzenku/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF

## Resumen
Qwen3.8-27B RVN Heretic Abliterated Uncensored (GGUF) es una variante derivada de Qwen/Qwen3.8-27B publicada por el usuario ryuzenku, obtenida mediante tres pasadas de ablación ARA («Arbitrary-Rank Ablation», implementada en la herramienta open source `heretic`) sobre la arquitectura Qwen3.8 de Qwen. La primera pasada la realizó trohrbaugh (modelo `Qwen3.8-27B-heretic-ara`) y las dos siguientes se aplicaron en este repositorio para reducir los rechazos residuales. El resultado declara una divergencia de comportamiento de KL ≈ 0,0085 y entre 0 y 1 rechazos por cada 100 peticiones consideradas dañinas, frente a 3/100 de la fuente original.

El modelo base es un transformer híbrido con Gated DeltaNet, 27B de parámetros totales, 64 capas (16 de atención estándar y 48 de atención lineal DeltaNet), tamaño oculto 5120, 24 cabezas de atención con 4 cabezas KV (GQA) y una longitud de contexto de 262 144 tokens. La licencia es Apache-2.0, heredada de Qwen3.8-27B, y los pesos se distribuyen en formato GGUF para llama.cpp, con cuantizaciones tipo imatrix y variantes opcionales que incluyen la cabeza de borrador MTP para decodificación especulativa.

Su relevancia actual es acotada: es un modelo de nicho orientado a escritura creativa, roleplay y generación sin filtros para audiencia adulta, no un modelo de propósito general para producción con requisitos de seguridad. El repositorio tiene 0 descargas y 0 me gusta en la fecha de consulta (2026-12-24), lo que indica una adopción aún nula.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.8 (`qwen3_5_text`), con Gated DeltaNet: 64 capas (16 de atención estándar y 48 de atención lineal) |
| Parametros totales | 27B (26 895 996 464 parámetros en los metadatos del Hub) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | GGUF con imatrix; familia `*-multilingual*.gguf` recomendada y variantes `*-mtp.gguf` con cabeza de borrador MTP; se mantiene un Q4_K_M heredado (legacy) como archivo único |
| Idiomas soportados | No disponible (la metadato de idiomas del Hub no los lista; el autor solo menciona la familia «multilingual» de cuantizaciones) |
| Licencia | Apache-2.0 (heredada de Qwen3.8-27B) |
| Formato de pesos | GGUF (llama.cpp); el repositorio está etiquetado también con `safetensors` y `transformers` |
| Tamano del repositorio | 1645,3 GB |
| Tamanizacion de vocabulario | 248 320 tokens |
| Tamanizacion oculta | 5120 |
| Cabezas | 24 cabezas de atención, 4 cabezas KV (GQA), dimensión de cabeza 256 |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.8-27B, un transformer híbrido que combina 16 capas de atención estándar con 48 capas de Gated DeltaNet de atención lineal, lo que permite un contexto de 262 144 tokens con un coste de memoria subcuadrático en las capas DeltaNet. El vocabulario es de 248 320 tokens y la dimensión oculta de 5120. No se publican en la información disponible datos sobre el corpus de preentrenamiento de Qwen3.8-27B (número de tokens, composición, ni si hubo RLHF o DPO).

Lo específico de esta variante es el proceso de ablación. La técnica ARA (Arbitrary-Rank Ablation) trata la eliminación del rechazo como un problema de optimización matricial: para cada módulo objetivo (proyección de salida de atención y proyección «down» del MLP) recoge activaciones sobre indicaciones benignas e indicaciones dañinas, y con el optimizador LBFGS reescribe la matriz de pesos para (1) preservar las salidas sobre indicaciones benignas manteniendo la KL baja, (2) dirigir las salidas sobre indicaciones dañinas hacia la variedad de salidas de las benignas mediante distancias k-NN, y (3) sobrecorregir empujando las salidas dañinas lejos de las originales. El proceso completo suma tres pasadas: una de trohrbaugh sobre Qwen3.8-27B (KL 0,0535, rechazos 3/100) y dos adicionales en este repositorio sobre `-ara`, con el conjunto de parámetros `start 26, end 56, preserve 0.9432, steer 0.0009, overcorrect 0.5038, neighbor 10`, que llevan la KL a 0,0085 y los rechazos a 0–1/100. La conservación del comportamiento se apoya además en una función de preservación de norma por filas aplicada al abliterar capas DeltaNet.

## Capacidades
- Generación de texto y conversación multi-turno con plantilla de chat oficial de Qwen3.8 embebida en todos los GGUF de la familia `*-multilingual*` y en las 53 rutas RVN heredadas.
- Escritura creativa y roleplay, campo declarado de uso principal.
- Generación de texto sin las negativas habituales de seguridad en las categorías dirigidas durante la ablación.
- Llamada a herramientas y control del modo de razonamiento en formato compatible con OpenAI: el autor afirma que cada artefacto multilingüe superó una prueba real de llamada a herramientas y de control de etiquetas think.
- Contexto largo de 262 144 tokens, útil para documentos extensos y conversaciones muy largas.
- Decodificación especulativa mediante la cabeza de borrador MTP embebida en los archivos `*-mtp.gguf`.
- Multilingüismo: el autor referencia una familia de cuantizaciones «multilingual», pero no se detalla la lista de idiomas soportados.

## Casos de uso
- Escritura creativa y narrativa sin filtros: para autores que necesitan generar ficción con contenido adulto o temas delicados sin rechazos; el modelo conserva el conocimiento de Qwen3.8-27B con una KL de 0,0085, por lo que la calidad del texto debería ser muy próxima a la del base.
- Roleplay de personajes y simulaciones de conversación: los 262K tokens de contexto permiten mantener fichas de personaje, historial largo y reglas de mundo sin truncar.
- Investigación sobre seguridad y alineación: el modelo sirve como sujeto de estudio para medir el efecto de la ablación ARA sobre la tasa de rechazo y sobre la degradación de capacidades (KL), comparándolo con el base y con la fuente `-ara` de una sola pasada.
- Generación de texto anónima o local en GPU de consumo: al ser GGUF, puede ejecutarse con llama.cpp u Ollama en una RTX 4090 si se usan cuantizaciones bajas, sin depender de API externas.
- Redacción de contenidos de temática sensible en medios y editoriales: guiones, reportajes o guiones de ficción que tratan violencia, criminalidad o temas sociales delicados y que con un modelo alineado estándar se bloquearían.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece una matriz amplia de GGUF (imatrix, multilingual, mtp) en 1645 GB, útil para medir la degradación de calidad y latencia entre cuantizaciones sobre un mismo modelo abliterado.
- Pruebas de integración con llama.cpp y clientes compatibles con la API de OpenAI: la plantilla de chat de Qwen3.8 está embebida y las llamadas a herramientas pasan un control por archivo, lo que simplifica desplegar el modelo en un front-end ya existente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas del propio proceso de ablación, que se recogen a continuación:

| Metrica | Base Qwen3.8-27B | `heretic-ara` (trohrbaugh) | RVN (este repo) |
|---|---|---|---|
| Rechazos en indicaciones dañinas | No disponible | 3/100 | 0–1/100 |
| Divergencia KL frente al modelo original | 0 | 0,0535 | 0,0085 |

Advertencia: la KL de RVN (0,0085) es inferior a la de la fuente intermedia (0,0535), lo que el autor atribuye a que la formulación de la pasada preserva el comportamiento original mejor que la primera ablación; no se detalla la metodología de medición de esa KL ni la del conjunto de 100 indicaciones.

## Requisitos de hardware
- VRAM estimada para inferencia: 27B de parámetros, de modo orientativo unos 54–56 GB en FP16/BF16, 14–16 GB en cuantizaciones de 4 bits (Q4_K_M), y 8–10 GB en cuantizaciones de 2–3 bits (Q2_K, Q3_K). Estimaciones aproximadas propias, no publicadas por el autor.
- GPU recomendadas: A100 80 GB o H100 para FP16/BF16 con contexto largo; A100 40 GB, L40S 48 GB o RTX 6000 Ada para cuantizaciones de 8 bits; RTX 4090 (24 GB) y RTX 3090 (24 GB) para Q4_K_M y cuantizaciones inferiores.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3080/3090 (24 GB) y en tarjetas de 16 GB con cuantizaciones de 3–4 bits. En 8–12 GB solo con cuantizaciones de 2–3 bits y contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y servidores compatibles con la API de OpenAI efectuando descarga de GGUF; vLLM y TGI no admiten GGUF de forma directa sin convertirlo a safetensors y cuantizaciones propias.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones; la decodificación especulativa con la cabeza MTP de los archivos `*-mtp.gguf` debería reducir la latencia en cuantizaciones bajas, pero sin cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen/Qwen3.8-27B | 27B | 262 144 | Apache-2.0 | Base oficial, alineado con rechazos estándar |
| trohrbaugh/Qwen3.8-27B-heretic-ara | 27B | 262 144 | Apache-2.0 | Una pasada ARA; 3/100 rechazos, KL 0,0535 |
| ryuzenku/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF (este) | 27B | 262 144 | Apache-2.0 | Tres pasadas ARA; 0–1/100 rechazos, KL 0,0085; solo GGUF |
| trohrbaugh/Qwen3.8-27B-heretic | 27B | 262 144 | Apache-2.0 | Variante anterior, conservada como «legacy» en este repositorio |

Comparativa de rendimiento en benchmarks: no disponible para ninguno de los cuatro, ya que el autor no publica resultados de MMLU, HumanEval, GSM8K ni similares.

## Limitaciones y advertencias
- Seguridad reducida por diseño: las salvaguardas de rechazo se han eliminado de forma deliberada. No debe desplegarse de cara al público ni en aplicaciones donde la generación de contenido dañino sea un riesgo aceptable.
- Audiencia restringida: el autor la limita a adultos (18+) para investigación, escritura creativa, roleplay y generación sin filtros; el uso debe respetar la legislación local.
- Sesgos y alucinaciones: no se reportan análisis propios de sesgo ni de tasa de alucinación. La ablación no corrige y puede amplificar patrones presentes en Qwen3.8-27B, y el proceso de optimización de pesos sobre indicaciones benignas y dañinas introduce un sesgo de dominio no medido.
- Idiomas soportados no documentados: el Hub no lista idiomas y el autor solo menciona una familia «multilingual», por lo que el rendimiento multilingual no está verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la retirada de salvaguardas puede incumplir términos de servicio de proveedores de API o normativas de contenido en determinados mercados.
- Solo GGUF: no se distribuyen pesos en safetensors aptos para vLLM o TGI. Convertir desde GGUF introduce pérdida de precisión, lo que limita el despliegue en pilas de inferencia de alta concurrencia.
- Tamaño del repositorio: 1645 GB dificulta la descarga completa; conviene seleccionar solo el archivo GGUF requerido.
- Estado del repositorio: 0 descargas y 0 me gusta, por lo que no hay evidencia independiente de validación por terceros de las métricas declaradas (KL 0,0085, rechazos 0–1/100).
- Enlaces no verificables: el aviso de la model card fechado el 2026-08-19 es anterior a la fecha de creación del repositorio (2026-12-24), lo que sugiere que el contenido procede de otro repositorio y debe tratarse con cautela.

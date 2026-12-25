# Xylolabs/Relic-Y2K-20B-Chat-GGUF

## Resumen

Relic-Y2K-20B-Chat-GGUF es la distribución en formato GGUF cuantizado del modelo Relic-Y2K-20B-Chat de General Reasoning, un transformador denso de 20B de parámetros con un corte de conocimiento fijado el 31 de diciembre de 1999. Xylolabs publica cuatro archivos GGUF (Q8_0, Q5_K_M, Q4_K_M e IQ4_NL) generados con cuantización por imatrix, pensados para ejecución local con llama.cpp.

El modelo está entrenado desde cero solo con texto anterior al 1 de enero de 2000 y utiliza un mecanismo de atención híbrido: cada quinta capa atiende de forma global, mientras las otras cuatro emplean una ventana deslizante de 1.024 tokens. Esto permite mantener una longitud de contexto de 131.072 tokens con un coste computacional reducido en la mayoría de las capas.

Su interés práctico es doble: por un lado, sirve para realizar predicciones y estimaciones científicas verificables contra lo que realmente ocurrió; por otro, permite estudiar sesgos de un modelo entrenado exclusivamente con información previa al año 2000. Esta versión GGUF requiere llama.cpp b13433 o superior y aplica cuantización K-quant con tipos vecinos en la mayoría de tensores, detalle que explica por qué los archivos son más grandes de lo habitual para sus cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only con atención híbrida (global cada 5 capas, ventana deslizante de 1024 tokens en el resto), GQA y RMSNorm en q/k |
| Parametros totales | 20.356.438.400 (~20B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M e IQ4_NL (imatrix) |
| Idiomas soportados | Inglés (declarado en la model card); se incluyen pruebas de acuerdo con coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo base en bfloat16) |

Otros datos técnicos relevantes del modelo base: 50 capas, 64 cabezas de consulta, 8 cabezas key-value, dimensión de cabeza 128, base RoPE de 1.000.000 en capas globales y 10.000 en capas de ventana deslizante, y vocabulario de 131.072 tokens. El repositorio ocupa 64,6 GB en total y contiene las cuatro cuantizaciones.

## Arquitectura y entrenamiento

Relic-Y2K es un transformer denso decoder-only de 50 capas. La estructura de atención híbrida (una capa global por cada cuatro de ventana deslizante de 1.024 tokens) reduce el coste de la atención en la mayor parte de la red, mientras las capas globales mantienen el alcance de 131.072 tokens. Usa Grouped Query Attention con 64 cabezas de consulta y 8 de key-value, y RMSNorm aplicado a consultas y claves. El entrenamiento se realizó en tres fases: pre-entrenamiento con un billón de tokens de texto filtrado escrito antes de 2000 (libros de dominio público, web temprana, documentos gubernamentales, literatura científica y código fuente, con muestreo más intensivo del material de los 90); mid-training con 28.200 millones de tokens (6.200 millones de trazas agénticas, 7.600 millones reproducidos del pre-entrenamiento y el resto texto de alta calidad no visto, con extensión de contexto hasta 131K); y post-entrenamiento con aprendizaje por refuerzo en 74 entornos, incluyendo matemáticas filtradas por año, código portado a Perl 5.005, C y Pascal, y tareas agénticas sobre un archivo de la web de 1999. Las trazas agénticas provienen de modelos modernos resolviendo problemas anteriores a 2000, filtradas para eliminar anacronismos y conocimiento posterior.

## Capacidades

- Generación de texto conversacional en inglés, con personalidad "ChatY2K" y fecha de referencia fija (31 de diciembre de 1999).
- Modo de razonamiento interno: el modelo piensa antes de responder usando etiquetas think.
- Razonamiento matemático y científico con conocimiento limitado a antes de 2000.
- Generación de código en lenguajes de la época, con entrenamiento específico en Perl 5.005, C y Pascal.
- Capacidades agénticas y de razonamiento multi-paso, entrenadas con trazas agénticas y RL en 74 entornos.
- Soporte parcial de coreano según las pruebas de la model card (dos de las siete preguntas de evaluación son en coreano).
- Contexto largo de 131.072 tokens para documentos extensos.

## Casos de uso

- Predicciones retrospectivas: gracias a su corte de conocimiento en 1999, se puede preguntar al modelo por pronósticos o estimaciones científicas y contrastar las respuestas con lo que realmente ocurrió, sin esperar décadas.
- Evaluación de sesgos temporales: permite analizar cómo un modelo entrenado solo con información previa a 2000 interpreta conceptos y eventos, útil en investigación sobre sesgo de datos históricos.
- Investigación sobre anacronismos: el modelo sirve como referencia para detectar conocimiento posterior a su corte y estudiar cómo los modelos modernos filtran o no ese tipo de información.
- Asistentes de código para lenguajes clásicos: su entrenamiento específico en Perl 5.005, C y Pascal lo hace adecuado para mantenimiento de sistemas heredados y ejercicios de programación con estilo de los años 90.
- Generación de texto con contexto largo: la ventana de 131.072 tokens permite procesar documentos extensos, como informes gubernamentales o corpus de época, en una sola sesión.
- Despliegue local en estaciones de trabajo: con cuantizaciones desde 11,79 GB, se puede ejecutar en tarjetas gráficas de consumo para prototipado y pruebas sin depender de la API.
- Simulación conversacional histórica: su personalidad fija y su conocimiento acotado lo hacen apto para aplicaciones educativas o de entretenimiento ambientadas en 1999.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks standard (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente métricas de fidelidad de cuantización frente al modelo en BF16, evaluadas con llama.cpp sobre una NVIDIA H200 en WikiText-2, chat en formato propio y texto coreano y de código reservados:

| Cuantizacion | Tamano | KL media | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|
| Q8_0 | 21,64 GB | 0,0005 | 98,83 % | 6/7 |
| Q5_K_M | 16,16 GB | 0,0023 | 97,65 % | 6/7 |
| Q4_K_M | 14,98 GB | 0,0069 | 96,33 % | 5/7 |
| IQ4_NL | 11,79 GB | 0,0110 | 94,64 % | 5/7 |

El modelo BF16 obtiene 6/7 en el conjunto de siete preguntas cortas (dos de ellas en coreano). La KL y el top-1 se comparan respecto al BF16 del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: entre unos 12 GB (IQ4_NL) y unos 22 GB (Q8_0) para pesos, más el espacio de contexto KV, que depende de la longitud de contexto configurada (la model card usa `-c 8192` en el ejemplo de inicio rápido).
- GPU recomendadas: la model card reporta mediciones en NVIDIA H200; por tamaño de pesos, una RTX 4090 de 24 GB puede alojar Q8_0 (21,64 GB) o Q5_K_M (16,16 GB) con contexto limitado, y Q4_K_M (14,98 GB) e IQ4_NL (11,79 GB) caben con más margen. GPUs de数据中心 como A100 40 GB u H100 permiten contexto más amplio.
- GPU de consumo: sí cabe en tarjetas de 16-24 GB (RTX 4080, 4090, 3090) en las cuantizaciones Q5_K_M, Q4_K_M e IQ4_NL.
- Opciones de despliegue: llama.cpp (requiere b13433 o superior), llama-server con descarga directa desde Hugging Face (`llama-server -hf Xylolabs/Relic-Y2K-20B-Chat-GGUF:Q4_K_M -c 8192`), integración con endpoints compatibles; el modelo base está disponible también mediante la API de General Reasoning.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Por categoría, el modelo pertenece al grupo de transformers densos de ~20B con contexto largo y licencia permisiva; una comparación cuantitativa no es posible con los datos disponibles.

## Limitaciones y advertencias

- Corte de conocimiento fijado en el 31 de diciembre de 1999: cualquier pregunta sobre eventos, tecnología o descubrimientos posteriores está fuera de su conocimiento y puede generar respuestas anacrónicas o incorrectas.
- Idioma: declarado solo en inglés; las pruebas con coreano muestran capacidad parcial, no cubierta como idioma soportado.
- Riesgo de alucinación en temas científicos y matemáticos, aunque filtrado al periodo pre-2000.
- El aviso de anacronismos del entrenamiento (filtrado de trazas agénticas) no garantiza ausencia total de conocimiento posterior.
- Los archivos GGUF son más grandes de lo que indican sus nombres (Q4_K_M y Q5_K_M usan tipos Q5_0/Q5_1 en la mayoría de tensores), lo que afecta al presupuesto de VRAM.
- Licencia Apache-2.0: uso comercial permitido, con obligación de conservar avisos de licencia y NOTICE.
- Requiere llama.cpp b13433 o superior; versiones anteriores no son compatibles con estos archivos.
- El gran contexto de 131.072 tokens no se prueba en las cuantizaciones con el ejemplo de inicio rápido (que usa 8.192).

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Anuncio de Relic: https://gr.inc/releases/relic
- Demo ChatY2K: https://chaty2k.com
- API de General Reasoning: https://platform.gr.inc
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF/blob/main/BENCHMARKS.md
- Accuracy by size (CSV): https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF/blob/main/NOTICE

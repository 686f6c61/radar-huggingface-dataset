# netprojects/Qwen4-35B-A3B-omp-adapted-GGUF

## Resumen

Qwen4-35B-A3B-omp-adapted-GGUF es una colección de cuantizaciones GGUF publicada por netprojects del modelo Qwen4-35B-A3B con el adaptador omp de Harness Hub ya fusionado. El modelo base, Qwen/Qwen4-35B-A3B, es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros nominales y 3.000 millones activos por token, según la nomenclatura A3B. El adaptador omp lo ajusta para funcionar como el motor detrás del agente de programación oh-my-pi (omp) en los niveles de esfuerzo de razonamiento low, high y xhigh.

La relevancia de esta publicación es práctica: elimina la necesidad de aplicar un adaptador por separado en llama.cpp y distribuye los pesos ya fusionados en cuantizaciones que van de 25,2 GB a 60 GB, con variantes LayerFit optimizadas mediante imatrix para reducir la divergencia KL respecto al modelo en BF16. Está orientada a usuarios de macOS con memoria unificada de 24 a 64 GB y a servidores llama.cpp, y conserva la entrada de imágenes mediante el proyector mmproj.

Los datos de exactitud y ahorro de tokens que reporta Harness Hub corresponden al modelo sin cuantizar; netprojects publica además mediciones propias de KL y de matemáticas (GSM8K) por archivo, pero no resultados de benchmarks del adaptador para estas cuantizaciones concretas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), según la nomenclatura A3B; confirmado por etiquetas del repositorio |
| Parámetros totales | 35.000 millones nominalmente (56.376.690.560 según metadatos del Hub, incluyendo el adaptador fusionado) |
| Parámetros activos | 3.000 millones (según nomenclatura A3B; no se detalla en la información) |
| Longitud de contexto | No disponible en la información; el autor usa 16K y 32K en sus pruebas de llama-server |
| Tipos de cuantización | Q2_K, LayerFit-Q2_K_XL, LayerFit-Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible; la batería de validación de KL se hizo en cinco idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token, lo que permite un coste de inferencia por token cercano al de un modelo denso de 3B manteniendo la capacidad representacional de un modelo mucho mayor. Sobre Qwen4-35B-A3B, Harness Hub aplicó un adaptador denominado omp para ajustar el comportamiento del modelo al agente de programación oh-my-pi en los niveles de esfuerzo de razonamiento low, high y xhigh. El adaptador se fusiona en los pesos antes de la cuantización, de modo que los archivos GGUF no requieren aplicar ningún LoRA por separado.

El proceso de cuantización lo realizó netprojects con llama.cpp (build b12974) e imatrix, calibrado sobre texto de prueba de cinco dominios y cinco idiomas (49 ventanas de 512 tokens). Se ofrecen cuantizaciones estándar K y variantes LayerFit con asignación de bits por capa, que reducen la divergencia KL respecto al modelo fusionado en BF16 (0,157 para Q2_K_XL frente a 1,282 para Q2_K; 0,053 para Q4_K_XL; 0,029 para Q8_0). El proyector de visión mmproj proviene de los pesos originales de visión de Qwen y no se ve alterado por el adaptador. No hay información sobre volumen de tokens de entrenamiento, composición del dataset ni métodos de alineación usados.

## Capacidades

- Generación de texto conversacional en el formato esperado por llama.cpp y llama-server.
- Razonamiento con niveles de esfuerzo configurables por petición mediante chat_template_kwargs con reasoning_effort (low, high, xhigh).
- Soporte de tool calling y de ciclos con llamada y retorno de resultados, validado por el autor antes de subir cada archivo.
- Entrada de imágenes a través del proyector mmproj-Qwen4-35B-A3B-BF16.gguf (pipeline image-text-to-text).
- Ejecución como motor de agente de programación dentro del flujo de oh-my-pi (omp).
- Ahorro de tokens de salida reportado por Harness Hub para el modelo sin cuantizar: 21 a 42 % menos en SWE-bench Pro y 39 %/49 % menos en Terminal-Bench 2.1 a low y high respectivamente (según datos del autor del adaptador).
- Multilingüe en la práctica, dado que la calibración de cuantización y la medición de KL se hicieron en cinco idiomas, aunque no hay una lista oficial de idiomas.

## Casos de uso

- Agentes de programación autónomos: el adaptador está entrenado específicamente para omp en esfuerzos low, high y xhigh, y el ahorro de tokens en SWE-bench Pro y Terminal-Bench 2.1 reduce el coste de ejecución de ciclos multi-paso donde el agente itera sobre parches y ejecuciones de tests.
- Asistente de código integrado en editor o CI: al soportar tool calling y devolución de resultados, puede invocarse desde un pipeline para generar parches, ejecutar linters y responder según el resultado; llama-server expone una API compatible con el formato conversacional.
- Despliegue local en Mac con memoria unificada: las variantes Q2_K (15 GB de pico) y LayerFit-Q2_K_XL (18 GB) caben en Macs de 24 y 32 GB; Q4_K_XL (25 GB) y Q6_K (27 GB) en Macs de 48 GB, con la tabla de n-gramas en SSD mediante --lazy-mode on.
- Inferencia sobre contexto medio (16K–32K) en un equipo de sobremesa con GPU de 24 GB: Q4_K_M y Q4_K_XL (24–25 GB de pico medido) permiten conversaciones largas con documentos o fragmentos de código sin salir del equipo.
- Tareas con entrada de imagen: el proyector mmproj añade unos 1 GB de memoria y habilita preguntas sobre capturas o diagramas técnicos, útil en flujos de soporte o revisión de interfaces.
- Cuantización para servidores llama.cpp en producción: Q8_0 (38 GB de pico) es la opción más fiel a BF16 (KL 0,029) y puede servir a través de la API de llama-server en máquinas con 64 GB o GPU de clase workstation.
- Evaluación comparativa de cuantizaciones: la tabla publicada con KL y resultado de GSM8K por archivo facilita elegir el compromiso tamaño/fidelidad según la memoria disponible, con la advertencia de que el test de matemáticas es solo de 50 preguntas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de esta cuantización en la información disponible. Harness Hub reporta, para el modelo sin cuantizar bajo omp 19.3.0, los siguientes datos respecto al modelo base:

| Bench | Setting | Cambio del adaptador | Intervalo 95 % |
|---|---|---|---|
| Terminal-Bench 2.1 | high | -5,7 puntos | -11,0 a -0,2 |
| SWE-bench Pro | xhigh | -5,2 puntos | -11,1 a 0,0 |
| SWE-bench Pro | (51 tareas más difíciles) | 21–42 % menos tokens por intento resuelto | no disponible |
| Terminal-Bench 2.1 | low | 39 % menos tokens | no disponible |
| Terminal-Bench 2.1 | high | 49 % menos tokens | no disponible |
| Terminal-Bench 2.1 | xhigh | sin cambio apreciable | no disponible |

El autor indica que en cuatro de los seis ajustes probados la exactitud queda dentro de 3 puntos del modelo base. Además, netprojects publica una única medida propia de calidad: GSM8K sobre 50 preguntas, con 47 aciertos para Q4_K_M; el resto de archivos figura sin dato ("–"). La divergencia KL media frente a BF16 sobre texto de 8 dominios y cinco idiomas (49 ventanas de 512 tokens, llama.cpp b12974) es:

| Archivo | KL | GSM8K (de 50) |
|---|---|---|
| Q2_K | 1,282 | no disponible |
| LayerFit-Q2_K_XL | 0,152 | no disponible |
| LayerFit-Q3_K_XL | 0,093 | no disponible |
| Q4_K_M | 0,060 | 47 |
| Q4_K_XL | 0,053 | no disponible |
| Q5_K_M | 0,061 | no disponible |
| Q6_K | 0,042 | no disponible |
| Q8_0 | 0,029 | no disponible |

## Requisitos de hardware

- VRAM o memoria unificada para inferencia con ventana de 16K (pico medido por el autor): Q2_K 15 GB; LayerFit-Q2_K_XL 18 GB; LayerFit-Q3_K_XL 20 GB; Q4_K_M y Q4_K_XL 24–25 GB; Q5_K_M 26 GB; Q6_K 27 GB; Q8_0 38 GB. El proyector de visión añade aproximadamente 1 GB.
- Recomendaciones para Mac: Q2_K para 24 GB; Q2_K_XL y Q3_K_XL para 32 GB; Q4_K_M, Q4_K_XL, Q5_K_M y Q6_K para 48 GB (con Q4_K_XL marcado como opción recomendada); Q8_0 para 64 GB. La tabla de n-gramas queda en SSD con --lazy-mode on, lo que reduce la memoria necesaria frente al tamaño del archivo.
- GPU: la documentación llama.cpp permite ejecutar en GPU con -ngl 99; las cuantizaciones Q2_K a Q4_K_XL (15–25 GB de pico) caben en GPUs consumer de 24 GB, mientras que Q6_K y Q8_0 (27–38 GB de pico) requieren GPUs de 32–40 GB o superiores, como A100 40/80 GB o H100. El autor no reporta números concretos de GPU más allá de los picos de memoria.
- Despliegue: llama.cpp (llama-server) con build b12974 o superior que soporte Qwen4; requiere --jinja y --mmproj para visión. Ollama, vLLM y TGI no se mencionan en la información. La etiqueta endpoints_compatible sugiere compatibilidad con endpoints estándar de conversación.
- Latencia y throughput: no se publican. Solo se indica que los archivos pasaron pruebas de llama-server (respuesta normal, tool call con retorno de resultado, esfuerzos low/high y tres preguntas de imagen).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-omp-adapted-GGUF | ~35B totales / 3B activos (56,4B según metadatos) | no disponible | Agente omp, visión, GGUF cuantizado | Apache 2.0 | Hugging Face, 12.935 descargas |
| harness-hub/Qwen4-35B-A3B-omp-adapted (base sin cuantizar) | ~35B / 3B activos | no disponible | Igual, en BF16 con adaptador fusionado | Apache 2.0 | Hugging Face |
| harness-hub/Qwen4-35B-A3B-omp-adapted-GGUF | ~35B / 3B activos | no disponible | Mismo modelo en Q8_0 (60 GB) | Apache 2.0 | Hugging Face |
| netprojects/Qwen4-35B-A3B-GGUF | ~35B / 3B activos | no disponible | Qwen4 base cuantizado sin adaptador | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | ~35B / 3B activos | no disponible | Modelo original de Qwen | no disponible | Hugging Face |

## Limitaciones y advertencias

- En dos de los seis ajustes probados por Harness Hub (Terminal-Bench 2.1 a high y SWE-bench Pro a xhigh) la exactitud del modelo con adaptador es inferior a la del base, en hasta 5,7 puntos. El intervalo de confianza del caso SWE-bench Pro toca cero por el extremo superior, por lo que la caída en xhigh puede no ser significativa, pero conviene validar en el dominio de uso propio.
- Las cifras de benchmark de Harness Hub corresponden al modelo sin cuantizar bajo omp 19.3.0, no a los archivos GGUF publicados aquí. La cuantización introduce pérdida adicional que el autor solo cuantifica mediante KL y un test pequeño de GSM8K.
- La cuantización Q2_K tiene KL 1,282 frente a los 0,152 de LayerFit-Q2_K_XL; el propio autor advierte que Q2_K es "claramente menos exacto" y solo está pensada para Macs de 24 GB.
- El test de matemáticas publicado es de 50 preguntas: una diferencia de una o dos respuestas correctas no es significativa.
- Los archivos pesan entre 25,2 y 60 GB; con ventana de 32K la memoria requerida crece respecto a los picos medidos a 16K.
- Los archivos GGUF requieren una versión de llama.cpp con soporte para Qwen4 (probada b12974) y la bandera --jinja; versiones anteriores pueden fallar.
- La licencia Apache 2.0 permite uso comercial con fines limitados por dicha licencia (requiere aviso de copyright y de licencia, y cláusula de patentes); no se indica que exista una restricción adicional de uso comercial.
- No se publica una lista de idiomas soportados ni datos de sesgo. Los "no disponibles" en el repositorio deben interpretarse como ausencia de documentación del autor, no como inexistencia de sesgos.
- Riesgo de alucinación no cuantificado: no hay datos de benchmarks generales de conocimiento (MMLU u otros) en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted
- Resultados del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted#results
- Repositorio GGUF de Harness Hub: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted-GGUF
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GGUF de Qwen4 en netprojects: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Agente oh-my-pi (omp): https://github.com/can1357/oh-my-pi
- Rama de archivos antiguos: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF/tree/older-files
- Archivo Q4_K_XL (recomendado): https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF/blob/main/Qwen4-35B-A3B-omp-adapted-Q4_K_XL.gguf
- Proyector de visión: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF/blob/main/mmproj-Qwen4-35B-A3B-BF16.gguf

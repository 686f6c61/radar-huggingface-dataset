# ThakiCloud/Qwen3-1.7B-Multilingual-GGUF

## Resumen
ThakiCloud/Qwen3-1.7B-Multilingual-GGUF es un repositorio de un único archivo GGUF cuantizado del modelo Qwen/Qwen3-1.7B (revisión `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`), publicado por ThakiCloud el 26 de diciembre de 2026. El archivo, `Qwen3-1.7B-Multilingual-4.45bpw.gguf`, ocupa 957.011.744 bytes (4,450 BPW sobre el archivo completo, 1,0 GB de repositorio) y se generó con la asignación automática orientada a tamaño de llama.cpp (`--target-scoring measured`) y una matriz de importancia calculada sobre texto de calibración multilingüe. No es un método de cuantización nuevo.

El modelo parte de Qwen3-1.7B, con 1.720.574.976 parámetros según los metadatos del Hub y soporte declarado para inglés, coreano, japonés y chino. La propuesta concreta de este archivo es reducir las repeticiones en generación larga en coreano: con 13,2 % de bucle frente al 19,8 % de la variante IQ4_XS pura del mismo pipeline y el 18,1 % de Unsloth, a cambio de pérdidas en precisión de opción múltiple en coreano y chino.

Resulta relevante porque documenta todas las comparaciones, incluidas las perdidas, con intervalos bootstrap del 90 % y con las reglas de decisión fijadas antes de medir. De cuatro tamaños probados (3,5; 4; 4,25 y 4,45), solo el de 4,45 pasó la regla de producto; los otros tres se descartaron por superar en más de 10 puntos el límite de repetición en coreano frente al modelo sin cuantizar. El repositorio no registra descargas ni likes en la fecha de consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no detallada en la model card; archivo GGUF para llama.cpp) |
| Parámetros totales | 1.720.574.976 (metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF a 4,450 BPW (asignación automática por tamaño con matriz de importancia); tamaños de clase 3,5, 4 y 4,25 no publicados por fallar el límite de repetición |
| Idiomas soportados | inglés, coreano, japonés, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un archivo de 957.011.744 bytes, 1,0 GB de repositorio) |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna del modelo base Qwen3-1.7B: la model card se centra en el proceso de cuantización. Lo indicado es que cada archivo se creó con la asignación automática orientada a tamaño de llama.cpp (`--target-scoring measured`) y una matriz de importancia (imatrix) calculada sobre texto de calibración multilingüe. El autor explicita que no se trata de un método de cuantización nuevo. Todos los resultados de evaluación se midieron en modo no-thinking.

El propio proceso de cuantización se documenta con criterios de selección: de cuatro clases de tamaño probadas (3,5; 4; 4,25 y 4,45), solo la de 4,45 superó la regla de producto, mientras que las tres menores se descartaron por presentar una tasa de repetición en coreano superior en más de 10 puntos a la del modelo sin cuantizar. Los registros del empaquetado se conservan en `recipes/<nombre del archivo sin .gguf>.json`. La model card no aporta datos sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF, DPO o aprendizaje por refuerzo.

## Capacidades
- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y con `endpoints_compatible` en el Hub.
- Razonamiento y matemáticas: la model card reporta evaluaciones de GSM8K y de opción múltiple, aunque todas en modo no-thinking.
- Capacidad multilingüe declarada para inglés, coreano, japonés y chino.
- Evaluación de opción múltiple: medida conjuntamente mediante probabilidades de las cuatro letras (H) y mediante la letra efectivamente generada.
- Inferencia en llama.cpp: archivo GGUF compatible con la librería `gguf` y con llama.cpp.
- Soporte de etiquetas think del modelo base: no verificado ni evaluado en la model card (todas las mediciones son en modo no-thinking).
- Tool calling, function calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso
- Generación larga conversacional en coreano: es el escenario donde este archivo muestra su mejor perfil, con una tasa de repetición (bucle) del 13,2 % frente al 19,8 % de la variante IQ4_XS pura del mismo pipeline, el 18,1 % de Unsloth IQ4_XS y el 7,8 % de BF16; adecuado para respuestas extensas en coreano donde las repeticiones degradan la calidad percibida.
- Despliegue en equipos con VRAM limitada: el archivo ocupa 957 MB (4,450 BPW) frente a 3,447 GB del BF16, es decir, un 72,2 % menos de tamaño, lo que permite ejecutar Qwen3-1.7B en GPU de consumo o incluso en CPU con llama.cpp.
- Evaluación rápida de modelos multilingües: útil como base cuantizada para comparativas de opción múltiple en coreano y chino y para medir el impacto de la cuantización en tareas de razonamiento, dado que la model card publica intervalos bootstrap del 90 % para cada comparación.
- Servicio de endpoint compatible con el Hub: el tag `endpoints_compatible` permite usarlo como modelo desplegable en el Hub, apropiado para prototipos conversacionales en inglés y lenguas east-asiáticas.
- Integración en aplicaciones de escritorio o locales con llama.cpp: al ser un único archivo GGUF con tamaño inferior a 1 GB, encaja en herramientas de inferencia local que cargan peso a demanda.
- Estudio metodológico de cuantización con imatrix: el repositorio sirve como referencia reproducible para quien quiera replicar la asignación automática por tamaño y la matriz de importancia multilingüe de llama.cpp, con registros completos de las decisiones (incluidas las variantes descartadas).
- Aviso: no debe usarse en producción para tareas de opción múltiple en coreano o chino si la precisión es crítica, dado que las variantes IQ4_XS superan a este archivo en esas métricas (hasta −11,7 pp en coreano H y −15,8 pp en chino con respuesta generada).

## Benchmarks y rendimiento

Las cifras de la siguiente tabla provienen de la model card y comparan este archivo con alternativas del mismo tamaño. Los valores entre corchetes son intervalos bootstrap del 90 %; las diferencias son «este archivo menos el otro».

| Comparación | Tamaño (este / otro) | Opción múltiple | GSM8K | Repetición en coreano |
|---|---|---|---|---|
| vs BF16 sin cuantizar | 0,957 GB / 3,447 GB (−72,2 %) | +0,5 pp [−0,7, +1,7] | +0,7 pp [−1,3, +2,7] | +5,4 pp [+2,8, +8,0] |
| vs IQ4_XS puro del mismo pipeline (no publicado) | 0,957 GB / 0,920 GB (+4,0 %) | −1,3 pp [−2,5, −0,1] | −0,2 pp [−2,0, +1,7] | −6,6 pp [−9,7, −3,5] |
| vs unsloth Q3_K_M | 0,957 GB / 0,940 GB (+1,9 %) | +14,3 pp [+12,4, +16,2] | +4,4 pp [+2,2, +6,7] | −13,2 pp [−16,7, −9,7] |
| vs unsloth UD-Q3_K_XL | 0,957 GB / 0,969 GB (−1,2 %) | +6,8 pp [+5,2, +8,5] | +1,3 pp [−0,9, +3,5] | −6,1 pp [−9,2, −2,9] |
| vs unsloth IQ4_XS | 0,957 GB / 1,010 GB (−5,3 %) | −1,4 pp [−2,9, +0,0] | −0,4 pp [−2,4, +1,6] | −4,9 pp [−8,2, −1,7] |

Precisión en coreano (opción múltiple, dos métricas):

| Archivo | Coreano H (probabilidades de letra) | Respuesta generada en coreano |
|---|---|---|
| `Qwen3-1.7B-Multilingual-4.45bpw.gguf` | 38,8 % | 53,8 % |
| IQ4_XS puro del mismo pipeline (no publicado) | 43,7 % | 58,1 % |
| unsloth Q3_K_M | 26,6 % | 28,7 % |
| unsloth UD-Q3_K_XL | 33,0 % | 44,4 % |
| unsloth IQ4_XS | 50,5 % | 58,4 % |
| BF16 sin cuantizar | 38,6 % | 54,1 % |

Rendimiento medido en el servidor del autor: velocidad de generación tg128 de 1,9× a 0,94× menor que las dos variantes IQ4_XS comparadas (la model card cita 0,94× frente a ambas) y 0,94× en generación; la tabla completa de velocidades de los demás archivos aparece truncada en la información disponible (pp512 y tg128 solo se registran parcialmente para archivos previos: por ejemplo, 29.396 t/s y 536,7 t/s para `c42_P_IQ3_S_ML`, y 28.976 t/s y 649,5 t/s para `c42_M_ML`).

## Requisitos de hardware
- VRAM estimada en inferencia: no disponible de forma explícita para este archivo concreto; el tamaño del archivo en disco es de 957 MB, y la model card registra el VRAM de servidor de otros archivos del mismo pipeline en torno a 15.804–15.972 MiB (medido en su entorno de servidor, no directamente extrapolable).
- GPU recomendadas: no disponibles en la información; al ser un archivo GGUF de menos de 1 GB es apto para GPU de consumo y CPU, pero no se detallan modelos concretos.
- Cabe en GPU de consumo: sí, por tamaño (957 MB); modelos concretos no disponibles.
- Opciones de despliegue: llama.cpp (forma de construcción indicada en la model card), librería `gguf`, endpoints compatibles del Hub; no se citan vLLM, Ollama ni TGI.
- Latencia y throughput: tg128 de 0,94× respecto a las variantes IQ4_XS de 0,920 GB y 1,010 GB; valores absolutos de este archivo no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tamaño (GGUF) | Notas |
|---|---|---|---|---|---|
| ThakiCloud/Qwen3-1.7B-Multilingual-GGUF (este) | 1.720.574.976 | no disponible | Apache-2.0 | 957 MB (4,450 BPW) | Mejor repetición en coreano (13,2 %), peor opción múltiple en coreano y chino que IQ4_XS |
| Qwen/Qwen3-1.7B (BF16) | 1.720.574.976 | no disponible | Apache-2.0 | 3,447 GB | Referencia sin cuantizar; repetición en coreano 7,8 %, opción múltiple parcialmente inferior a IQ4_XS |
| unsloth/Qwen3-1.7B-GGUF IQ4_XS | 1.720.574.976 | no disponible | Apache-2.0 (hereda del base) | 1,010 GB | Mejor precisión en coreano (50,5 % H; 58,4 % generada) y chino; bucle en coreano 18,1 % |
| unsloth/Qwen3-1.7B-GGUF Q3_K_M | 1.720.574.976 | no disponible | Apache-2.0 (hereda del base) | 0,940 GB | Peor precisión en coreano (26,6 % H); peor opción múltiple (−14,3 pp frente a este archivo) |
| unsloth/Qwen3-1.7B-GGUF UD-Q3_K_XL | 1.720.574.976 | no disponible | Apache-2.0 (hereda del base) | 0,969 GB | Intermedio; opción múltiple −6,8 pp frente a este archivo |
| Variante IQ4_XS pura del mismo pipeline (no publicada) | 1.720.574.976 | no disponible | Apache-2.0 (hereda del base) | 0,920 GB | Mejor opción múltiple (+1,3 pp) pero más repetición en coreano (19,8 %) |

Las comparaciones de precisión y repetición corresponden a las métricas publicadas por el autor con su propio código de evaluación; la longitud de contexto no aparece en la información disponible para ninguno de los archivos.

## Limitaciones y advertencias
- Rendimiento desigual por idioma: la opción múltiple en coreano (38,8 % H; 53,8 % generada) y en chino con respuesta generada (−15,8 pp y −14,5 pp frente a las dos variantes IQ4_XS) queda por debajo de alternativas IQ4_XS.
- Métrica coreana ambigua: el propio autor advierte de que la métrica H (probabilidades de letra) no mide bien la capacidad del modelo —38,6 % en BF16 frente a 54,1 % con respuesta generada— y que la brecha supera el límite de 10 pp fijado antes de medir; por eso publica ambas medidas.
- Repetición (bucle) superior al BF16: 13,2 % frente al 7,8 % del modelo sin cuantizar (+5,4 pp [+2,8, +8,0]).
- Respuestas chinas sin letra de opción: 237 respuestas de este archivo contienen opción vacía, frente a 127 (IQ4_XS puro), 119 (Unsloth) y 279 (BF16).
- No hay diferencia estadísticamente concluyente frente a BF16 en opción múltiple ni GSM8K (los intervalos del 90 % incluyen cero), lo que no demuestra equivalencia.
- Velocidad inferior: tg128 de 0,94× frente a las variantes IQ4_XS.
- Todas las medidas son en modo no-thinking; el comportamiento con etiquetas think no se ha evaluado.
- Repositorio sin tracción: 0 descargas y 0 likes en la fecha de consulta; sin resultados publicados de benchmarks estándar (MMLU, HumanEval) ni longitud de contexto.
- Licencia Apache-2.0 heredada del modelo base; verificar las condiciones del modelo base Qwen3-1.7B antes de uso comercial en producción.
- Posibles sesgos, alucinaciones y limitaciones de idioma o contexto no documentadas en la información disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ThakiCloud/Qwen3-1.7B-Multilingual-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen3-1.7B-GGUF
- Revisión base documentada: `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`
- Papers, blogs, repos adicionales y demos: no disponibles en la información proporcionada.

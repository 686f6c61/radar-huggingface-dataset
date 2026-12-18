# sprisa/Swift-Qwen4-35B-A3B-oQ3h-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ3h-mtp es una cuantización de 3 bits en formato oQh trellis (oQh v2) del modelo ukisai/Swift-Qwen4-35B-A3B, un ajuste fino de razonamiento eficiente de UkisAI sobre Qwen/Qwen4-35B-A3B. Lo publica el usuario sprisa y está pensado para ejecutarse en Macs con memoria limitada mediante la librería oMLX (versión 0.8.6rc2 o posterior). Incluye el modelo de lenguaje, el embedding n-gram, el codificador de visión y la cabeza de predicción multi-token (MTP), de modo que Lightning MTP funciona dentro de oMLX.

El checkpoint ocupa 30,9 GB en disco y, con la opción SSD N-gram Offload activada, carga 17,8 GB de pesos en memoria (frente a 30,6 GB con la tabla n-gram en memoria). La tabla n-gram de 12,8 GB en 4 bits puede permanecer en SSD y oMLX lee solo las filas necesarias por token. Es relevante porque permite ejecutar un modelo MoE de 35B con capacidades de visión y razonamiento en equipos Apple Silicon de gama alta con memoria reducida, a cambio de una deriva mayor respecto al BF16 original (KL medio de 0,097 frente a 0,023 del build oQ8e).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con cabeza MTP y codificador de visión; cuantización oQh trellis v2 |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | A3B (3B activos, según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits oQh trellis (expertos enrutados: 4, 3,5 y 3 bits según capa; atención y proyecciones densas mayoritariamente 6 bits); tabla n-gram en 4 bits; cabeza MTP en 4-8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh v2, requiere oMLX 0.8.6rc2+) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4 con 35B de parámetros totales y 3B activos, al que se añade una cabeza de predicción multi-token (MTP) para decodificación especulativa y un codificador de visión para tareas image-text-to-text. El ajuste fino de UkisAI está orientado a razonamiento eficiente y emplea etiquetas think. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La cuantización se realizó con el cuantizador oQ de oMLX v0.8.6rc2 (nivel oQ3, precisión oQh) a partir de los pesos BF16 de ukisai/Swift-Qwen4-35B-A3B, con un tiempo de codificación de 4 horas y 15 minutos en un M5 Ultra. La sensibilidad se midió sobre ukisai/Swift-Qwen4-35B-A3B-MLX-8bit para que el plan de bits siguiera los pesos del ajuste fino. Se usó la matriz de importancia `oqe_code_multilingual` (384 muestras x 512 tokens, 31.473 de 31.488 expertos enrutados activos). El plan de bits asigna 4 bits trellis a los expertos enrutados de las 10 capas más sensibles (0, 12, 13, 17, 21, 22, 23, 25, 26 y 36), 3,5 bits a 20 capas y 3 bits a 10 capas; atención, expertos compartidos y otras proyecciones densas usan mayoritariamente 6 bits. La cabeza MTP se conserva a 4-8 bits; como Swift mantiene la cabeza MTP del modelo base sin cambios, la tasa de aceptación del borrador puede ser algo inferior a la del base.

## Capacidades

- Generación de texto y razonamiento con etiquetas think (modo de razonamiento del ajuste fino).
- Comprensión de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión incluido.
- Generación y asistencia de código, con calibración orientada a código multilingüe.
- Decodificación especulativa mediante la cabeza MTP (Lightning MTP en oMLX).
- Ejecución local en Apple Silicon mediante oMLX con offload de la tabla n-gram a SSD.
- Soporte multilingüe: no disponible como dato explícito, aunque la matriz de calibración es multilingüe.
- Tool calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local: el modelo puede generar y completar código en un Mac con 18-31 GB de memoria libre, usando la cuantización de 3 bits para equipos con menos RAM que los necesarios para los builds de 6 u 8 bits.
- Razonamiento con modo think en estación de trabajo Apple Silicon: útil para depuración de problemas técnicos y análisis paso a paso, aprovechando el ajuste fino de razonamiento eficiente de UkisAI.
- Análisis de imágenes y documentos con texto: al incluir el codificador de visión, permite describir capturas, diagramas o documentos escaneados en un flujo local sin enviar datos a la nube.
- Decodificación acelerada con MTP: en oMLX 0.8.6rc2+, la cabeza MTP permite generar tokens en paralelo con aceptación del borrador, reduciendo la latencia percibida en respuestas largas.
- Prototipado de agentes multimodales en Mac: como checkpoint de bajo consumo de memoria, sirve para validar pipelines image-text-to-text antes de pasar a builds de mayor precisión.
- Evaluación de cuantizaciones: el repo incluye `oq_imatrix_report.json` y métricas de KL, por lo que es útil como referencia para estudiar el impacto de la cuantización de 3 bits frente a 6 y 8 bits en un MoE de 35B.
- Uso offline con privacidad: al ejecutarse íntegramente en local con oMLX, encaja en entornos donde no se permite enviar código o documentos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para este build en la información disponible. GPQA-Diamond no se ejecutó para los builds de 3 bits; los builds de 6 y 8 bits de sprisa obtuvieron entre 85,9 % y 87,9 % en una semilla del harness de UkisAI, frente a 87,2 % del BF16, y se espera que los de 3 bits puntúen más bajo.

Sí se publican métricas de deriva (KL con teacher forcing frente a BF16 sobre 32.768 tokens retenidos: 8 archivos de la biblioteca estándar de Python y 8 artículos de WikiText-2, 2.048 tokens cada uno; perplejidad BF16 de 2,971):

| Build | Tamano en disco | KL medio (codigo) | KL medio (prosa) | KL medio (total) | KL p99 | Acuerdo top-1 | Perplejidad |
|---|---|---|---|---|---|---|---|
| oQ8e | 62,1 GB | 0,025 | 0,021 | 0,023 | 0,36 | 95,9 % | 2,983 |
| oQ6h-ngram | 71,6 GB | 0,027 | 0,022 | 0,024 | 0,38 | 95,7 % | 2,975 |
| oQ6h | 48,5 GB | 0,029 | 0,023 | 0,026 | 0,42 | 95,6 % | 2,985 |
| oQ3h-ngram | 59,0 GB | 0,107 | 0,071 | 0,089 | 1,50 | 92,2 % | 3,052 |
| oQ3h (este modelo) | 30,9 GB | 0,123 | 0,071 | 0,097 | 1,65 | 91,8 % | 3,065 |
| ukisai MLX-8bit | 61,6 GB | 0,031 | 0,024 | 0,028 | 0,41 | 95,4 % | 2,983 |

## Requisitos de hardware

- Pesos en memoria medidos en oMLX: 17,8 GB con SSD N-gram Offload activado; 30,6 GB con la tabla n-gram en memoria. El KV cache y los buffers de ejecución se suman a estas cifras.
- La tabla n-gram de 12,8 GB (4 bits) puede residir en SSD y leerse por filas, lo que reduce la memoria residente.
- Entorno de referencia de las mediciones: Apple M5 Ultra con 96 GB de memoria unificada.
- No está pensado para GPU NVIDIA ni para CUDA: requiere oMLX 0.8.6rc2 o posterior en macOS; mlx-lm, mlx-vlm y versiones anteriores de oMLX no pueden cargarlo.
- Opciones de despliegue: únicamente oMLX (con la opción SSD N-gram Offload). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Memoria (offload on) | KL total vs BF16 | Licencia | Entorno de ejecución |
|---|---|---|---|---|---|
| sprisa oQ3h (este) | 30,9 GB | 17,8 GB | 0,097 | Apache 2.0 | oMLX 0.8.6rc2+ |
| sprisa oQ3h-ngram | 59,0 GB | 17,8 GB | 0,089 | Apache 2.0 | oMLX 0.8.6rc2+ |
| sprisa oQ6h | 48,5 GB | 30,1 GB | 0,026 | Apache 2.0 | oMLX 0.8.6rc2+ |
| sprisa oQ6h-ngram | 71,6 GB | 30,1 GB | 0,024 | Apache 2.0 | oMLX 0.8.6rc2+ |
| sprisa oQ8e | 62,1 GB | 38,1 GB | 0,023 | Apache 2.0 | Formato MLX estándar |
| ukisai MLX-8bit | 61,6 GB | no disponible | 0,028 | Apache 2.0 | MLX |

Frente a los demás builds de sprisa, oQ3h es el que menos disco y memoria consume (17,8 GB con offload), pero deriva aproximadamente 3,7 veces más que oQ6h-ngram respecto a BF16. oQ8e es el único que funciona fuera de oMLX y el de menor deriva.

## Limitaciones y advertencias

- Deriva notable frente a BF16: KL medio de 0,097 y acuerdo top-1 del 91,8 %, con p99 de 1,65; el rendimiento en tareas complejas de razonamiento (como GPQA-Diamond) no está medido para este build y se espera inferior al de los de 6 y 8 bits.
- Requiere oMLX 0.8.6rc2 o posterior; no es compatible con mlx-lm, mlx-vlm ni versiones antiguas de oMLX.
- Requiere activar Trust Remote Code, ya que el tokenizador y el renderizado de chat ejecutan código Python del repositorio; implica un riesgo de seguridad si no se revisa el código.
- La tasa de aceptación del borrador MTP puede ser inferior a la del modelo base, porque Swift conserva la cabeza MTP del base sin reentrenar.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado para este build; la cuantización agresiva de 3 bits puede incrementarlo respecto a BF16.
- Longitud de contexto e idiomas soportados: no disponibles.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y del ajuste fino.
- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ3h-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Copia MLX 8 bits usada para medir sensibilidad: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit
- Build oQ8e: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Build oQ6h-ngram: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ6h-ngram-mtp
- Build oQ6h: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp
- Build oQ3h-ngram: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ3h-ngram-mtp
- Repositorio oMLX: https://github.com/jundot/omlx

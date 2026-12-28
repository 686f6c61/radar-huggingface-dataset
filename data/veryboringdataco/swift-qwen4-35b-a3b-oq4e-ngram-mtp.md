# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp es una cuantización de precisión mixta en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, a su vez un fine-tune de Qwen/Qwen4-35B-A3B. La publica VeryBoringDataCo y está pensada exclusivamente para Apple silicon, cargándola con el runtime oMLX. El checkpoint conserva la cabeza de predicción multi-token (MTP), la torre de visión y la tabla de búsqueda n-gram en precisión original, sin cuantizar.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño (la nomenclatura indica 35B de parámetros totales y 3B activos, aunque el recuento de parámetros figura como no verificado) sobre equipos Mac con memoria unificada amplia, manteniendo el modo thinking y las capacidades de imagen y texto. El nivel oQ4e emplea una matriz de importancia para asignar más bits a los pesos críticos, con grupo de 64, y el tamaño total en disco del repositorio es de 63,4 GB, de los que unos 26 GB corresponden a la tabla n-gram sin cuantizar.

El modelo está orientado a inferencia local de razonamiento, código y preguntas de conocimiento general con entrada de imagen y texto, y su licencia Apache 2.0 permite uso comercial con las mismas condiciones que el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (familia Qwen4, tag `qwen4_moe`) con cabeza MTP y tabla n-gram; no se detalla más en la información disponible |
| Parámetros totales | 35B según el nombre del modelo (recuento sin verificar; el autor advierte de no inferir tamaño de pesos a partir de él) |
| Parámetros activos | 3B según el nombre del modelo (sin verificar) |
| Longitud de contexto | No disponible de forma explícita; la evaluación usa hasta 250 000 tokens de salida máxima y se aportan mediciones con prompts de hasta 64K tokens |
| Tipos de cuantización | oQ4e (nivel oQ4, modo enhanced con matriz de importancia), group size 64; tabla n-gram en precisión original; per-tensor bits en `config.json` |
| Idiomas soportados | No disponible (el conjunto de calibración se denomina `oqe_code_multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (solo Apple silicon) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización de solo pesos de ukisai/Swift-Qwen4-35B-A3B, realizado con el cuantizador de precisión mixta oQ de oMLX v0.8.6rc2 y sin fine-tuning ni otros cambios sobre el modelo base. El modelo base es a su vez un fine-tune de Qwen/Qwen4-35B-A3B. La arquitectura etiquetada como `qwen4_moe` combina una mezcla de expertos con una cabeza de predicción multi-token (MTP), que se conserva intacta en el checkpoint, y una tabla de búsqueda n-gram que también se guarda sin cuantizar en el tipo del checkpoint; esta tabla supone unos 26 GB del build y puede mapearse en memoria desde disco con oMLX en lugar de residir en RAM.

El proceso de cuantización emplea el conjunto de calibración `oqe_code_multilingual` de oMLX con muestras de 512 tokens, 128 solicitadas inicialmente y ampliadas en pasos de 128 hasta 1 024 para cubrir todos los expertos. La semilla de muestras es 4002 en todos los niveles, de modo que todos comparten la misma matriz de importancia. Se incluye la torre de visión y se despliegan archivos fuente del repositorio base en la revisión `1b5a2e9eaf9d`. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable, evaluado con GPQA Diamond.
- Generación y resolución de problemas de código, evaluada con LiveCodeBench v6.
- Respuesta a preguntas de conocimiento general sin herramientas (SimpleQA).
- Procesamiento de entrada de imagen y texto (`image-text-to-text`), con torre de visión incluida.
- Decodificación multi-token mediante la cabeza MTP preservada.
- Aceleración por tabla n-gram en precisión original, con opción de offload a SSD.
- Soporte multilingüe probable por el calibrador `oqe_code_multilingual`, aunque no se detallan los idiomas.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Razonamiento científico local en Mac: el modelo puntúa 84,3 % en GPQA Diamond en modo thinking, y el checkpoint permite ejecutarlo con memoria unificada en lugar de GPU dedicada.
- Asistencia de programación offline: LiveCodeBench v6 de 57,1 % y prompts de hasta 64K tokens permiten analizar repositorios medianos y generar código en un Mac Studio sin conexión.
- Análisis de imagen y texto en escritorio: la torre de visión incluida admite flujos de captura y descripción o extracción de información de documentos.
- Evaluación de conocimiento general: SimpleQA de 9,0 % sin herramientas lo hace adecuado como baseline honesto de conocimiento paramétrico, no como buscador.
- Despliegue por lotes con paralelismo moderado: 8 peticiones simultáneas con 32K de prompt ofrecen 173 tok/s de salida y 37,3 GB de pico de memoria.
- Investigación en cuantización: la matriz de importancia compartida y los ocho niveles oQ2e a oQ8e permiten estudios comparativos de precisión y memoria sobre un mismo modelo base.
- Prototipado de agentes con contexto largo: ventanas de más de 100K tokens (hasta 250 000 de salida en la evaluación) permiten mantener historiales extensos en flujos multi-turno.

## Benchmarks y rendimiento

Evaluación local independiente del nivel oQ4e-ngram-mtp, con modo thinking activado, temperatura 0, máximo 250 000 tokens de salida, 4 peticiones en paralelo, servido con oMLX y tabla n-gram mapeada desde disco. Una única pasada; el autor advierte de que variaciones de comparables rondan varios puntos.

| Benchmark | Puntuación | Cortados por límite | Minutos | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| GPQA Diamond | 84,3 % | 8 de 198 | 121 | 81,7 GB | 3 130 783 |
| LiveCodeBench v6 | 57,1 % | 24 de 175 | 265 | 77,5 GB | 7 295 033 |
| SimpleQA (muestra de 300) | 9,0 % | 15 de 300 | 156 | 80,0 GB | 4 231 457 |

Rendimiento por longitud de prompt en Mac Studio M5 Ultra (256 GB), oMLX v0.8.6rc2, n-gram en SSD, 1 024 tokens generados por petición y velocidad de salida calculada como tokens totales sobre tiempo total:

| Prompt | Peticiones | Prefill tok/s | Salida tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 9 438 | 236 | 4,3 s | 26,3 GB |
| 8K | 4 | 8 432 | 329 | 12,4 s | 27,3 GB |
| 8K | 8 | 7 674 | 382 | 21,4 s | 30,0 GB |
| 16K | 1 | 10 045 | 189 | 5,4 s | 27,2 GB |
| 16K | 4 | 8 379 | 253 | 16,2 s | 29,3 GB |
| 16K | 8 | 7 857 | 269 | 30,5 s | 32,4 GB |
| 32K | 1 | 10 102 | 144 | 7,1 s | 28,3 GB |
| 32K | 8 | 7 695 | 173 | 47,5 s | 37,3 GB |
| 64K | 1 | 10 027 | 95 | 10,8 s | 30,4 GB |
| 64K | 8 | 7 995 | 102 | 79,9 s | 48,4 GB |

## Requisitos de hardware

- Plataforma: solo Apple silicon. El formato es MLX safetensors y el runtime probado es oMLX v0.8.6rc2; otros runtimes MLX no han sido validados.
- Memoria pico medida en inferencia: 26,3 GB a 8K con una petición, 32,4 GB a 16K con 8, hasta 48,4 GB a 64K con 8. En evaluación de larga duración el pico llega a 81,7 GB.
- Hardware de referencia: Mac Studio con M5 Ultra y 256 GB de memoria unificada.
- Opción de offload: la tabla n-gram (unos 26 GB) puede mapearse desde SSD, reduciendo la memoria residente a costa de I/O.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) por formato MLX; para Apple silicon se recomienda al menos 64 GB de memoria unificada con n-gram en disco, y 128 GB o más para evaluaciones de contexto largo.
- Despliegue: oMLX (dashboard o API) con `trust_remote_code` activado. vLLM, llama.cpp, Ollama y TGI no están soportados por este checkpoint.
- Velocidad: hasta 10 102 tok/s de prefill con 32K de prompt y 1 petición; 382 tok/s de salida máxima con 8K y 8 peticiones; a 64K baja a 95-103 tok/s.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño en disco | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (oQ4e-ngram-mtp) | MLX safetensors | 63,4 GB | oQ4e, grupo 64, n-gram sin cuantizar | Apache 2.0 | MTP y tabla n-gram preservados, torre de visión incluida |
| Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp | MLX safetensors | 59,0 GB | oQ3e | Apache 2.0 | Misma configuración y semilla, 4,4 GB menos |
| Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp | MLX safetensors | 55,5 GB | oQ2e | Apache 2.0 |Nivel mínimo; no evaluado en la ficha |
| Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp | MLX safetensors | 80,0 GB | oQ8e | Apache 2.0 | Nivel máximo; mayor memoria |
| ukisai/Swift-Qwen4-35B-A3B | No disponible | No disponible | Sin cuantizar | Apache 2.0 | Modelo base del que deriva |
| Qwen/Qwen4-35B-A3B | No disponible | No disponible | Sin cuantizar | No disponible | Modelo original |

## Limitaciones y advertencias

- Solo Apple silicon y solo oMLX v0.8.6rc2: no hay otras rutas de despliegue validadas.
- El recuento de parámetros del nombre (35B totales, 3B activos) está sin verificar; el autor pide no inferir tamaños de pesos ni VRAM a partir de él.
- La evaluación es local, de una sola pasada y sin entrada oficial en leaderboards; pasadas repetidas de builds comparables difieren varios puntos.
- SimpleQA de 9,0 % implica un riesgo alto de alucinación en preguntas factuales sin herramientas; no usar como fuente de verdad.
- Cortados por límite: 8 de 198 en GPQA Diamond, 24 de 175 en LiveCodeBench v6 y 15 de 300 en SimpleQA, contabilizados como fallos; activar thinking sin tope de tokens produce peticiones muy largas.
- Los otros ocho niveles oQ no han sido evaluados, por lo que no hay datos de calidad frente a memoria para comparar niveles.
- Requisitos de memoria elevados: con 64K y 8 peticiones se alcanzan 48,4 GB solo de modelo, además de la memoria del sistema operativo y de la KV cache de la capa MLX.
- Requiere `trust_remote_code`, ya que se incluyen código de tokenizer y processor del repositorio base; el código debe auditarse antes de producción.
- Idiomas no documentados formalmente; no hay garantía de cobertura multilingüe más allá de la calibración.
- Licencia Apache 2.0, permisiva para uso comercial, pero derivada de dos repositorios previos cuyos términos de licencia individuales no se detallan en la información disponible.

## Enlaces

- [Repositorio Hugging Face](https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp)
- [Modelo base: ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- [Modelo origen: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Quantizador oMLX](https://github.com/jundot/omlx)
- Variantes del mismo modelo: [oQ2e](https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp), [oQ2.5e](https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp), [oQ2.7e](https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.7e-ngram-mtp), [oQ3e](https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp), [oQ3.5e](https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3.5e-ngram-mtp), [oQ5e](https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ5e-ngram-mtp), [oQ6e](https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ6e-ngram-mtp), [oQ8e](https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp)

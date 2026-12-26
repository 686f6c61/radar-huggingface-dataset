# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.7e-ngram-mtp

## Resumen
Swift-Qwen4-35B-A3B-oQ2.7e-ngram-mtp es una cuantización MLX del modelo ukisai/Swift-Qwen4-35B-A3B, un ajuste fino de Qwen/Qwen4-35B-A3B con arquitectura MoE y capacidad multimodal (pipeline image-text-to-text). La publica el usuario VeryBoringDataCo y está generada con el cuantizador de precisión mixta oQ de oMLX v0.8.6rc2 en nivel oQ2.7e (modo *enhanced*, con matriz de importancia). El objetivo es reducir el peso en disco hasta 56,7 GB manteniendo intactos la cabeza de predicción multitoken (MTP) y la tabla de búsqueda n-gram, que se guarda sin cuantizar.

La relevancia de la ficha es doble: por un lado documenta un punto de la escala de cuantizaciones (oQ2, oQ2.5, oQ2.7 y oQ4) construidas con idénticos ajustes y semilla de calibración, lo que permite comparar niveles; por otro, muestra una evaluación ejecutada en local sobre una Mac Studio M5 Ultra de 256 GB en la que el nivel oQ4e alcanza 84,3 % en GPQA Diamond y 57,1 % en LiveCodeBench v6 con *thinking* activado.

Los resultados en este repositorio concreto no se han publicado: la evaluación disponible corresponde al nivel oQ4e, no a oQ2.7e. El modelo no declara idiomas soportados y la licencia es Apache 2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE, familia Qwen4 (qwen4_moe); incluye torre de visión, cabeza MTP y tabla n-gram |
| Parametros totales | 35B segun el nombre del modelo (no verificado por el autor del recuento) |
| Parametros activos | 3B segun el nombre del modelo (no verificado) |
| Longitud de contexto | No disponible en la documentación; las pruebas de velocidad llegan a prompts de 64K tokens |
| Tipos de cuantizacion | oQ2.7e (precisión mixta con matriz de importancia, nivel oQ2.7, variante enhanced), tamaño de grupo 64; asignación de bits por tensor en config.json |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (Apple silicon) |

Datos adicionales: tamaño en disco 56,7 GB, cuantizador oMLX v0.8.6rc2, cabeza MTP conservada y tabla n-gram sin cuantizar (aproximadamente 26 GB de cada build, mapeable desde disco).

## Arquitectura y entrenamiento
El checkpoint deriva de ukisai/Swift-Qwen4-35B-A3B, a su vez ajuste fino de Qwen/Qwen4-35B-A3B. Se trata de un modelo MoE multimodal: la etiqueta oq del autor indica arquitectura qwen4_moe y el pipeline es image-text-to-text con torre de visión incluida. El nombre del repositorio indica 35B parámetros totales y 3B activos, aunque el autor advierte de que el recuento de parámetros no está verificado, por lo que estos valores deben tratarse como nominales. El módulo MTP (predicción multitoken) se conserva, junto con una tabla de búsqueda n-gram almacenada a la precisión original para acelerar la decodificación.

No hay información sobre el entrenamiento del modelo base: no se declara número de tokens, composición del dataset ni uso de RLHF o DPO. Respecto al proceso de cuantización, el autor especifica: calibración con el conjunto `oqe_code_multilingual` de oMLX en muestras de 512 tokens (128 solicitadas, ampliadas en pasos de 128 hasta 1.024 para cubrir todos los expertos), semilla 4002 común a todos los niveles, grupo de cuantización de 64 y fuente tomada sin modificar de la revisión `1b5a2e9eaf9d` del repositorio base. La relación con el base es solo de cuantización de pesos, sin reentrenamiento.

## Capacidades
- Generación de texto multimodal: el pipeline es image-text-to-text e incluye torre de visión, por lo que admite entrada de imagen y texto.
- Razonamiento y matemáticas: el autor documenta evaluación con *thinking* activado en GPQA Diamond y se menciona un modo de razonamiento por etiquetas think.
- Generación de código: evaluado en LiveCodeBench v6 (57,1 % en el nivel oQ4e).
- Conocimiento factual: evaluado en SimpleQA, con puntuación baja (9,0 % en oQ4e).
- Decodificación especulativa: la cabeza MTP y la tabla n-gram permiten predicción multitoken y búsqueda aproximada, con la tabla n-gram mapeada desde disco.
- Memoria de trabajo muy grande: los benchmarks del nivel oQ4e se ejecutaron con 250.000 tokens máximos de salida y 4 peticiones en paralelo.
- Idioma: no se declara lista de idiomas ni capacidades multilingües verificadas.
- Soporte de tool calling, function calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso
- Razonamiento científico asistido en estación local: con prompts de hasta 64K tokens y modo *thinking*, encaja en flujos de análisis de problemas de nivel GPQA, revisión de hipótesis o resolución de ejercicios avanzados, ejecutándose íntegramente en un Mac Studio sin enviar datos a terceros.
- Asistente de código en entorno de escritorio: el modelo genera y revisa código con contexto largo (hasta 64K en las pruebas de rendimiento); a 221 tok/s de salida con un único flujo y 8K de prompt, es viable para autocompletado y refactorización asistida en un único puesto de trabajo.
- Análisis de documentos e imágenes con contexto extenso: la torre de visión y la ventana de hasta 64K permiten pasar capturas, diagramas o páginas escaneadas junto a documentación técnica larga en una sola petición.
- Prototipado y evaluación de cuantizaciones: al existir cuatro niveles (oQ2, oQ2.5, oQ2.7 y oQ4) con la misma semilla y matriz de importancia, este repositorio sirve como punto intermedio para medir la pérdida de calidad frente al nivel oQ2 y el ahorro de disco frente al oQ4 (56,7 GB frente a 63,4 GB).
- Servicio local multiusuario con pocos clientes: con 4 peticiones en paralelo y 32K de prompt se obtienen 161 tok/s de salida y 26,2 GB de pico de memoria, un perfil adecuado para un equipo pequeño que prefiera inferencia en local.
- Investigación con modelos cuantizados: la tabla n-gram de aproximadamente 26 GB puede mapearse desde disco en lugar de residir en memoria, lo que reduce el consumo de RAM y facilita reproducir experimentos comparando nivel de cuantización y offload.
- Tareas de contexto muy largo con salidas extensas: la configuración de los benchmarks (250.000 tokens de salida, 4 solicitudes paralelas, 81,7 GB de pico) muestra que el checkpoint puede sostener generaciones de cientos de miles de tokens, útil para generación de documentación larga o análisis exhaustivo.

## Benchmarks y rendimiento
Los únicos datos publicados corresponden al nivel **oQ4e-ngram-mtp**, no a este repositorio oQ2.7e. Se ejecutaron en local con oMLX, *thinking* activado, temperatura 0, 250.000 tokens máximos de salida, 4 peticiones en paralelo y tabla n-gram mapeada desde disco. Una sola pasada; el autor indica que pasadas repetidas varían varios puntos.

| Benchmark | Resultado (oQ4e) | Cortados por límite | Minutos | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| GPQA Diamond | 84,3 % | 8 de 198 | 121 | 81,7 GB | 3.130.783 |
| LiveCodeBench v6 | 57,1 % | 24 de 175 | 265 | 77,5 GB | 7.295.033 |
| SimpleQA (muestra de 300) | 9,0 % | 15 de 300 | 156 | 80,0 GB | 4.231.457 |

Rendimiento de servicio medido en Mac Studio M5 Ultra (256 GB, oMLX v0.8.6rc2), prompt indicado y 1.024 tokens generados; la velocidad de salida incluye el procesado del prompt.

| Prompt | Peticiones en paralelo | Prefill tok/s | Salida tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 9.037 | 221 | 4,6 s | 20,1 GB |
| 8K | 4 | 7.981 | 321 | 12,8 s | 20,8 GB |
| 8K | 8 | 7.123 | 358 | 22,9 s | 23,9 GB |
| 16K | 1 | 9.422 | 171 | 6,0 s | 21,1 GB |
| 16K | 4 | 8.164 | 247 | 16,6 s | 23,7 GB |
| 32K | 1 | 9.573 | 137 | 7,5 s | 22,2 GB |
| 32K | 4 | 8.308 | 161 | 25,4 s | 26,2 GB |
| 64K | 1 | 9.623 | 91 | 11,2 s | 24,1 GB |
| 64K | 4 | 8.332 | 98 | 41,8 s | 31,6 GB |
| 64K | 8 | 7.512 | 97 | 84,3 s | 41,9 GB |

No se han publicado resultados de benchmarks para el nivel oQ2.7e de este repositorio.

## Requisitos de hardware
- Plataforma: MLX safetensors para Apple silicon; el autor solo lo ha probado con oMLX v0.8.6rc2. Otros runtimes MLX no están verificados.
- Tamaño del repositorio: 56,7 GB en disco, de los cuales unos 26 GB son la tabla n-gram, que puede mapearse desde disco en lugar de cargarse en memoria.
- Memoria: con la tabla n-gram en disco, las pruebas de servicio registran entre 20,1 GB (8K, 1 petición) y 41,9 GB (64K, 8 peticiones) de pico. Las evaluaciones con 250.000 tokens de salida alcanzaron 81,7 GB de pico.
- Mac recomendadas: las pruebas se hicieron en una Mac Studio con chip M5 Ultra y 256 GB de memoria unificada; para cargar el checkpoint y sostener contexto largo se necesita un equipo con 64 GB o más, y 96-128 GB para las cargas de evaluación descritas. No se proporcionan datos para chips M1-M4, ni para GPUs NVIDIA (el formato MLX no es directamente ejecutable en CUDA) ni para GPUs de consumo convencionales.
- Despliegue: oMLX v0.8.6rc2 con el cargador de esta arquitectura, con la opción `trust_remote_code` activada por petición (el modelo trae tokenizer y processor personalizados del repositorio base) y la opción de offload de la tabla n-gram a SSD. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Rendimiento esperado: entre 91 y 221 tok/s de salida con un solo flujo según el prompt sea de 64K u 8K, y hasta 358 tok/s con 8 peticiones en paralelo sobre 8K; prefill entre 7.100 y 9.600 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ2.7e-ngram-mtp (este) | 35B totales / 3B activos (nominales, no verificados) | No disponible | No evaluado en este nivel | Apache 2.0 | MLX, solo Apple silicon |
| Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp | 35B totales / 3B activos (nominales) | No disponible | GPQA Diamond 84,3 %, LiveCodeBench v6 57,1 %, SimpleQA 9,0 % | Apache 2.0 | MLX, 63,4 GB |
| Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp | 35B totales / 3B activos (nominales) | No disponible | No disponible | Apache 2.0 | MLX, 55,5 GB |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos (nominales) | No disponible | No disponible | Apache 2.0 | Formatos del repositorio base |
| Qwen/Qwen4-35B-A3B (origen) | 35B totales / 3B activos (nominales) | No disponible | No disponible | No disponible | No disponible |

Para modelos de otras familias comparables en tamaño o tarea: no disponible en la información proporcionada.

## Limitaciones y advertencias
- Los niveles cuantizados distintos de oQ4e no tienen evaluación publicada; no hay datos que cuantifiquen la pérdida de calidad de oQ2.7e frente a oQ4e ni frente al modelo base.
- El evaluador advierte de ruido relevante: pasadas repetidas de builds comparables difieren varios puntos, y los recuentos de parámetros no están verificados.
- Las puntuaciones de GPQA y LiveCodeBench tienen cortes por límite de tokens (8 de 198 y 24 de 175 respectivamente), contabilizados como fallo.
- El conocimiento factual es débil en la única medición disponible: 9,0 % en SimpleQA sin herramientas ni búsqueda. Debe evitarse su uso como fuente de hechos sin verificación externa.
- No se declara lista de idiomas; no hay base para asumir calidad multilingüe ni español verificado.
- Licencia Apache 2.0 heredada del modelo base, con texto incluido en LICENSE; la ficha final solo remite a la model card del base para uso previsto y limitaciones, que no están detalladas aquí.
- Dependencia de un runtime concreto: solo probado con oMLX v0.8.6rc2 y requiere `trust_remote_code`. Fuera de Apple silicon no hay vía de ejecución documentada.
- El peso de la tabla n-gram (aproximadamente 26 GB) domina el tamaño del repositorio; sin activar el offload a SSD, la memoria necesaria crece de forma notable.
- Es un cuantizado de pesos sin ajuste posterior; no corrige sesgos, alucinaciones ni limitaciones del modelo base, cuyos datos de entrenamiento y gobernanza no están disponibles.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.7e-ngram-mtp
- Modelo base (ajuste fino): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo origen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador oMLX: https://github.com/jundot/omlx
- Otros niveles: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp
- Otros niveles: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp
- Otros niveles: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp

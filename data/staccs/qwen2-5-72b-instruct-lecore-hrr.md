# staccs/Qwen2.5-72B-Instruct-lecore-hrr

## Resumen

Qwen2.5-72B-Instruct-lecore-hrr es un experimento de investigación publicado por el usuario staccs sobre el modelo Qwen2.5-72B-Instruct de Alibaba. No se trata de un modelo nuevo entrenado desde cero, sino de un conjunto de tensores de compuerta (5,4 MB en `hrr_gates.pt`) que sustituyen la atención completa del modelo base por una atención híbrida de ventana deslizante (W=256) más un estado recurrente HRR (holographic reduced representation) con compuertas. El objetivo es conseguir memoria de decodificación O(1) respecto a la longitud de contexto, eliminando la caché KV que crece con el contexto.

El autor declara explícitamente que es un trabajo en progreso y que no es un modelo utilizable: la recuperación de passkey falla, aunque sí está verificada la afirmación de memoria constante (un estado de atención fijo de 3,3 MB). Los pesos base de Qwen2.5-72B-Instruct permanecen sin modificar (0 bits alterados); solo se entrenaron las compuertas nuevas por destilación del propio mecanismo de atención del modelo base.

La relevancia es metodológica más que práctica: publica el código, el kernel Triton y los registros de entrenamiento para que el experimento sea reproducible. La evidencia del autor en un modelo pequeño emparejado (lecore-303m-rerun) muestra que la atención gated-HRR es un 41,5% peor en pérdida de validación, lo que cuantifica el coste real en calidad de la memoria constante barata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen2.5-72B-Instruct con atención sustituida por HRRSWAAttention (ventana deslizante W=256 + estado recurrente HRR con compuertas) |
| Parametros totales | 72B (modelo base); las compuertas HRR entrenadas ocupan 5,4 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de atención de 256 tokens; el estado recurrente es de memoria constante (3,3 MB) independiente del contexto |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other (pesos base de Qwen2.5-72B-Instruct; solo se entrenaron las compuertas HRR) |
| Formato de pesos | safetensors (modelo base) y `hrr_gates.pt` (compuertas entrenadas, formato PyTorch) |

## Arquitectura y entrenamiento

La modificación sustituye la atención completa de cada capa por un módulo `HRRSWAAttention(old, cfg, window=256)` que combina una softmax de ventana deslizante fija de 256 tokens con un estado recurrente basado en representaciones holográficas reducidas (HRR) y compuertas. El estado de atención resultante es de tamaño fijo (3,3 MB), de modo que la memoria de decodificación es O(1) en la longitud de contexto en lugar de crecer con la caché KV. El módulo está en `code/hrr_swa.py` y el kernel de escaneo en Triton en `code/gated_scan_triton.py`, que según el autor es unas 10 veces más rápido que el bucle en Python y reduce el consumo de 75 a 42 GB.

El entrenamiento es una destilación por conocimiento (KD) desde la atención original del propio modelo base, que actúa como profesor, hacia los nuevos parámetros HRR (theta, beta, hnorm, mix). Solo se entrenan esos parámetros nuevos; los pesos base no se tocan. Según `train_log.json`: 450 pasos, 0,92 M de tokens vistos, 384 tok/s, 40,1 minutos de reloj, pérdida KD mediana de los últimos 10 pasos registrados de 0,0683 y mínimo de 0,0364. El autor advierte que la pérdida es ruidosa y que la mediana de los últimos 10 pasos es la métrica comparable.

## Capacidades

- Generación de texto: hereda la arquitectura y los pesos del modelo base Qwen2.5-72B-Instruct, pero el autor indica que el modelo sustituido no es utilizable todavía (falla la recuperación de passkey).
- Memoria de decodificación constante: el estado de atención es de 3,3 MB independientemente de la longitud de contexto, lo que es la afirmación verificada del experimento.
- Destilación reproducible: se publican las compuertas entrenadas, el driver de entrenamiento, el módulo de atención y el kernel Triton.
- Idiomas: solo se declara inglés (`en`).
- Tool calling, agentes, visión, audio y modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre atención de memoria constante: el repositorio sirve para reproducir el experimento de sustituir la atención completa por un híbrido ventana + HRR y medir el coste en calidad frente al ahorro de memoria.
- Estudio de destilación de mecanismos de atención: el driver `code/bigjob.py` muestra cómo usar la atención original como profesor y entrenar solo los parámetros nuevos, un patrón reutilizable en otros modelos.
- Evaluación de kernels Triton para escaneo con compuertas: `code/gated_scan_triton.py` documenta una implementación de escaneo gated unas 10 veces más rápida que el bucle en Python, útil como referencia para implementaciones propias.
- Análisis del compromiso memoria-calidad: los datos de lecore-303m-rerun (41,5% peor en pérdida de validación) permiten estudiar cuantitativamente el precio de la memoria constante barata antes de invertir en producción.
- Docencia y divulgación: el conjunto de ficheros pequeños (compuertas de 5,4 MB, código de pocos KB, registro de entrenamiento de 3,3 KB) facilita explicar atención híbrida, HRR y destilación con un caso real.
- Verificación de integridad de pesos: el ecosistema Qwencoin/Leanify del autor incluye circuitos residentes en pesos para comprobaciones SHA-256, útil para auditar la cadena de custodia de artefactos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son los del entrenamiento y la comparación del autor en un modelo pequeño emparejado:

| Metrica | Valor |
|---|---|
| Pasos de entrenamiento | 450 |
| Tokens vistos | 0,92 M |
| Throughput | 384 tok/s |
| Tiempo de reloj | 40,1 min |
| Perdida KD, mediana ultimos 10 pasos | 0,0683 |
| Perdida KD, minimo | 0,0364 |
| Estado de atencion (memoria) | 3,3 MB constante |
| Validacion lecore-303m-rerun, softmax | 3,1902 (4,6025 bits/byte) |
| Validacion lecore-303m-rerun, gated-HRR | 4,5138 (6,5120 bits/byte); 41,5% peor |

## Requisitos de hardware

- VRAM para el modelo base de 72B: no disponible en la información proporcionada; depende de la cuantización, que no se detalla.
- GPU recomendadas: no disponible. El autor menciona servir con vLLM (`vllm serve`) y un runner `uvx qwencoin run` que ajusta RAM/VRAM automáticamente, pero no especifica GPU.
- Cabe en GPU de consumo: no disponible. El modelo base de 72B excede la VRAM de las GPU de consumo habituales en precisión completa; no se confirma ningún escenario concreto.
- Opciones de despliegue: vLLM, el runner `qwencoin` (vía `uvx` o script de arranque) y la API compatible con OpenAI `/v1` alojada en aichat.fyi.
- Latencia y throughput: 384 tok/s durante el entrenamiento; no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria de atencion | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen2.5-72B-Instruct-lecore-hrr | 72B (base) + compuertas HRR | ventana 256 + estado recurrente | 3,3 MB constante | other | trabajo en progreso, no utilizable |
| Qwen2.5-72B-Instruct | 72B | 128K tokens (según el modelo base) | cache KV que crece con el contexto | licencia de Qwen | disponible y estable |
| staccs/lecore-303m-rerun | 303M | no disponible | constante (gated-HRR) | no disponible | evidencia de investigación |
| staccs/lecore-hrr-gpt2 | GPT-2 pequeño | no disponible | constante (gated-HRR) | no disponible | evidencia de investigación |

## Limitaciones y advertencias

- El autor declara que es un trabajo en progreso y que no es un modelo utilizable: la recuperación de passkey falla.
- La evidencia del propio autor en un modelo pequeño muestra un 41,5% peor pérdida de validación con gated-HRR frente a softmax, lo que indica un coste real en calidad.
- Solo se declara soporte de inglés; no hay datos sobre otros idiomas.
- La licencia es "other" y remite a la del modelo base Qwen2.5-72B-Instruct; conviene revisar las condiciones de uso comercial del modelo base antes de cualquier uso derivado.
- El repositorio incluye material promocional del ecosistema Qwencoin/Leanify del autor (servicios alojados, verificación de circuitos) que no forma parte del modelo y debe evaluarse por separado.
- No hay benchmarks publicados del modelo sustituido; cualquier afirmación de rendimiento en tareas reales carece de respaldo en la información disponible.
- La pérdida de destilación es ruidosa entre pasos y se dispara en lotes difíciles; la mediana de los últimos 10 pasos es la única métrica comparable según el autor.
- Riesgo de alucinación y sesgos: no disponibles para este checkpoint; no se han evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-hrr
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Evidencia del operador en modelo pequeño: https://huggingface.co/staccs/lecore-303m-rerun
- Write-ups y benchmarks del gemelo pequeño: https://huggingface.co/staccs/lecore-hrr-gpt2
- Chat alojado: https://aichat.fyi/?model=staccs/Qwen2.5-72B-Instruct-lecore-hrr
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Qwen2.5-72B-Instruct-lecore-hrr
- Colección Qwencoin Universal Models: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Leanify-1-Kernel: https://huggingface.co/staccs/Leanify-1-Kernel
- Verificador de circuitos en navegador: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Código fuente: https://github.com/staccdotsol/qwencoin

# staccs/Qwen3-32B-lecore-hrr

## Resumen

Qwen3-32B-lecore-hrr es un experimento de investigación publicado por el usuario staccs (no vinculado al equipo oficial de Qwen) que sustituye la atención completa de Qwen3-32B por un mecanismo híbrido de ventana deslizante más un estado recurrente basado en representaciones holográficas reducidas (HRR) con compuertas entrenadas. El objetivo declarado es conseguir memoria de decodificación O(1) respecto a la longitud de contexto, eliminando la caché KV que crece linealmente. El repositorio no contiene los pesos del modelo base (que se descargan aparte), sino únicamente las compuertas entrenadas (4,3 MB) y el código que las produce.

El autor indica explícitamente que el modelo **no es funcional todavía**: la recuperación de passkey falla, de modo que la sustitución de atención no conserva la capacidad de recuperar información del contexto. Lo verificado es la propiedad de memoria constante (3,3 MB de estado de atención fijo) y que la destilación no modifica ningún peso base. Se publica para hacer reproducible el experimento y no perder el checkpoint, no como artefacto listo para producción.

La relevancia es metodológica: cuantifica el coste de calidad de la memoria constante. En un experimento pareado a 303M parámetros y 1B tokens, la variante gated-HRR obtiene una pérdida de validación un 41,5 % peor que softmax (4,5138 frente a 3,1902; 6,5120 frente a 4,6025 bits/byte). Es material para investigadores que evalúan alternativas a la caché KV, no para despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-32B) con atención sustituida por ventana deslizante softmax (W=256) + estado recurrente gated-HRR |
| Parametros totales | 32 000 millones (modelo base Qwen3-32B); las compuertas entrenadas suman 4,3 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana local de 256 tokens; el estado recurrente es de longitud ilimitada en teoría) |
| Tipos de cuantizacion | no disponible (el repo solo publica compuertas en `hrr_gates.pt`, no pesos cuantizados) |
| Idiomas soportados | en (según model card) |
| Licencia | apache-2.0 |
| Formato de pesos | `hrr_gates.pt` (PyTorch); pesos base en safetensors vía Qwen/Qwen3-32B |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3-32B intacto y reemplaza cada capa de atención por `HRRSWAAttention(old, cfg, window=256)`: una softmax de ventana deslizante fija de 256 tokens combinada con un estado recurrente gated-HRR que comprime el historial en un vector de tamaño constante. El estado de atención resultante ocupa 3,3 MB independientemente de la longitud de contexto, frente a una caché KV que crece con ella. El kernel de escaneo está implementado en Triton (`gated_scan_triton.py`), lo que según el autor multiplica por 10 la velocidad frente al bucle en Python y reduce el consumo de 75 a 42 GB.

El entrenamiento es destilación por KD: se carga una copia del modelo, se congela la atención original como profesor y se entrenan únicamente los nuevos parámetros (theta, beta, hnorm, mix). El registro (`train_log.json`) reporta 1.060 pasos, 2,17 millones de tokens vistos, 606 tok/s, 59,8 minutos de reloj, pérdida KD mediana de los últimos 10 pasos registrados de 0,0611 y mínimo de 0,0355. No se mencionan RLHF ni DPO. La pérdida es ruidosa entre pasos y el autor advierte que la mediana de los últimos 10 es la cifra comparable.

## Capacidades

- El modelo **no es funcional**: la recuperación de passkey falla, por lo que no puede considerarse que conserve las capacidades de contexto largo de Qwen3-32B.
- Generación de texto: heredada del base en teoría, pero no validada tras la sustitución de atención.
- Razonamiento, código y matemáticas: no evaluados en este checkpoint.
- Tool calling / function calling: no evaluado; depende de que la sustitución preserve el comportamiento del base, lo cual no está demostrado.
- Agentes y razonamiento multi-paso: no evaluado.
- Multilingüe: la model card declara solo `en`; el multilingüismo de Qwen3-32B no se ha verificado tras el swap.
- Memoria constante: capacidad verificada (estado de atención fijo de 3,3 MB).
- No incluye visión ni audio.

## Casos de uso

- Investigación sobre alternativas a la caché KV: sirve como artefacto reproducible para estudiar el compromiso entre memoria constante y calidad, cargando las compuertas con `convert()` y comparando la pérdida KD con la del profesor.
- Reproducción de experimentos de destilación de atención: el driver `code/bigjob.py` documenta el flujo completo (profesor congelado, alumno híbrido, subida de compuertas al Hub), útil para replicar el método en otros tamaños.
- Benchmarking de kernels Triton: `gated_scan_triton.py` puede evaluarse de forma aislada para medir throughput y consumo de memoria del escaneo con compuertas frente a implementaciones en Python.
- Estudio del coste de calidad de HRR: el par pareado de `staccs/lecore-303m-rerun` permite analizar la degradación (41,5 % peor en pérdida de validación) antes de invertir en modelos mayores.
- Docencia y divulgación: ejemplo concreto de por qué la memoria O(1) no es gratuita en calidad, con números publicados y código abierto.
- No se recomienda ningún caso de uso en producción: el propio autor indica que el checkpoint no es utilizable y la recuperación de información del contexto falla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son los de entrenamiento y el experimento pareado a 303M:

| Metrica | Valor |
|---|---|
| Pasos de destilacion | 1.060 |
| Tokens vistos | 2,17 M |
| Throughput de entrenamiento | 606 tok/s |
| Tiempo de reloj | 59,8 min |
| Perdida KD (mediana ultimos 10) | 0,0611 |
| Perdida KD (minimo) | 0,0355 |
| Perdida de validacion, gated-HRR (303M/1B tokens) | 4,5138 (6,5120 bits/byte) |
| Perdida de validacion, softmax (303M/1B tokens) | 3,1902 (4,6025 bits/byte) |
| Degradacion relativa | 41,5 % peor |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint; el modelo base Qwen3-32B en FP16 requiere aproximadamente 64 GB, y en cuantizaciones de 4 bits en torno a 18-20 GB, pero no se han publicado mediciones del modelo con la atención sustituida.
- El autor reporta que el kernel Triton reduce el consumo de 75 a 42 GB durante el entrenamiento, cifra que no equivale a los requisitos de inferencia.
- GPU recomendadas: no disponible; por tamaño del base, cabría esperar A100 80 GB o H100 para FP16, y RTX 4090 (24 GB) solo con cuantización agresiva, sin verificación publicada.
- Despliegue: la model card menciona `vllm serve` y `uvx qwencoin run`, pero al no ser un modelo funcional estas instrucciones no garantizan una inferencia correcta.
- Latencia y throughput: solo se publica el throughput de entrenamiento (606 tok/s); no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria de atencion | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3-32B-lecore-hrr | 32B (base) + 4,3 MB de compuertas | ventana 256 + estado recurrente | O(1), 3,3 MB | apache-2.0 | experimental, no funcional |
| Qwen/Qwen3-32B | 32B | no disponible en esta ficha | cache KV lineal | apache-2.0 | produccion |
| staccs/lecore-303m-rerun | 303M | no disponible | O(1) | no disponible | evidencia pareada del metodo |
| staccs/lecore-hrr-gpt2 | GPT-2 (tamano no disponible) | no disponible | O(1) | no disponible | benchmark de juguete del metodo |

La comparación relevante es con el propio Qwen3-32B sin modificar: este checkpoint no iguala su calidad y no debe tratarse como sustituto. Frente a otras alternativas de memoria constante (Mamba, atención lineal), no hay comparación publicada en la información disponible.

## Limitaciones y advertencias

- **No es un modelo utilizable**: el autor lo declara work in progress y confirma que la recuperación de passkey falla.
- Pérdida de calidad demostrada: en el experimento pareado, gated-HRR es un 41,5 % peor en pérdida de validación que softmax.
- Ventana local de solo 256 tokens; la información fuera de esa ventana depende por completo del estado recurrente, que no ha demostrado retenerla.
- Idiomas: la model card declara únicamente inglés; el comportamiento multilingüe del base no está verificado tras el swap.
- Riesgo de alucinación: no evaluado, pero la pérdida de recuperación de contexto lo hace previsiblemente alto en tareas que requieran memoria.
- Licencia apache-2.0 sobre las compuertas; los pesos base se rigen por la licencia de Qwen/Qwen3-32B, que debe consultarse por separado.
- El repositorio incluye componentes promocionales (Qwencoin, Leanify/1, enlaces a servicios externos) ajenos al modelo en sí; deben tratarse con cautela y no como aval técnico.
- No hay benchmarks estándar ni evaluaciones de seguridad publicadas.
- Uso comercial: técnicamente permitido por la licencia, pero desaconsejado por la ausencia de validación funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-hrr
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Evidencia pareada del operador (303M): https://huggingface.co/staccs/lecore-303m-rerun
- Benchmarks de juguete y mediciones de huella: https://huggingface.co/staccs/lecore-hrr-gpt2
- Repositorio de código: https://github.com/staccdotsol/qwencoin
- Colección Qwencoin Universal Models: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Leanify/1: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Leanify-1-Kernel: https://huggingface.co/staccs/Leanify-1-Kernel
- Verificador de circuitos en navegador: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Chat alojado (servicio externo del autor): https://aichat.fyi/?model=staccs/Qwen3-32B-lecore-hrr

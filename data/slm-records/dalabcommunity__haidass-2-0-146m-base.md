# SLM-Records/DALabCommunity__Haidass-2.0-146M-Base

## Resumen

Haidass 2.0 146M Base es un modelo de lenguaje causal de 146 millones de parámetros publicado por DALabCommunity bajo el identificador de hub SLM-Records. Se trata de un checkpoint de preentrenamiento puro (no instruido) obtenido tras 413.896 pasos sobre un corpus de 264.000 millones de tokens en inglés, partiendo de inicialización aleatoria y sin promediado de checkpoints ni fusión de modelos.

El modelo emplea una arquitectura decoder-only derivada del diseño de Boris-2 de OpenCerebral, con innovaciones concretas: normalización de query y key, RoPE parcial sobre la mitad de cada cabeza de atención, una puerta sigmoide aprendida por cabeza y una conexión residual desde los valores de atención de la primera capa. Su contexto nativo es de 2.048 tokens y el vocabulario es bilingüe (36.864 entradas, con 4.096 slots reservados para chino aunque el preentrenamiento no incluyó texto en chino).

Es relevante ahora porque documenta un caso poco frecuente de preentrenamiento abierto de un modelo pequeño sobre datos públicos decontaminados (ClimbMix, FineMath-3plus y UltraData-Math-L3), con evaluaciones zero-shot reproducibles y un hermano instruct-tuned derivado directamente de este checkpoint. Por su tamaño encaja en GPU de consumo y sirve como referencia para estudiar modelos de escala SLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con qk_norm, RoPE parcial (0,5), head gate sigmoide y value residual; tablas de búsqueda de bigramas y trigramas persistentes |
| Parámetros totales | 146.420.938 elementos (145.952.188 parámetros entrenables + 468.750 buffers int64 de N-gramas); embeddings de entrada y salida atados |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens nativos (max_position_embeddings=2048, rope_theta=10000.0) |
| Tipos de cuantización | No disponible (el repo solo publica safetensors; la evaluación publicada se hizo en CPU FP32) |
| Idiomas soportados | Inglés (preentrenamiento); tokenizador bilingüe con slots reservados para chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño de repo 0,6 GB) |
| Biblioteca y dependencias | transformers con código personalizado (trust_remote_code); requiere torch==2.14.1 y transformers==5.15.0; use_cache=False en generación con Transformers 5.x |
| Tokenizador | 36.864 entradas, con separación de números en dígitos individuales |

## Arquitectura y entrenamiento

La arquitectura es un decoder-only clásico modificado sobre el diseño del decodificador de Boris-2 (OpenCerebral), con definición en PyTorch bajo licencia Apache-2.0 cargada directamente desde el repositorio. Los cambios respecto al diseño upstream son cuatro: normalización de query y key en la atención, rotación posicional aplicada solo al 50 % de cada cabeza (partial_rope_frac=0.5), una puerta sigmoide aprendida por cabeza de atención y una conexión residual que arrastra los valores de atención de la primera capa a capas posteriores. Además, el modelo incorpora tablas de búsqueda de bigramas y trigramas (468.750 buffers enteros de 64 bits) reconstruidas específicamente para Haidass, lo que explica que el recuento de elementos totales (146.420.938) supere al de parámetros entrenables (145.952.188).

El preentrenamiento consumió 264.000 millones de tokens procedentes exclusivamente de tres corpus públicos en inglés, decontaminados: ClimbMix (84,81 %), FineMath-3plus (7,87 %) y UltraData-Math-L3 (7,32 %), sin texto en chino. Se excluyeron los splits de entrenamiento y validación de benchmarks, ejemplos sintéticos de ArithMark y se aplicó cribado por coincidencia exacta y aproximada frente a benchmarks. El run arrancó desde pesos aleatorios y finalizó en el paso 413.896 sin promediado de checkpoints ni merging. No se documenta uso de RLHF, DPO ni SFT en este checkpoint.

## Capacidades

- Generación de texto causal autoregresiva en inglés a partir de un prompt.
- Modelado de lenguaje puro y puntuación de secuencias (perplejidad, likelihood por token).
- Razonamiento matemático y aritmético básico, favorecido por la composición del corpus (7,87 % FinMath y 7,32 % UltraData-Math) y por el benchmark ArithMark.
- Tokenización numérica dígito a dígito, útil para tareas aritméticas y de conteo.
- Capacidad plurilingüe limitada: el tokenizador reserva 4.096 entradas para chino, pero el preentrenamiento fue solo en inglés.
- Ventana de contexto de 2.048 tokens para tareas de continuación y clasificación de secuencias cortas.
- No soporta tool calling, function calling ni comportamiento de agente: al ser un checkpoint base sin ajuste por instrucciones, no hay formato de chat ni parada por diálogo.
- No dispone de modo pensamiento, visión, audio ni decodificación especulativa documentada.
- Los N-gramas de bigramas y trigramas están integrados en el modelo como buffers persistentes, por lo que operan en inferencia junto con la atención.

## Casos de uso

- Investigación sobre modelos de escala SLM: sirve como línea base reproducible de 146M parámetros con un protocolo de preentrenamiento y evaluación documentado, útil para comparar arquitecturas o datos de entrenamiento.
- Preentrenamiento continuo y dominio específico: al ser un base checkpoint con embeddings atados y contexto de 2.048 tokens, es un punto de partida económico para adaptar a un dominio concreto (legal, técnico, código) en GPU de consumo.
- Ajuste fino instruccional propio: el propio autor publica un hermano Instruct derivado de este checkpoint, lo que demuestra que es una base válida para SFT y DPO; se puede replicar el proceso con datasets privados.
- Experimentos de arquitectura NLP: las modificaciones (qk_norm, RoPE parcial, head gate, value residual) permiten aislar el efecto de cada cambio frente a un decoder estándar del mismo tamaño.
- Generación de continuaciones y scoring de corpus: útil para calcular perplejidad y filtrar corpus (por ejemplo, comparar calidad de datasets matemáticos con estadísticas de likelihood por token).
- Evaluación de benchmarks zero-shot en CPU: la model card documenta ejecución en FP32 sobre CPU con LM Evaluation Harness, de modo que el modelo se puede evaluar en máquinas sin GPU como parte de pipelines de validación.
- Tareas didácticas de aritmética y razonamiento numérico: el tokenizador dígito a dígito y el entrenamiento con UltraData-Math encajan en prototipos de cálculo con cadena de pasos, siempre sobre ventanas de hasta 2.048 tokens.

## Benchmarks y rendimiento

Evaluación zero-shot publicada por el autor (LM Evaluation Harness 0.4.12, Transformers 5.15.0, CPU FP32, 0-shot, métrica acc_norm):

| Benchmark | Precisión normalizada (%) |
|---|---:|
| HellaSwag | 50,23 |
| ARC-Easy | 61,87 |
| ARC-Challenge | 33,36 |
| PIQA | 72,14 |
| ArithMark-3 | 52,30 |

Métricas adicionales:

| Benchmark | Perplejidad | Precisión (%) |
|---|---:|---:|
| LAMBADA (OpenAI) | 20,09 | 41,80 |

ArithMark-3 se evaluó con el evaluador independiente bencharithmark-3.py sobre 1.000 ítems en CPU FP32. ArithMark-4.0 es privado y lo evalúan los mantenedores de OpenSLM de forma independiente. No hay comparación publicada frente a otros modelos de 146M en la información disponible.

## Requisitos de hardware

- VRAM estimada: en FP32 los 145,95M de parámetros ocupan unos 580 MB de pesos más buffers y activaciones; en BF16/FP16 bajaría a unos 290 MB; una cuantización a 8 bits rondaría 150 MB y a 4 bits unos 75 MB. El repo pesa 0,6 GB, coherente con el almacenamiento en FP32.
- GPU recomendadas: el modelo cabe holgadamente en cualquier GPU con 2-4 GB de VRAM, incluidas GTX 1650, RTX 3050, RTX 3060, RTX 4060 y RTX 4090; también en iGPU con más de 4 GB asignados.
- Cabe en GPU de consumo sin reservas: por tamaño, se puede ejecutar con batches razonables en una única GPU consumer.
- Opciones de despliegue: transformers con trust_remote_code (vía oficial documentada, requiriendo torch==2.14.1 y transformers==5.15.0 y use_cache=False en generación). No hay GGUF ni repositorio oficial de Ollama o llama.cpp publicado; serían necesarias conversiones externas, y la arquitectura personalizada (qk_norm, head gates, value residual, buffers N-grama) complica esas conversiones. vLLM y TGI no están documentados para esta arquitectura custom.
- Latencia y throughput: no publicados. Con 146M de parámetros en FP32 sobre CPU la inferencia es viable para evaluaciones por lotes; en GPU la generación debería ser interactiva, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Relevancia |
|---|---:|---:|---|---|
| Haidass 2.0 146M Base | 145,95M entrenables (+468.750 buffers N-grama) | 2.048 | Apache-2.0 | Checkpoint base con evaluación zero-shot publicada |
| DALabCommunity/Haidass-2.0-146M-Instruct | misma base | 2.048 (se asume, no disponible en el README citado) | No disponible en la información proporcionada | Hermano instruido derivado de este checkpoint; documentado por el autor |
| Boris-2 (opencerebral/Boris-2) | No disponible | No disponible | Apache-2.0 (definición adaptada por Haidass) | Diseño de decoder upstream del que Haidass adapta implementación y configuración |
| Modelos SLM de ~135-160M | No disponible | hasta 2.048 | variable | No hay datos de comparación en la información proporcionada |

Otros modelos de referencia del mismo rango (p. ej. variantes de la familia Pythia de 160M o SmolLM de 135M) no aparecen en la información proporcionada, por lo que no se ofrece tabla comparativa con sus cifras.

## Limitaciones y advertencias

- Solo inglés: el preentrenamiento excluyó texto en chino y no se documenta rendimiento en otros idiomas, pese a las entradas reservadas en el tokenizador.
- Contexto corto: 2.048 tokens nativos; no debe usarse para documentos largos ni conversaciones extensas sin estrategias externas de truncado.
- Es un modelo base: no sigue instrucciones, no respeta formatos de chat y no tiene alineamiento por RLHF o DPO; no es apto para chat de usuario sin un ajuste previo.
- Sin filtrado de seguridad documentado: al ser preentrenamiento sobre corpus públicos, puede reproducir contenido sesgado o tóxico; no hay datos de evaluaciones de sesgo.
- Riesgo de alucinación elevado, esperable en un 146M sin alineamiento y con contexto de 2K; los resultados de HellaSwag (50,23 %) y ARC-Challenge (33,36 %) indican rendimiento cerca de azar en tareas de conocimiento y razonamiento complejo.
- Dependencia de código personalizado: requiere trust_remote_code y versiones muy concretas (torch==2.14.1, transformers==5.15.0); futuras versiones pueden romper la carga.
- use_cache=False obligatorio en generación con Transformers 5.x, lo que empeora la latencia respecto a generación con caché.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones, con obligación de conservar avisos de licencia y NOTICE; la definición de modelo adapta la implementación de Boris-2 (OpenCerebral), por lo que conviene revisar el NOTICE antes de redistribuir.
- Uso de N-gramas: los buffers bigrama/trigrama son parte del estado del modelo; cualquier portabilidad o cuantización debe preservarlos o reproducir su comportamiento.
- Sin verificación externa: el modelo tiene 0 descargas y 0 likes en el hub y fue creado el 2026-12-31; no hay evidencia independiente de su calidad más allá de los números de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/DALabCommunity__Haidass-2.0-146M-Base
- Modelo hermano instruct: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Instruct
- Diseño de decoder upstream (Boris-2): https://huggingface.co/opencerebral/Boris-2
- Repositorio de licencia y avisos citados en la model card: LICENSE y NOTICE dentro del propio repositorio
- Evaluador de ArithMark-3: bencharithmark-3.py (mencionado en la model card; sin URL directa en la información proporcionada)

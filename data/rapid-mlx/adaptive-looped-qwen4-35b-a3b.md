# rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B

## Resumen

Adaptive-Looped-Qwen4-35B-A3B es un sidecar de inferencia que añade escalado adaptativo de profundidad latente (test-time latent depth scaling) sobre el modelo base Qwen4-35B-A3B, un MoE de 35B parámetros totales y 3B activos desarrollado por Qwen. Lo publica el usuario rapid-mlx bajo licencia Apache 2.0 y no modifica ni duplica los pesos del modelo base: en su lugar, un pequeño módulo de 23,9 MB (11,75M parámetros) aprende a repetir el núcleo de razonamiento intermedio (capas L12..27) un número variable de veces por token, de modo que el mismo checkpoint puede ejecutarse con 40, 56 o 72 capas efectivas según la dificultad del token.

El mecanismo se apoya en la arquitectura híbrida del base: 40 capas con atención GatedDeltaNet y QSA en proporción 3:1 y Hyper-Connections de 4 flujos. El sidecar incluye un WorkspaceEntry y varios CrossPassMixers en las salidas QSA de L15, L19, L23 y L27, y decide la profundidad con un síndrome de residuo por pares de Hyper-Connection que no requiere router auxiliar ni parámetros adicionales en tiempo de inferencia. El resultado son dos modos: Adaptive Fast Gear (T entre 1 y 3, media en torno a 2,05-2,19 pasadas) y Max-Depth Gear (T=3 fijo, 72 capas efectivas con caché de solo 40 capas).

La relevancia del modelo está en que mejora métricas de razonamiento y código sobre el base sin reentrenar los 35B de pesos y con un coste de memoria adicional nulo en pesos base: +4,45 pp en AIME 2024 con -21,4 % de tokens think en modo Max-Depth, +7,78 pp en AIME 2024 con presupuesto ajustado de 8k en Adaptive Gear, y +6,66 pp en LiveCodeBench v6 en Max-Depth. Está pensado para despliegues en vLLM, SGLang y Transformers sobre GPU NVIDIA, con una variante MLX de 4 bits para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención GatedDeltaNet + QSA (3:1) y Hyper-Connections de 4 flujos; sidecar de bucle latente adaptativo sobre las capas L12..27 |
| Parametros totales | 35B en el modelo base; 11,75M adicionales en el sidecar (23,9 MB) |
| Parametros activos | 3B (MoE del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (base Qwen4-35B-A3B-FP8) y 4-bit MLX en la variante para Apple Silicon |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (base); sidecar de 23,9 MB con plugins out-of-tree para vLLM y SGLang; variante MLX 4-bit empaquetada |
| Capas del base | 40 (12 + 16 del núcleo de razonamiento + 12) |
| Capas efectivas | 40 (T=1), 56 (T=2) o 72 (T=3) |
| Núcleo de bucle | L12..27 (16 capas) |
| Puntos de mezcla cruzada | L15, L19, L23, L27 (QSA-exit CrossPassMixers) |
| Umbrales del síndrome | tau_p1 = 2,536153; tau_p2 = 2,607781 |
| Memoria de caché en Max-Depth | 40 capas comprometidas en lugar de 72 (-66,7 % en capas medias) |
| Librería declarada | vLLM (también SGLang y Transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parámetros totales y 3B activos, con 40 capas y una atención híbrida que combina GatedDeltaNet (atención lineal recurrente) y QSA en proporción 3:1, más Hyper-Connections de 4 flujos que mantienen cuatro residuos paralelos a lo largo de la red. Sobre esa estructura, el sidecar introduce un bucle latente sobre las 16 capas centrales (L12..27): en cada pasada adicional se reinyectan los estados del workspace mediante un WorkspaceEntry y se mezclan las salidas QSA en L15, L19, L23 y L27 con CrossPassMixers específicos. El sidecar tiene 11,75M parámetros y 23,9 MB, y se entrena de forma calibrada para no alterar los pesos congelados del base (cero deriva, cero LoRA, cero GB extra de VRAM en pesos base).

La decisión de profundidad por token se toma con un síndrome de residuo por pares de Hyper-Connection, calculado en float32 a la salida del núcleo (L27): s = 4 - (1/4)·||Σ u_a||² con a de 0 a 3, en el rango [0, 4]. Si el síndrome queda por debajo de tau_p1 el token sale con T=1; entre tau_p1 y tau_p2 con T=2; por encima, con T=3. No hay router aprendido ni parámetros adicionales en inferencia. En Max-Depth Gear se fija T=3 y solo se comprometen los estados KV, el indexador QSA y los estados recurrentes de GatedDeltaNet de la pasada 1 (commit_p1), lo que reduce la caché de capas medias un 66,7 %. El autor no detalla en la información disponible el volumen de tokens de entrenamiento del sidecar ni la composición exacta del dataset de calibración.

## Capacidades

- Generación de texto y razonamiento multi-paso con profundidad de cómputo adaptativa por token.
- Razonamiento matemático de nivel olimpiada (AIME 2024) y matemáticas de competición con presupuesto de tokens ajustable.
- Síntesis de código algorítmico competitivo (LiveCodeBench v6) y generación de código en Python sujeta a tests estrictos (HumanEval+).
- Razonamiento científico de nivel doctorado en física, química y biología (GPQA-Diamond).
- Ingeniería de software con múltiples librerías (BigCodeBench-Hard).
- Modo de pensamiento con etiquetas think, con reducción de tokens de razonamiento en varios benchmarks (-21,4 % en AIME 2024 Max-Depth, -22,4 % en MATH-500).
- Dos marchas de ejecución conmutables en tiempo de inferencia desde el mismo checkpoint: Adaptive Fast Gear (T variable) y Max-Depth Gear (T=3).
- Compatibilidad con vLLM, SGLang y Transformers mediante plugins out-of-tree, y con MLX 4-bit en Apple Silicon.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático de competición con control de coste: en Adaptive Fast Gear el modelo mantiene 85,56 % en AIME 2024 con un presupuesto de 12k tokens y sube a 87,78 % en Max-Depth, útil para pipelines de verificación de soluciones donde conviene gastar cómputo solo en los pasos difíciles.
- Generación de código algorítmico en producción: con Max-Depth Gear alcanza 68,33 % en LiveCodeBench v6 (+6,66 pp sobre el base), adecuado para asistentes de programación que resuelven problemas de estructuras de datos y algoritmos con tests automáticos.
- Evaluación científica asistida: 81,31 % en GPQA-Diamond en Adaptive Gear con -10,2 % de tokens think, apropiado para herramientas de revisión de hipótesis o preguntas de nivel doctorado donde el presupuesto de razonamiento importa.
- Generación de código con verificación estricta: 89,02 % en HumanEval+ con 164 suites de test, útil en pipelines de CI/CD que ejecutan tests unitarios generados o corregidos por el modelo antes de fusionar.
- Despliegue en clústeres con presupuesto de VRAM ajustado: el sidecar reutiliza los pesos FP8 existentes de Qwen4-35B-A3B sin re-descarga de 60 GB y sin VRAM adicional en pesos base, lo que facilita adoptarlo en infraestructura ya existente con vLLM o SGLang.
- Servicio local en Apple Silicon: la variante 4-bit MLX permite servir el modelo con un solo comando en 34,1 GB de memoria unificada, útil para prototipado y demos en portátiles o estaciones Mac.
- Reducción de coste de razonamiento en cargas mixtas: con una media de T entre 2,05 y 2,19, el modo Adaptive reparte cómputo entre tokens triviales (T=1) y tokens difíciles (T=3), lo que baja el coste medio frente a forzar siempre la profundidad máxima.
- Ajuste fino de agentes con presupuesto de tokens: la reducción de tokens think en MATH-500 (-22,4 % a igual precisión) permite encajar más pasos de razonamiento en ventanas de contexto limitadas.

## Benchmarks y rendimiento

Evaluaciones del autor con prompts idénticos, decodificación greedy y cero timeouts, comparando el base Qwen4-35B-A3B-FP8 (T=1) con las dos marchas del sidecar.

| Benchmark | Dominio | Base T=1 (40L) | Adaptive Gear | Max-Depth T=3 (72L) | Mejor ganancia |
|---|---|---|---|---|---|
| AIME 2024 (avg@3, 12k) | Matemáticas olimpiada | 83,33 % (4.795 tok think) | 85,56 % (T̄=2,05; 4.437 tok) | 87,78 % (3.769 tok, -21,4 %) | +4,45 pp y -21,4 % tok think |
| AIME 2024 (avg@3, 8k) | Matemáticas presupuesto ajustado | 73,33 % | 81,11 % | 77,78 % | +7,78 pp |
| LiveCodeBench v6 (dev60, 8k) | Algoritmos competitivos | 61,67 % (37/60) | 63,33 % (38/60, T̄=2,19) | 68,33 % (41/60) | +6,66 pp |
| GPQA-Diamond (198 items, 8k) | Física/química/biología PhD | 80,30 % (159/198) | 81,31 % (161/198, -10,2 % tok) | 76,77 % (152/198) | +1,01 pp |
| HumanEval+ (164 suites) | Generación de código | 88,41 % (145/164) | 89,02 % (146/164) | 89,02 % (146/164) | +0,61 pp |
| MATH-500 (dev100) | Razonamiento matemático | 74,00 % (851 tok think) | 74,00 % (660 tok, -22,4 %) | 74,00 % (-22,4 % tok) | -22,4 % tok think a igual precisión |
| BigCodeBench-Hard (148 tareas) | SWE multi-librería | 24,32 % (36/148) | 22,30 % (33/148) | 22,97 % (34/148, -5,8 % tok) | Dentro del ruido de 2 tareas |

Distribución de pasadas por token en Adaptive Gear: en AIME 2024 (T̄=2,12) el 34,2 % de tokens sale en T=1, el 20,0 % en T=2 y el 45,8 % ejecuta T=3; en LiveCodeBench v6 (T̄=2,19) los porcentajes son 30,3 %, 20,3 % y 49,4 % respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que el sidecar no añade GB extra de VRAM en pesos base y que reutiliza los pesos FP8 de Qwen4-35B-A3B sin re-descarga de 60 GB. La variante MLX 4-bit requiere 34,1 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: no disponibles en la información proporcionada; el repo declara soporte para vLLM, SGLang y Transformers sobre GPU NVIDIA.
- ¿Cabe en GPU consumer?: no disponible. El tamaño del base (35B totales, 3B activos) y la variante FP8 sugieren que no cabe en GPUs consumer de gama media; la variante MLX 4-bit está pensada para Apple Silicon con al menos 34,1 GB de memoria unificada.
- Opciones de despliegue: vLLM (librería declarada), SGLang, Transformers con plugins out-of-tree, y rapid-mlx con MLX 4-bit en Apple Silicon.
- Latencia y throughput estimados: no disponibles. El autor reporta una media de T entre 2,05 y 2,19 en Adaptive Gear, lo que implica entre 1,05 y 1,19 pasadas adicionales por token sobre el núcleo de 16 capas; en Max-Depth son 3 pasadas fijas con caché de 40 capas (-66,7 % en capas medias).

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | AIME 2024 | LiveCodeBench v6 | GPQA-Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Adaptive-Looped-Qwen4-35B-A3B (Max-Depth) | 35B / 3B + 11,75M sidecar | no disponible | 87,78 % (12k) | 68,33 % (8k) | 76,77 % (8k) | Apache 2.0 | Hugging Face (sidecar 23,9 MB + plugins) |
| Adaptive-Looped-Qwen4-35B-A3B (Adaptive) | 35B / 3B + 11,75M sidecar | no disponible | 85,56 % (12k) / 81,11 % (8k) | 63,33 % (8k) | 81,31 % (8k) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base, T=1) | 35B / 3B | no disponible | 83,33 % (12k) / 73,33 % (8k) | 61,67 % (8k) | 80,30 % (8k) | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-FP8 (base cuantizado) | 35B / 3B | no disponible | mismo harness que base T=1 | mismo harness | mismo harness | Apache 2.0 | Hugging Face (Qwen) |

El autor advierte que los modelos frontera en la nube y los modelos abiertos de escala servidor (176B-552B) suelen reportar sus puntuaciones con presupuestos de 32k-64k tokens de razonamiento, mientras que las cifras de esta ficha se miden con topes de 8k/12k en un solo dispositivo, por lo que la comparación directa con esos modelos no es equivalente. No se dispone de comparativas con otros modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El sidecar es un complemento de inferencia, no un modelo independiente: requiere los pesos de Qwen/Qwen4-35B-A3B o Qwen/Qwen4-35B-A3B-FP8 y los plugins out-of-tree de vLLM o SGLang para funcionar.
- En BigCodeBench-Hard el modelo queda dentro del ruido (22,30 %-22,97 % frente a 24,32 % del base), por lo que no hay mejora demostrada en tareas SWE multi-librería.
- En GPQA-Diamond el modo Max-Depth rinde peor que el base (76,77 % frente a 80,30 %); el autor recomienda Adaptive Gear para razonamiento científico.
- Los umbrales tau_p1 y tau_p2 están calibrados sobre un conjunto concreto; no se documenta en la información disponible su robustez fuera de los benchmarks reportados.
- Los resultados se han medido con topes de 8k/12k tokens y decodificación greedy; no hay datos de rendimiento con sampling, temperaturas altas ni contextos largos.
- No se han publicado datos de sesgos, alucinación, idiomas soportados ni longitud de contexto en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, que también es Apache 2.0 según los tags.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB, lo que sugiere que el sidecar se distribuye aparte de los pesos base.
- La variante MLX 4-bit en Apple Silicon implica cuantización adicional y no se han publicado sus métricas de benchmarks en la información disponible.

## Enlaces

- Repositorio principal (sidecar NVIDIA): https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B
- Variante MLX 4-bit para Apple Silicon: https://huggingface.co/rapid-mlx/Adaptive-Looped-Qwen4-35B-A3B-4bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base cuantizado FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper, blog o demo adicionales: no disponible en la información proporcionada.

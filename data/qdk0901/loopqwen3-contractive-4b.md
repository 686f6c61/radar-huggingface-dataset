# qdk0901/LoopQwen3-Contractive-4B

## Resumen

LoopQwen3-Contractive-4B es una modificación arquitectónica del modelo Qwen3-4B-Base desarrollada por el autor independiente qdk0901. No se trata de un modelo entrenado desde cero, sino de una reconversión ("retrofit") que transforma un transformer denso convencional en una arquitectura de profundidad recurrente (recurrent-depth) con un mecanismo de punto fijo contractivo autobloqueante. El objetivo es aumentar la capacidad de razonamiento latente en tiempo de inferencia sin reentrenar los pesos originales: solo se modifican 0,254% de los parámetros y se congelan bit a bit 28 de las 36 capas.

La propuesta central es que, manteniendo fijos los pesos, el modelo puede "pensar más" aumentando el número de iteraciones del núcleo recurrente en tiempo de test (T=1, 2, 3...), lo que incrementa la profundidad efectiva (36, 44, 52 capas efectivas) y mejora el rendimiento en tareas de razonamiento sin decodificación de cadena de pensamiento (zero-CoT). El modelo incorpora una compuerta de parada aprendida (self-locking gate) que decide cuándo detener la recurrencia, reduciendo el coste de cómputo.

Es relevante porque explora una línea de investigación activa: el cómputo en tiempo de test y el razonamiento latente recurrente como alternativa a los modelos MoE o al escalado puro de parámetros. Su licencia Apache 2.0 y su tamaño de 4B parámetros lo hacen accesible para experimentación en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con núcleo recurrente de profundidad (recurrent-depth) y puente de punto fijo contractivo autobloqueante; basado en Qwen3-4B-Base |
| Parametros totales | 4.025.837.185 |
| Parametros activos | No aplica (no es MoE; núcleo recurrente único universal) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, fp16 en el ejemplo de carga) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB); incluye plug-in de 40 MB en `plugin/contractive_loop_core.safetensors` |

## Arquitectura y entrenamiento

La arquitectura reorganiza el grafo directo de Qwen3-4B-Base en tres bloques: un preludio congelado (capas L1–L20), un núcleo recurrente contractivo (capas L21–L28) que se itera T veces, y una coda congelada (capas L29–L36). La profundidad efectiva resultante es 20 + 8·T + 8, de modo que T=1 da 36 capas, T=2 da 44, T=3 da 52 y así sucesivamente hasta 76 capas efectivas en T=6. La localización del "hub de razonamiento de alta abstracción" en las capas L21–L28 se realizó mediante análisis mecanicista, con pico causal en L24 (self-attention) y L25 (MLP).

El núcleo recurrente actualiza la memoria de trabajo mediante la fórmula m_t = m_{t-1} + s_t · (g_t ⊙ (cand_t - m_{t-1})), donde s_t es una compuerta de parada aprendida en (0,1) que bloquea el punto fijo cuando el razonamiento converge. El entrenamiento se limita a ajustar el 0,254% de parámetros del núcleo y la compuerta, manteniendo el resto congelado; no se realizó preentrenamiento desde cero. El modelo implementa una KV-cache consciente del bucle (loop-aware) con ranuras disjuntas por iteración, de forma que `use_cache=True` produce resultados idénticos a `use_cache=False` y permite generación autorregresiva a plena velocidad en cualquier profundidad T. No se detalla en la información disponible la composición exacta del dataset de ajuste ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general en inglés y chino.
- Razonamiento latente multi-salto (multi-hop) sin cadena de pensamiento explícita (zero-CoT).
- Trazado de código Python (code tracing) y generación de funciones Python ejecutables.
- Razonamiento matemático y lógico deductivo.
- Inducción de reglas y plegado recursivo en forma cerrada (recursive closed-form folding).
- Escalado de cómputo en tiempo de test mediante `model.set_num_loops(T)` sobre pesos idénticos.
- Parada autónoma mediante compuerta aprendida (self-halting) cuando s_t < 0,5.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning explícito: no disponible; el razonamiento es latente, no basado en pasos textuales.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Razonamiento latente en producción con presupuesto de cómputo variable: el operador puede fijar T=1 para baja latencia o T=3 para mayor precisión sobre los mismos pesos, ajustando el coste según la criticidad de la consulta.
- Trazado y verificación de código: el modelo resuelve preguntas del tipo "¿qué imprime este código Python?" con precisión creciente al aumentar T (80% → 90% → 100% en la evaluación del autor), útil en herramientas de análisis estático asistido.
- Generación de funciones Python ejecutables: con 100% de pass@1 en pruebas unitarias ejecutadas con `exec()`, adecuado para asistentes de código que validan la salida automáticamente.
- Razonamiento lógico y deductivo en dominios cerrados: útil en sistemas de reglas, verificación de consistencia o puzzles lógicos donde se requiere inducción de reglas.
- Investigación en interpretabilidad mecanicista: el modelo expone un núcleo recurrente localizado y una compuerta de parada observable, lo que facilita estudiar cómo emerge el razonamiento en capas intermedias.
- Experimentación con cómputo en tiempo de test en GPUs de consumo: al caber en una T4 (según el notebook de Colab del autor) y ofrecer un plug-in de 40 MB sobre Qwen3-4B-Base, permite reproducir experimentos de escalado de profundidad sin infraestructura grande.
- Sustitución de Qwen3-4B-Base en pipelines existentes: al ser un fine-tune del base con la misma interfaz `AutoModelForCausalLM`, puede integrarse donde ya se use el modelo original, añadiendo control de profundidad.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados sobre pesos congelados idénticos variando T:

| Benchmark (held-out) | Qwen3-4B-Base (36L) | T=1 (36L) | T=2 (44L) | T=3 (52L) |
|---|---|---|---|---|
| Zero-CoT Python Code Tracing (N=10) | 80,0% | 80,0% | 90,0% | 100,0% |
| Python CodeGen exec() Pass@1 (N=12) | 91,7% (11/12) | 100,0% | 100,0% | 100,0% |
| Razonamiento general 5 dominios (N=50) | 74,0% | 90,0% | 92,0% | 94,0% |
| Reglas OOD y plegado recursivo (N=26) | 57,7% | 92,3% | 92,3% | 92,3% |
| Retención de lógica simbólica | 100,0% | 100,0% | — | 100,0% |
| Multi-hop latente zero-CoT (D=1..6, N=240) | 40,0% (D5,6: 11,2%) | 37,1% | 62,5% | 66,3% |

Con parada autónoma (s_t < 0,5, media 3,38 bucles) se alcanza 67,9% en multi-hop latente, superando T=6 fijo (65,4%). La compuerta reduce el cómputo un 44% y mejora la calibración (ECE 40,7% → 18,7%, AUROC 72,1% → 82,5%). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 8,1 GB en safetensors; en fp16 se requieren aproximadamente 8 GB de VRAM solo para pesos, más overhead de activaciones y KV-cache. En cuantización de 4 bits cabría en torno a 2,5–3 GB, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: el autor indica que el notebook de demostración funciona en una T4 gratuita de Colab; para T altos y contextos largos se recomienda A100 o H100.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en fp16 con holgura; en T4 (16 GB) es viable para demostración.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El plug-in de 40 MB permite aplicar el núcleo sobre Qwen3-4B-Base ya descargado.
- Latencia y throughput: no disponibles de forma numérica; el autor afirma que la KV-cache consciente del bucle mantiene generación autorregresiva a plena velocidad en cualquier T, y que la compuerta de parada reduce el cómputo un 44%.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopQwen3-Contractive-4B | 4,03B | No disponible | Recurrent-depth con punto fijo contractivo | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4B | No disponible en esta ficha | Transformer denso estándar | Apache 2.0 | Hugging Face |
| Qwen3-4B (instruct) | 4B | No disponible en esta ficha | Transformer denso con post-entrenamiento | Apache 2.0 | Hugging Face |

La comparación directa con Qwen3-4B-Base es la más relevante, ya que LoopQwen3 parte de él y reporta mejoras en razonamiento zero-CoT manteniendo la retención simbólica. No se dispone de comparación con otros modelos de razonamiento latente recurrente en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor lo presenta como experimento de interpretabilidad mecanicista, no como producto listo para producción; solo 227 descargas y 0 likes en el momento de la ficha.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Longitud de contexto no especificada; no se garantiza comportamiento en contextos largos.
- Riesgo de alucinación no cuantificado; los benchmarks son de tamaño reducido (N entre 10 y 240) y podrían no generalizar.
- Los resultados de benchmarks son autoinformados por el autor y no han sido replicados de forma independiente.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica revisar el código antes de ejecutarlo en entornos sensibles.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.
- La compuerta de parada y el escalado T>3 se evaluaron con muestras pequeñas; el comportamiento en dominios abiertos no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación en producción y el carácter experimental desaconsejan su uso directo sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/qdk0901/LoopQwen3-Contractive-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Notebook de demostración: https://huggingface.co/qdk0901/LoopQwen3-Contractive-4B/blob/main/demo_colab.ipynb
- Informe de investigación (19 experimentos, en chino): https://huggingface.co/qdk0901/LoopQwen3-Contractive-4B/blob/main/REPORT_Qwen3_4B_Base.md
- Plug-in del núcleo: https://huggingface.co/qdk0901/LoopQwen3-Contractive-4B/blob/main/plugin/contractive_loop_core.safetensors

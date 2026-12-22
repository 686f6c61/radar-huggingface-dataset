# oahzxl/LoopRes-Qwen3-1.7B

## Resumen

LoopRes-Qwen3-1.7B es un checkpoint experimental de tipo transformer con bucles (*looped transformer*) construido sobre Qwen/Qwen3-1.7B-Base y publicado por el autor oahzxl, asociado al repositorio de código NUS-HPC-AI-Lab/LoopRes. La idea central es aplicar un bloque de capas decodificadoras varias veces por token en lugar de una sola pasada: un preludio se ejecuta una vez, un núcleo de capas se repite bajo residuales de atención por bloques con claves estáticas entrenadas, y una coda lee el último paso.

En concreto, este checkpoint ejecuta 3 pasos de bucle sobre las capas 7-21, organizadas en 2 bloques de 7 capas, donde cada lectura alcanza los bloques del paso anterior. Se entrenó durante 12.000 pasos con secuencias de 16k tokens sobre las respuestas de Qwen3-8B del dataset oahzxl/LoopRes-Qwen3-SFT. El modelo tiene 1.721.009.152 parámetros y está pensado para generación de texto conversacional en inglés.

Su relevancia radica en que demuestra que aumentar la profundidad efectiva mediante bucles de capas mejora de forma notable el razonamiento matemático y la generación de código frente a un SFT del mismo modelo base entrenado con los mismos datos a un solo paso, manteniendo el tamaño de 1,7B parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer): preludio, núcleo de capas repetido y coda; residuales de atención por bloques con claves estáticas |
| Parámetros totales | 1.721.009.152 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 16k tokens; el ejemplo de uso genera hasta 32.768 tokens nuevos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LoopRes-Qwen3-1.7B parte de Qwen/Qwen3-1.7B-Base y sustituye el recorrido lineal por un esquema con bucles: un preludio se ejecuta una vez, un núcleo de capas decodificadoras se aplica 3 veces por token (capas 7-21 en 2 bloques de 7 capas) y una coda extrae la representación del último paso. Los residuales de atención por bloques emplean fuentes con claves estáticas entrenadas que se leen mediante queries aprendidas de bucle y de contenido; cada lectura alcanza los bloques del paso anterior. La innovación técnica principal es, por tanto, el mecanismo de atención residual entre pasos del bucle, que permite reutilizar pesos y aumentar la profundidad efectiva sin aumentar los parámetros.

El entrenamiento se realizó durante 12.000 pasos con secuencias de 16k tokens sobre las respuestas de Qwen3-8B del dataset LoopRes-Qwen3-SFT. No se indica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento adicionales, ni la composición detallada del dataset más allá de su origen.

## Capacidades

- Generación de texto conversacional en inglés mediante plantilla de chat.
- Razonamiento matemático: el ejemplo de la model card resuelve problemas de aritmética modular y los benchmarks muestran mejoras en AIME, AMC, OlympiadBench y MATH-500.
- Generación de código: evaluado con HumanEval+ y MBPP+.
- Modo de razonamiento con etiquetas think, activable mediante `enable_thinking=True` en la plantilla de chat.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el bucle interno de capas no equivale a razonamiento agéntico.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Visión o audio: no disponible.

## Casos de uso

- Resolución de problemas matemáticos competitivos: el modelo está entrenado y evaluado en AIME, AMC y OlympiadBench, con mejoras de hasta 13 puntos porcentuales sobre el SFT equivalente; es adecuado para prototipos de tutores matemáticos o generación de soluciones paso a paso con etiquetas think.
- Generación de código asistida: con resultados de 75,5 % en HumanEval+ (base) y 79,4 % en MBPP+ (base), puede usarse en tareas de autocompletado y generación de funciones en pipelines de desarrollo, aunque requiere el paquete `loopres` para cargarse.
- Investigación sobre arquitecturas con bucles: es un caso de estudio reproducible para comparar profundidad efectiva frente a número de parámetros, con código y dataset públicos.
- Evaluación de técnicas de razonamiento largo: el ejemplo de la model card genera hasta 32.768 tokens nuevos, lo que permite experimentar con cadenas de razonamiento extensas en un modelo de 1,7B parámetros.
- Fine-tuning experimental para dominios específicos: al estar bajo licencia MIT y sobre una base Qwen3, se puede adaptar a tareas de razonamiento numérico o código en inglés.
- Benchmarking de infraestructura de inferencia: útil para medir el coste de los bucles de capas (3 pasos sobre 14 capas) frente a un transformer estándar del mismo tamaño en GPUs de consumo.
- Educación e investigación académica: el repositorio NUS-HPC-AI-Lab/LoopRes y el paper asociado permiten reproducir el entrenamiento y estudiar el mecanismo de residuales de atención por bloques.

## Benchmarks y rendimiento

Resultados publicados en la model card, con 32.768 tokens nuevos, temperatura 0,6, top-p 0,95 y top-k 20. La columna SFT corresponde a Qwen3-1.7B-Base entrenado con los mismos datos a un solo paso.

| Benchmark | Muestras | SFT | LoopRes |
|---|---|---|---|
| AIME 2025 | 16 | 13,8 | 26,9 |
| AIME 2026 | 16 | 10,8 | 21,7 |
| AMC 2023 | 16 | 46,7 | 61,3 |
| OlympiadBench | 1 | 43,6 | 53,0 |
| MATH-500 | 1 | 73,8 | 82,2 |
| HumanEval+ (base/plus) | 4 | 62,7 / 57,6 | 75,5 / 71,2 |
| MBPP+ (base/plus) | 2 | 64,4 / 55,4 | 79,4 / 67,3 |

No se han publicado resultados de benchmarks frente a otros modelos de la misma categoría en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,72B parámetros, en fp16 rondaría unos 3,5 GB de pesos más la caché KV para contextos de hasta 32k tokens, y en cuantizaciones de 4-8 bits podría reducirse por debajo de 2 GB, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en fp16 para contextos moderados, y en GPUs de datacenter (A100, H100) para contextos largos.
- Cabe en consumer GPU: previsiblemente sí, aunque no hay datos oficiales de memoria ni de latencia.
- Opciones de despliegue: requiere el paquete `loopres` del repositorio NUS-HPC-AI-Lab/LoopRes para registrar el tipo de modelo `loopres` en transformers; no se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI, y el formato GGUF no está disponible.
- Latencia y throughput estimados: no disponible; el bucle de 3 pasos sobre 14 capas incrementa el coste de cómputo por token respecto a un transformer estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopRes-Qwen3-1.7B | 1,72B | no disponible (entrenado a 16k) | MATH-500 82,2; HumanEval+ 75,5 | MIT | Hugging Face, requiere paquete `loopres` |
| Qwen3-1.7B-Base (SFT de referencia) | 1,72B | no disponible | MATH-500 73,8; HumanEval+ 62,7 | MIT (según base) | Hugging Face |
| Qwen3-1.7B-Base | 1,72B | no disponible | no disponible en la información | MIT (según base) | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; la única comparación publicada es frente al SFT del mismo modelo base con los mismos datos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado sobre respuestas de Qwen3-8B y solo en inglés, hereda los sesgos de ese modelo y del dataset.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo de 1,7B con razonamiento largo, es esperable que persista en problemas matemáticos y de código.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto oficial no está documentada y el entrenamiento se hizo a 16k tokens, por lo que generar 32k tokens nuevos puede exceder la ventana efectiva.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base Qwen3-1.7B-Base tiene su propia licencia que conviene revisar.
- Caveats para producción: requiere instalar el paquete `loopres` desde el repositorio de GitHub para que transformers reconozca el tipo de modelo; sin él, la carga falla. No hay soporte documentado en servidores de inferencia estándar (vLLM, TGI, llama.cpp), ni pesos GGUF. Los benchmarks tienen pocas muestras (1 a 16), por lo que los resultados tienen alta varianza. El tamaño del repo es de 10,3 GB, mayor de lo esperable para 1,72B parámetros, lo que sugiere la presencia de múltiples checkpoints o artefactos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oahzxl/LoopRes-Qwen3-1.7B
- Paper (arXiv): https://arxiv.org/abs/2611.31094
- Paper en Hugging Face: https://huggingface.co/papers/2611.31094
- Código: https://github.com/NUS-HPC-AI-Lab/LoopRes
- Dataset: https://huggingface.co/datasets/oahzxl/LoopRes-Qwen3-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base

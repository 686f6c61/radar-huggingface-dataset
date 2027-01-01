# SLM-Records/erengz__EV1-3M-Base

## Resumen
EV1-3M-Base es un modelo de lenguaje decoder-only de 2.963.917 parámetros, entrenado desde cero (from scratch) por el autor SLM-Records (erengz). Su propósito es explorar el entrenamiento de modelos de lenguaje muy pequeños en hardware de consumo: se entrenó en una única GPU de portátil (RTX 3050, 6 GB) sobre aproximadamente 4,57B de tokens (4.570.021.888 en total), procedentes de una mezcla de datos generales, matemáticos y aritmética sintética generada por reglas propias del proyecto.

El modelo se distribuye con código personalizado (`trust_remote_code=True`), vocabulario BPE de 4.096 tokens (con los dígitos separados uno por token), contexto de 1.024 posiciones y embeddings atados. Su especialización declarada es la evaluación mediante log-verosimilitudes y tareas aritméticas de formato reducido; la model card advierte explícitamente de que `generate()` no está implementado y que el modelo está pensado para scoring y evaluación.

Es relevante como referencia reproducible de un pipeline completo de preentrenamiento (fases múltiples, optimizador Muon, datos mixtos y descontaminación frente a benchmarks conocidos) ejecutado íntegramente en una GPU de consumo, lo que permite validar metodologías de entrenamiento e incentivar la experimentación en modelos de escala mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con código personalizado (`trust_remote_code=True`), 6 capas, hidden size 192, 4 cabezas de atención, MLP ReLU² (hidden 560), QK-norm, value residual, conexiones skip tipo U-Net, logit softcap 15 |
| Parametros totales | 2.963.917 (786.432 de embeddings + 2.177.485 restantes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (RoPE, base 10.000) |
| Tipos de cuantizacion | No disponible (evaluaciones realizadas en FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | EN (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de 6 capas con hidden size 192, 4 cabezas de atención y un MLP de expansión a 560 dimensiones con activación ReLU². Incorpora varias técnicas habituales de modelos recientes a escala reducida: normalización QK (QK-norm), value residual, conexiones skip tipo U-Net entre capas, logit softcap de 15 y embeddings atados con vocabulario de 4.096 tokens BPE (dígitos separados uno por token). La posición se modela con RoPE de base 10.000 y ventana de 1.024 tokens.

El entrenamiento se realizó desde inicialización aleatoria (sin fusión ni destilación) en fases encadenadas: un preentrenamiento principal de 2,40B de tokens con mezcla general más texto aritmético generado por proyectos propios; una continuación de 1,0B de tokens con documentos generales no vistos y datos matemáticos (OpenMathInstruct-2, orca-math-word-problems-200k, deepmind/math_dataset); cuatro continuaciones de 90M, 90M, 300M y 300M de tokens con re-calentamiento del learning rate a 0,1× del pico; una continuación de control v10 de 300M de tokens (total acumulado ≈4,48B); y un tramo final de 90.013.696 tokens que mezcló ~36M de aritmética nueva, 45M de replay de texto general y 9M de replay aritmético. El optimizador fue Muon para matrices y AdamW para embeddings y escalares. Los datos generales provienen de FineWeb-Edu, Cosmopedia, TinyStories y Wikipedia. Se aplicó descontaminación mediante eliminación de coincidencias de 13-gramas frente a HellaSwag, ARC, PIQA y ArithMark (todos los splits) y se verificó 0 overlap entre la aritmética sintética y ArithMark-3.

## Capacidades
- Producción de log-verosimilitudes para scoring y evaluación (la model card indica que `generate()` no está implementado).
- Puntuación de opciones múltiples y tareas de selección en inglés (ARC-Easy, ARC-Challenge, HellaSwag, PIQA).
- Aritmética de formato corto y problemas verbales sencillos generados por reglas, con respuestas con unidad (por ejemplo, " 42 cents.").
- Comprensión limitada de texto en inglés a nivel de documentos cortos (ventana de 1.024 tokens).
- Sin soporte declarado de tool calling, function calling, uso de agentes, visión, audio, razonamiento multi-paso ni modo de pensamiento; la model card no lo documenta.
- Capacidades multilingües: únicamente inglés.

## Casos de uso
- Evaluación de pipelines de preentrenamiento en escala mínima: usar el modelo para validar de extremo a extremo una receta (Muon, QK-norm, logit softcap, fases de continuación) en una sola GPU de consumo antes de escalar, mediante sus scripts de scoring en FP32.
- Investigación en tokenización de aritmética: el vocabulario de 4.096 BPE con dígitos separados hace del modelo una bancada reproducible para estudiar cómo afecta la segmentación de números a la exactitud en AritMark-3 y en problemas de dos pasos.
- Prototipado de scorers léxicos y de perplejidad: integrar los log-verosimilitudes en pipelines de filtrado de datos (por ejemplo, selección de documentos por puntuación de modelo tipo FineWeb-Edu) dentro de un entorno educativo o de investigación.
- Detección de fugas de benchmarks: servir de referencia controlada en estudios de descontaminación, comparando resultados frente a modelos con ensuciamiento documentado, gracias a que el autor verifica 0 candidatos de 13-gram en ArithMark-3.
- Educación en IA: proyecto pedagógico para explicar desde los datos (mix general + matemáticas) hasta los lead-in de fases, con reproducibilidad completa en RTX 3050 (6 GB) o equivalente.
- Estudio de la degradación por fine-tuning continuado: la tabla de comparación del autor (AritMark-3 pública baja -15,20 pp mientras los sets locales suben +24/+28 pp) permite analizar sobreajuste o especialización con datos sintéticos.

## Benchmarks y rendimiento

Los datos proceden del `model-index` declarado por el autor (0-shot; `acc_norm` para HellaSwag, ARC y PIQA; `acc` para ArithMark-3). Las cifras no están verificadas por terceros (`verified: false`).

| Benchmark | Metric | Valor |
|---|---|---|
| ARC-Easy (test) | acc_norm (0-shot) | 31,19% |
| ARC-Challenge (test) | acc_norm (0-shot) | 21,67% |
| HellaSwag (validation) | acc_norm (0-shot) | 27,43% |
| PIQA (validation) | acc_norm (0-shot) | 53,70% |
| ArithMark-3 (train split) | acc (0-shot) | 63,60% |

La model card añade además las métricas `acc` para los mismos cuatro benchmarks (HellaSwag 27,08%; ARC-Easy 30,72%; ARC-Challenge 16,98%; PIQA 55,28%) y el siguiente análisis de comparación antes/después de la última continuación de 90,013,696 tokens:

| Test | Baseline (ckpt_v10c9155.pt) | Tras entrenar (ckpt_v10c2747.pt) | Cambio |
|---|---:|---:|---:|
| ArithMark-3 pública | 78,80% | 63,60% | -15,20 pp |
| Conjunto de desarrollo local | 31,40% | 56,91% | +25,51 pp |
| Test local reservado (3.200 preguntas) | 34,97% | 59,00% | +24,03 pp |
| Tres temas de dos pasos en test local (568 preguntas) | 26,23% | 54,58% | +28,35 pp |

Los conjuntos locales son evaluaciones sintéticas creadas por el autor.

## Requisitos de hardware
- 2,96M de parámetros: en FP32 ocupa aproximadamente 12 MB de memoria para pesos (más activaciones), por lo que cabe de sobra en cualquier GPU de consumo, iGPU e incluso CPU.
- GPU recomendadas: no requiere GPU dedicada; el propio autor lo entrenó en una RTX 3050 (6 GB). Para inferencia basta con RTX 4090, RTX 3050, GPUs integradas o CPU. No se documenta entrenamiento en A100/H100 porque el proyecto no los necesita.
- Despliegue: la vía soportada es `transformers` con `trust_remote_code=True` y cálculo de log-verosimilitudes en FP32. La model card no menciona vLLM, llama.cpp, Ollama, TGI ni pesos GGUF, y `generate()` no está implementado.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EV1-3M-Base | 2,96M | 1.024 | Apache 2.0 | Hugging Face (código personalizado) |
| Modelos tipo TinyStories small (aprox. 1-30M) | ~1-30M | 1.024 (típico) | Por modelo | Varios repos públicos |
| SmolLM2-135M | 135M | 2.048 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,49B | 32.768 | Apache 2.0 | Hugging Face |

No se dispone de resultados de estos modelos comparables en los mismo benchmarks en la información proporcionada, por lo que no es posible una comparación numérica de rendimiento.

## Limitaciones y advertencias
- Escala muy reducida (2,96M parámetros): el conocimiento factual y la capacidad de razonamiento están muy acotados; los valores de ARC-Challenge (21,67%) o HellaSwag (27,43%) indican un rendimiento próximo al azar en varias tareas de sentido común.
- `generate()` no está implementado; el modelo está pensado para scoring, no para generación de texto en producción.
- El `acc_norm` reportado no está verificado por terceros (`verified: false`); los datos provienen del autor. Además, ArithMark-3 se evaluó sobre el split `train`, lo que conviene tener en cuenta.
- Idioma: únicamente inglés; no hay soporte multilingüe documentado.
- Dinámica del entrenamiento: la última continuación empeoró la precisión en ArithMark-3 pública en -15,20 pp, lo que indica sensibilidad al dato sintético y riesgo de sobreajuste a distribuciones locales.
- Descontaminación declarada (eliminación de coincidencias de 13-gramas), pero no contrastada externamente.
- Licencia Apache 2.0: permite uso comercial, pero el código personalizado requiere `trust_remote_code=True`, con el riesgo de ejecución de código que ello implica.
- Datasets de origen con licencias mixtas (ODC-By 1.0, CDLA-Sharing-1.0, CC-BY-SA-3.0/GDML, CC-BY-4.0, MIT, Apache 2.0); Apache 2.0 para los pesos no resuelve por sí solo las obligaciones de atribución de los corpus de entrada.
- No se han publicado mediciones de latencia, throughput ni cuantización; no se recomienda asumir rendimiento generativo sin realizar una evaluación propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/erengz__EV1-3M-Base
- Autores/repositorio del proyecto: no disponible (no se encontraron enlaces al repositorio ni al paper en la información proporcionada)

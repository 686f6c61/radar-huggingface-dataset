# NihalGazi/IsoLM-DailyDialog-4L-Narrow

## Resumen

IsoLM-DailyDialog-4L-Narrow es un transformer causal de 4 capas y 14,4 millones de parámetros desarrollado por NihalGazi, derivado de NihalGazi/IsoLM-WT103-Pure-4L y afinado sobre el corpus conversacional ConvLab/dailydialog. Implementa la arquitectura IsoLM (Isotropic Language Model), descrita en el paper arXiv:2612.17062, que sustituye las tablas de embeddings y de salida softmax de tamaño V x d por una variedad semántica contrastiva compartida y blanqueada con ZCA, derivada de google/embeddinggemma-2. El modelo predice direcciones unitarias en la hiperesfera de 768 dimensiones (S^767) en lugar de logits sobre un vocabulario fijo de tokens.

La relevancia de esta variante radica en que contiene cero parámetros léxicos por palabra: el vocabulario puede ampliarse en inferencia con palabras no vistas (zero-shot) o recortarse a un dominio concreto sin reentrenamiento. Esta ficha corresponde a la versión "Narrow", en la que el banco de conceptos se redujo de 38.525 a 21.264 tokens de vocabulario DailyDialog (un 45% menos en la cabeza de salida) sin actualizaciones de gradiente, conservando la transformación (zca_mean, zca_mat) para añadir términos fuera de vocabulario en dispositivo.

El modelo ocupa un repositorio de 0,1 GB, se distribuye con licencia MIT y está pensado para despliegue en dispositivos con recursos limitados, incluidos navegadores mediante ONNX Runtime Web y WebGPU. A fecha de creación (31 de diciembre de 2026) no registra descargas ni "likes" en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 4 capas (d_model=512, n_heads=8, d_ff=1408, RoPE + SwiGLU + RMSNorm, variante "pure_eg2") con cabeza de salida sobre variedad semántica ZCA de embeddinggemma-2 |
| Parametros totales | 14.392.833 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | max_seq_len=272 (evaluación realizada con max_seq_len=256) |
| Tipos de cuantizacion | INT8 (backbone ONNX q8) y FP32 (word_adapter, bias_mlp y banco de conceptos) |
| Idiomas soportados | no disponible (entrenado con wikitext-103 y DailyDialog, ambos en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, geometry.safetensors), ONNX (web/isolm_backbone_q8.onnx, web/word_adapter.onnx), binarios propios (web/bank_pack.bin, web/oov_eg2_pack.bin) |

## Arquitectura y entrenamiento

El backbone es un transformer causal de 4 capas con dimensión de modelo 512, 8 cabezas de atención, dimensión feed-forward de 1408 y una longitud máxima de secuencia de 272. Usa RoPE, SwiGLU y RMSNorm. La diferencia clave frente a un transformer estándar es la cabeza de salida: en lugar de una matriz de embeddings y una proyección softmax de tamaño V x d, el modelo predice direcciones unitarias en S^767 sobre el espacio semántico de google/embeddinggemma-2 blanqueado con ZCA, complementado con un adaptador residual compartido (word_adapter), un prior unigramo condicionado por embedding (bias_mlp) y una escala de logit coseno aprendida. Al no haber parámetros léxicos por palabra, el vocabulario es dinámico: se puede expandir en inferencia o recortar sin reentrenar.

El entrenamiento se organizó en tres etapas. La etapa 1 preentrenó el modelo base NihalGazi/IsoLM-WT103-Pure-4L sobre 10.000.000 tokens de Salesforce/wikitext (wikitext-103-raw-v1) con un vocabulario V=30.000 y un banco de conceptos ZCA en float32. La etapa 2 amplió el vocabulario de forma zero-shot de 30.000 a 38.525 tokens (+8.525 tokens de DailyDialog y de control de turno `<USER>`, `<ASSISTANT>` y `<EOT>`, proyectados mediante la matriz ZCA guardada, con 0 parámetros añadidos) y realizó SFT durante 6 épocas (lr=3e-4, schedule coseno, weight_decay=0.05, pérdida de entropía cruzada enmascarada solo en respuestas del asistente) sobre 11.118 diálogos multiturno de entrenamiento (1.395.556 palabras totales en el dataset; 582.697 tokens objetivo de respuesta del asistente). La etapa 3 recortó el banco de conceptos en tiempo de ejecución de 38.525 a 21.264 tokens de vocabulario DailyDialog sin actualizaciones de gradiente, conservando la transformación (zca_mean, zca_mat) en geometry.safetensors para permitir ampliaciones en dispositivo. El conjunto de validación contiene 1.000 diálogos con 57.009 tokens de evaluación (0,71% OOV) y el de test otros 1.000 diálogos con 56.089 tokens (0,83% OOV).

## Capacidades

- Generación de texto conversacional multiturno en inglés, con marcadores de turno `<USER>`, `<ASSISTANT>` y `<EOT>`.
- Modelado de lenguaje causal general heredado del preentrenamiento en wikitext-103.
- Vocabulario ampliable zero-shot: proyección de palabras no vistas mediante la matriz ZCA guardada y el adaptador word_adapter, sin reentrenar.
- Recorte de vocabulario para dominios estrechos sin cambios en los pesos.
- Cabeza de salida compacta (21.264 conceptos tras el recorte) apta para inferencia en dispositivo.
- Despliegue en navegador con ONNX Runtime Web, WebGPU y backbone cuantizado en INT8.
- Razonamiento de múltiples pasos, tool calling, function calling, matemáticas avanzadas, visión y audio: no disponibles según la información proporcionada.

## Casos de uso

- Asistente conversacional ligero en navegador: el checkpoint incluye un backbone ONNX INT8 y un word_adapter FP32 que ejecutan turnos de diálogo íntegramente en cliente con WebGPU, sin servidor ni coste de API, gracias a los 14,4 millones de parámetros y a los 272 tokens de contexto.
- Atención al cliente de dominio estrecho: el recorte del banco de conceptos a 21.264 tokens reduce un 45% la cabeza de salida, lo que permite alojar el modelo en dispositivos embebidos para respuestas de primer nivel sobre consultas frecuentes.
- Prototipado de diálogo con vocabulario específico de negocio: las palabras nuevas del dominio se proyectan en inferencia con la matriz ZCA, de modo que se puede cubrir terminología propia sin reentrenar el modelo.
- Investigación sobre cabezas de salida sin vocabulario: el modelo sirve como referencia reproducible (pesos, geometry.safetensors y métricas) para estudiar el rendimiento de cabezas basadas en embeddings contrastivos frente a tablas softmax tradicionales.
- Evaluación comparativa en entornos con restricciones de memoria: con 0,1 GB de repositorio y un backbone INT8, es viable ejecutar experimentos de diálogo en portátiles sin GPU dedicada.
- Enseñanza y demostraciones de modelos de lenguaje: la página de proyecto y la demo en navegador permiten ilustrar el funcionamiento de transformers pequeños y de la expansión zero-shot de vocabulario en tiempo real.
- Filtrado y generación de plantillas de respuesta en pipelines de datos: el modelo puede generar continuaciones de diálogo para aumentar datasets de entrenamiento conversacional de bajo coste.

## Benchmarks y rendimiento

Evaluación sobre ConvLab/dailydialog, restringida a tokens de respuesta del asistente sin máscara (max_seq_len=256; palabras raras definidas como 1 <= frecuencia de entrenamiento <= 15):

| Modelo (4L d=512) | Params entrenables | Vocab | Val Loss | Val PPL | Val Rare PPL | Test Loss | Test PPL | Test Rare PPL | Test Top-1 / Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Scratch 4L d=512 (desde cero) | 34,65M | 21.264 | 3,7713 | 43,44 | 21.167,43 | 3,8399 | 46,52 | 19.100,82 | 33,91% / 55,61% |
| IsoLM Pure 4L (desde cero) | 14,39M | 21.264 | 3,8277 | 45,96 | 17.245,82 | 3,9080 | 49,80 | 18.394,54 | 33,42% / 54,87% |
| IsoLM WT103 -> DD SFT (banco completo) | 14,39M | 38.525 | 3,4257 | 30,74 | 4.681,36 | 3,4874 | 32,70 | 4.852,54 | 37,58% / 60,21% |
| IsoLM-DailyDialog-4L-Narrow (este modelo) | 14,39M | 21.264 | 3,4182 | 30,52 | 4.490,80 | 3.4846 | 32,61 | 4.659,68 | 37,58% / 60,20% |

Según la model card, el modelo usa 2,41 veces menos parámetros entrenables que el transformer Scratch 4L d=512 emparejado (14,39M frente a 34,65M), obtiene una perplejidad de test 13,91 puntos inferior (32,61 frente a 46,52), una perplejidad de palabras raras 4,1 veces menor (4.659,68 frente a 19.100,82) y +3,67% de precisión Top-1 en test.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,1 GB; con pesos FP32 (14,4M de parámetros, aproximadamente 58 MB) la inferencia cabe holgadamente en menos de 1 GB de VRAM; la variante ONNX INT8 reduce aún más el backbone.
- GPU recomendadas: cualquiera con soporte de WebGPU para la demo en navegador; en servidor no requiere GPU dedicada, aunque puede ejecutarse en A100, H100 o RTX 4090 sin aprovechar su capacidad.
- GPU de consumo: sí, cabe en cualquier GPU de consumo moderna e incluso en CPU y en dispositivos móviles, dado el tamaño de 14,4M de parámetros.
- Opciones de despliegue: PyTorch (librería declarada en el Hub), ONNX Runtime Web con WebGPU (assets incluidos en web/), y en general runtimes de ONNX; vLLM, llama.cpp, Ollama y TGI no están documentados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento (dialogue DD) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| IsoLM-DailyDialog-4L-Narrow | 14,39M | 272 | Test PPL 32,61; Top-1 37,58% | MIT | Hugging Face (pesos + ONNX) |
| IsoLM WT103 -> DD SFT (banco completo) | 14,39M | 272 | Test PPL 32,70; Top-1 37,58% | MIT | Hugging Face |
| Scratch 4L d=512 (referencia del autor) | 34,65M | 272 | Test PPL 46,52; Top-1 33,91% | no disponible | no disponible |
| IsoLM Pure 4L (desde cero) | 14,39M | 272 | Test PPL 49,80; Top-1 33,42% | MIT | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento usa wikitext-103 y DailyDialog, por lo que puede heredar sesgos presentes en esos corpus.
- Riesgo de alucinación: propio de un modelo de 14,4M de parámetros con solo 10M de tokens de preentrenamiento; la perplejidad de test en DailyDialog es de 32,61, y la de palabras raras supera 4.600, lo que indica un rendimiento muy bajo en términos poco frecuentes.
- El contexto máximo es de 272 tokens, insuficiente para conversaciones largas o documentos.
- Idiomas: únicamente inglés según los datasets indicados; no hay declaración formal de idiomas en el Hub.
- Licencia MIT: permite uso comercial con atribución; el componente base google/embeddinggemma-2 puede tener sus propias condiciones que conviene revisar antes de producción.
- En evaluación hay un 0,83% de tokens fuera de vocabulario en test; las palabras no cubiertas requieren proyección zero-shot y degradan la calidad de la salida.
- El recorte a 21.264 conceptos elimina tokens de Wikipedia; el modelo puede rendir peor en texto general fuera de DailyDialog.
- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni datos de latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NihalGazi/IsoLM-DailyDialog-4L-Narrow
- Modelo base: https://huggingface.co/NihalGazi/IsoLM-WT103-Pure-4L
- Embedding congelado: https://huggingface.co/google/embeddinggemma-2
- Paper: https://arxiv.org/abs/2612.17062
- Código: https://github.com/nihal-gazi/IsoLM
- Demo en navegador y página del proyecto: https://nihal-gazi.github.io/isolm-project-page/
- Dataset de preentrenamiento: Salesforce/wikitext (wikitext-103-raw-v1)
- Dataset de SFT: ConvLab/dailydialog

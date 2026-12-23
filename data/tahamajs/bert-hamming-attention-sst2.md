# tahamajs/bert-hamming-attention-sst2

## Resumen

`bert-hamming-attention-sst2` es un checkpoint de clasificación de sentimiento publicado por el usuario `tahamajs` (con créditos a Hoosha AI y a la librería NeuralOps) que parte de `bert-base-uncased` y sustituye en sus 12 capas el mecanismo de atención softmax cuadrático por una atención denominada `hamming_attention`, de complejidad subcuadrática. El modelo se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE mediante un protocolo de destilación de representaciones en caché ("Cached Representation Distillation Protocol") ejecutado en una única RTX 3090 de 24 GB.

El resultado declarado por el autor es un 89,33 % de accuracy en la partición de validación de SST-2 (872 ejemplos binarios), frente al 91,63 % de su modelo profesor `bert-base-uncased` y al 83,83 % del estudiante antes de la destilación. La relevancia práctica del experimento es metodológica: demuestra que es posible reemplazar la atención cuadrática por una alternativa lineal o cuasi-lineal en un transformer encoder estándar y recuperar casi todo el rendimiento con una destilación breve (215 pasos, 49,4 s) y sin asignar VRAM al profesor.

El repositorio publica únicamente los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB), de modo que los pesos congelados del BERT base se inicializan al vuelo mediante código remoto (`trust_remote_code=True`). Es, por tanto, un artefacto de investigación más que un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (12 capas, encoder transformer) con atención `hamming_attention` subcuadrática en lugar de MHA softmax |
| Parametros totales | 110 M (base `bert-base-uncased`); el repositorio solo almacena los parámetros de atención y la cabeza de clasificación |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de `bert-base-uncased`, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible; los pesos publicados están en FP16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB); requiere `trust_remote_code=True` o la API de NeuralOps |

## Arquitectura y entrenamiento

El modelo reutiliza la topología de `bert-base-uncased` (12 capas de encoder, 110 M de parámetros) pero reemplaza los bloques de multi-head attention softmax por `hamming_attention`, un mecanismo que el autor describe con complejidad operativa efectiva O(N) u O(N log N) frente a O(N²). No se detalla en la model card la formulación matemática exacta del mecanismo ni si emplea hashing, proyecciones binarias o kernels aproximados.

El entrenamiento sigue un protocolo de destilación en dos etapas: alineación de subespacios ocultos (Stage 1) y combinación de KL sobre logits con entropía cruzada de la tarea (Stage 2). El profesor es `bert-base-uncased` y las representaciones se cachean offline, de modo que no ocupa VRAM durante el entrenamiento del estudiante. La ejecución se realizó en una NVIDIA GeForce RTX 3090 (24 GB, Ampere), con 215 pasos de optimización, 49,4 s de duración total, un throughput efectivo de 35 668 tokens/s y un pico de VRAM de 9 193 MB. El conjunto de evaluación es la partición de validación de SST-2 (872 muestras binarias) dentro de GLUE.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo).
- Clasificación de secuencias cortas a medias, heredando el tokenizador WordPiece de `bert-base-uncased`.
- Inferencia con atención subcuadrática, pensada para reducir el coste asintótico en secuencias largas.
- Carga modular: los pesos de atención se aplican sobre el BERT base congelado mediante código remoto o la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito: es exclusivamente un cabezal de clasificación.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo devuelve directamente una etiqueta binaria por secuencia, adecuado para pipelines de moderación o agregación de opiniones donde no se necesita generación.
- Filtrado de comentarios en foros y redes: clasificación rápida de mensajes cortos con un modelo de 110 M y pesos de atención de 55 MB, fácil de desplegar en CPU o GPU de gama media.
- Investigación en atención subcuadrática: sirve como referencia reproducible para comparar `hamming_attention` frente a softmax estándar en una tarea GLUE concreta, con métricas y telemetría de entrenamiento publicadas.
- Docencia y experimentación con destilación de representaciones: el protocolo de caché offline y los 215 pasos de entrenamiento lo convierten en un caso de estudio barato (una sola RTX 3090) para probar técnicas de knowledge distillation.
- Base para ablaciones en eficiencia: al sustituir solo los bloques de atención, permite medir el impacto aislado del cambio de mecanismo sin reentrenar el encoder completo.
- Prototipado de clasificadores de texto con la API de NeuralOps: útil para equipos que ya usan esa librería y quieren cargar el checkpoint con una línea (`load_surgeried_model`).

## Benchmarks y rendimiento

Datos declarados por el autor sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 83,83 % | 89,33 % | +5,50 pp |
| Cross-entropy de validación | 0,2428 | no disponible (sin calibrar) | 0,3275 | no disponible |

Telemetría de entrenamiento: 215 pasos, 49,4 s, 35 668 tokens/s, pico de VRAM de 9 193 MB en RTX 3090. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ronda los 220 MB de pesos (110 M de parámetros), más activaciones; cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: no requiere hardware de gama alta; cualquier RTX 3060 o superior es suficiente. El entrenamiento se realizó en una RTX 3090 con un pico de 9 193 MB.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`neuralops.hub`), o exportación manual a ONNX/TorchScript. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles para inferencia; el throughput de 35 668 tokens/s corresponde al entrenamiento en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Notas |
|---|---|---|---|---|---|
| `tahamajs/bert-hamming-attention-sst2` | 110 M (base) | no disponible | 89,33 % (validación) | MIT | Atención subcuadrática, pesos modulares de 55 MB |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (validación, según el autor) | Apache 2.0 | Atención softmax cuadrática estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % (referencia habitual) | Apache 2.0 | Destilación estándar de BERT, ampliamente usado |

La comparativa con DistilBERT se ofrece como referencia de categoría; los números de DistilBERT no provienen de la información proporcionada y deben verificarse en su model card.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado exclusivamente en inglés.
- Tarea única: es un clasificador binario de sentimiento; no genera texto ni resuelve otras tareas de NLP.
- Brecha de rendimiento: pierde 2,30 puntos de accuracy frente al profesor `bert-base-uncased` (89,33 % frente a 91,63 %).
- Requiere código remoto: la carga con `transformers` exige `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar `modeling_neuralops_bert.py` antes de usarlo en producción.
- Dependencia de la librería NeuralOps: la API alternativa (`load_pretrained_bert`, `load_surgeried_model`) obliga a instalar esa librería.
- Pesos parciales: el repositorio no contiene el BERT base completo; si el código remoto falla o cambia la versión de `bert-base-uncased`, la reconstrucción puede romperse.
- Validación limitada: las métricas proceden de una única partición de validación de 872 ejemplos; no hay evaluación en test ni en otros dominios.
- Sesgos: no se documentan análisis de sesgo; al heredar el encoder de `bert-base-uncased`, es previsible que arrastre los sesgos del corpus original.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas en textos ambiguos o fuera de dominio.
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia (Apache 2.0) que debe respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-hamming-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com

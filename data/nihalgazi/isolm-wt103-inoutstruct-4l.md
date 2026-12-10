# NihalGazi/IsoLM-WT103-InOutStruct-4L

## Resumen

IsoLM-WT103-InOutStruct-4L es un modelo de lenguaje de investigación desarrollado por el usuario NihalGazi, publicado bajo licencia MIT. Se trata de una implementación experimental de la familia IsoLM (Isotropic Language Model), un enfoque que sustituye las matrices de embedding de vocabulario y de proyección softmax aprendidas (habitualmente de dimensión V x d) por una variedad contrastiva compartida y blanqueada con ZCA, derivada de las representaciones congeladas de google/embeddinggemma-2. El objetivo es explorar vocabularios de tamaño cero (zero-shot) y representaciones isotrópicas más eficientes en parámetros.

El modelo concreto es una variante `inout_struct` de 4 capas Transformer con d_model=512, 8 cabezas de atención, d_ff=1408 y un total de 15.672.450 parámetros entrenables. Emplea RoPE, SwiGLU y RMSNorm, y añade adaptadores de entrada/salida de 512 dimensiones junto con 128 overrides estructurales. Fue entrenado sobre WikiText-103 (aproximadamente 10 millones de tokens) con un vocabulario de 30.000 palabras.

Su relevancia es fundamentalmente académica: demuestra que es posible desacoplar el vocabulario del conjunto de pesos entrenables mediante una geometría precalculada, lo que abre la puerta a expansión de vocabulario sin reentrenamiento. No obstante, sus métricas de calidad son modestas (perplejidad de validación de 58,39 y una perplejidad muy elevada en palabras raras), por lo que no está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (4 capas, RoPE + SwiGLU + RMSNorm) |
| Parametros totales | 15.672.450 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only de 4 capas con dimensión de modelo 512, 8 cabezas de atención, dimensión feed-forward de 1408, activación SwiGLU, normalización RMSNorm y codificación posicional rotatoria (RoPE). La innovación principal reside en el módulo IsoLM: en lugar de aprender una matriz de embedding de vocabulario V x d y una matriz de proyección softmax separada, el modelo utiliza una variedad contrastiva compartida y blanqueada con ZCA, construida a partir de las representaciones congeladas de google/embeddinggemma-2. Esta variedad geométrica se guarda junto con la transformación ZCA, lo que permite la expansión zero-shot del vocabulario a palabras fuera del conjunto original (OOV). La variante incluye además adaptadores de entrada/salida de 512 dimensiones y 128 overrides estructurales.

El entrenamiento se realizó sobre WikiText-103 con aproximadamente 10 millones de tokens y un vocabulario de 30.000 palabras. Según los datos reportados por el autor, el pico de VRAM durante el entrenamiento fue de 2,17 GB y el tiempo total de entrenamiento de 2204,6 segundos. No se especifica en la información disponible si se aplicaron técnicas de RLHF, DPO u otras fases de alineación, ni la composición detallada del dataset más allá de WikiText-103.

## Capacidades

- Generación de texto autoregresiva a nivel de palabra (tokenización por palabras, no subpalabras), mediante las funciones `tokenize_words` y `detokenize_words` de la librería `isolm`.
- Modelado de lenguaje con vocabulario de 30.000 entradas y capacidad de expansión zero-shot a palabras fuera de vocabulario gracias a la geometría ZCA guardada.
- Representaciones isotrópicas compartidas entre entrada y salida, lo que reduce el número de parámetros dedicados a embedding y proyección.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (los idiomas soportados no se especifican).
- No se ha documentado modo thinking, visión ni audio.
- Capacidad de generación condicionada por prompt con `model.generate(prompt_ids, max_new_tokens=N)`.

## Casos de uso

- Investigación sobre embeddings isotrópicos: el modelo sirve como banco de pruebas para estudiar cómo afecta el blanqueamiento ZCA y la sustitución de matrices de vocabulario por una variedad contrastiva compartida a la calidad del modelado de lenguaje.
- Experimentos de expansión de vocabulario zero-shot: gracias a la transformación ZCA guardada, se puede evaluar la capacidad del modelo para puntuar palabras OOV sin reentrenamiento, un escenario útil en dominios con jerga técnica emergente.
- Docencia y divulgación: por su tamaño reducido (15,7 M de parámetros) y su bajo requisito de VRAM (2,17 GB en entrenamiento), es adecuado para demostrar arquitecturas Transformer y técnicas de representación en entornos académicos.
- Reproducción de experimentos: el repositorio incluye métricas de entrenamiento (val_loss, ppl, top1_acc, top5_acc) que permiten replicar y comparar variantes de la familia IsoLM.
- Estudio de eficiencia de parámetros: comparar el coste de un vocabulario aprendido frente a una geometría precalculada en modelos de menos de 20 M de parámetros.
- Prototipado de tokenizadores a nivel de palabra: útil para analizar el impacto de la tokenización por palabras frente a subpalabras en tareas de generación controlada.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las métricas de validación reportadas por el autor durante el entrenamiento:

| Metrica | Valor |
|---|---|
| val_loss | 4,0672 |
| Perplejidad (ppl) | 58,39 |
| Perplejidad solo palabras vistas (seen_only_ppl) | 63,29 |
| Perplejidad en palabras raras (rare_ppl) | 12802,52 |
| Top-1 accuracy | 32,71 % |
| Top-5 accuracy | 54,28 % |
| Pico de VRAM en entrenamiento | 2,17 GB |
| Tiempo de entrenamiento | 2204,6 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor reporta 2,17 GB de pico durante el entrenamiento, por lo que la inferencia en fp32 debería caber holgadamente en GPUs de consumo con 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo es compatible con tarjetas de consumo como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, con margen amplio dado su tamaño de 15,7 M de parámetros.
- Opciones de despliegue: la model card solo documenta el uso mediante la librería `isolm` con `IsoLM.from_pretrained(..., device="cuda")`. No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos IsoLM u otros modelos de 15 M de parámetros con vocabulario zero-shot) en la información proporcionada. La comparación con alternativas como GPT-2 small (124 M), TinyLlama (1,1 B) o modelos de embedding como google/embeddinggemma-2 no es directa por diferencias de escala, propósito y tokenización, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Calidad limitada: la perplejidad de validación de 58,39 y la perplejidad en palabras raras de 12.802,52 indican un rendimiento bajo, especialmente en vocabulario poco frecuente.
- Tokenización por palabras: al operar a nivel de palabra con un vocabulario de 30.000 entradas, el manejo de palabras fuera de vocabulario depende de la expansión zero-shot, que puede ser poco fiable.
- Riesgo de alucinación: no evaluado en la información disponible, pero esperable en un modelo de este tamaño y con estas métricas.
- Sesgos conocidos: no documentados; el entrenamiento sobre WikiText-103 puede heredar sesgos del corpus.
- Idiomas soportados: no especificados, lo que impide garantizar un comportamiento multilingüe.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; sin embargo, el modelo base google/embeddinggemma-2 puede tener sus propias condiciones que conviene revisar.
- Contexto máximo: no documentado, lo que limita su uso en tareas que requieran ventanas largas.
- Madurez: modelo con 0 descargas y 0 likes en el momento de la consulta, sin validación externa ni pipeline declarado; no recomendado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NihalGazi/IsoLM-WT103-InOutStruct-4L
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Repositorio del autor en Hugging Face: https://huggingface.co/NihalGazi
- Paper, blog o repositorio de la librería `isolm`: no disponible en la información proporcionada.

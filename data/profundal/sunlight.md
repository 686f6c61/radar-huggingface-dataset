# Profundal/Sunlight

## Resumen

Sunlight es un repositorio de investigación publicado por Profundal que contiene una arquitectura Transformer de tipo Mixture-of-Experts (MoE) dispersa de pequeño tamaño, junto con el código de entrenamiento y los kernels CUDA empleados para entrenarla en una única GPU RTX 5060 Ti de 16 GB. El modelo entrenado con esta arquitectura se denomina Marrow y la configuración activa es `mini32h`, con 707,9 millones de parámetros totales y aproximadamente 76,9 millones activos por token. El checkpoint publicado (`marrow_step2000.pt`) corresponde al paso 2.000 de la ejecución `long1`, que continúa la rama de mezcla de datos C tras unos 1,5 mil millones de tokens vistos.

La relevancia de este lanzamiento es metodológica más que de producto: demuestra que es posible entrenar un MoE disperso con optimizador Muon, tablas de embeddings de n-gramas inyectadas en el flujo residual y kernels CUDA propios (compilados para sm_120 con CUTLASS 3.8) en hardware de consumo. El propio autor advierte que el estado es de investigación y entrenamiento intermedio: los pesos no constituyen un asistente útil, ya que el modelo genera inglés fluido pero comete errores factuales con frecuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (`mini32h`), GQA con RoPE y flex attention |
| Parametros totales | 707,9 M |
| Parametros activos | Aproximadamente 76,9 M por token |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | No disponible (la model card indica que genera ingles fluido) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | PyTorch (`.pt`, fp32) |

Detalles adicionales de la configuracion `mini32h`: anchura d = 640, 12 capas, atencion GQA con 6 cabezas de consulta y 2 de clave/valor, dimension de cabeza 128, feed-forward MoE con 96 expertos, top-8 mas un experto compartido, tablas de embeddings de n-gramas de 134,2 M de parametros inyectadas en el flujo residual, y cabeza de salida con softmax agrupada en dos niveles sobre un vocabulario de 32.768 tokens.

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con atencion de consulta agrupada (GQA) y RoPE, implementada con flex attention. La capa feed-forward es un MoE disperso de 96 expertos con enrutamiento top-8 y un experto compartido adicional. Ademas, se inyectan tablas de embeddings de n-gramas (134,2 M de parametros) directamente en el flujo residual, una tecnica que aporta memoria de secuencias cortas sin aumentar el coste de atencion. La cabeza de salida emplea un softmax agrupado en dos niveles sobre 32.768 tokens.

El entrenamiento usa Muon para las matrices y AdamW para embeddings, normalizaciones y tablas. La variante `mini32x` activa XSA con compuertas (adoptada para ejecuciones futuras, con una mejora de 0,023 en pérdida de validación a 117 M de tokens, una sola semilla). Otras opciones presentes en `sunlight.py` (Peri-LN, memoria product-key, capa de revisión, capas en bucle) están desactivadas por defecto porque no superaron sus pruebas. El checkpoint publicado es el paso 2.000 de la ejecución `long1`, que parte de la rama C de mezcla de datos con unos 1,5 mil millones de tokens acumulados. El rendimiento de entrenamiento con `--fast` en una RTX 5060 Ti es de aproximadamente 31.000 tokens/s con pasos de 16.384 tokens y 13,5 GB de memoria.

## Capacidades

- Generacion de texto en ingles fluido, aunque con fiabilidad factual baja segun el propio autor.
- Razonamiento y conocimiento limitados: MMLU cloze esta en el nivel del azar.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues no disponibles.
- No se documentan modos de pensamiento, vision ni audio.
- Incluye utilidades de evaluacion (`eval_vs.py`) con HellaSwag, PIQA, LAMBADA, ARC, WinoGrande, MMLU cloze y bits per byte.

## Casos de uso

- Investigacion en arquitecturas MoE dispersas: el repositorio permite reproducir y modificar el diseno `mini32h` (top-8 sobre 96 expertos, experto compartido, embeddings de n-gramas) para estudiar el equilibrio entre parametros totales y activos en hardware de consumo.
- Estudio de optimizadores: la implementacion de Muon + AdamW en `optim.py` sirve como referencia para experimentar con optimizadores de matrices en modelos pequenos.
- Desarrollo de kernels CUDA: el directorio `fast/` incluye kernels propios compilados para sm_120 con CUTLASS 3.8, utiles como base para optimizar el entrenamiento en GPUs Blackwell de gama de consumo.
- Evaluacion de tecnicas de memoria: las tablas de embeddings de n-gramas inyectadas en el flujo residual son un mecanismo replicable para dotar de memoria local a modelos con contexto de 4.096 tokens sin ampliar la ventana de atencion.
- Analisis de salud de entrenamiento: `health.py` y `undertow.py` proporcionan comprobaciones de salud durante el entrenamiento, aplicables a otros proyectos de preentrenamiento.
- Experimentos de mezcla de datos: `data.py` implementa un cargador de tokens multi-fuente ponderado, adecuado para estudiar el impacto de distintas mezclas (como la rama C) en el rendimiento zero-shot.
- Linea base para comparativas de escala: con 707,9 M de parametros totales y 76,9 M activos, el modelo sirve como referencia para medir la eficiencia de MoE dispersos frente a modelos densos de tamano comparable.

## Benchmarks y rendimiento

El checkpoint publicado no ha sido evaluado directamente. Los datos mas cercanos corresponden a la rama C tras su decaimiento de tasa de aprendizaje (zero-shot, en porcentaje):

| Modelo | HellaSwag (norm) | PIQA | LAMBADA | ARC-Easy | ARC-Challenge | WinoGrande | MMLU (cloze) |
|---|---|---|---|---|---|---|---|
| Branch C | 30,47 | 60,39 | 26,99 | 44,23 | 19,28 | 52,72 | 24,83 |
| GPT-2 small (124M, 2019) | 31,3 | 63,1 | 33,7 | 43,9 | No disponible | No disponible | No disponible |

El autor senala que MMLU esta en el nivel del azar. No se han publicado resultados de benchmarks del checkpoint `marrow_step2000.pt` en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos en fp32 ocupan aproximadamente 2,8 GB (tamano del repositorio), por lo que la inferencia en fp32 requiere alrededor de 3-4 GB contando activaciones y cache KV para 4.096 tokens.
- GPU recomendadas: el entrenamiento con `--fast` se valido en una RTX 5060 Ti de 16 GB (13,5 GB de uso con pasos de 16.384 tokens). Sin `--fast`, el entrenador funciona en cualquier GPU CUDA reciente.
- Cabe en GPU de consumo: si, la arquitectura se diseno especificamente para entrenar en una RTX 5060 Ti de 16 GB; la inferencia cabe en GPUs de consumo con 4 GB o mas en fp32.
- Opciones de despliegue: el repositorio incluye `infer.py` y `sample.py` para generacion con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras de inferencia. En entrenamiento, aproximadamente 31.000 tokens/s con `--fast` en RTX 5060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sunlight (Marrow, `mini32h`) | 707,9 M totales / 76,9 M activos | 4.096 | Branch C: 30,47 HellaSwag, 60,39 PIQA, 24,83 MMLU cloze | Apache-2.0 | Hugging Face (checkpoint de investigacion) |
| GPT-2 small | 124 M | 1.024 | 31,3 HellaSwag, 63,1 PIQA, 33,7 LAMBADA, 43,9 ARC-Easy | MIT (segun publicacion original) | Ampliamente disponible |
| Modelos densos de ~700 M | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con GPT-2 small muestra un rendimiento inferior en LAMBADA (26,99 frente a 33,7) y ligeramente inferior en HellaSwag y PIQA, aunque superior en ARC-Easy (44,23 frente a 43,9). Dado que el checkpoint esta en entrenamiento intermedio y no ha sido evaluado, la comparacion debe tomarse con cautela.

## Limitaciones y advertencias

- Estado de investigacion y entrenamiento intermedio: el autor indica explicitamente que los pesos no son un asistente util y que el modelo suele equivocarse en los hechos.
- Riesgo de alucinacion alto: genera ingles fluido pero con fiabilidad factual baja; MMLU cloze esta en el nivel del azar.
- Contexto limitado a 4.096 tokens, insuficiente para tareas de documentos largos o conversaciones extensas.
- Idiomas: solo se documenta generacion en ingles; no hay informacion sobre otros idiomas.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el estado del modelo lo desaconseja para produccion.
- Dependencias de entrenamiento: los kernels `--fast` requieren CUDA 12.9, CUTLASS 3.8 y sm_120; las rutas de datos del entrenador son locales y el usuario debe aportar sus propios shards de tokens.
- Varias opciones de arquitectura (Peri-LN, memoria product-key, capa de revision, capas en bucle) estan desactivadas porque no superaron sus pruebas, lo que limita la reproducibilidad de resultados con esas variantes.
- El checkpoint publicado es el paso 2.000 de una ejecucion de 20B tokens (`long1`), por lo que representa una fraccion minima del entrenamiento previsto.

## Enlaces

- Hugging Face: https://huggingface.co/Profundal/Sunlight

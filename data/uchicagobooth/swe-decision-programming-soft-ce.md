# uchicagobooth/SWE-Decision-Programming-Soft-CE

## Resumen

SWE-Decision Programming — Soft CE es un conjunto de cabezas de proyección (projection heads) entrenadas sobre embeddings congelados del codificador Qwen3-8B, desarrollado por Giulio Frey y Kawin Ethayarajh (University of Chicago). No es un modelo generativo de lenguaje: es un modelo de decisión que, dado un estado (entorno y objetivo) y una lista ordenada de opciones textuales, asigna una distribución de probabilidad sobre esas opciones para la tarea de programación dentro del benchmark SWE-Decision.

El repositorio contiene 48 checkpoints (16 escalas de entrenamiento × 3 semillas: 11, 22 y 33). Cada checkpoint pesa aproximadamente 75,6 MB y almacena únicamente dos cabezas de proyección y un parámetro escalar `logit_scale`; el codificador congelado (Qwen3-8B) y los embeddings del dataset se cargan por separado. El checkpoint por defecto (`model.safetensors`) corresponde a datos completos con semilla 11.

Su relevancia radica en que permite evaluar calibración y precisión de decisiones de programación con un coste de inferencia muy bajo una vez precalculados los embeddings, y sirve como referencia reproducible para estudiar el efecto del tamaño de datos de entrenamiento en la calibración de modelos de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de proyección MLP sobre embeddings congelados de Qwen3-8B (entrada 4096, anchura 1536, profundidad 3, GELU, LayerNorm oculta, proyección de 512 dimensiones) más `logit_scale` escalar |
| Parametros totales | 18.887.680 (según metadatos del Hub; cada checkpoint ~75,6 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana del modelo; el codificador admite cadenas de menos de 32.768 tokens sin truncado |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el codificador usa bfloat16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` y `checkpoints/<training-size>/seed-<seed>.safetensors`) |

## Arquitectura y entrenamiento

El modelo no es un transformer generativo completo, sino un conjunto de cabezas de proyección entrenadas sobre las representaciones congeladas de `Contrastive-LM/CLM-v0.1-8B`, inicializadas desde CLM-v0.1-8B, con entradas de 4096 dimensiones, anchura 1536, profundidad 3, activación GELU, LayerNorm oculta y proyecciones de 512 dimensiones. El codificador es `Qwen/Qwen3-8B` en la revisión `b968826d9c46dd6066d109eabc6255188de91218`, en bfloat16, con atención SDPA y configuración posicional original sin escalado RoPE.

El objetivo de entrenamiento es entropía cruzada frente a las distribuciones de probabilidad de un ensamblado (`target`) del dataset `uchicagobooth/SWE-Decision`. La receta de embeddings concatena `env`, dos saltos de línea y `objective` como texto de estado; cada opción se codifica de forma independiente sin prefijos de ID ni plantilla de chat, sin tokens especiales añadidos y sin truncado. Se aplica padding a la derecha, se agrupa el último token no padding, se convierte a float32, se normaliza L2, se aplica la cabeza de proyección correspondiente, se vuelve a normalizar L2 y se calcula `exp(logit_scale).clamp(max=100) × cosine_similarity`; finalmente se aplica softmax sobre las opciones en el orden almacenado. Los checkpoints se seleccionan por la entropía cruzada de validación de cada objetivo.

## Capacidades

- Clasificación y puntuación de opciones para tareas de decisión en programación: devuelve un diccionario opción-a-probabilidad y el ID de opción predicho.
- Calibración de confianza: el repositorio reporta ECE relativo al objetivo con 15 bins de igual recuento por semilla.
- Reutilización de embeddings: los vectores de estado `[batch, 4096]` y de opciones `[batch, options, 4096]` pueden pasarse directamente a la cabeza, y un banco compartido de opciones `[options, 4096]` también está soportado.
- Soporte de múltiples escalas de entrenamiento y semillas: 16 escalas × 3 semillas seleccionables mediante `--n-train` y `--seed`.
- No es un modelo generativo: no produce texto libre, no hace razonamiento multi-paso ni tool calling, y no tiene capacidades multimodales ni de audio.
- Entrada en inglés únicamente; no se declara soporte multilingüe.

## Casos de uso

- Evaluación de calibración en decisiones de programación: usar los checkpoints de distintas escalas para medir cómo evoluciona la ECE relativa al objetivo (de 2,68 % con 500 ejemplos a 0,43 % con 13.429.352) y estudiar la relación entre volumen de datos y fiabilidad de las probabilidades.
- Selección de la mejor opción en un entorno de ingeniería: dado un estado (`env` + `objective`) y un conjunto de opciones textuales, obtener la opción más probable para tareas de decisión de programación del dataset SWE-Decision.
- Investigación sobre nudges para máquinas: el modelo forma parte del trabajo "Mecha-nudges for Machines" y sirve para experimentar con la manipulación de distribuciones de decisión mediante proyecciones sobre embeddings congelados.
- Servicio de inferencia de bajo coste: una vez precalculados los embeddings con Qwen3-8B, la cabeza de ~75,6 MB puede ejecutarse en CPU (el repositorio incluye un `--self-test --device cpu` con vectores sintéticos), lo que permite desplegar la etapa de decisión sin GPU.
- Reutilización de embeddings entre checkpoints: al compartir los mismos embeddings de estado y opciones entre las 48 variantes, se pueden comparar escalas y semillas sin recomputar la codificación, útil en pipelines de evaluación por lotes.
- Integración en pipelines de análisis de decisiones de código: alimentar el modelo con pares estado/opciones extraídos de herramientas de desarrollo para obtener una distribución de probabilidad calibrada sobre alternativas, como señal auxiliar en sistemas de recomendación de acciones.

## Benchmarks y rendimiento

Medias de tres semillas sobre los objetivos de test publicados. La precisión se mide frente a `gold_label`; la entropía cruzada de test puntúa `target`; la ECE relativa al objetivo usa 15 bins de igual recuento por semilla.

| Ejemplos de entrenamiento | Precisión de test | Entropía cruzada de test (bits) | ECE relativa al objetivo |
|---:|---:|---:|---:|
| 500 | 71,30 % | 0,8956 | 2,68 % |
| 1.000 | 72,60 % | 0,8745 | 3,78 % |
| 2.000 | 74,45 % | 0,8473 | 3,12 % |
| 4.000 | 75,79 % | 0,8286 | 3,10 % |
| 8.000 | 78,07 % | 0,7906 | 2,56 % |
| 16.000 | 78,94 % | 0,7703 | 2,38 % |
| 32.000 | 80,46 % | 0,7483 | 2,04 % |
| 64.000 | 81,71 % | 0,7251 | 2,02 % |
| 128.000 | 82,72 % | 0,7011 | 3,09 % |
| 256.000 | 84,26 % | 0,6703 | 2,17 % |
| 512.000 | 85,50 % | 0,6489 | 2,03 % |
| 1.024.000 | 85,73 % | 0,6344 | 1,08 % |
| 2.048.000 | 86,66 % | 0,6230 | 0,51 % |
| 4.096.000 | 86,90 % | 0,6177 | 0,52 % |
| 8.192.000 | 86,73 % | 0,6138 | 0,37 % |
| 13.429.352 | 86,92 % | 0,6104 | 0,43 % |

Los resultados por semilla están en `results.csv` y `checkpoints.json` registra tamaño de entrenamiento, semilla, época seleccionada, métricas y checksum de cada archivo.

## Requisitos de hardware

- VRAM para la cabeza de proyección: ~75,6 MB por checkpoint en safetensors; ejecutable en CPU para el smoke test de proyección (`--self-test --device cpu`).
- VRAM para la codificación: requiere GPU con CUDA para generar embeddings con Qwen3-8B en bfloat16; el tamaño exacto de VRAM no está disponible en la información proporcionada, pero un modelo de 8B en bfloat16 implica del orden de 16 GB de pesos más memoria de activaciones.
- GPU recomendadas: no disponible de forma explícita; cualquier GPU CUDA capaz de alojar Qwen3-8B en bfloat16 (por ejemplo, A100, H100 o RTX 4090 de 24 GB) es candidata razonable, aunque el autor no publica una lista.
- Cabe en GPU de consumo: la cabeza sí (75,6 MB); el codificador de 8B en bfloat16 no cabe en GPUs de consumo de menos de 16 GB sin cuantización, y la cuantización del codificador no está documentada.
- Opciones de despliegue: script `inference.py` del propio repositorio con `huggingface_hub`; interfaz Python `DecisionModel` y `FrozenEncoder`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El repositorio indica que los embeddings repetidos exactos pueden cachearse y que pueden reutilizarse entre todos los checkpoints.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El modelo pertenece a una categoría específica (cabezas de proyección de decisión sobre embeddings congelados) sin alternativas identificadas en la documentación proporcionada. Como referencia interna, el propio repositorio compara sus 16 escalas de entrenamiento entre sí (véase la tabla de benchmarks).

## Limitaciones y advertencias

- No es un modelo generativo: no genera texto, código ni razonamiento; solo puntúa opciones predefinidas.
- Dependencia estricta de la receta de embeddings: cualquier desviación (plantilla de chat, prefijos de ID, truncado, padding incorrecto, pooling distinto del último token no padding) invalida las probabilidades.
- Idioma: solo inglés (`en`); no hay soporte declarado para otros idiomas.
- Alcance de tarea: entrenado exclusivamente para la tarea `programming` del dataset SWE-Decision; no se documenta generalización a otras tareas.
- Sesgos: no se documentan sesgos específicos, pero el modelo hereda los del codificador Qwen3-8B y los del dataset `uchicagobooth/SWE-Decision`.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución del dataset; la ECE relativa al objetivo varía entre 0,37 % y 3,78 % según la escala.
- Restricciones de licencia: Apache 2.0, con atribución a Contrastive Language Models y Qwen3-8B según `NOTICE`; el uso comercial está permitido por la licencia, pero deben respetarse las licencias de los modelos base.
- Caveat de producción: el codificador debe fijarse a la revisión exacta `b968826d9c46dd6066d109eabc6255188de91218`; usar otra revisión cambia los embeddings y degrada los resultados.
- El checkpoint por defecto es datos completos con semilla 11; para reproducir las medias de tres semillas hay que evaluar las semillas 11, 22 y 33.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uchicagobooth/SWE-Decision-Programming-Soft-CE
- Dataset SWE-Decision: https://huggingface.co/datasets/uchicagobooth/SWE-Decision
- Esquema del dataset: https://huggingface.co/datasets/uchicagobooth/SWE-Decision#schema
- Modelo base Contrastive-LM/CLM-v0.1-8B: https://huggingface.co/Contrastive-LM/CLM-v0.1-8B
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Proyecto Contrastive Language Models: https://contrastive-lm.notion.site/
- Ficheros del repositorio: `inference.py`, `requirements.txt`, `example.json`, `results.csv`, `checkpoints.json`, `LICENSE`, `NOTICE` (disponibles en la URL del modelo)

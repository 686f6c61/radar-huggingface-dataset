# xkucht04/AF-experiments

## Resumen

AF-97M es un experimento de investigación publicado en Hugging Face por el usuario xkucht04 bajo el identificador `xkucht04/AF-experiments`. No es un modelo listo para producción, sino un conjunto de checkpoints de entrenamiento (estados completos de PyTorch con optimizador incluido) que compara tres variantes de entrenamiento sobre una arquitectura transformer tipo GPT-2: backpropagation ordinaria (BP), Anticipated Feedback (AF) y una corrección local basada en el historial del optimizador (fixed, off, taper).

El modelo tiene 97.194.240 parámetros, 48 capas organizadas en cuatro grupos, 384 canales, 24 cabezas de atención y 12 cabezas key/value. Usa los token IDs de GPT-2, una longitud de contexto de 512 tokens y ventanas de ocho documentos por actualización. El objetivo del estudio es medir bits per byte (BPB) de desarrollo sobre 250 documentos de FineWeb, comparando políticas al mismo paso y semilla.

Su relevancia es metodológica: explora si una señal de gradiente anticipada o corregida localmente puede competir con backpropagation estándar en un presupuesto de entrenamiento fijo (20.000 pasos, 81.920.000 objetivos). El repositorio ocupa 20,6 GB y contiene checkpoints de las semillas 610, 611 y 612.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2, 48 capas en cuatro grupos, 384 canales, 24 cabezas de atención, 12 cabezas key/value |
| Parametros totales | 97.194.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tokenizador GPT-2, entrenado sobre FineWeb en inglés) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints de PyTorch (`.pt`) con estado completo de entrenamiento (modelo, optimizador AdamW, colas de replay, estados del generador, digest del orden de datos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT-2 con pesos atados (tied embeddings), 48 capas distribuidas en cuatro grupos, dimensión de modelo de 384 canales, 24 cabezas de atención y 12 cabezas key/value (atención con grouped-query). El tokenizador es el de GPT-2 y la ventana de contexto es de 512 tokens, con ocho ventanas por actualización.

El entrenamiento se realizó sobre ventanas de FineWeb (shard `fineweb_train_000001.bin` del dataset `kjj0/fineweb10B-gpt2`), con 20.000 pasos que cubren 81.920.000 objetivos. Se comparan varias políticas: BP ordinaria, AF (con un ancla inmediata cada diez actualizaciones), y una corrección fija que proyecta la entrada de la última matriz feed-forward del grupo local a través del primer momento de Adam dividido elemento a elemento por la raíz cuadrada del segundo momento más 1e-8, normaliza el vector y resta el 10% de la norma del gradiente predicho en actualizaciones ordinarias. Las variantes `off` y `taper` parten del estado fijo en el paso 10.000; `off` desactiva la corrección y `taper` reduce linealmente su coeficiente hasta cero en el paso 20.000. La semilla 610 completó los 20.000 pasos; las semillas 611 y 612 se pausaron en el paso 2.000 con el mismo calendario.

## Capacidades

- Generación de texto autorregresiva con tokenizador GPT-2 y contexto de 512 tokens.
- Modelo de lenguaje de escala pequeña (97M parámetros) entrenado sobre FineWeb; útil como banco de pruebas de algoritmos de entrenamiento, no como asistente general.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agente.
- No dispone de visión, audio ni multimodalidad.
- Capacidad multilingüe no documentada; el corpus de entrenamiento (FineWeb) es predominantemente en inglés.
- El checkpoint incluye el optimizador AdamW y el estado completo, lo que permite reanudar entrenamiento con backpropagation ordinaria mediante el loader portable `load97.py`.

## Casos de uso

- Reproducción de experimentos de entrenamiento: cargar los checkpoints `fixed`, `af`, `bp`, `off` y `taper` de la semilla 610 en el paso 20.000 para comparar BPB de desarrollo (1,483997 para BP frente a 1,537975 para AF) y analizar el efecto de cada política.
- Investigación sobre reglas de actualización alternativas: usar el estado completo (optimizador, colas de replay, RNG) para continuar el entrenamiento con el trainer AF original y validar si la corrección local escala a pasos adicionales.
- Estudio de estabilidad entre semillas: comparar los checkpoints de las semillas 611 y 612 en el paso 2.000 (BPB entre 1,851849 y 1,892506) para medir varianza inicial de cada política.
- Benchmark de infraestructura de carga de checkpoints: el repositorio incluye `manifest.json` con SHA-256 y un loader portable (`load97.py`) que verifica integridad y restaura modelo y optimizador, útil para probar pipelines de descarga y verificación en el Hub.
- Fine-tuning de un modelo pequeño de 97M parámetros sobre un dominio concreto partiendo de un checkpoint verificado, eligiendo un nuevo calendario de learning rate (el último paso del estudio ya alcanza el suelo del calendario).
- Validación de implementaciones de inferencia: el checkpoint `fixed` del paso 10.000 reprodujo los hashes de modelo y decoder del paso 10.500 en el trainer original, y el loader portable coincidió exactamente con los logits de referencia en una comprobación CPU de tres tokens, por lo que sirve como fixture de regresión.

## Benchmarks y rendimiento

Los únicos datos publicados son bits per byte (BPB) de desarrollo sobre 250 documentos de FineWeb. Menor es mejor.

| Semilla | Política | Paso | Dev BPB |
|---:|---|---:|---:|
| 610 | af | 20000 | 1,537975 |
| 610 | bp | 20000 | 1,483997 |
| 610 | fixed | 10000 | 1,672838 |
| 610 | fixed | 20000 | 1,532792 |
| 610 | off | 20000 | 1,537979 |
| 610 | taper | 20000 | 1,534421 |
| 611 | af | 2000 | 1,891273 |
| 611 | bp | 2000 | 1,855233 |
| 611 | fixed | 2000 | 1,864938 |
| 612 | af | 2000 | 1,892506 |
| 612 | bp | 2000 | 1,851849 |
| 612 | fixed | 2000 | 1,864998 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 97,2M de parámetros en FP32 (unos 389 MB de pesos) y AdamW (dos momentos adicionales, unos 778 MB), el estado completo ronda 1,2 GB más buffers y colas de replay.
- GPU recomendadas: no especificadas; el repo menciona un entorno CUDA para el trainer AF original, sin detallar modelo de GPU.
- Cabe en GPU consumer: sí, por tamaño de parámetros, aunque no hay validación publicada en GPU concreta.
- Opciones de despliegue: el loader portable `load97.py` con PyTorch 2.8, NumPy y `huggingface_hub` (Python 3.11 o superior) para inferencia con backpropagation ordinaria. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni conversión a GGUF o safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría (por ejemplo, GPT-2 small de 124M u otros transformers de ~100M parámetros); el propio estudio solo compara políticas de entrenamiento internas (BP, AF, fixed, off, taper) sobre la misma arquitectura.

## Limitaciones y advertencias

- No es un modelo de producción: es un artefacto de investigación con checkpoints de entrenamiento, no un modelo instruido ni alineado (sin RLHF/DPO documentado).
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier uso fuera de investigación.
- Los checkpoints son estados completos de PyTorch con objetos Python y NumPy; solo deben deserializarse archivos de confianza y verificando el SHA-256 contra `manifest.json`.
- El loader portable no implementa el trainer AF experimental; la continuación exacta de AF requiere ese trainer, su fixture de evaluación, el entorno CUDA correspondiente y el mismo shard de FineWeb.
- Para reanudar hay que restaurar optimizador y RNG antes de la siguiente actualización, preservar la permutación original y usar el horizonte de 20.000 pasos; para un fine-tuning nuevo hay que elegir un calendario de learning rate distinto porque el último paso ya alcanza el suelo.
- Contexto limitado a 512 tokens, insuficiente para tareas de contexto largo.
- Idiomas soportados no documentados; el entrenamiento con FineWeb es principalmente en inglés.
- Riesgo de alucinación no evaluado; no hay benchmarks de calidad generativa.
- Las semillas 611 y 612 están incompletas (pausadas en el paso 2.000), por lo que las comparativas entre semillas solo son válidas a ese paso.
- Los resultados muestran que BP ordinaria obtiene mejor BPB que las variantes AF en todos los pasos comparados de la semilla 610 (1,483997 frente a 1,537975 en el paso 20.000), lo que debe tenerse en cuenta al interpretar el estudio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xkucht04/AF-experiments
- Métricas emparejadas: https://huggingface.co/xkucht04/AF-experiments/blob/main/AF-97M/results.csv
- Manifiesto de checkpoints: https://huggingface.co/xkucht04/AF-experiments/blob/main/AF-97M/manifest.json
- Loader portable: https://huggingface.co/xkucht04/AF-experiments/blob/main/AF-97M/load97.py
- Shard de FineWeb usado: https://huggingface.co/datasets/kjj0/fineweb10B-gpt2/blob/889765ea1f903759787add96995d81171b632d0c/fineweb_train_000001.bin

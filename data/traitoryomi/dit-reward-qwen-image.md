# TraitorYomi/DiT-Reward-Qwen-Image

## Resumen

DiT-Reward-Qwen-Image es un modelo de recompensa (reward model) para puntuar pares imagen-texto, desarrollado por TraitorYomi como publicación oficial del trabajo DiT-Reward (ICLR 2027). No es un pipeline de generación de imágenes: recibe una imagen y su prompt textual y devuelve una puntuación escalar que indica la preferencia predicha por el modelo. La puntuación es relativa a este reward model concreto y no está calibrada frente a otros.

El modelo se construye sobre el backbone Qwen/Qwen-Image, un diffusion transformer de aproximadamente 28.870 millones de parámetros totales, y añade una cabeza MLP de recompensa que consume características extraídas de los bloques 29, 39, 49 y 59 del transformer. El repositorio ocupa 57,7 GB e incluye todos los tensores necesarios (transformer, VAE, codificador de texto Qwen, normalización y cabeza de recompensa), por lo que no requiere descargar los pesos originales de Qwen.

Su relevancia práctica radica en que permite puntuar imágenes generadas o candidatas frente a prompts en pipelines de optimización, filtrado de datos o evaluación de modelos de difusión, con una implementación de inferencia autocontenida y verificación de integridad por SHA-256.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (backbone Qwen/Qwen-Image) con cabeza MLP de recompensa (1536 → 384 → 1, GELU) sobre características de los bloques 29, 39, 49 y 59 |
| Parámetros totales | 28.868.951.348 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 para los pesos; MIT para el código Python (LICENSE-code) |
| Formato de pesos | safetensors (shards sin recodificación de tensores), librería pytorch |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen-Image, un diffusion transformer de ~28,9 mil millones de parámetros. Sobre él se extraen características de los bloques zero-indexados [29, 39, 49, 59], que se concatenan tras pooling y normalización, y se pasan por una MLP de recompensa con capas 1536 → 384 → 1, activación GELU y dropout en entrenamiento. El pipeline de inferencia conserva la muestreo posterior del VAE original, el ruido de flow matching con coeficiente 0,005, la codificación completa del prompt y los hooks de características. Se exige condicionamiento textual real: no se permite un fallback silencioso solo de visión.

El checkpoint se obtuvo por interpolación lineal de parámetros en fp32 de tres checkpoints fuente (pasos 13400, 14000 y 13800) con pesos 0,5, 0,4 y 0,1. El preprocesado de imagen es redimensionado bicúbico del lado corto a 512, recorte central a 512×512, RGB y normalización a [-1, 1]. Los pesos se distribuyen en shards sin recodificar tensores, conservando nombres, dtypes, formas y bytes; solo se eliminó metadatos identificativos de cabecera y se registran hashes anónimos en `checkpoint_provenance.json`. No se incluyen estados de optimizador, argumentos de entrenamiento originales ni logs. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Puntuación escalar de pares imagen-texto (image-text scoring) mediante un reward model.
- Evaluación de preferencia de imágenes generadas frente a un prompt textual.
- Extracción de características multi-bloque del diffusion transformer (bloques 29, 39, 49, 59).
- Procesamiento de lotes mediante `batch_size` y entrada por JSONL con registros `{"image": ..., "prompt": ...}`.
- Verificación de integridad de shards mediante manifiesto SHA-256 (`--verify-hashes`).
- Rechazo de checkpoints incompletos o con formas inconsistentes y de pesos o puntuaciones no finitas.
- No dispone de generación de imágenes, tool calling, agentes, visión general ni modo de razonamiento; su única salida es una puntuación de recompensa.

## Casos de uso

- Filtrado de datasets de imágenes sintéticas: puntuar cada par imagen-prompt y descartar muestras con recompensa baja antes de entrenar o publicar un dataset, usando el scoring por lotes vía JSONL.
- Selección de candidatos en generación de imágenes: dado un prompt y varias imágenes candidatas, ordenarlas por puntuación para elegir la mejor sin intervención humana.
- Evaluación automática de modelos de difusión: comparar la distribución de recompensas de dos generadores sobre el mismo conjunto de prompts para detectar regresiones tras un cambio de checkpoint.
- Optimización guiada por recompensa: usar la puntuación como señal en bucles de búsqueda o refinamiento de prompts e imágenes, aprovechando que la inferencia es autocontenida y determinista con semilla fija.
- Control de calidad en pipelines de contenido: verificar que las imágenes publicadas se corresponden con su texto asociado, rechazando pares con puntuación anómala.
- Investigación en reward modeling para difusión: reproducir el forward de recompensa con `qwen_reward_model.py` y los hooks de características para estudiar qué bloques contribuyen a la preferencia.
- Auditoría de integridad en producción: desplegar la verificación SHA-256 de shards como paso previo a la carga del modelo en entornos con requisitos de cadena de custodia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la publicación del checkpoint no reclama ningún resultado nuevo de benchmark; `verification.json` recoge el entorno de ejecución probado y una verificación de inferencia pequeña, no una reevaluación completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 57,7 GB y la model card advierte de que la VRAM depende del backbone y de la longitud de los prompts, recomendando empezar con `batch_size=1`.
- GPU recomendadas: no disponibles en la información proporcionada; se requiere PyTorch con CUDA compatible (`--device cuda`).
- Cabe en GPU de consumo: no disponible; por el tamaño del backbone (~28,9 mil millones de parámetros) y el peso del repositorio, no es esperable que quepa en GPU de consumo sin cuantización, y no se documentan tipos de cuantización.
- Opciones de despliegue: inferencia propia mediante `inference.py` y la clase `DiTReward` del repositorio, con entorno Python 3.10+ y `requirements-inference.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se advierte que las puntuaciones repetidas independientemente no tienen por qué ser idénticas bit a bit por el muestreo estocástico de latentes/ruido y los kernels de GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (reward models para difusión) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Las puntuaciones solo son comparables dentro de este modelo: no están calibradas frente a otros reward models.
- No es un pipeline de generación de imágenes; usarlo como tal no es válido.
- El condicionamiento textual es obligatorio: no existe fallback solo de visión.
- La inferencia es estocástica (muestreo posterior del VAE y ruido de flow matching con coeficiente 0,005); para reproducibilidad hay que fijar semilla y registrar batch size, orden de evaluación, dispositivo y versiones de dependencias.
- Solo se declara soporte de inglés; no hay información sobre otros idiomas.
- Riesgo de sesgo y de alucinación en la puntuación: no se documentan análisis de sesgo ni tasas de error en la información disponible.
- Licencia: pesos bajo Apache-2.0 (con LICENSE y NOTICE) y código Python bajo MIT (LICENSE-code); los pesos conservan la licencia upstream de Qwen.
- No se incluyen estados de optimizador, argumentos de entrenamiento ni logs, lo que limita la reproducibilidad completa del entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/TraitorYomi/DiT-Reward-Qwen-Image
- Paper: https://arxiv.org/abs/2606.23626
- Código y documentación: https://github.com/yomi1117/DiT-Reward
- Modelo base: https://huggingface.co/Qwen/Qwen-Image
